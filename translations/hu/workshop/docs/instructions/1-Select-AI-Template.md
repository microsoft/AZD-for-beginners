# 1. Sablon kiválasztása

> [!TIP]
> **A modul végére képes leszel:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Építési hasonlat

Egy modern, vállalati használatra kész AI-alkalmazás felépítése _a nulláról_ ijesztő lehet. Kicsit olyan, mintha egyedül, tégláról téglára építenéd fel az új otthonodat. Igen, meg lehet csinálni! De ez nem a leghatékonyabb módja a kívánt végeredmény elérésének! 

Ehelyett gyakran egy meglévő _tervrajzból_, indulunk ki, és egy építésszel együtt az igényeinkre szabjuk. Pontosan ezt a megközelítést érdemes alkalmazni intelligens alkalmazások készítésekor. Először keress egy, a problématerületedhez illő jó architektúrát. Ezután egy megoldástervezővel együtt szabjátok testre és fejlesszétek ki a konkrét forgatókönyvhöz illő megoldást.

De hol találhatunk ilyen tervrajzokat? És hogyan találhatunk olyan építészt, aki megtanít minket arra, hogyan szabjuk testre és telepítsük ezeket önállóan? Ezen a workshopon három technológia bemutatásával válaszolunk ezekre a kérdésekre:

1. [Azure Developer CLI](https://aka.ms/azd) – egy nyílt forráskódú eszköz, amely felgyorsítja a fejlesztők útját a helyi fejlesztéstől (a kód elkészítéséig) a felhőbe történő telepítésig (a kiadásig).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) – szabványosított, nyílt forráskódú tárolók, amelyek egy AI-megoldásarchitektúra telepítéséhez szükséges mintakódot, infrastruktúra- és konfigurációs fájlokat tartalmaznak.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – Azure-ismeretekre épülő kódoló ügynök, amely természetes nyelven segít eligazodni a kódbázisban és módosításokat végezni.

Ezekkel az eszközökkel most már _megkereshetjük_ a megfelelő sablont, _telepíthetjük_ annak ellenőrzésére, hogy működik-e, majd _testre szabhatjuk_ a saját forgatókönyveinkhez. Vágjunk bele, és tanuljuk meg, hogyan működnek ezek az eszközök.


---

## 2. Azure Developer CLI

Az [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (vagyis `azd`) egy nyílt forráskódú parancssori eszköz, amely fejlesztőbarát, a különböző IDE-kben (fejlesztési) és CI/CD (DevOps) környezetekben egyaránt működő parancsokkal felgyorsíthatja a kódtól a felhőig vezető utadat.

A segítségével `azd`, a telepítési folyamatod akár ilyen egyszerű is lehet:

- `azd init` – Új AI-projekt inicializálása egy meglévő AZD-sablonból.
- `azd up` – Az infrastruktúra kiépítése és az alkalmazás telepítése egyetlen lépésben.
- `azd monitor` – Valós idejű monitorozás és diagnosztika az üzembe helyezett alkalmazáshoz.
- `azd pipeline config` – CI/CD-folyamatok beállítása az Azure-ba történő telepítés automatizálásához.

**🎯 | GYAKORLAT**: <br/> Fedezd fel a `azd` parancssori eszközt a jelenlegi workshop-környezetedben. Ez lehet GitHub Codespaces, egy fejlesztői konténer vagy egy helyi klón telepített előfeltételekkel. Kezdd azzal, hogy beírod ezt a parancsot, és megnézed, mire képes az eszköz:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/hu/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Az AZD-sablon

Ahhoz, hogy `azd` ezt megvalósítsa, ismernie kell a kiépítendő infrastruktúrát, az érvényesítendő konfigurációs beállításokat és a telepítendő alkalmazást. Ebben segítenek az [AZD-sablonok](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

Az AZD-sablonok nyílt forráskódú tárolók, amelyek a megoldásarchitektúra telepítéséhez szükséges mintakódot, infrastruktúra- és konfigurációs fájlokat egyesítik.
Az _infrastruktúra mint kód_ ((IaC)) megközelítésnek köszönhetően a sablon erőforrás-definíciói és konfigurációs beállításai ugyanúgy verziókezelhetők, (akárcsak az alkalmazás forráskódja) – így a projekt felhasználói között újrafelhasználható és következetes munkafolyamatok jönnek létre.

AZD-sablon létrehozásakor vagy újrafelhasználásakor a _saját_ forgatókönyvedhez vedd figyelembe a következő kérdéseket:

1. Mit építesz? → Van olyan sablon, amely kiinduló kódot kínál ehhez a forgatókönyvhöz?
1. Hogyan épül fel a megoldásod? → Van olyan sablon, amely tartalmazza a szükséges erőforrásokat?
1. Hogyan telepíted a megoldást? → Vedd számításba `azd deploy` az előfeldolgozási és/utófeldolgozási hookokat!
1. Hogyan optimalizálhatod tovább? → Gondolj a beépített monitorozásra és az automatizálási folyamatokra!

**🎯 | GYAKORLAT**: <br/> 
Látogass el az [Awesome AZD](https://azure.github.io/awesome-azd/) galériába, és a szűrők segítségével fedezd fel a jelenleg elérhető több mint 250 sablont. Nézd meg, találsz-e olyat, amely megfelel a _saját_ forgatókönyved követelményeinek.

![Kód](../../../../../translated_images/hu/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI-alkalmazássablonok

AI-alapú alkalmazásokhoz a Microsoft speciális sablonokat kínál, amelyek a **Microsoft Foundry** és a **Foundry Agents**. segítségével felgyorsítják az intelligens, éles használatra kész alkalmazások készítését.

### Microsoft Foundry- és Foundry Agents-sablonok

Válassz egy sablont az alábbiak közül a telepítéshez. Minden sablon elérhető az [Awesome AZD](https://azure.github.io/awesome-azd/) oldalon, és egyetlen paranccsal inicializálható.

| Sablon | Leírás | Telepítési parancs |
|----------|-------------|----------------|
| **[AI Chat with RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Keresésalapú csevegőalkalmazás | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Ügynök által működtetett csevegőalkalmazás; a workshop során végig ezt használjuk | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Get Started with AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Kezdő AI-csevegőalkalmazás | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Ezek alternatívák: inicializáld **az egyik** saját, üres könyvtárában. A parancs végén álló `.` a könyvtárat választja ki; elhagyása a jelenlegi AZD-verziókban a sablon nevével megegyező alkönyvtárat hoz létre. Az inicializálás letölt egy projektet; `azd up` pedig elindítja a díjköteles telepítést, miután áttekintetted az előfeltételeket, az erőforrásokat, a régió támogatását és a kvótát.

### Gyors kezdés

1. **Sablonok böngészése**: Látogass el ide: [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) és szűrj `AI`, `Agents`, vagy `Microsoft Foundry`
2. **Válaszd ki a sablonodat**: Válassz egyet, amely megfelel a felhasználási esetednek
3. **Inicializálás**: Futtasd a `azd init` parancsot a kiválasztott sablonhoz
4. **Telepítés**: Futtasd a `azd up` parancsot az erőforrások kiépítéséhez és az alkalmazás telepítéséhez

**🎯 | GYAKORLAT**: <br/>
A forgatókönyved alapján válassz egyet a fenti sablonok közül:

- **A workshop folytatásához?** → Válaszd a **Get Started with AI Agents**
- **Keresésalapú csevegés készítése?** → Fedezd fel az **AI Chat with RAG** külön
- **Más architektúrára van szükséged?** → Keress a galériában, és ellenőrizd a tényleges tárolót, a megvalósítás állapotát és az előfeltételeket

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **További sablonok felfedezése**
> Az [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) több mint 250 sablont tartalmaz. A szűrők segítségével keress az adott nyelvi, keretrendszer- és Azure-szolgáltatás-követelményeidnek megfelelő sablonokat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->