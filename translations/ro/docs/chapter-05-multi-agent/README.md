# Capitolul 5: Soluții AI multi-agent

**📚 Curs**: [AZD For Beginners](../../README.md) | **⏱️ Durată**: 2-3 ore | **⭐ Complexitate**: Avansat

---

## Prezentare generală

Acest capitol prezintă modele avansate de arhitectură multi-agent, orchestrarea agenților și activitățile de proiectare necesare pentru implementări în producție.

> **Domeniul analizei:** Recomandările privind comenzile din capitol au fost verificate în raport cu `azd 1.37.2`
> în noiembrie. Validarea exemplului din [validarea exemplului din decembrie](../../examples/VALIDATION.md)
> utilizează `azd 1.40.2`; apelurile modelului retail nu certifică funcționarea unei aplicații multi-agent.

## Obiective de învățare

După parcurgerea acestui capitol, vei putea:
- Să înțelegi modelele de arhitectură multi-agent
- Să implementezi sisteme coordonate de agenți AI
- Să implementezi comunicarea între agenți
- Să identifici cerințele de implementare și operaționale înainte de lansarea în producție

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Noțiuni de bază despre sistemele multi-agent](multi-agent-basics.md) | Practică: implementează o aplicație multi-agent funcțională cu `azd up` | 45 min |
| 2 | [Modele de coordonare](../chapter-06-pre-deployment/coordination-patterns.md) | Strategii de orchestrare a agenților (continuă în capitolul 6) | 30 min |
| 3 | [Implementarea șablonului ARM](../../examples/retail-multiagent-arm-template/README.md) | Structură de bază pentru infrastructură și verificări cu modele sintetice; nu include o aplicație agent | Depinde de plan |

> **Începe cu lecția 1.** Este singura lecție din acest capitol care include activități practice complete și poate fi implementată. Lecția 2 se găsește în capitolul 6 (este inclusă în planificarea pre-implementare), iar [Soluția Retail Multi-Agent](../../examples/retail-scenario.md) este un proiect de arhitectură — o referință de proiectare, nu un șablon care se implementează printr-o singură comandă.

---

## 🚀 Pornire rapidă

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Ce abordare?** Folosește `azd init --template` pentru a începe de la un exemplu funcțional. Folosește `azd ai agent init` în mod interactiv sau `azd ai agent init --template <path-to-azure.yaml>` pentru a adopta un proiect de agenți actual. Consultă [referința AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) pentru cerințele de versiune și migrarea evaluării.

Rulează aceste variante în directoare goale separate. Fluxul de lucru Foundry GA necesită `azd >= 1.37.0`; fluxul său interactiv nu generează conducta Service Bus personalizată din lecția despre coordonare. Pentru testare locală, implementarea codului și curățarea proiectelor noi față de cele reutilizate, urmează [tutorialul pentru agenți găzduiți](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arhitectură multi-agent

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Soluție recomandată: Retail Multi-Agent

Următoarea [Soluție Retail Multi-Agent](../../examples/retail-scenario.md) propune
următoarea arhitectură; acești agenți nu sunt implementați de containerele
marcatoare de substituent:

- **Agentul pentru clienți**: Gestionează interacțiunile și preferințele utilizatorilor
- **Agentul de inventar**: Gestionează stocurile și procesarea comenzilor
- **Orchestrator**: Coordonează interacțiunile dintre agenți
- **Memorie partajată**: Gestionează contextul între agenți

### Servicii utilizate

| Serviciu | Scop |
|---------|---------|
| Modele Microsoft Foundry | Înțelegerea limbajului |
| Azure AI Search | Catalog de produse |
| Cosmos DB | Starea și memoria agenților |
| Container Apps | Găzduirea agenților |
| Application Insights | Monitorizare |

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 4: Infrastructură](../chapter-04-infrastructure/README.md) |
| **Următorul** | [Capitolul 6: Pre-implementare](../chapter-06-pre-deployment/README.md) |

---

## 📖 Resurse conexe

- [Ghidul agenților AI](../chapter-02-ai-development/agents.md)
- [Practici AI pentru producție](../chapter-08-production/production-ai-practices.md)
- [Depanarea problemelor AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->