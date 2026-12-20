# Poglavlje 5: Rješenja s više agenata umjetne inteligencije

**📚 Tečaj**: [AZD za početnike](../../README.md) | **⏱️ Trajanje**: 2–3 sata | **⭐ Složenost**: Napredno

---

## Pregled

Ovo poglavlje obrađuje napredne obrasce arhitekture s više agenata, orkestraciju agenata i projektantski rad potreban za produkcijske implementacije.

> **Opseg pregleda:** Smjernice za naredbe u ovom poglavlju pregledane su prema `azd 1.37.2`
> u studenome. Primjer za [prosinačku provjeru valjanosti uzorka](../../examples/VALIDATION.md)
> koristi `azd 1.40.2`; pozivi modela za maloprodaju ne potvrđuju da funkcionalna aplikacija s više agenata radi.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Razumjeti obrasce arhitekture s više agenata
- Implementirati koordinirane sustave agenata umjetne inteligencije
- Implementirati komunikaciju između agenata
- Prepoznati zahtjeve za implementaciju i rad prije produkcije

---

## 📚 Lekcije

| # | Lekcija | Opis | Trajanje |
|---|--------|-------------|------|
| 1 | [Osnove sustava s više agenata](multi-agent-basics.md) | Praktični rad: implementirajte funkcionalnu aplikaciju s više agenata pomoću `azd up` | 45 min |
| 2 | [Obrasci koordinacije](../chapter-06-pre-deployment/coordination-patterns.md) | Strategije orkestracije agenata (nastavlja se u 6. poglavlju) | 30 min |
| 3 | [Implementacija ARM predloška](../../examples/retail-multiagent-arm-template/README.md) | Predložak infrastrukture i sintetičke provjere modela; ne uključuje aplikaciju agenata | Ovisi o planu |

> **Započnite s 1. lekcijom.** To je jedina lekcija u ovom poglavlju koja je u potpunosti praktična i može se implementirati. 2. lekcija nalazi se u 6. poglavlju (dijeli se s planiranjem prije implementacije), a [Rješenje Retail Multi-Agent](../../examples/retail-scenario.md) nacrt je arhitekture — referenca za dizajn, a ne predložak koji se pokreće jednom naredbom.

---

## 🚀 Brzi početak

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Koji pristup?** Upotrijebite `azd init --template` za početak s funkcionalnim primjerom. Upotrijebite `azd ai agent init` interaktivno ili `azd ai agent init --template <path-to-azure.yaml>` za usvajanje aktualnog projekta agenta. Pogledajte [referencu za AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) zahtjeva za verziju i migracije evaluacije.

Pokrenite ove alternative u zasebnim praznim mapama. Tijek rada GA Foundry zahtijeva `azd >= 1.37.0`; njegov interaktivni tijek ne generira prilagođeni cjevovod Service Bus u lekciji o koordinaciji. Za lokalno testiranje, implementaciju koda i čišćenje novih i ponovno upotrijebljenih projekata slijedite [vodič za hostirani agent](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arhitektura s više agenata

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Istaknuto rješenje: Retail Multi-Agent

Rješenje [Retail Multi-Agent](../../examples/retail-scenario.md) predlaže
sljedeću arhitekturu; ti agenti nisu implementirani u njegovim zamjenskim
spremnicima:

- **Agent za korisnike**: Obrađuje interakcije s korisnicima i njihove preferencije
- **Agent za zalihe**: Upravlja zalihama i obradom narudžbi
- **Orkestrator**: Koordinira rad agenata
- **Zajednička memorija**: Upravljanje kontekstom među agentima

### Korištene usluge

| Usluga | Namjena |
|---------|---------|
| Modeli Microsoft Foundry | Razumijevanje jezika |
| Azure AI Search | Katalog proizvoda |
| Cosmos DB | Stanje i memorija agenata |
| Container Apps | Udomljavanje agenata |
| Application Insights | Nadzor |

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 4: Infrastruktura](../chapter-04-infrastructure/README.md) |
| **Sljedeće** | [Poglavlje 6: Prije implementacije](../chapter-06-pre-deployment/README.md) |

---

## 📖 Povezani resursi

- [Vodič za AI agente](../chapter-02-ai-development/agents.md)
- [Prakse za produkcijsku umjetnu inteligenciju](../chapter-08-production/production-ai-practices.md)
- [Rješavanje problema s umjetnom inteligencijom](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->