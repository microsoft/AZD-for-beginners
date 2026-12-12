# Tanulási útmutató – átfogó tanulási célok

**Tanulási útvonal navigációja**
- **📚 Kurzus kezdőlapja**: [AZD kezdőknek](../README.md)
- **📖 Tanulás megkezdése**: [1. fejezet: Alapok és gyors kezdés](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Haladás nyomon követése**: [Kurzus teljesítése](../README.md#-course-completion--certification)

## Bevezetés

Ez az átfogó tanulási útmutató rendszerezett tanulási célokat, kulcsfogalmakat, gyakorlófeladatokat és értékelési anyagokat kínál, hogy segítsen elsajátítani az Azure Developer CLI használatát (azd). Az útmutató segítségével nyomon követheti a haladását, és meggyőződhet arról, hogy minden fontos témát áttekintett.

## Tanulási célok

Az útmutató elvégzésével Ön képes lesz:
- Az Azure Developer CLI alapvető és haladó fogalmainak elsajátítására
- Azure-alkalmazások üzembe helyezésére és kezelésére szolgáló gyakorlati készségek fejlesztésére
- Magabiztosabbá válni az üzembe helyezések hibaelhárításában és optimalizálásában
- Az éles környezetre kész üzembehelyezési gyakorlatok és biztonsági szempontok megértésére

## Tanulási eredmények

A tanulási útmutató összes szakaszának elvégzése után Ön képes lesz:
- Teljes alkalmazásarchitektúrák megtervezésére, üzembe helyezésére és kezelésére az azd használatával
- Átfogó monitorozási, biztonsági és költségoptimalizálási stratégiák megvalósítására
- Összetett üzembehelyezési problémák önálló elhárítására
- Egyéni sablonok készítésére és az azd közösségéhez való hozzájárulásra

## A tanulás 8 fejezetből álló felépítése

Használja az [dátummal ellátott mintarekord ellenőrzését](../examples/VALIDATION.md) ezen útmutató mellett.
Az útmutató decemberi alapverziója **azd 1.40.2**; a Foundry csomag
**1.37.0-s minimumkövetelménye** nem a legújabb verzióra vonatkozó állítás. A smoke teszt egy működő szolgáltatás egyszerű ellenőrzése,
például az állapotválaszának vizsgálata. A sikeres build
önmagában nem bizonyítja, hogy a szolgáltatás üzembe helyezhető vagy működik.

Kezdje a [helyi alkalmazások tanulási útvonalával](../examples/README.md#recommended-learning-path).
Használjon generált bemeneteket és Microsoft Entra-hitelesítést, ne tárolt API-kulcsokat vagy valódi ügyféladatokat. A kiskereskedelmi váz és a külső projektek
megvalósítási, csomaghálózati és üzembehelyezési korlátai különböznek; az
rögzített bizonyítékok alapján válasszon gyakorlatot, és ne feltételezze, hogy
minden példa változtatás nélkül
futtatható.

### 1. fejezet: Alapok és gyors kezdés (1. hét)
**Időtartam**: 75–120 perc, az első üzembe helyezéssel együtt | **Nehézség**: ⭐

#### Tanulási célok
- Az Azure Developer CLI alapfogalmainak és terminológiájának megértése
- Az AZD sikeres telepítése és konfigurálása a fejlesztői platformon
- Az első alkalmazás üzembe helyezése meglévő sablon használatával
- Az AZD parancssori felületének hatékony használata

#### Elsajátítandó kulcsfogalmak
- Az AZD-projekt felépítése és összetevői (azure.yaml, infra/, src/)
- Sablonalapú üzembehelyezési munkafolyamatok
- A környezetkonfiguráció alapjai
- Erőforráscsoportok és előfizetések kezelése

#### Gyakorlati feladatok
1. **A telepítés ellenőrzése**: Telepítse az AZD-t, és ellenőrizze a következővel: `azd version`
2. **Első üzembe helyezés**: Helyezze üzembe a [helyi Flask API-t](../../../examples/container-app/simple-flask-api) és ellenőrizze az állapotát, valamint a CRUD-válaszokat; ne az archivált todo-sablonokkal kezdje
3. **Környezet beállítása**: Konfigurálja az első környezeti változóit
4. **Erőforrások feltérképezése**: Tekintse meg az üzembe helyezett erőforrásokat az Azure Portalon
5. **Fejlesztői környezet**: Ellenőrizze a `azd version` következőt a [dev containerben](../docs/chapter-01-foundation/dev-containers.md); különböztesse meg a lemezkép buildjének sikerét a létrehozás utáni beállításoktól és az interaktív indítástól
6. **Törlés ellenőrzése**: Tekintse át a `azd down` kiválasztott környezethez tartozó beállítást, és erősítse meg, hogy az erőforrásai eltűnnek; ne törölje automatikusan vagy véglegesen az újrahasznált projekteket

#### Ellenőrző kérdések
- Melyek az AZD-projekt alapvető összetevői?
- Hogyan inicializálhat új projektet sablonból?
- Mi a különbség a `azd up` és a `azd deploy`?
- között? Hogyan kezelhet több környezetet az AZD-vel?

---

### 2. fejezet: AI-központú fejlesztés (2. hét)
**Időtartam**: 4–5 óra, a műhellyel együtt | **Nehézség**: ⭐⭐

#### Tanulási célok
- A Microsoft Foundry-szolgáltatások integrálása az AZD-munkafolyamatokba
- Használja a GA `microsoft.foundry` csomagot AZD 1.37.0 vagy újabb verzióval hosztolt ügynökök fejlesztéséhez
- AI-alapú alkalmazások üzembe helyezése és konfigurálása
- A RAG (visszakereséssel támogatott generálás) megvalósítási mintáinak megértése
- AI-modellek üzembe helyezése és méretezése

#### Elsajátítandó kulcsfogalmak
- A Microsoft Foundry Models szolgáltatás integrálása és API-kezelés
- Az AI Search konfigurálása és vektorindexelés
- Modell-üzembehelyezési stratégiák és kapacitástervezés
- AI-alkalmazások monitorozása és teljesítményoptimalizálása
- A helyi Agent Inspector és a felhőbeli nyomkövetések, a forráskód üzembe helyezése, valamint az értékelési eszközök verziókezelése közötti különbség

#### Gyakorlati feladatok
1. **Jelszó nélküli csevegés**: Kövesse a [helyi chat CLI](../../../examples/azure-openai-chat) útmutatóját a dedikált erőforrások létrehozásához, majd ellenőrizzen egy szintetikus választ és beszélgetési előzményt
2. **Nem kötelező RAG-projekt**: Tekintse át a [Search + OpenAI üzembehelyezési tervet](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) a generált dokumentumok indexelése előtt; a háttérprogram-lemezkép buildje nem igazolja a teljes alkalmazás működését
3. **Modellkonfiguráció**: Állítson be több, különböző célú AI-modellt
4. **AI-monitorozás**: Valósítsa meg az Application Insights használatát AI-munkaterhelésekhez
5. **GA hosztolt ügynök**: Kövesse a [hosztolt ügynökökhöz készült útmutatót](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); hasonlítsa össze a helyi és felhőbeli válaszokat, tekintsen át egy értékelési eredményt, és ellenőrizze a törlés felelősségi körét

#### Ellenőrző kérdések
- Hogyan konfigurálhatja a Microsoft Foundry Models szolgáltatásait egy AZD-sablonban?
- Melyek a RAG-architektúra fő összetevői?
- Hogyan kezelheti az AI-modellek kapacitását és méretezését?
- Mely monitorozási mérőszámok fontosak az AI-alkalmazásoknál?
- Mely bővítményeket tartalmazza a `microsoft.foundry`csomag, és miért külön telepítendők az értékelések?
- Miért járnak továbbra is Azure-modellköltséggel a helyi ügynöktesztek?
- Mit hagy hátra a `azd down` meglévő Foundry-projekt újrahasználatakor?
- Miért nem bizonyítja egy működő helyi chat CLI, hogy hosztolt ügynök- vagy RAG-alkalmazást telepítettek?

---

### 3. fejezet: Konfiguráció és hitelesítés (3. hét)
**Időtartam**: 90–150 perc, az integrációs gyakorlattal együtt | **Nehézség**: ⭐⭐

#### Tanulási célok
- A környezetkonfigurációs és -kezelési stratégiák elsajátítása
- Biztonságos hitelesítési minták és felügyelt identitás megvalósítása
- Erőforrások rendszerezése megfelelő elnevezési konvenciókkal
- Többkörnyezetes üzembe helyezések konfigurálása (dev, staging, prod)

#### Elsajátítandó kulcsfogalmak
- Környezeti hierarchia és a konfigurációk elsőbbségi sorrendje
- Felügyelt identitással és szolgáltatásnévvel történő hitelesítés
- A Key Vault integrálása titkok kezeléséhez
- Környezetspecifikus paraméterek kezelése

#### Gyakorlati feladatok
1. **Több környezet beállítása**: Konfigurálja a dev, staging és prod környezeteket
2. **Biztonsági konfiguráció**: Valósítsa meg a felügyelt identitással történő hitelesítést
3. **Titkok kezelése**: Integrálja az Azure Key Vaultot az érzékeny adatok kezeléséhez
4. **Paraméterek kezelése**: Hozzon létre környezetspecifikus konfigurációkat

#### Ellenőrző kérdések
- Hogyan konfigurálhat különböző környezeteket az AZD-vel?
- Milyen előnyei vannak a felügyelt identitás használatának a szolgáltatásnevekkel szemben?
- Hogyan kezelheti biztonságosan az alkalmazás titkait?
- Mi az AZD konfigurációs hierarchiája?

---

### 4. fejezet: Infrastruktúra kódként és üzembe helyezés (4–5. hét)
**Időtartam**: 2–3 óra olvasás; számoljon további üzembehelyezési idővel | **Nehézség**: ⭐⭐⭐

#### Tanulási célok
- Bicep-infrastruktúrasablonok létrehozása és testreszabása
- Haladó üzembehelyezési minták és munkafolyamatok megvalósítása
- Az erőforrások kiépítési stratégiáinak megértése
- Skálázható, több szolgáltatásból álló architektúrák tervezése

- Konténerizált alkalmazások üzembe helyezése az Azure Container Apps és az AZD használatával


#### Elsajátítandó kulcsfogalmak
- A Bicep-sablonok felépítése és bevált módszerek
- Erőforrás-függőségek és az üzembe helyezés sorrendje
- Paraméterfájlok és a sablonok modularitása
- Egyéni hookok és üzembehelyezési automatizálás
- Konténeralkalmazások üzembehelyezési mintái (gyors kezdés, éles környezet, mikroszolgáltatások)

#### Gyakorlati feladatok
1. **Egyéni sablon létrehozása**: Készítsen több szolgáltatásból álló alkalmazássablont
2. **Bicep mesterfokon**: Hozzon létre moduláris, újrafelhasználható infrastruktúra-összetevőket
3. **Üzembehelyezési automatizálás**: Valósítsa meg az üzembe helyezés előtti és/utáni hookokat
4. **Architektúra tervezése**: Helyezzen üzembe összetett mikroszolgáltatás-architektúrát
5. **Konténeralkalmazás üzembe helyezése**: Helyezze üzembe a [Simple Flask API](../../../examples/container-app/simple-flask-api) és a [Microservices Architecture](../../../examples/container-app/microservices) példákat az AZD használatával

#### Ellenőrző kérdések
- Hogyan hozhat létre egyéni Bicep-sablonokat az AZD-hez?
- Melyek az infrastruktúrakód rendszerezésének bevált módszerei?
- Hogyan kezelhetők az erőforrás-függőségek a sablonokban?
- Mely üzembehelyezési minták támogatják a leállás nélküli frissítéseket?

---

### 5. fejezet: Többügynökös AI-megoldások (6–7. hét)
**Időtartam**: 2–3 óra | **Nehézség**: ⭐⭐⭐⭐

#### Tanulási célok
- Többügynökös AI-architektúrák tervezése és megvalósítása
- Az ügynökök összehangolásának és kommunikációjának vezénylése
- Az éles üzem előtt szükséges megvalósítási és monitorozási feladatok felismerése
- Az ügynökök specializációjának és munkafolyamat-mintáinak megértése
- Konténerizált mikroszolgáltatások integrálása többügynökös megoldások részeként

#### Elsajátítandó kulcsfogalmak
- Többügynökös architektúraminták és tervezési alapelvek
- Ügynökkommunikációs protokollok és adatáramlás
- AI-ügynökök terheléselosztási és méretezési stratégiái
- Többügynökös rendszerek éles környezeti monitorozása
- Szolgáltatások közötti kommunikáció konténerizált környezetben

#### Gyakorlati feladatok
1. **Kiskereskedelmi architektúra áttekintése**: Elemezze a kiskereskedelmi tervet, és azonosítsa, mely alkalmazás-összetevőket kell megvalósítani az üzembe helyezés előtt
2. **Ügynökök megtervezése**: Határozza meg a Customer és Inventory ügynökök működését megvalósítási feladatként; a kiskereskedelmi konténerek nem tartalmaznak ügynökkódot
3. **Architektúra méretezése**: Készítsen terheléselosztási és feladatátvételi tesztterveket ahelyett, hogy feltételezné ezek meglétét
4. **Éles környezeti monitorozás**: Határozza meg a monitorozási és riasztási követelményeket; az Application Insights kiépítése nem biztosítja egy alkalmazás műszerezését
5. **Mikroszolgáltatások integrációja**: Bővítse ki a [Microservices Architecture](../../../examples/container-app/microservices) példát ügynökalapú munkafolyamatok támogatásával
6. **Nem kötelező modellteszt**: Tekintse át a kiskereskedelmi [szintetikus következtetés-ellenőrzőt](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) külön jóváhagyott kiépítés után; mind a négy üzembe helyezés szükséges, a modellkövetkeztetés pedig nem teljes körű ügynökteszt

#### Ellenőrző kérdések
- Hogyan tervezhet hatékony kommunikációs mintákat több ügynök között?
- Melyek az AI-ügynökök munkaterhelésének méretezésével kapcsolatos fő szempontok?
- Hogyan monitorozhat és háríthat el hibákat többügynökös AI-rendszerekben?
- Milyen éles környezeti minták biztosítják az AI-ügynökök megbízhatóságát?

---

### 6. fejezet: Üzembe helyezés előtti ellenőrzés és tervezés (8. hét)
**Időtartam**: 2–4 óra olvasás; számoljon további idővel az átdolgozott laborfeladatokhoz | **Nehézség**: ⭐⭐

#### Tanulási célok
- Átfogó kapacitástervezés és erőforrás-ellenőrzés elvégzése
- A költséghatékonyság szempontjából optimális Azure SKU-k kiválasztása
- Automatizált előzetes ellenőrzések és validálás megvalósítása
- Üzembe helyezések tervezése költségoptimalizálási stratégiákkal

#### Elsajátítandó kulcsfogalmak
- Azure-erőforráskvóták és kapacitáskorlátok
- SKU-kiválasztási szempontok és költségoptimalizálás
- Automatizált ellenőrző szkriptek és tesztelés
- Üzembehelyezési tervezés és kockázatértékelés

#### Gyakorlati feladatok
1. **Kapacitáselemzés**: Elemezze alkalmazásai erőforrásigényét
2. **SKU-optimalizálás**: Hasonlítsa össze, majd válassza ki a költséghatékony szolgáltatási szinteket
3. **Validálás automatizálása**: Valósítson meg üzembe helyezés előtti ellenőrző szkripteket
4. **Költségtervezés**: Készítsen üzembehelyezési költségbecsléseket és költségkereteket

#### Ellenőrző kérdések
- Hogyan ellenőrizheti az Azure-kapacitást üzembe helyezés előtt?
- Milyen tényezők befolyásolják az SKU kiválasztását?
- Hogyan automatizálhatja az üzembe helyezés előtti validálást?
- Milyen stratégiákkal optimalizálhatók az üzembehelyezési költségek?
- Miért fordulhat elő, hogy az ARM-validálás és a rendelkezésre álló modellkvóta rendben van, a szolgáltatás mégis elutasítja a kiépítést?
- Mit kell tennie, ha az Azure kapacitáshiány helyett fiókszintű kiépítési korlátozást jelez?

---

### 7. fejezet: Hibaelhárítás és hibakeresés (9. hét)
**Időtartam**: 1–1,5 óra | **Nehézség**: ⭐⭐

#### Tanulási célok
- Rendszeres hibakeresési megközelítések kidolgozása AZD-üzembe helyezésekhez
- Gyakori üzembehelyezési és konfigurációs problémák megoldása
- AI-specifikus problémák és teljesítményproblémák hibakeresése
- Monitorozás és riasztás megvalósítása a problémák proaktív észleléséhez

#### Elsajátítandó kulcsfogalmak
- Diagnosztikai technikák és naplózási stratégiák
- Gyakori hibaminták és megoldásaik
- Teljesítmény-monitorozás és -optimalizálás
- Incidenskezelési és helyreállítási eljárások

#### Gyakorlati feladatok
1. **Diagnosztikai készségek**: Gyakoroljon szándékosan hibás üzembe helyezésekkel
2. **Naplóelemzés**: Használja hatékonyan az Azure Monitort és az Application Insightst
3. **Teljesítményhangolás**: Optimalizálja a lassan működő alkalmazásokat
4. **Helyreállítási eljárások**: Valósítson meg biztonsági mentési és vészhelyreállítási megoldást
5. **Biztonságos hibakezelés**: Távolítsa el a bizalmas adatokat a diagnosztikából; szolgáltatásoldali kiépítési korlátozás esetén álljon le, és forduljon az Azure ügyfélszolgálatához ahelyett, hogy identitás-, régió- vagy API-módosításokkal próbálná megkerülni azt

#### Ellenőrző kérdések
- Melyek az AZD-üzembe helyezések leggyakoribb hibái?
- Hogyan háríthatja el a hitelesítési és engedélyezési problémákat?
- Milyen monitorozási stratégiák segítenek megelőzni az éles környezeti problémákat?
- Hogyan optimalizálhatja az alkalmazások teljesítményét az Azure-ban?

---

### 8. fejezet: Éles környezeti és nagyvállalati minták (10–11. hét)
**Időtartam**: 2–3 óra | **Nehézség**: ⭐⭐⭐⭐

#### Tanulási célok
- Nagyvállalati szintű üzembehelyezési stratégiák megvalósítása
- Biztonsági minták és megfelelőségi keretrendszerek tervezése
- Monitorozás, irányítás és költségkezelés kialakítása
- Skálázható CI/CD-folyamatok létrehozása AZD-integrációval
- Bevált módszerek alkalmazása éles környezetű konténeralkalmazások üzembe helyezéséhez (biztonság, monitorozás, költség, CI/CD)

#### Elsajátítandó kulcsfogalmak
- Nagyvállalati biztonsági és megfelelőségi követelmények
- Irányítási keretrendszerek és szabályzatok megvalósítása
- Haladó monitorozás és költségkezelés
- CI/CD-integráció és automatizált üzembehelyezési folyamatok
- Kék-zöld és kanári üzembehelyezési stratégiák konténerizált munkaterhelésekhez

#### Gyakorlati feladatok
1. **Nagyvállalati biztonság**: Valósítson meg átfogó biztonsági mintákat
2. **Irányítási keretrendszer**: Állítsa be az Azure Policyt és az erőforrás-kezelést
3. **Haladó monitorozás**: Hozzon létre irányítópultokat és automatizált riasztásokat
4. **CI/CD-integráció**: Készítsen automatizált üzembehelyezési folyamatokat
5. **Éles üzemi Container Apps**: Alkalmazzon biztonsági, monitorozási és költségoptimalizálási megoldásokat a következő [Microservices Architecture](../../../examples/container-app/microservices) példára

#### Feladatok
- Hogyan valósítható meg vállalati szintű biztonság az AZD-telepítésekben?
- Milyen irányítási minták biztosítják a megfelelőséget és a költségkontrollt?
- Hogyan tervezhető skálázható monitorozás éles rendszerekhez?
- Milyen CI/CD-minták működnek a legjobban az AZD-munkafolyamatokkal?

#### Tanulási célok
- Az Azure Developer CLI alapjainak és alapfogalmainak megértése
- Az azd sikeres telepítése és konfigurálása a fejlesztői környezetben
- Az első telepítés végrehajtása meglévő sablon használatával
- Az azd projektstruktúrájának áttekintése és fő összetevőinek megértése

#### Elsajátítandó alapfogalmak
- Sablonok, környezetek és szolgáltatások
- Az azure.yaml konfigurációs struktúrája
- Alapvető azd-parancsok (init, up, down, deploy)
- Az infrastruktúra kódként (IaC) alapelvei
- Azure-hitelesítés és -engedélyezés

#### Gyakorlófeladatok

**1.1. feladat: Telepítés és beállítás**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**1.2. feladat: Első telepítés**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**1.3. feladat: A projektstruktúra elemzése**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Önellenőrző kérdések
1. Mi az azd architektúrájának három alapfogalma?
2. Mi a azure.yaml fájl célja?
3. Hogyan segítenek a környezetek a különböző telepítési célok kezelésében?
4. Milyen hitelesítési módszerek használhatók az azd-vel?
5. Mi történik, amikor először futtatja a `azd up` parancsot?

---

## Haladáskövetés és értékelési keretrendszer
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**2.2. feladat: Haladó konfiguráció**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**2.3. feladat: Biztonsági konfiguráció**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Önellenőrző kérdések
1. Hogyan kezeli az azd a környezeti változók elsőbbségi sorrendjét?
2. Mik azok a telepítési hookok, és mikor érdemes használni őket?
3. Hogyan konfigurálhatók különböző SKU-k az egyes környezetekhez?
4. Milyen biztonsági következményei vannak az egyes hitelesítési módszereknek?
5. Hogyan kezelhetők a titkok és az érzékeny konfigurációs adatok?

### 3. modul: Telepítés és erőforrás-létrehozás (4. hét)

#### Tanulási célok
- A telepítési munkafolyamatok és bevált gyakorlatok elsajátítása
- Az infrastruktúra kódként történő kezelésének megértése Bicep-sablonokkal
- Összetett, több szolgáltatásból álló architektúrák megvalósítása
- A telepítési teljesítmény és megbízhatóság optimalizálása

#### Elsajátítandó alapfogalmak
- A Bicep-sablonok struktúrája és moduljai
- Erőforrás-függőségek és -sorrend
- Telepítési stratégiák (blue-green, fokozatos frissítések)
- Több régióra kiterjedő telepítések
- Adatbázis-migrációk és adatkezelés

#### Gyakorlófeladatok

**3.1. feladat: Egyéni infrastruktúra**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**3.2. feladat: Több szolgáltatásból álló alkalmazás**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**3.3. feladat: Adatbázis-integráció**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Önellenőrző kérdések
1. Milyen előnyei vannak a Bicep használatának az ARM-sablonokkal szemben?
2. Hogyan kezelhetők az adatbázis-migrációk az azd-telepítésekben?
3. Milyen stratégiák teszik lehetővé az állásidő nélküli telepítést?
4. Hogyan kezelhetők a szolgáltatások közötti függőségek?
5. Milyen szempontokat kell figyelembe venni a több régióra kiterjedő telepítéseknél?

### 4. modul: Telepítés előtti ellenőrzés (5. hét)

#### Tanulási célok
- Átfogó, telepítés előtti ellenőrzések megvalósítása
- Kapacitástervezés és erőforrás-ellenőrzés elsajátítása
- Az SKU-k kiválasztásának és a költségoptimalizálásnak a megértése
- Automatizált ellenőrzési folyamatok kialakítása

#### Elsajátítandó alapfogalmak
- Azure-erőforráskvóták és -korlátok
- Az SKU kiválasztásának szempontjai és költségvonzatai
- Automatizált ellenőrző szkriptek és eszközök
- Kapacitástervezési módszertanok
- Teljesítménytesztelés és optimalizálás

#### Gyakorlófeladatok

**4.1. feladat: Kapacitástervezés**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**4.2. feladat: Indítás előtti ellenőrzés**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**4.3. feladat: SKU-optimalizálás**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Önellenőrző kérdések
1. Milyen tényezők befolyásolják az SKU kiválasztását?
2. Hogyan ellenőrizhető az Azure-erőforrások rendelkezésre állása a telepítés előtt?
3. Melyek az indítás előtti ellenőrzőrendszer fő összetevői?
4. Hogyan becsülhetők meg és szabályozhatók a telepítési költségek?
5. Milyen monitorozás nélkülözhetetlen a kapacitástervezéshez?

### 5. modul: Hibaelhárítás és hibakeresés (6. hét)

#### Tanulási célok
- A szisztematikus hibaelhárítási módszerek elsajátítása
- Szakértelem szerzése az összetett telepítési problémák hibakeresésében
- Átfogó monitorozás és riasztás megvalósítása
- Incidenskezelési és helyreállítási eljárások kialakítása

#### Elsajátítandó alapfogalmak
- Gyakori telepítési hibaminták
- Naplóelemzési és korrelációs technikák
- Teljesítmény-monitorozás és optimalizálás
- Biztonsági incidensek észlelése és kezelése
- Katasztrófa-helyreállítás és üzletmenet-folytonosság

#### Gyakorlófeladatok

**5.1. feladat: Hibaelhárítási helyzetek**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**5.2. feladat: Monitorozás megvalósítása**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**5.3. feladat: Incidenskezelés**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Önellenőrző kérdések
1. Mi az azd-telepítések hibaelhárításának módszeres megközelítése?
2. Hogyan korrelálhatók a naplók több szolgáltatás és erőforrás között?
3. Mely monitorozási mérőszámok a legfontosabbak a problémák korai észleléséhez?
4. Hogyan valósíthatók meg hatékony katasztrófa-helyreállítási eljárások?
5. Melyek az incidenskezelési terv fő összetevői?

### 6. modul: Haladó témák és bevált gyakorlatok (7–8. hét)

#### Tanulási célok
- Vállalati szintű telepítési minták megvalósítása
- A CI/CD-integráció és automatizálás elsajátítása
- Egyéni sablonok fejlesztése és közösségi hozzájárulás
- A haladó biztonsági és megfelelőségi követelmények megértése

#### Elsajátítandó alapfogalmak
- CI/CD-folyamatok integrációs mintái
- Egyéni sablonok fejlesztése és terjesztése
- Vállalati irányítás és megfelelőség
- Haladó hálózati és biztonsági konfigurációk
- Teljesítményoptimalizálás és költségkezelés

#### Gyakorlófeladatok

**6.1. feladat: CI/CD-integráció**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**6.2. feladat: Egyéni sablon fejlesztése**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**6.3. feladat: Vállalati megvalósítás**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Önellenőrző kérdések
1. Hogyan integrálható az azd a meglévő CI/CD-munkafolyamatokba?
2. Melyek az egyéni sablonok fejlesztésének legfontosabb szempontjai?
3. Hogyan valósítható meg az irányítás és a megfelelőség az azd-telepítésekben?
4. Melyek a vállalati méretű telepítések bevált gyakorlatai?
5. Hogyan járulhat hozzá hatékonyan az azd közösségéhez?

## Gyakorlati projektek

### 1. projekt: Személyes portfóliówebhely
**Nehézségi szint**: Kezdő  
**Időtartam**: 1–2 hét

Készítsen és telepítsen személyes portfóliówebhelyet a következőkkel:
- Statikus webhelyek üzemeltetése Azure Storage-ban
- Egyéni tartomány konfigurálása
- CDN-integráció a globális teljesítményért
- Automatizált telepítési folyamat

**Eredmények**:
- Működő, Azure-ra telepített webhely
- Egyéni azd-sablon portfóliók telepítéséhez
- A telepítési folyamat dokumentációja
- Költségelemzés és optimalizálási javaslatok

### 2. projekt: Feladatkezelő alkalmazás
**Nehézségi szint**: Középhaladó  
**Időtartam**: 2–3 hét

Készítsen teljes veremű feladatkezelő alkalmazást a következőkkel:
- React frontend telepítése App Service-be
- Node.js API-háttérrendszer hitelesítéssel
- PostgreSQL-adatbázis migrációkkal
- Application Insights-monitorozás

**Eredmények**:
- Teljes alkalmazás felhasználói hitelesítéssel
- Adatbázisséma és migrációs szkriptek
- Monitorozási irányítópultok és riasztási szabályok
- Több környezetet kezelő telepítési konfiguráció

### 3. projekt: Mikroszolgáltatás-alapú e-kereskedelmi platform
**Nehézségi szint**: Haladó  
**Időtartam**: 4–6 hét

Tervezzen és valósítson meg mikroszolgáltatásokra épülő e-kereskedelmi platformot:
- Több API-szolgáltatás (katalógus, rendelések, fizetések, felhasználók)
- Üzenetsor-integráció a Service Bus használatával
- Redis-gyorsítótár a teljesítmény optimalizálásához
- Átfogó naplózás és monitorozás

**Referenciapélda**: Tekintse meg a [Microservices Architecture](../../../examples/container-app/microservices) oldalt egy kétszolgáltatásos tanulási példáért és telepítési útmutatóért. A várólisták, az adattárolás, a hitelesítés, a fizetésfeldolgozás és az éles környezetre való felkészítés külön projektmunkát igényel.

**Eredmények**:
- Teljes mikroszolgáltatás-architektúra
- Szolgáltatások közötti kommunikációs minták
- Teljesítménytesztelés és optimalizálás
- Éles környezetre kész biztonsági megvalósítás

## Értékelés és tanúsítás

### Tudásellenőrzések

Minden modul után végezze el ezeket az értékeléseket:

**1. modul értékelése**: Alapfogalmak és telepítés
- Feleletválasztós kérdések az alapfogalmakról
- Gyakorlati telepítési és konfigurációs feladatok
- Egyszerű telepítési gyakorlat

**2. modul értékelése**: Konfiguráció és környezetek
- Környezetkezelési helyzetek
- Konfigurációs hibaelhárítási gyakorlatok
- Biztonsági konfiguráció megvalósítása

**3. modul értékelése**: Telepítés és erőforrás-létrehozás
- Infrastruktúratervezési kihívások
- Több szolgáltatás telepítését bemutató helyzetek
- Teljesítményoptimalizálási gyakorlatok

**4. modul értékelése**: Telepítés előtti ellenőrzés
- Kapacitástervezési esettanulmányok
- Költségoptimalizálási helyzetek
- Ellenőrzési folyamat megvalósítása

**5. modul értékelése**: Hibaelhárítás és hibakeresés
- Problémadiagnosztikai gyakorlatok
- Monitorozásmegvalósítási feladatok
- Incidenskezelési szimulációk

**6. modul értékelése**: Haladó témák
- CI/CD-folyamatok tervezése
- Egyéni sablon fejlesztése
- Vállalati architektúrával kapcsolatos helyzetek

### Záróprojekt

Tervezzen és valósítson meg olyan teljes megoldást, amely bizonyítja az összes fogalom elsajátítását:

**Követelmények**:
- Többrétegű alkalmazásarchitektúra
- Több telepítési környezet
- Átfogó monitorozás és riasztás
- Biztonság és megfelelőség megvalósítása
- Költségoptimalizálás és teljesítményhangolás
- Teljes dokumentáció és üzemeltetési útmutatók

**Értékelési szempontok**:
- A technikai megvalósítás minősége
- A dokumentáció teljessége
- A biztonsági előírások és bevált gyakorlatok betartása
- Teljesítmény- és költségoptimalizálás
- A hibaelhárítás és a monitorozás hatékonysága

## Tanulási források és hivatkozások

### Hivatalos dokumentáció
- [Azure Developer CLI dokumentáció](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-dokumentáció](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Közösségi források
- [AZD-sablongyűjtemény](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub-szervezet](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub-adattár](https://github.com/Azure/azure-dev)

### Gyakorlókörnyezetek
- [Azure ingyenes fiók](https://azure.microsoft.com/free/)
- [Azure DevOps ingyenes csomag](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### További eszközök
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Javasolt tanulási ütemtervek

### Nappali tagozatos tanulás (8 hét)
- **1–2. hét**: 1–2. modul (Bevezetés, konfiguráció)
- **3–4. hét**: 3–4. modul (Telepítés, telepítés előtti ellenőrzés)
- **5–6. hét**: 5–6. modul (Hibaelhárítás, haladó témák)
- **7–8. hét**: Gyakorlati projektek és záróértékelés

### Részmunkaidős tanulás (16 hét)
- **1–4. hét**: 1. modul (Bevezetés)
- **5–7. hét**: 2. modul (Konfiguráció és környezetek)
- **8–10. hét**: 3. modul (Telepítés és erőforrás-létrehozás)
- **11–12. hét**: 4. modul (Telepítés előtti ellenőrzés)
- **13–14. hét**: 5. modul (Hibaelhárítás és hibakeresés)
- **15–16. hét**: 6. modul (Haladó témák és értékelés)

---

## Haladáskövetési és értékelési keretrendszer

### Fejezetek teljesítési ellenőrzőlistája

Kövesse nyomon az egyes fejezetekben elért haladását ezekkel a mérhető eredményekkel:

#### 📚 1. fejezet: Alapok és gyors kezdés
- [ ] **Telepítés befejezve**: Az AZD telepítve és ellenőrizve az Ön platformján
- [ ] **Első telepítés**: A todo-nodejs-mongo sablon sikeres telepítése
- [ ] **Környezet beállítása**: Az első környezeti változók konfigurálása
- [ ] **Erőforrások áttekintése**: A telepített erőforrások áttekintése az Azure Portalon
- [ ] **Parancsok elsajátítása**: Az alapvető AZD-parancsok magabiztos használata

#### 🤖 2. fejezet: AI-központú fejlesztés  
- [ ] **AI-sablon telepítése**: Az azure-search-openai-demo sikeres telepítése
- [ ] **RAG megvalósítása**: Dokumentumindexelés és -keresés konfigurálása
- [ ] **Modellkonfiguráció**: Több, különböző célú AI-modell beállítása
- [ ] **AI-monitorozás**: Application Insights bevezetése AI-munkaterhelésekhez
- [ ] **Teljesítményoptimalizálás**: Az AI-alkalmazás teljesítményének hangolása

#### ⚙️ 3. fejezet: Konfiguráció és hitelesítés
- [ ] **Több környezet beállítása**: Fejlesztői, teszt- és éles környezet konfigurálása
- [ ] **Biztonság megvalósítása**: Felügyelt identitással történő hitelesítés beállítása
- [ ] **Titkok kezelése**: Az Azure Key Vault integrálása érzékeny adatokhoz
- [ ] **Paraméterek kezelése**: Környezetenkénti konfigurációk létrehozása
- [ ] **Hitelesítés elsajátítása**: Biztonságos hozzáférési minták megvalósítása

#### 🏗️ 4. fejezet: Infrastruktúra kódként és telepítés
- [ ] **Egyéni sablon létrehozása**: Több szolgáltatásból álló alkalmazássablon készítése
- [ ] **Bicep elsajátítása**: Moduláris, újrafelhasználható infrastruktúra-összetevők létrehozása
- [ ] **Telepítés automatizálása**: Előtelepítési/és utótelepítési hookok megvalósítása
- [ ] **Architektúra tervezése**: Összetett mikroszolgáltatás-architektúra telepítése
- [ ] **Sablon optimalizálása**: Sablonok teljesítményre és költségre optimalizálása

#### 🎯 5. fejezet: Többügynökös AI-megoldások
- [ ] **Kiskereskedelmi architektúra áttekintése**: A hiányzó alkalmazás-összetevők azonosítása, valamint megvalósításuk és ellenőrzésük megtervezése
- [ ] **Ügynökök testreszabása**: A Customer és Inventory ügynökök viselkedésének módosítása
- [ ] **Architektúra skálázása**: Terheléselosztás és automatikus skálázás megvalósítása
- [ ] **Éles környezet monitorozása**: Átfogó monitorozás és riasztás beállítása
- [ ] **Teljesítményhangolás**: A többügynökös rendszer teljesítményének optimalizálása

#### 🔍 6. fejezet: Telepítés előtti ellenőrzés és tervezés
- [ ] **Kapacitáselemzés**: Alkalmazások erőforrásigényeinek elemzése
- [ ] **SKU-optimalizálás**: Költséghatékony szolgáltatási szintek kiválasztása
- [ ] **Validáció automatizálása**: Telepítés előtti ellenőrző szkriptek megvalósítása
- [ ] **Költségtervezés**: Telepítési költségbecslések és költségvetések készítése
- [ ] **Kockázatértékelés**: Telepítési kockázatok azonosítása és mérséklése

#### 🚨 7. fejezet: Hibaelhárítás és hibakeresés
- [ ] **Diagnosztikai készségek**: Szándékosan hibás telepítések sikeres hibakeresése
- [ ] **Naplóelemzés**: Az Azure Monitor és az Application Insights hatékony használata
- [ ] **Teljesítményhangolás**: Lassú alkalmazások teljesítményének optimalizálása
- [ ] **Helyreállítási eljárások**: Biztonsági mentési és vészhelyreállítási megoldások megvalósítása
- [ ] **Monitorozás beállítása**: Proaktív monitorozás és riasztás létrehozása

#### 🏢 8. fejezet: Éles környezetek és vállalati minták
- [ ] **Vállalati biztonság**: Átfogó biztonsági minták megvalósítása
- [ ] **Irányítási keretrendszer**: Az Azure Policy és az erőforrás-kezelés beállítása
- [ ] **Speciális monitorozás**: Irányítópultok és automatizált riasztások létrehozása
- [ ] **CI/CD-integráció**: Automatizált telepítési folyamatok kialakítása
- [ ] **Megfelelőség megvalósítása**: Vállalati megfelelőségi követelmények teljesítése

### Tanulási ütemterv és mérföldkövek

#### 1–2. hét: Az alapok elsajátítása
- **Mérföldkő**: Az első AI-alkalmazás telepítése AZD használatával
- **Ellenőrzés**: Nyilvános URL-en keresztül elérhető, működő alkalmazás
- **Készségek**: Alapvető AZD-munkafolyamatok és AI-szolgáltatások integrálása

#### 3–4. hét: A konfiguráció mesteri szintű elsajátítása
- **Mérföldkő**: Több környezetbe történő telepítés biztonságos hitelesítéssel
- **Ellenőrzés**: Ugyanannak az alkalmazásnak a telepítése fejlesztői környezetbe/tesztkörnyezetbe/éles környezetbe
- **Készségek**: Környezetkezelés és biztonság megvalósítása

#### 5–6. hét: Infrastruktúra-szakértelem
- **Mérföldkő**: Egyedi sablon összetett, több szolgáltatásból álló alkalmazáshoz
- **Ellenőrzés**: Másik csapattag által telepített, újrafelhasználható sablon
- **Készségek**: A Bicep mesteri szintű használata és az infrastruktúra automatizálása

#### 7–8. hét: Speciális AI-megvalósítás
- **Mérföldkő**: Éles használatra kész, többügynökös AI-megoldás
- **Ellenőrzés**: Valós terhelést kezelő, monitorozással ellátott rendszer
- **Készségek**: Többügynökös vezénylés és teljesítményoptimalizálás

#### 9–10. hét: Felkészülés az éles használatra
- **Mérföldkő**: Vállalati szintű telepítés teljes körű megfelelőséggel
- **Ellenőrzés**: Sikeres biztonsági felülvizsgálat és költségoptimalizálási audit
- **Készségek**: Irányítás, monitorozás és CI/CD-integráció

### Felmérés és minősítés

#### A tudás ellenőrzésének módszerei
1. **Gyakorlati telepítések**: Minden fejezethez működő alkalmazások
2. **Kódellenőrzések**: A sablonok és konfigurációk minőségének felmérése
3. **Problémamegoldás**: Hibaelhárítási helyzetek és megoldások
4. **Társak oktatása**: Fogalmak magyarázata más tanulóknak
5. **Közösségi hozzájárulás**: Sablonok vagy fejlesztések megosztása

#### Szakmai fejlődés eredményei
- **Portfólióprojektek**: Tanulási célú telepítések és architekturális gyakorlatok; az éles használatra való felkészítés külön megvalósítást és felülvizsgálatot igényel
- **Technikai készségek**: Az AZD és az AI-telepítés iparági szabványoknak megfelelő szakértelme
- **Problémamegoldó képességek**: Önálló hibaelhárítás és optimalizálás
- **Közösségi elismerés**: Aktív részvétel az Azure-fejlesztők közösségében
- **Karrierépítés**: A felhő- és AI-munkakörökben közvetlenül alkalmazható készségek

#### Sikermutatók
- **A sikeres telepítések aránya**: >A telepítések 95%-a sikeres
- **Hibaelhárítási idő**: <Gyakori problémák megoldása 30 perc alatt
- **Teljesítményoptimalizálás**: Igazolható költség- és teljesítményjavulás
- **Biztonsági felülvizsgálat**: Dokumentálja az ellenőrzéseket és a fennmaradó hiányosságokat a szervezete követelményeihez viszonyítva; a tanfolyam elvégzése nem igazolja a megfelelőséget
- **Tudásátadás**: Más fejlesztők mentorálásának képessége

### Folyamatos tanulás és közösségi szerepvállalás

#### Legyen naprakész
- **Azure-frissítések**: Kövesse az Azure Developer CLI kiadási megjegyzéseit
- **Közösségi események**: Vegyen részt Azure- és AI-fejlesztőknek szóló eseményeken
- **Dokumentáció**: Járuljon hozzá a közösségi dokumentációhoz és példákhoz
- **Visszajelzési folyamat**: Adjon visszajelzést a tanfolyam anyagáról és az Azure-szolgáltatásokról

#### Karrierfejlesztés
- **Szakmai kapcsolati háló**: Lépjen kapcsolatba Azure- és AI-szakértőkkel
- **Előadási lehetőségek**: Mutassa be a tanultakat konferenciákon vagy találkozókon
- **Hozzájárulás nyílt forráskódú projektekhez**: Járuljon hozzá AZD-sablonokhoz és -eszközökhöz
- **Mentorálás**: Segítse más fejlesztők AZD-tanulását

---

**Navigáció a fejezetek között:**
- **📚 A tanfolyam kezdőlapja**: [AZD kezdőknek](../README.md)
- **📖 Tanulás megkezdése**: [1. fejezet: Alapok és gyors kezdés](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Haladás nyomon követése**: Kövesse nyomon előrehaladását az átfogó, 8 fejezetből álló tanulási programban
- **🤝 Közösség**: [Azure Discord](https://discord.gg/microsoft-azure) segítségért és beszélgetésért

**A tanulási előrehaladás nyomon követése**: Ezzel a strukturált útmutatóval, fokozatos és gyakorlati tanulással, mérhető eredményekkel és szakmai fejlődési előnyökkel sajátíthatja el az Azure Developer CLI használatát.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->