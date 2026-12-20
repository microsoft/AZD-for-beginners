# Kapitola 5: Riešenia AI s viacerými agentmi

**📚 Kurz**: [AZD pre začiatočníkov](../../README.md) | **⏱️ Trvanie**: 2 – 3 hodiny | **⭐ Zložitosť**: Pokročilá

---

## Prehľad

Táto kapitola sa venuje pokročilým vzorom architektúry s viacerými agentmi, orchestrácii agentov a návrhu potrebnému na nasadenie do produkcie.

> **Rozsah kontroly:** Pokyny k príkazom v tejto kapitole boli overené voči `azd 1.37.2`
> v novembri. [Decembrová validácia ukážky](../../examples/VALIDATION.md)
> používa `azd 1.40.2`; volania modelov pre maloobchodné riešenie nepotvrdzujú funkčnosť aplikácie s viacerými agentmi.

## Ciele vzdelávania

Po absolvovaní tejto kapitoly budete vedieť:
- Porozumieť vzorom architektúry s viacerými agentmi
- Nasadzovať koordinované systémy agentov AI
- Implementovať komunikáciu medzi agentmi
- Pred nasadením do produkcie identifikovať požiadavky na implementáciu a prevádzku

---

## 📚 Lekcie

| # | Lekcia | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Základy systémov s viacerými agentmi](multi-agent-basics.md) | Praktická úloha: nasadiť funkčnú aplikáciu s viacerými agentmi pomocou `azd up` | 45 min |
| 2 | [Vzory koordinácie](../chapter-06-pre-deployment/coordination-patterns.md) | Stratégie orchestrácie agentov (pokračujú v kapitole 6) | 30 min |
| 3 | [Nasadenie šablóny ARM](../../examples/retail-multiagent-arm-template/README.md) | Základ infraštruktúry a syntetické kontroly modelu; bez aplikácie agenta | Závisí od plánu |

> **Začnite lekciou 1.** Je to jediná plne praktická lekcia v tejto kapitole, ktorú možno nasadiť. Lekcia 2 je v kapitole 6 ((zdieľa sa s plánovaním pred nasadením)), a [Riešenie Retail Multi-Agent](../../examples/retail-scenario.md) je architektonický návrh – referencia pre návrh, nie šablóna na nasadenie jedným príkazom.

---

## 🚀 Rýchly štart

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Ktorý prístup?** Použite `azd init --template` interaktívne alebo `azd ai agent init` na prevzatie aktuálneho projektu agenta. Pozrite si `azd ai agent init --template <path-to-azure.yaml>` referenciu k AZD AI CLI [prečítajte si požiadavky na verziu a informácie o migrácii vyhodnocovania.](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) kvôli požiadavkám na verziu a migrácii vyhodnocovania.

Tieto alternatívy spúšťajte v samostatných prázdnych priečinkoch. Pracovný postup GA Foundry vyžaduje `azd >= 1.37.0`; jeho interaktívny postup nevytvára vlastný kanál Service Bus v lekcii o koordinácii. Pri lokálnom testovaní, nasadzovaní kódu a čistení nových alebo opätovne použitých projektov postupujte podľa [návodu na používanie hostovaných agentov](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Architektúra s viacerými agentmi

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Odporúčané riešenie: Retail Multi-Agent

Riešenie [Retail Multi-Agent](../../examples/retail-scenario.md) navrhuje
nasledujúcu architektúru; títo agenti nie sú implementovaní v jeho zástupných
kontajneroch:

- **Zákaznícky agent**: Spracúva interakcie s používateľmi a ich preferencie
- **Agent zásob**: Spravuje skladové zásoby a spracovanie objednávok
- **Orchestrátor**: Koordinuje spoluprácu medzi agentmi
- **Zdieľaná pamäť**: Správa kontextu naprieč agentmi

### Použité služby

| Služba | Účel |
|---------|---------|
| Modely Microsoft Foundry | Porozumenie jazyku |
| Azure AI Search | Katalóg produktov |
| Cosmos DB | Stav a pamäť agenta |
| Container Apps | Hostovanie agentov |
| Application Insights | Monitorovanie |

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 4: Infraštruktúra](../chapter-04-infrastructure/README.md) |
| **Nasledujúca** | [Kapitola 6: Príprava na nasadenie](../chapter-06-pre-deployment/README.md) |

---

## 📖 Súvisiace zdroje

- [Sprievodca agentmi AI](../chapter-02-ai-development/agents.md)
- [Postupy pre AI v produkcii](../chapter-08-production/production-ai-practices.md)
- [Riešenie problémov s AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->