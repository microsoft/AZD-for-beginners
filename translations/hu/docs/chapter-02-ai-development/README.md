# 2. fejezet: AI-központú fejlesztés

**📚 Tanfolyam**: [AZD kezdőknek](../../README.md) | **⏱️ Időtartam**: 4–5 óra, a műhellyel együtt | **⭐ Nehézség**: Középhaladó

---

## Áttekintés

Ez a fejezet az Azure Developer CLI és a Microsoft Foundry szolgáltatásainak használatával történő, AI-alapú alkalmazások telepítésére összpontosít. Az egyszerű AI-chatalkalmazásoktól az eszközökkel rendelkező intelligens ügynökökig.

> **Foundry GA-frissítés (2026-11-09):** A `microsoft.foundry` 1.0-s csomag [általánosan elérhető](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Használja a `azd >= 1.37.0`; az értékelések továbbra is külön telepítést igényelnek. A [hostolt ügynök bemutatója](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) bemutatja a helyi tesztelést az Agent Inspectorral és a kód távoli telepítését. Ez dokumentációs áttekintés, nem éles telepítés ellenőrzése; az opcionális előzetes verziójú funkciók továbbra is saját állapotuk szerint érhetők el.

> **Példa az ellenőrzésre (2026-12-10):** Az [azd 1.40.2-vel végzett ellenőrzés feljegyzése](../../examples/VALIDATION.md)
> jelszó nélküli, helyi következtetést tartalmaz a chat CLI használatával. Ez nem ellenőrzi a
> hostolt ügynök bemutatóját, az értékeléseket vagy a teljes, külső RAG-alapú/ügynökalkalmazásokat.

## Tanulási célok

A fejezet elvégzésével Ön képes lesz:
- Előre elkészített AZD-sablonokkal AI-alkalmazásokat telepíteni
- Megérteni a Microsoft Foundry és az AZD integrációját
- Telepíteni a GA-csomagot, helyben tesztelni egy hostolt ügynököt, majd telepíteni annak forráskódját a Foundryba
- Áttekinteni `azure.yaml`az értékelési erőforrásokat, valamint az új és az újrahasznált projektek eltávolítását
- Eszközökkel rendelkező AI-ügynököket konfigurálni és testre szabni
- RAG-alapú ((visszakereséssel bővített generálású)) alkalmazásokat telepíteni

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry-integráció](microsoft-foundry-integration.md) | GA-csomag, a hostolt ügynök helyitől felhőig tartó munkafolyamata és értékelések | 60 perc |
| 2 | [Útmutató az AI-ügynökökhöz](agents.md) | Eszközökkel rendelkező intelligens ügynökök telepítése | 45 perc |
| 3 | [AI-modell telepítése](ai-model-deployment.md) | AI-modellek telepítése és konfigurálása | 30 perc |
| 4 | [AI-műhelyfeladat](ai-workshop-lab.md) | Gyakorlati feladat: sablon felfedezése és az átalakítás megtervezése | 2–3 óra |

---

## 🚀 Gyors kezdés

Válasszon egy lehetőséget egy új, üres könyvtárban. A parancs végére írt `.` inicializálja az aktuális könyvtárat; egyébként az AZD létrehozhat egy alkönyvtárat anélkül, hogy megváltoztatná a shell munkakönyvtárát.

A **GA hostoltügynök-kódtelepítési útvonalhoz**, kezdje a [részletes útmutatóval](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Ehhez AZD 1.37.0 vagy újabb verzió, aktuális uv, Python 3.13 vagy újabb verzió, Foundry-engedélyek és modellkvóta szükséges. Az alábbi teljes alkalmazássablonok alternatívák, nem előfeltételei ennek az útmutatónak.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Kiemelt AI-sablonok

| Sablon | Leírás | Szolgáltatások |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-alapú chat hivatkozásokkal | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Eszközöket használó AI-ügynök | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Alapszintű AI-chat | OpenAI + Container Apps |

---

## 💰 Költségek

Ezek tájékoztató jellegű tartományok, nem árajánlatok vagy felső korlátok; a modellforgalom, a Search/számítási SKU-i, a régió és az opcionális funkciók miatt a költség meghaladhatja ezeket. Az erőforrások létrehozása előtt tekintse át a kiválasztott minta aktuális árazási útmutatóját.

| Környezet | Becsült havi költség |
|-------------|----------------------|
| Fejlesztés | $80-150 |
| Tesztelés | $150-300 |
| Éles környezet | $300-3,500+ |

**Takarítás:** A megerősítés előtt tekintse át a következőt: `azd down` egy újonnan létrehozott Foundry-projekt esetén törli az erőforráscsoportot és annak teljes tartalmát. Újrahasznált Foundry-projekt esetén a projektet és az ügynökerőforrásokat a helyükön hagyja; a nem kívánt erőforrások külön eltávolításához kövesse a [bemutató takarítási útmutatóját](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [1. fejezet: Alapok](../chapter-01-foundation/README.md) |
| **Következő** | [3. fejezet: Konfiguráció](../chapter-03-configuration/README.md) |
| **Ugrás ide:** | [8. fejezet: Éles környezeti minták](../chapter-08-production/README.md) |

---

## 📖 Kapcsolódó anyagok

- [AI-hibaelhárítás](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [AI az éles környezetben](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->