# 5. fejezet: Többügynökös MI-megoldások

**📚 Tanfolyam**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 2–3 óra | **⭐ Nehézség**: Haladó

---

## Áttekintés

Ez a fejezet a többügynökös architektúra fejlett mintáival, az ügynökök összehangolásával és az éles környezetbe történő telepítéshez szükséges tervezési munkával foglalkozik.

> **Felülvizsgálat hatóköre:** A fejezet parancsaira vonatkozó útmutatót a következő alapján ellenőriztük: `azd 1.37.2`
> novemberben. A [decemberi mintavalidálás](../../examples/VALIDATION.md)
> ezt használja `azd 1.40.2`; a Retail-modellhívások nem igazolják egy működő többügynökös alkalmazás megfelelőségét.

## Tanulási célok

A fejezet elvégzése után képes leszel:
- Megérteni a többügynökös architektúra mintáit
- Összehangolt MI-ügynökrendszereket telepíteni
- Megvalósítani az ügynökök közötti kommunikációt
- Azonosítani a megvalósítási és üzemeltetési követelményeket az éles üzem előtt

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [A többügynökös rendszerek alapjai](multi-agent-basics.md) | Gyakorlati feladat: telepíts egy működő többügynökös alkalmazást a következővel: `azd up` | 45 perc |
| 2 | [Koordinációs minták](../chapter-06-pre-deployment/coordination-patterns.md) | Ügynök-összehangolási stratégiák (a 6. fejezetben folytatódik) | 30 perc |
| 3 | [ARM-sablon telepítése](../../examples/retail-multiagent-arm-template/README.md) | Infrastruktúra-váz és szintetikus modell-ellenőrzések; ügynökalkalmazás nélkül | A csomagtól függ |

> **Kezdd az 1. leckével.** Ez az egyetlen teljes egészében gyakorlati, telepíthető lecke ebben a fejezetben. A 2. lecke a 6. fejezetben található ((az éles üzem előtti tervezéssel közösen szerepel)), és a [Retail Multi-Agent Solution](../../examples/retail-scenario.md) architektúraterv — tervezési referencia, nem egyetlen paranccsal használható sablon.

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

> **Melyik megközelítést?** Használd a `azd init --template` egy működő mintából való kiinduláshoz. Használd a `azd ai agent init` interaktívan, vagy `azd ai agent init --template <path-to-azure.yaml>` egy aktuális ügynökprojekt átvételéhez. Lásd az [AZD AI CLI referenciát](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) a verziókövetelményekről és az értékelési folyamat átállásáról.

Ezeket az alternatívákat különálló, üres mappákban futtasd. A Foundry GA-munkafolyamatához szükséges a `azd >= 1.37.0`; az interaktív folyamat nem hozza létre a koordinációs leckében szereplő egyéni Service Bus-folyamatot. A helyi teszteléshez, a kódtelepítéshez, valamint az új és az újrafelhasznált projektek tisztításához kövesd a [hosztolt ügynökökről szóló útmutatót](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Többügynökös architektúra

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Kiemelt megoldás: Retail Multi-Agent

A [Retail Multi-Agent Solution](../../examples/retail-scenario.md) a következő architektúrát javasolja; az ügynököket nem valósítják meg a helyőrző
tárolói:
konténerek:

- **Ügyfélügynök**: A felhasználói interakciókat és preferenciákat kezeli
- **Készletügynök**: A készlet- és rendelésfeldolgozást kezeli
- **Orchestrator**: Összehangolja az ügynökök működését
- **Megosztott memória**: Az ügynökök közötti kontextus kezelése

### Használt szolgáltatások

| Szolgáltatás | Cél |
|---------|---------|
| Microsoft Foundry Models | Nyelvi megértés |
| Azure AI Search | Termékkatalógus |
| Cosmos DB | Ügynökállapot és memória |
| Container Apps | Ügynökök üzemeltetése |
| Application Insights | Monitorozás |

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [4. fejezet: Infrastruktúra](../chapter-04-infrastructure/README.md) |
| **Következő** | [6. fejezet: Telepítés előtti teendők](../chapter-06-pre-deployment/README.md) |

---

## 📖 Kapcsolódó források

- [MI-ügynökök útmutatója](../chapter-02-ai-development/agents.md)
- [MI éles környezetben való alkalmazásának gyakorlata](../chapter-08-production/production-ai-practices.md)
- [MI-hibaelhárítás](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->