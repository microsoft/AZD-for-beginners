# 5. Sablon testreszabása

[!TIP]
> **A MODUL VÉGÉRE KÉPES LESZ:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Alapállapot rögzítése

Használja az inicializált [Bevezetés az AI-ügynökök használatába](https://github.com/Azure-Samples/get-started-with-ai-agents) az előző modulokból származó tárházat. Mielőtt bármit módosítana, jegyezze fel a sablon verzióját, az AZD verzióját, a kiválasztott környezetet, a modelltelepítést és a működő mintakérdéseket.

A minta egy ügynökalapú csevegőalkalmazást valósít meg. Ettől **nem** lesz kétügynökös kiskereskedelmi rendszer pusztán környezeti változók beállításával vagy további utasításfájlok mentésével. További ügynökökhöz, eszközkezelőkhöz, útválasztáshoz, jogosultságkezeléshez és adateléréshez alkalmazáskód szükséges.

Vizsgálja meg a Foundryban az aktuálisan telepített ügynök utasításait és eszközeit. Tegyen fel egy tényszerű kérdést, egy keresést igénylő kérdést, valamint egy olyat, amelyre a minta adatai nem adhatnak választ. Ellenőrizze a hivatkozásokat a tényleges forrásdokumentumok alapján, és ne feltételezze, hogy egy gördülékeny válasz helyes.

## 5.2 A tudás-visszakeresés testreszabása

A sablon fájlalapú keresést és opcionális Azure AI Search-integrációt támogat. Kövesse az [aktuális AI Search-útmutatót](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) az indexeléshez és az eszköz konfigurálásához.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

A szolgáltatás engedélyezése csak a keresés egyik lépése. Mielőtt feltöltené a saját adatait:

1. Győződjön meg arról, hogy jogosult a dokumentumok használatára, és távolítsa el az érzékeny információkat.
2. Válasszon a régiójában támogatott beágyazási modellt, és állítsa be a kompatibilis verziót, az üzembehelyezési típust és a vektordimenziókat.
3. Hozza létre/és töltse fel az indexet a mintában dokumentált eljárással.
4. Állítsa be az ügynök keresőeszközét úgy, hogy ezt az indexet használja.
5. Tesztelje a keresést, a hivatkozásokat, a jogosultságkezelést és azt, hogyan viselkedik a rendszer, ha nincs releváns dokumentum.

Ne váltson a `text-embedding-3-small` modellről egy másik beágyazási modellre anélkül, hogy ellenőrizné a dimenziókat, és szükség szerint újjáépítené, illetve/újraindexelné a vektorokat. Egy olyan név, mint a `retail-products` nem jelent megvalósított katalógust vagy hozzáférés-vezérlési szabályzatot.

## 5.3 Nyomkövetés és monitorozás

Kövesse a [minta megfigyelhetőségi útmutatóját](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Győződjön meg arról, hogy a szükséges Application Insights-erőforrás és -kapcsolat már rendelkezésre áll; az infrastruktúra-beállítások módosításakor használja a `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Küldjön tesztkérést, majd vizsgálja meg a Container App alkalmazásnaplóit és az ügynök nyomkövetési nézetét a Foundryban. Ellenőrizze a késleltetést, az eszközhívásokat, a hibákat, valamint a kérés és a nyomkövetés közötti korrelációt. Ne feltételezze, hogy a telemetria csatlakoztatva van pusztán azért, mert az üzembe helyezés sikerült.

Hagyja a `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` beállítást letiltva, hacsak nem ellenőrizte kifejezetten a hozzájárulást, az adatok kitakarását, a megőrzést és a hozzáférés-vezérlést. A nyomkövetések érzékeny eszközargumentumokat vagy dokumentumtartalmat is tartalmazhatnak, még akkor is, ha a szokásos alkalmazásnaplók ártalmatlannak tűnnek.

## 5.4 Ügynökök értékelése

A minta értékelési belépési pontja most [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)nem egy `evals/` könyvtár. A minta gyökérkönyvtárából használjon a dokumentált követelményeknek megfelelő Python-környezetet:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Futtatás előtt teljesítse az [értékelés előfeltételeit](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). A tesztek a kiválasztott `.azure/<environment>/.env`konfigurációját töltik be; ellenőrizze, hogy a kívánt környezet van-e kiválasztva. Fontos bemenetek:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, az aktuális minta által megkövetelt formátumban (a felülvizsgált verzióban használt `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, amely a bírálómodell üzembe helyezése

Vizsgálja meg a teszteket, hogy megértse az értékelő kiválasztását, a küszöbértékeket, a szükséges szerepköröket és a modellköltségeket. A sikeresen befejezett futtatás nem feltétlenül jelenti azt, hogy a minőségi kapu teljesült; vizsgálja meg a pontszámokat, a sikertelen/és hibás eseteket, valamint a hivatkozott Foundry-eredményeket.

### Különálló AZD evaluations-bővítmény

A fenti Python-teszt egy **mintaspecifikus munkafolyamat**. Az opcionális `azure.ai.evaluations` bővítmény egy ettől eltérő munkafolyamat, saját `evals/azure.eval.yaml` konfigurációval. Külön kell telepíteni; nem része az általánosan elérhető `microsoft.foundry` 1.0-s csomagnak:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

A bővítmény teljes beállításához lásd az [értékelési munkafolyamatokról és az áttelepítésről szóló útmutatót](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Az agents extension beta.22 óta ne használja az eltávolított `azd ai agent eval` parancsokat. Az evaluations-bővítmény telepítése nem alakítja át a minta Python-tesztjeit, és nem hoz létre automatikusan értékelési konfigurációt.

Különálló **GA hosztoltügynök-gyakorlathoz**, használjon egy üres mappát a műhely mintáján kívül, és kövesse a [Foundry helyi környezetből felhőbe vezető útmutatóját](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Ehhez AZD 1.37.0 vagy újabb verzió, a `microsoft.foundry` csomag, Python 3.13 vagy újabb verzió és az aktuális uv szükséges. Megvizsgálja a `azure.yaml`kódot, helyben teszteli az Agent Inspectorral, a forráskódot egy távoli Foundry-buildhez telepíti, majd létrehoz egy/adatkészletet és értékelési szempontsort, mielőtt beállítja a `azd ai eval init --name quality`beállítást. Ne cserélje le ezzel a minta tesztjeit, és ne feltételezze, hogy a csomag telepítése megváltoztatja a hosztolási modellt.

## 5.5 AI red teaming és folyamatos értékelés

Az aktuális minta a következőt biztosítja: [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Futtatás előtt teljesítse az előfeltételeket, és tekintse át a megcélzott rendszert, valamint a költségeket:

```bash
pytest tests/test_red_teaming.py -s
```

Engedélyezett teszttelepítést és szintetikus adatokat használjon. Tekintse át a létrehozott támadásokat és az eredményeket; ez a vizsgálat nem bizonyítja, hogy egy alkalmazás biztonságos vagy megfelel az előírásoknak.

A [megfigyelhetőségi útmutató](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) a tároló indulásakor beállítható folyamatos értékelést is ismerteti. Ez valós felhasználói interakciókat értékel, nem generált tesztforgalmat, az értékelők támogatása pedig régiónként eltérő. Interakciók hiányában nem jönnek létre értékelési bejegyzések. Ellenőrizze a telepített minta verzióját és az értékelő konfigurációját, ne feltételezze, hogy minden telepítés alapértelmezése azonos.

A hitelesítés különálló az értékeléstől. Kövesse a minta dokumentált identitás- és/hozzáférés-beállítási útmutatóját. Nincs dokumentált „alapvető hitelesítési tartalékmegoldás”, amelyre egy nyilvános végpont védelmét alapozhatná.

## 5.6 Tervezési gyakorlat: kiskereskedelmi testreszabás

> [!WARNING]
> **Tervezési gyakorlat, nem kész üzembe helyezés**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Készítsen rövid tervet a következőkről:

| Terület | Döntés és összegyűjtendő bizonyítékok |
|------|----------------------------------|
| Ügynökök feladatai | Induljon egyetlen ügynökkel, vagy indokolja meg külön Vásárló és Hűségprogram ügynökök, valamint útválasztási logika használatát |
| Adatok | Határozzon meg egy szintetikus katalógust/és jutalmazási adatkészletet, valamint a frissítések felelőseit |
| Eszközök | Először csak olvasási műveleteket végző kezelőket valósítson meg; minden írási művelethez határozza meg a jogosultságkezelést és az ellenőrzést |
| Modellek | Válasszon elérhető modell/verziót/és SKU-kombinációkat, majd ellenőrizze a kvótát; kerülje a nem használt modellek üzembe helyezését |
| Keresés | Határozza meg az indexelést, a beágyazási dimenziókat, a hivatkozásokat és a dokumentumszintű hozzáférés-vezérlést |
| Értékelés | Adjon hozzá elvárt válaszokra, megválaszolhatatlan kérdésekre, eszközhasználatra és biztonságra vonatkozó eseteket, egyértelmű küszöbértékekkel |
| Üzemeltetés | Határozza meg a telemetriát, a késleltetést/és a hibakereteket, a költséghatárokat, valamint a takarításért felelősöket |

A mentés `custom-agents/shopper-agent-instructions.md` nem tölti be automatikusan a mintába. Keresse meg azt az alkalmazáskódot, amely létrehozza/vagy frissíti az ügynököt, kapcsolja hozzá az átnézett utasításokat, majd tesztelés előtt ellenőrizze az eredményül kapott ügynökverziót. Az utasítások nem adhatnak hozzáférést olyan adatokhoz vagy eszközökhöz, amelyeket nem valósított meg.

Egyszerre csak egy módosítást alkalmazzon, telepítse újra az érintett összetevőket, majd futtassa újra az alapállapot kérdéseit és az értékeléseket. Az összehasonlításhoz őrizzen meg egy működő verziót. Architektúrával kapcsolatos ötletekért tekintse meg a [kiskereskedelmi tervrajzot](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), amely szintén nem teljes kiskereskedelmi alkalmazás.

> [!NOTE]
> **A LABOR VÉGÉRE RENDELKEZNIE KELL**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Folytatás ezzel: [Az infrastruktúra lebontása](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->