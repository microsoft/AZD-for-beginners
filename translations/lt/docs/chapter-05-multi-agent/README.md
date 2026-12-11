# 5 skyrius: kelių agentų DI sprendimai

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 2–3 val. | **⭐ Sudėtingumas**: pažengusiems

---

## Apžvalga

Šiame skyriuje aptariami pažangūs kelių agentų architektūros modeliai, agentų orkestravimas ir gamybai paruošti DI diegimai sudėtingiems scenarijams.

> Komandų rekomendacijos patikrintos pagal išleistą `azd 1.37.2` nuorodą. Diegimai debesyje nebuvo vykdomi.

## Mokymosi tikslai

Baigę šį skyrių, gebėsite:
- Suprasti kelių agentų architektūros modelius
- Diegti koordinuotas DI agentų sistemas
- Įgyvendinti agentų tarpusavio komunikaciją
- Kurti gamybai paruoštus kelių agentų sprendimus

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Laikas |
|---|--------|-------------|------|
| 1 | [Kelių agentų pagrindai](multi-agent-basics.md) | Praktinė užduotis: įdiekite veikiančią kelių agentų programą su `azd up` | 45 min. |
| 2 | [Koordinavimo modeliai](../chapter-06-pre-deployment/coordination-patterns.md) | Agentų orkestravimo strategijos (tęsiama 6 skyriuje) | 30 min. |
| 3 | [ARM šablono diegimas](../../examples/retail-multiagent-arm-template/README.md) | Diegimo vienu spustelėjimu pavyzdys | 30 min. |

> **Pradėkite nuo 1 pamokos.** Tai vienintelė šiame skyriuje esanti visiškai praktinė pamoka, kurios sprendimą galima įdiegti. 2 pamoka pateikta 6 skyriuje (ji taip pat skirta pasiruošimui prieš diegimą), o [kelių agentų mažmeninės prekybos sprendimas](../../examples/retail-scenario.md) yra architektūros planas – projektavimo pavyzdys, o ne šablonas, kurį galima paleisti viena komanda.

---

## 🚀 Greita pradžia

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Kurį būdą pasirinkti?** Naudokite `azd init --template`, kad pradėtumėte nuo veikiančio pavyzdžio. Naudokite `azd ai agent init` interaktyviai arba `azd ai agent init --template <path-to-azure.yaml>`, kad pritaikytumėte esamą agento projektą. Versijų reikalavimus ir vertinimo migravimą rasite [AZD AI CLI nuorodoje](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions).

Šias alternatyvas vykdykite atskiruose tuščiuose aplankuose. GA Foundry darbo eigai reikalingas `azd >= 1.37.0`; jos interaktyvus procesas nesukuria pasirinktinio Service Bus konvejerio, aprašyto koordinavimo pamokoje. Vietinio testavimo, kodo diegimo ir naujo ar pakartotinai naudojamo projekto išteklių išvalymo instrukcijas rasite [priglobto agento nuoseklioje pamokoje](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Kelių agentų architektūra

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Išskirtinis sprendimas: kelių agentų mažmeninė prekyba

[Kelių agentų mažmeninės prekybos sprendimas](../../examples/retail-scenario.md) demonstruoja:

- **Kliento agentas**: apdoroja naudotojų sąveikas ir nuostatas
- **Atsargų agentas**: tvarko atsargas ir užsakymų apdorojimą
- **Orkestratorius**: koordinuoja agentų veiklą
- **Bendra atmintis**: valdo kontekstą tarp agentų

### Naudojamos paslaugos

| Paslauga | Paskirtis |
|---------|---------|
| Microsoft Foundry modeliai | Kalbos supratimas |
| Azure AI Search | Produktų katalogas |
| Cosmos DB | Agento būsena ir atmintis |
| Container Apps | Agentų priegloba |
| Application Insights | Stebėsena |

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [4 skyrius: infrastruktūra](../chapter-04-infrastructure/README.md) |
| **Kitas** | [6 skyrius: pasiruošimas prieš diegimą](../chapter-06-pre-deployment/README.md) |

---

## 📖 Susiję ištekliai

- [DI agentų vadovas](../chapter-02-ai-development/agents.md)
- [DI taikymo gamyboje praktika](../chapter-08-production/production-ai-practices.md)
- [DI trikčių šalinimas](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->