# Kapitel 5: AI-lösningar med flera agenter

**📚 Kurs**: [AZD för nybörjare](../../README.md) | **⏱️ Varaktighet**: 2–3 timmar | **⭐ Komplexitet**: Avancerad

---

## Översikt

Det här kapitlet behandlar avancerade arkitekturmönster för flera agenter, agentorkestrering och det designarbete som krävs för produktionsdistributioner.

> **Granskningsomfattning:** Vägledningen för kapitelkommandon granskades mot `azd 1.37.2`
> i november. Den [validering av decemberexemplet](../../examples/VALIDATION.md)
> använder `azd 1.40.2`; modellanropen för detaljhandeln intygar inte att en fungerande applikation med flera agenter finns.

## Lärandemål

När du har slutfört det här kapitlet kommer du att kunna:
- Förstå arkitekturmönster för flera agenter
- Distribuera samordnade AI-agentsystem
- Implementera kommunikation mellan agenter
- Identifiera krav för implementering och drift före produktionssättning

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Grunderna i system med flera agenter](multi-agent-basics.md) | Praktisk övning: distribuera en fungerande app med flera agenter med `azd up` | 45 min |
| 2 | [Samordningsmönster](../chapter-06-pre-deployment/coordination-patterns.md) | Strategier för agentorkestrering (fortsätter i kapitel 6) | 30 min |
| 3 | [Distribution med ARM-mall](../../examples/retail-multiagent-arm-template/README.md) | Infrastrukturskal och syntetiska modellkontroller; ingen agentapplikation | Beror på plan |

> **Börja med lektion 1.** Det är den enda helt praktiska lektionen i kapitlet som går att distribuera. Lektion 2 finns i kapitel 6 ((den delas med planeringen inför driftsättning)), och [Retail Multi-Agent Solution](../../examples/retail-scenario.md) är en arkitekturblåkopia – en designreferens, inte en mall som kan köras med ett enda kommando.

---

## 🚀 Snabbstart

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Vilket tillvägagångssätt?** Använd `azd init --template` för att utgå från ett fungerande exempel. Använd `azd ai agent init` interaktivt, eller `azd ai agent init --template <path-to-azure.yaml>` för att använda ett aktuellt agentprojekt. Se [referensen för AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) för versionskrav och migrering av utvärderingar.

Kör de här alternativen i separata, tomma mappar. GA Foundry-arbetsflödet kräver `azd >= 1.37.0`; det interaktiva flödet genererar inte den anpassade Service Bus-pipelinen i samordningslektionen. Följ [genomgången av värdbaserade agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arkitektur för flera agenter

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Utvald lösning: Retail Multi-Agent

Den [Retail Multi-Agent Solution](../../examples/retail-scenario.md) föreslår
följande arkitektur; dessa agenter är inte implementerade i dess platshållar-
containrar:

- **Kundagent**: Hanterar användarinteraktioner och inställningar
- **Lageragent**: Hanterar lager och orderbehandling
- **Orkestrerare**: Samordnar agenterna
- **Delat minne**: Hantering av kontext mellan agenter

### Använda tjänster

| Tjänst | Syfte |
|---------|---------|
| Microsoft Foundry Models | Språkförståelse |
| Azure AI Search | Produktkatalog |
| Cosmos DB | Agenttillstånd och minne |
| Container Apps | Agentvärdtjänst |
| Application Insights | Övervakning |

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Nästa** | [Kapitel 6: Inför driftsättning](../chapter-06-pre-deployment/README.md) |

---

## 📖 Relaterade resurser

- [Guide till AI-agenter](../chapter-02-ai-development/agents.md)
- [Metoder för AI i produktion](../chapter-08-production/production-ai-practices.md)
- [Felsökning av AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->