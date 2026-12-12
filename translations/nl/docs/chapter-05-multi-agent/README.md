# Hoofdstuk 5: Multi-agent-AI-oplossingen

**📚 Cursus**: [AZD voor beginners](../../README.md) | **⏱️ Duur**: 2-3 uur | **⭐ Complexiteit**: Gevorderd

---

## Overzicht

Dit hoofdstuk behandelt geavanceerde architectuurpatronen voor meerdere agents, orkestratie van agents en het ontwerpwerk dat nodig is voor productie-implementaties.

> **Beoordelingsomvang:** De richtlijnen voor hoofdstukopdrachten zijn gecontroleerd aan de hand van `azd 1.37.2`
> in november. De [validatie van het voorbeeld van december](../../examples/VALIDATION.md)
> maakt gebruik van `azd 1.40.2`; modelaanroepen voor retail bevestigen niet dat een werkende multi-agenttoepassing is gerealiseerd.

## Leerdoelen

Na afronding van dit hoofdstuk kun je:
- Architectuurpatronen voor meerdere agents begrijpen
- Gecoördineerde AI-agentsystemen implementeren
- Communicatie tussen agents implementeren
- Implementatie- en operationele vereisten vaststellen voordat je naar productie gaat

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [Basisprincipes van multi-agent-systemen](multi-agent-basics.md) | Praktisch: implementeer een werkende multi-agent-app met `azd up` | 45 min |
| 2 | [Coördinatiepatronen](../chapter-06-pre-deployment/coordination-patterns.md) | Strategieën voor agentorkestratie (wordt vervolgd in hoofdstuk 6) | 30 min |
| 3 | [ARM-sjabloonimplementatie](../../examples/retail-multiagent-arm-template/README.md) | Infrastructuursjabloon en synthetische modelcontroles; geen agenttoepassing | Afhankelijk van het abonnement |

> **Begin met les 1.** Dit is de enige volledig praktische les in dit hoofdstuk die je kunt implementeren. Les 2 staat in hoofdstuk 6 (wordt gedeeld met de planning vóór de implementatie), en de [Retail Multi-Agent-oplossing](../../examples/retail-scenario.md) is een architectuurblauwdruk: een ontwerp als referentie, geen sjabloon dat je met één opdracht implementeert.

---

## 🚀 Snel aan de slag

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Welke aanpak?** Gebruik `azd init --template` om te beginnen met een werkend voorbeeld. Gebruik `azd ai agent init` interactief, of `azd ai agent init --template <path-to-azure.yaml>` om een actueel agentproject te gebruiken. Raadpleeg de [referentie voor de AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) voor versievereisten en de migratie van evaluaties.

Voer deze alternatieven uit in afzonderlijke, lege mappen. De GA Foundry-workflow vereist `azd >= 1.37.0`; de interactieve flow genereert de aangepaste Service Bus-pijplijn uit de coördinatieles niet. Volg voor lokaal testen, code-implementatie en het opschonen van nieuwe of hergebruikte projecten de [stapsgewijze uitleg voor gehoste agents](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Multi-agent-architectuur

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Uitgelichte oplossing: Retail Multi-Agent

De [Retail Multi-Agent-oplossing](../../examples/retail-scenario.md) stelt de volgende architectuur voor; deze agents zijn niet geïmplementeerd in de tijdelijke
containers:
containers:

- **Klantagent**: Verwerkt gebruikersinteracties en voorkeuren
- **Voorraadagent**: Beheert voorraad en orderverwerking
- **Orkestrator**: Coördineert de communicatie tussen agents
- **Gedeeld geheugen**: Beheer van context tussen agents

### Gebruikte services

| Service | Doel |
|---------|---------|
| Microsoft Foundry-modellen | Taalbegrip |
| Azure AI Search | Productcatalogus |
| Cosmos DB | Agentstatus en geheugen |
| Container Apps | Hosting van agents |
| Application Insights | Monitoring |

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 4: Infrastructuur](../chapter-04-infrastructure/README.md) |
| **Volgende** | [Hoofdstuk 6: Voorbereiding op implementatie](../chapter-06-pre-deployment/README.md) |

---

## 📖 Gerelateerde bronnen

- [Handleiding voor AI-agents](../chapter-02-ai-development/agents.md)
- [AI-praktijken voor productie](../chapter-08-production/production-ai-practices.md)
- [Problemen met AI oplossen](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->