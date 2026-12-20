# Kapittel 5: Multiagentbaserte AI-løsninger

**📚 Kurs**: [AZD for nybegynnere](../../README.md) | **⏱️ Varighet**: 2–3 timer | **⭐ Kompleksitet**: Avansert

---

## Oversikt

Dette kapittelet dekker avanserte arkitekturmønstre for multiagentsystemer, orkestrering av agenter og designarbeidet som kreves for produksjonsdistribusjoner.

> **Gjennomgangens omfang:** Veiledningen for kapittelkommandoer ble gjennomgått mot `azd 1.37.2`
> i november. Eksempelvalideringen fra [desember](../../examples/VALIDATION.md)
> bruker `azd 1.40.2`; modellkall for detaljhandel bekrefter ikke at en fungerende multiagentapplikasjon er på plass.

## Læringsmål

Når du har fullført dette kapittelet, vil du kunne:
- Forstå arkitekturmønstre for multiagentsystemer
- Distribuere koordinerte AI-agentsystemer
- Implementere kommunikasjon mellom agenter
- Identifisere krav til implementering og drift før produksjonssetting

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Grunnleggende om multiagentsystemer](multi-agent-basics.md) | Praktisk: distribuer en fungerende multiagentapp med `azd up` | 45 min |
| 2 | [Koordineringsmønstre](../chapter-06-pre-deployment/coordination-patterns.md) | Strategier for agentorkestrering (fortsetter i kapittel 6) | 30 min |
| 3 | [Distribusjon med ARM-mal](../../examples/retail-multiagent-arm-template/README.md) | Infrastrukturskjelett og syntetiske modellkontroller; ingen agentapplikasjon | Avhenger av planen |

> **Begynn med leksjon 1.** Dette er den eneste fullt praktiske leksjonen i dette kapittelet som kan distribueres. Leksjon 2 er i kapittel 6 (den deles med planlegging før distribusjon), og [Retail Multi-Agent Solution](../../examples/retail-scenario.md) er en arkitekturplan – en designreferanse, ikke en mal som kan kjøres med én kommando.

---

## 🚀 Hurtigstart

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Hvilken tilnærming?** Bruk `azd init --template` for å ta utgangspunkt i et fungerende eksempel. Bruk `azd ai agent init` interaktivt, eller `azd ai agent init --template <path-to-azure.yaml>` for å ta i bruk et nåværende agentprosjekt. Se [referansen for AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) for versjonskrav og migrering av evalueringer.

Kjør disse alternativene i separate, tomme mapper. GA Foundry-arbeidsflyten krever `azd >= 1.37.0`; den interaktive flyten genererer ikke den tilpassede Service Bus-pipelinen i koordineringsleksjonen. Følg [gjennomgangen av vertsbaserte agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Multiagentarkitektur

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Utvalgt løsning: Retail Multi-Agent

Den [Retail Multi-Agent Solution](../../examples/retail-scenario.md) foreslår
følgende arkitektur; disse agentene er ikke implementert av plassholder-
containerne:

- **Kundeagent**: Håndterer brukerinteraksjoner og preferanser
- **Lageragent**: Administrerer lagerbeholdning og ordrebehandling
- **Orkestrator**: Koordinerer mellom agenter
- **Delt minne**: Håndtering av kontekst på tvers av agenter

### Brukte tjenester

| Tjeneste | Formål |
|---------|---------|
| Microsoft Foundry Models | Språkforståelse |
| Azure AI Search | Produktkatalog |
| Cosmos DB | Agenttilstand og minne |
| Container Apps | Vertsdrift for agenter |
| Application Insights | Overvåking |

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Neste** | [Kapittel 6: Før distribusjon](../chapter-06-pre-deployment/README.md) |

---

## 📖 Relaterte ressurser

- [Veiledning for AI-agenter](../chapter-02-ai-development/agents.md)
- [Beste praksis for AI i produksjon](../chapter-08-production/production-ai-practices.md)
- [Feilsøking av AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->