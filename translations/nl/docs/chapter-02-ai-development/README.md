# Hoofdstuk 2: AI-first ontwikkeling

**📚 Cursus**: [AZD voor beginners](../../README.md) | **⏱Duur**: 4-5 uur, inclusief de workshop | **⭐ Complexiteit**: Gemiddeld

---

## Overzicht

Dit hoofdstuk richt zich op het implementeren van AI-aangedreven toepassingen met Azure Developer CLI en Microsoft Foundry-services. Van eenvoudige AI-chatapps tot intelligente agents met tools.

> **Foundry GA-update (2026-11-09):** De `microsoft.foundry` bundel 1.0 is [algemeen beschikbaar](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gebruik `azd >= 1.37.0`; evaluaties moeten nog steeds afzonderlijk worden geïnstalleerd. De [walkthrough voor gehoste agents](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) behandelt lokaal testen met Agent Inspector en externe code-implementatie. Dit is een documentatiereview, geen validatie van een live implementatie; optionele previewfuncties behouden hun eigen status.

> **Voorbeeldbewijs (2026-12-10):** De [validatieregistratie van azd 1.40.2](../../examples/VALIDATION.md)
> omvat wachtwoordloze inferentie via de lokale chat-CLI. Dit valideert niet de
> walkthrough voor gehoste agents, evaluaties of volledige externe RAG/agenttoepassingen.

## Leerdoelen

Na het afronden van dit hoofdstuk kun je:
- AI-toepassingen implementeren met vooraf gebouwde AZD-sjablonen
- De integratie van Microsoft Foundry met AZD begrijpen
- De GA-bundel installeren en een gehoste agent lokaal testen voordat je de broncode implementeert in Foundry
- Bekijk `azure.yaml`, evaluatie-assets en het opschonen van nieuwe versus hergebruikte projecten
- AI-agents met tools configureren en aanpassen
- RAG implementeren (Retrieval-Augmented Generation) toepassingen

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry-integratie](microsoft-foundry-integration.md) | GA-bundel, workflow van gehoste agent van lokaal naar cloud en evaluaties | 60 min |
| 2 | [Handleiding voor AI-agents](agents.md) | Intelligente agents met tools implementeren | 45 min |
| 3 | [Implementatie van AI-modellen](ai-model-deployment.md) | AI-modellen implementeren en configureren | 30 min |
| 4 | [Praktijklab voor AI](ai-workshop-lab.md) | Praktijk: een sjabloon verkennen en je conversie plannen | 2-3 uur |

---

## 🚀 Snel aan de slag

Kies één optie in een nieuwe, lege map. De afsluitende `.` initialiseert de huidige map; anders kan AZD een submap maken zonder de werkmap van je shell te wijzigen.

Voor het **GA-traject voor code-implementatie van gehoste agents**, begin je met de [begeleide walkthrough](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)Hiervoor zijn AZD 1.37.0+, de actuele versie van uv, Python 3.13+, Foundry-machtigingen en modelquota vereist. De volledige toepassingssjablonen hieronder zijn alternatieven, geen vereisten voor die walkthrough.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Uitgelichte AI-sjablonen

| Sjabloon | Beschrijving | Services |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-chat met bronvermeldingen | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI-agent met tools | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Eenvoudige AI-chat | OpenAI + Container Apps |

---

## 💰 Kostenbewustzijn

Dit zijn indicatieve bedragen, geen offertes of bovengrenzen; modelverkeer, SKU's voor Search/en compute, regio en optionele functies kunnen deze bedragen overschrijden. Raadpleeg de actuele prijsinformatie van het gekozen voorbeeld voordat je resources inricht.

| Omgeving | Geschatte maandelijkse kosten |
|-------------|----------------------|
| Ontwikkeling | $80-150 |
| Staging | $150-300 |
| Productie | $300-3,500+ |

**Opschonen:** Controleer `azd down` dit voordat je bevestigt: voor een nieuw gemaakt Foundry-project worden de resourcegroep en alles daarin verwijderd. Voor een hergebruikt Foundry-project blijven het project en de agentresources behouden; volg de [opschooninstructies van de walkthrough](microsoft-foundry-integration.md#7-clean-up-deliberately) om ongewenste resources afzonderlijk te verwijderen.

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 1: Fundament](../chapter-01-foundation/README.md) |
| **Volgende** | [Hoofdstuk 3: Configuratie](../chapter-03-configuration/README.md) |
| **Ga naar** | [Hoofdstuk 8: Productiepatronen](../chapter-08-production/README.md) |

---

## 📖 Gerelateerde bronnen

- [Probleemoplossing voor AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [AI-praktijken voor productie](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->