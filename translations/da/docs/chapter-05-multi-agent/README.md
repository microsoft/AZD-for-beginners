# Kapitel 5: AI-løsninger med flere agenter

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱Varighed**: 2-3 timer | **⭐ Sværhedsgrad**: Avanceret

---

## Oversigt

Dette kapitel gennemgår avancerede arkitekturmønstre med flere agenter, orkestrering af agenter og det designarbejde, der kræves til produktionsimplementeringer.

> **Omfang af gennemgangen:** Vejledningen til kommandoer i kapitlet blev gennemgået i forhold til `azd 1.37.2`
> i november. Den [validering af decembereksemplet](../../examples/VALIDATION.md)
> bruger `azd 1.40.2`; modelkald til detailhandel bekræfter ikke, at en fungerende applikation med flere agenter er implementeret.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Forstå arkitekturmønstre med flere agenter
- Implementere koordinerede AI-agentsystemer
- Implementere kommunikation mellem agenter
- Identificere implementeringsmæssige og driftsmæssige krav før produktion

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Grundlæggende om flere agenter](multi-agent-basics.md) | Praktisk øvelse: Implementer en fungerende app med flere agenter ved hjælp af `azd up` | 45 min. |
| 2 | [Koordineringsmønstre](../chapter-06-pre-deployment/coordination-patterns.md) | Strategier for orkestrering af agenter (fortsætter i kapitel 6) | 30 min. |
| 3 | [Implementering af ARM-skabelon](../../examples/retail-multiagent-arm-template/README.md) | Infrastrukturskelet og syntetiske modelkontroller; ingen agentapplikation | Afhænger af planen |

> **Begynd med lektion 1.** Det er den eneste lektion i dette kapitel, der er helt praktisk og kan implementeres. Lektion 2 findes i kapitel 6 (den deles med planlægningen før implementering), og [Retail Multi-Agent Solution](../../examples/retail-scenario.md) er en arkitekturplan – en designreference, ikke en skabelon, der kan køres med én kommando.

---

## 🚀 Hurtig start

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Hvilken fremgangsmåde?** Brug `azd init --template` for at tage udgangspunkt i et fungerende eksempel. Brug `azd ai agent init` interaktivt, eller `azd ai agent init --template <path-to-azure.yaml>` for at tage et aktuelt agentprojekt i brug. Se [AZD AI CLI-referencen](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) for versionskrav og migrering af evalueringer.

Kør disse alternativer i hver sin tomme mappe. GA Foundry-arbejdsforløbet kræver `azd >= 1.37.0`; dets interaktive forløb genererer ikke den tilpassede Service Bus-pipeline i koordineringslektionen. Følg [vejledningen til hostede agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arkitektur med flere agenter

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Udvalgt løsning: Retail Multi-Agent

Den [Retail Multi-Agent Solution](../../examples/retail-scenario.md) foreslår
følgende arkitektur; disse agenter er ikke implementeret i løsningens pladsholder-
containere:

- **Kundeagent**: Håndterer brugerinteraktioner og præferencer
- **Lageragent**: Administrerer lagerbeholdning og ordrebehandling
- **Orkestrator**: Koordinerer mellem agenter
- **Delt hukommelse**: Håndtering af kontekst på tværs af agenter

### Anvendte tjenester

| Tjeneste | Formål |
|---------|---------|
| Microsoft Foundry-modeller | Sprogforståelse |
| Azure AI Search | Produktkatalog |
| Cosmos DB | Agenttilstand og -hukommelse |
| Container Apps | Agenthosting |
| Application Insights | Overvågning |

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Næste** | [Kapitel 6: Før implementering](../chapter-06-pre-deployment/README.md) |

---

## 📖 Relaterede ressourcer

- [Vejledning til AI-agenter](../chapter-02-ai-development/agents.md)
- [Praksis for AI i produktion](../chapter-08-production/production-ai-practices.md)
- [Fejlfinding af AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->