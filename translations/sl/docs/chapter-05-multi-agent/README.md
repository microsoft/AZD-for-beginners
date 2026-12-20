# Poglavje 5: Večagentne rešitve umetne inteligence

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱Trajanje**: 2–3 ure | **⭐ Zahtevnost**: Napredno

---

## Pregled

To poglavje obravnava napredne vzorce večagentne arhitekture, orkestracijo agentov in načrtovanje, potrebno za produkcijske uvedbe.

> **Obseg pregleda:** Navodila za ukaze v poglavju so bila pregledana glede na `azd 1.37.2`
> novembra. Vzorec iz [validacije vzorca iz decembra](../../examples/VALIDATION.md)
> uporablja `azd 1.40.2`; klici maloprodajnega modela ne potrjujejo delujoče večagentne aplikacije.

## Učni cilji

Po zaključku tega poglavja boste znali:
- Razumeti vzorce večagentne arhitekture
- Uvesti usklajene sisteme agentov umetne inteligence
- Implementirati komunikacijo med agenti
- Pred produkcijsko uvedbo prepoznati zahteve glede implementacije in delovanja

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Osnove večagentnih sistemov](multi-agent-basics.md) | Praktično: uvedite delujočo večagentno aplikacijo z uporabo `azd up` | 45 min |
| 2 | [Vzorci usklajevanja](../chapter-06-pre-deployment/coordination-patterns.md) | Strategije orkestracije agentov (se nadaljujejo v 6. poglavju) | 30 min |
| 3 | [Uvedba predloge ARM](../../examples/retail-multiagent-arm-template/README.md) | Osnova infrastrukture in sintetični preizkusi modelov; brez agentne aplikacije | Odvisno od načrta |

> **Začnite z lekcijo 1.** To je edina lekcija v tem poglavju, ki je v celoti praktična in jo je mogoče uvesti. Lekcija 2 je v 6. poglavju (skupaj z načrtovanjem pred uvedbo), rešitev [Maloprodajna večagentna rešitev](../../examples/retail-scenario.md) pa je arhitekturni načrt — referenca za zasnovo, ne predloga za uvedbo z enim ukazom.

---

## 🚀 Hiter začetek

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Kateri pristop?** Uporabite `azd init --template` za začetek z delujočim vzorcem. Uporabite `azd ai agent init` interaktivno ali `azd ai agent init --template <path-to-azure.yaml>` za prevzem trenutnega agentnega projekta. Oglejte si [referenco za AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) za zahteve glede različic in prehod evalvacije.

Te alternative zaženite v ločenih praznih mapah. Potek dela GA Foundry zahteva `azd >= 1.37.0`; njegov interaktivni potek ne ustvari prilagojenega cevovoda Service Bus iz lekcije o usklajevanju. Za lokalno testiranje, uvedbo kode in čiščenje novih ali ponovno uporabljenih projektov upoštevajte [vodnik za gostovane agente](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Večagentna arhitektura

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Izpostavljena rešitev: maloprodajni večagentni sistem

Rešitev [Maloprodajni večagentni sistem](../../examples/retail-scenario.md) predlaga
naslednjo arhitekturo; ti agenti niso implementirani v nadomestnih
vsebnikih:

- **Agent za stranke**: Obravnava interakcije z uporabniki in njihove nastavitve
- **Agent za zaloge**: Upravlja zaloge in obdelavo naročil
- **Orkestrator**: Usklajuje delovanje agentov
- **Skupni pomnilnik**: Upravljanje konteksta med agenti

### Uporabljene storitve

| Storitev | Namen |
|---------|---------|
| Modeli Microsoft Foundry | Razumevanje jezika |
| Azure AI Search | Katalog izdelkov |
| Cosmos DB | Stanje in pomnilnik agentov |
| Container Apps | Gostovanje agentov |
| Application Insights | Spremljanje |

---

## 🔗 Krmarjenje

| Smer | Poglavje |
|-----------|---------|
| **Prejšnje** | [Poglavje 4: Infrastruktura](../chapter-04-infrastructure/README.md) |
| **Naslednje** | [Poglavje 6: Pred uvedbo](../chapter-06-pre-deployment/README.md) |

---

## 📖 Povezani viri

- [Vodnik za agente umetne inteligence](../chapter-02-ai-development/agents.md)
- [Prakse za produkcijsko umetno inteligenco](../chapter-08-production/production-ai-practices.md)
- [Odpravljanje težav z umetno inteligenco](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->