# Kapitola 5: Víceagentní řešení AI

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱Doba trvání**: 2–3 hodiny | **⭐ Složitost**: Pokročilá

---

## Přehled

Tato kapitola se věnuje pokročilým vzorům víceagentní architektury, orchestraci agentů a návrhu potřebnému pro nasazení v produkčním prostředí.

> **Rozsah kontroly:** Pokyny k příkazům v této kapitole byly ověřeny podle `azd 1.37.2`
> v listopadu. Prosincové [ověření ukázky](../../examples/VALIDATION.md)
> používá `azd 1.40.2`; volání modelů pro maloobchodní scénář nepotvrzují, že víceagentní aplikace funguje.

## Cíle vzdělávání

Po dokončení této kapitoly budete umět:
- Porozumět vzorům víceagentní architektury
- Nasazovat koordinované systémy agentů AI
- Implementovat komunikaci mezi agenty
- Určit požadavky na implementaci a provoz před nasazením do produkčního prostředí

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Základy víceagentních systémů](multi-agent-basics.md) | Prakticky: nasaďte funkční víceagentní aplikaci pomocí `azd up` | 45 min |
| 2 | [Vzory koordinace](../chapter-06-pre-deployment/coordination-patterns.md) | Strategie orchestrací agentů (pokračují v kapitole 6) | 30 min |
| 3 | [Nasazení šablony ARM](../../examples/retail-multiagent-arm-template/README.md) | Základ infrastruktury a syntetické kontroly modelů; žádná aplikace agentů | Závisí na plánu |

> **Začněte lekcí 1.** Je to jediná plně praktická lekce v této kapitole, kterou lze nasadit. Lekce 2 je v kapitole 6 (je sdílena s plánováním před nasazením), a [Víceagentní řešení pro maloobchod](../../examples/retail-scenario.md) je návrhem architektury – referenčním návrhem, nikoli šablonou pro nasazení jediným příkazem.

---

## 🚀 Rychlý start

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Který přístup?** Použijte `azd init --template` a začněte s funkční ukázkou. Použijte `azd ai agent init` interaktivně, nebo `azd ai agent init --template <path-to-azure.yaml>` k převzetí aktuálního projektu agentů. Viz [referenční příručka AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) s informacemi o požadavcích na verze a migraci vyhodnocování.

Tyto alternativy spouštějte v samostatných prázdných složkách. Pracovní postup GA Foundry vyžaduje `azd >= 1.37.0`; jeho interaktivní průvodce nevytváří vlastní kanál Service Bus popsaný v lekci o koordinaci. Informace o místním testování, nasazení kódu a úklidu nových a znovu použitých projektů najdete v [průvodci hostovanými agenty](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Víceagentní architektura

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Doporučené řešení: Víceagentní řešení pro maloobchod

Řešení [Víceagentní řešení pro maloobchod](../../examples/retail-scenario.md) navrhuje
následující architekturu; tito agenti nejsou implementováni pomocí jeho zástupných
kontejnerů:

- **Zákaznický agent**: Zajišťuje interakce s uživateli a jejich preference
- **Agent inventáře**: Spravuje skladové zásoby a zpracování objednávek
- **Orchestrátor**: Koordinuje činnost agentů
- **Sdílená paměť**: Správa kontextu napříč agenty

### Používané služby

| Služba | Účel |
|---------|---------|
| Modely Microsoft Foundry | Porozumění jazyku |
| Azure AI Search | Katalog produktů |
| Cosmos DB | Stav a paměť agenta |
| Container Apps | Hostování agentů |
| Application Insights | Monitorování |

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 4: Infrastruktura](../chapter-04-infrastructure/README.md) |
| **Následující** | [Kapitola 6: Před nasazením](../chapter-06-pre-deployment/README.md) |

---

## 📖 Související zdroje

- [Průvodce agenty AI](../chapter-02-ai-development/agents.md)
- [Osvědčené postupy pro AI v produkčním prostředí](../chapter-08-production/production-ai-practices.md)
- [Řešení problémů s AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->