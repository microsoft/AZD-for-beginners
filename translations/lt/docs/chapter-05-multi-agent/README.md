# 5 skyrius. Kelių agentų DI sprendimai

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 2–3 valandos | **⭐ Sudėtingumas**: Pažengusiems

---

## Apžvalga

Šiame skyriuje aptariami pažangūs kelių agentų architektūros šablonai, agentų orkestravimas ir projektavimo darbai, reikalingi diegiant sprendimus gamybinėje aplinkoje.

> **Peržiūros apimtis:** Skyriaus komandų gairės buvo patikrintos pagal `azd 1.37.2`
> lapkritį. Gruodžio mėnesio [pavyzdžio patikra](../../examples/VALIDATION.md)
> naudoja `azd 1.40.2`; mažmeninės prekybos modelio iškvietimai nepatvirtina, kad veikia kelių agentų programa.

## Mokymosi tikslai

Baigę šį skyrių, gebėsite:
- Suprasti kelių agentų architektūros šablonus
- Diegti koordinuojamas DI agentų sistemas
- Įgyvendinti agentų tarpusavio ryšį
- Prieš diegdami gamybinėje aplinkoje nustatyti įgyvendinimo ir eksploatavimo reikalavimus

---

## 📚 Pamokos

| # | Pamoka | Aprašas | Trukmė |
|---|--------|-------------|------|
| 1 | [Kelių agentų pagrindai](multi-agent-basics.md) | Praktinis darbas: įdiekite veikiančią kelių agentų programą naudodami `azd up` | 45 min. |
| 2 | [Koordinavimo šablonai](../chapter-06-pre-deployment/coordination-patterns.md) | Agentų orkestravimo strategijos (tęsiami 6 skyriuje) | 30 min. |
| 3 | [ARM šablono diegimas](../../examples/retail-multiagent-arm-template/README.md) | Infrastruktūros karkasas ir sintetiniai modelių patikrinimai; agentų programos nėra | Priklauso nuo plano |

> **Pradėkite nuo 1 pamokos.** Tai vienintelė šio skyriaus pamoka, kurioje atliekamas visas praktinis darbas ir kurią galima įdiegti. 2 pamoka yra 6 skyriuje (ji taip pat įtraukta į parengiamojo diegimo planavimą), o [Mažmeninės prekybos kelių agentų sprendimas](../../examples/retail-scenario.md) yra architektūros planas — projektavimo pavyzdys, o ne šablonas, diegiamas viena komanda.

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

> **Kurį būdą?** Naudokite `azd init --template` norėdami pradėti nuo veikiančio pavyzdžio. Naudokite `azd ai agent init` interaktyviai arba `azd ai agent init --template <path-to-azure.yaml>` norėdami pritaikyti esamą agentų projektą. Žr. [AZD AI CLI informacinį vadovą](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) apie versijų reikalavimus ir vertinimo perkėlimą.

Šias alternatyvas vykdykite atskiruose tuščiuose aplankuose. GA Foundry darbo eigai reikia `azd >= 1.37.0`; jos interaktyvi eiga nesukuria koordinavimo pamokoje aprašyto pasirinktinio Service Bus konvejerio. Apie vietinį testavimą, kodo diegimą ir naujo ar pakartotinai naudojamo projekto sutvarkymą skaitykite [priglobtų agentų vadove](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Kelių agentų architektūra

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Pavyzdinis sprendimas: mažmeninės prekybos kelių agentų sprendimas

Toliau [Mažmeninės prekybos kelių agentų sprendimas](../../examples/retail-scenario.md) siūloma architektūra; šie agentai nėra įgyvendinti jo vietaženkliuose
konteineriuose:
konteineriuose:

- **Klientų agentas**: Tvarko naudotojų sąveikas ir nuostatas
- **Atsargų agentas**: Tvarko atsargas ir užsakymų apdorojimą
- **Orkestratorius**: Koordinuoja agentų veiklą
- **Bendroji atmintis**: Tvarko kontekstą tarp agentų

### Naudojamos paslaugos

| Paslauga | Paskirtis |
|---------|---------|
| Microsoft Foundry modeliai | Kalbos supratimas |
| Azure AI Search | Produktų katalogas |
| Cosmos DB | Agentų būsena ir atmintis |
| Container Apps | Agentų priegloba |
| Application Insights | Stebėsena |

---

## 🔗 Naršymas

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [4 skyrius. Infrastruktūra](../chapter-04-infrastructure/README.md) |
| **Kitas** | [6 skyrius. Pasirengimas diegimui](../chapter-06-pre-deployment/README.md) |

---

## 📖 Susiję ištekliai

- [DI agentų vadovas](../chapter-02-ai-development/agents.md)
- [DI taikymo gamybinėje aplinkoje praktika](../chapter-08-production/production-ai-practices.md)
- [DI trikčių šalinimas](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->