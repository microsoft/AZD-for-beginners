# 5. fejezet: Többügynökös AI-megoldások

**📚 Tanfolyam**: [AZD kezdőknek](../../README.md) | **⏱️ Időtartam**: 2–3 óra | **⭐ Nehézség**: Haladó

---

## Áttekintés

Ez a fejezet a többügynökös architektúrák haladó mintáival, az ügynökök összehangolásával és az összetett helyzetekre készült, éles környezetben használható AI-telepítésekkel foglalkozik.

> A parancsokra vonatkozó útmutatást a kiadott `azd 1.37.2` referencia alapján ellenőriztük. Felhőtelepítéseket nem hajtottunk végre.

## Tanulási célok

A fejezet elvégzése után képes leszel:
- Megérteni a többügynökös architektúrák mintáit
- Összehangolt AI-ügynökrendszereket telepíteni
- Ügynökök közötti kommunikációt megvalósítani
- Éles környezetben használható többügynökös megoldásokat készíteni

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [A többügynökös rendszerek alapjai](multi-agent-basics.md) | Gyakorlat: telepíts egy működő többügynökös alkalmazást a következővel: `azd up` | 45 perc |
| 2 | [Összehangolási minták](../chapter-06-pre-deployment/coordination-patterns.md) | Ügynök-összehangolási stratégiák (a 6. fejezetben folytatódik) | 30 perc |
| 3 | [ARM-sablon telepítése](../../examples/retail-multiagent-arm-template/README.md) | Példa az egykattintásos telepítésre | 30 perc |

> **Kezdd az 1. leckével.** Ez a fejezet egyetlen teljes mértékben gyakorlati, telepíthető leckéje. A 2. lecke a 6. fejezetben található (az üzembe helyezés előtti tervezéssel közösen szerepel), a [Kiskereskedelmi többügynökös megoldás](../../examples/retail-scenario.md) pedig architektúraterv – tervezési referencia, nem egylépéses sablon.

---

## 🚀 Gyors kezdés

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Melyik megközelítést?** Használd a `azd init --template` kezdd el egy működő mintával. Használd a `azd ai agent init` interaktív módon, vagy a `azd ai agent init --template <path-to-azure.yaml>` egy jelenlegi ügynökprojekt átvételéhez. Lásd az [AZD AI CLI-referenciát](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) a verziókövetelményekért és az értékelés migrációjával kapcsolatos tudnivalókért.

Ezeket az alternatívákat különálló, üres mappákban futtasd. A GA Foundry-munkafolyamathoz szükséges: `azd >= 1.37.0`; az interaktív folyamat nem hozza létre az összehangolási leckében szereplő egyéni Service Bus-folyamatot. Helyi teszteléshez, kódtelepítéshez, valamint az új és újrahasznált projektek rendbetételéhez kövesd a [hostolt ügynökökről szóló útmutatót](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Többügynökös architektúra

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Kiemelt megoldás: Kiskereskedelmi többügynökös megoldás

A [Kiskereskedelmi többügynökös megoldás](../../examples/retail-scenario.md) a következőket mutatja be:

- **Ügyfélügynök**: Kezeli a felhasználói interakciókat és preferenciákat
- **Készletügynök**: Kezeli a készleteket és a rendelések feldolgozását
- **Orchestrator**: Összehangolja az ügynökök közötti működést
- **Megosztott memória**: Ügynökök közötti kontextuskezelés

### Használt szolgáltatások

| Szolgáltatás | Rendeltetés |
|---------|---------|
| Microsoft Foundry Models | Nyelvi értelmezés |
| Azure AI Search | Termékkatalógus |
| Cosmos DB | Ügynökállapot és memória |
| Container Apps | Ügynökök futtatása |
| Application Insights | Monitorozás |

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [4. fejezet: Infrastruktúra](../chapter-04-infrastructure/README.md) |
| **Következő** | [6. fejezet: Üzembe helyezés előtt](../chapter-06-pre-deployment/README.md) |

---

## 📖 Kapcsolódó források

- [AI-ügynökök útmutatója](../chapter-02-ai-development/agents.md)
- [AI-gyakorlatok éles környezethez](../chapter-08-production/production-ai-practices.md)
- [AI-hibaelhárítás](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->