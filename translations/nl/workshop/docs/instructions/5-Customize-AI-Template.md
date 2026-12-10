# 5. Een sjabloon aanpassen

[!TIP]
> **NA AFLOOP VAN DEZE MODULE KUNT U:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Een basislijn vaststellen

Gebruik de geïnitialiseerde [Aan de slag met AI-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) repository uit de vorige modules. Noteer de sjabloonrevisie, AZD-versie, geselecteerde omgeving, modelimplementatie en werkende voorbeeldvragen voordat u iets wijzigt.

Het voorbeeld implementeert een chattoepassing met een agent. Het **wordt niet** zomaar een retailsysteem met twee agents door simpelweg omgevingsvariabelen in te stellen of extra instructiebestanden op te slaan. Extra agents, toolhandlers, routering, autorisatie en gegevenstoegang vereisen toepassingscode.

Inspecteer de instructies en tools van de momenteel geïmplementeerde agent in Foundry. Test een feitelijke vraag, een vraag waarvoor informatie moet worden opgehaald en een vraag die niet met de voorbeeldgegevens kan worden beantwoord. Controleer citaten aan de hand van de daadwerkelijke brondocumenten in plaats van ervan uit te gaan dat een vloeiend antwoord correct is.

## 5.2 Kennis ophalen aanpassen

De sjabloon ondersteunt ophalen op basis van bestanden en optionele integratie met Azure AI Search. Volg de [actuele AI Search-gids](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) voor indexering en toolconfiguratie.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

De service inschakelen is slechts één onderdeel van het ophalen van informatie. Voordat u uw eigen gegevens uploadt:

1. Controleer of u toestemming hebt om de documenten te gebruiken en verwijder gevoelige informatie.
2. Selecteer een embeddingmodel dat in uw regio wordt ondersteund en stel de compatibele versie, het implementatietype en de vectordimensies in.
3. Maak/en vul de index volgens het gedocumenteerde proces van het voorbeeld.
4. Configureer de ophaaltool van de agent voor gebruik van die index.
5. Test het ophalen van informatie, de citaten, de autorisatie en het gedrag wanneer er geen relevant document bestaat.

Schakel niet over van `text-embedding-3-small` naar een ander embeddingmodel zonder de dimensies te controleren en de vectoren opnieuw op te bouwen/of opnieuw te indexeren indien nodig. Een naam zoals `retail-products` is geen geïmplementeerde catalogus of een beleid voor toegangsbeheer.

## 5.3 Tracering en bewaking

Volg de [observability-gids van het voorbeeld](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Zorg ervoor dat de vereiste Application Insights-resource en -verbinding al bestaan; gebruik `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Stuur een testaanvraag en inspecteer vervolgens de toepassingslogboeken van de Container App en de traceringsweergave van de agent in Foundry. Controleer de latentie, toolaanroepen, fouten en de correlatie tussen de aanvraag en de trace. Ga er niet van uit dat telemetrie is aangesloten alleen omdat de implementatie is geslaagd.

Laat `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` uitgeschakeld, tenzij u toestemming, redactie, bewaartermijnen en toegangsbeheer expliciet hebt gecontroleerd. Traces kunnen gevoelige toolargumenten of documentinhoud bevatten, ook wanneer gewone toepassingslogboeken onschuldig lijken.

## 5.4 Agentbeoordeling

Het evaluatie-ingangspunt van het voorbeeld is nu [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), niet een `evals/` map. Gebruik vanuit de hoofdmap van het voorbeeld een Python-omgeving die aan de gedocumenteerde vereisten voldoet:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Voltooi voordat u de tests uitvoert de [vereisten voor evaluatie](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). De tests laden de configuratie uit de geselecteerde `.azure/<environment>/.env`; controleer of de bedoelde omgeving is geselecteerd. Belangrijke invoer omvat:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, volgens de indeling die het huidige voorbeeld vereist (de beoordeelde versie gebruikt `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, gebruikt als de implementatie van het beoordelingsmodel

Inspecteer de tests om inzicht te krijgen in de keuze van de evaluator, drempelwaarden, vereiste rollen en modelkosten. Een voltooide uitvoering betekent niet automatisch dat de kwaliteitscontrole is geslaagd; inspecteer de scores, mislukte/en foutgelopen gevallen, en de gekoppelde Foundry-resultaten.

### Afzonderlijke AZD-evaluatie-extensie

De Python-test hierboven is een **workflow die specifiek is voor het voorbeeld**. De optionele `azure.ai.evaluations` extensie is een andere workflow, met een eigen `evals/azure.eval.yaml` configuratie. Deze wordt afzonderlijk geïnstalleerd en is niet inbegrepen in de algemeen beschikbare `microsoft.foundry` 1.0-bundel:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Raadpleeg voor een volledige installatie van de extensie [evaluatieworkflows en migratie](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Gebruik sinds agents extension beta.22 de verwijderde `azd ai agent eval` opdrachten niet meer. De installatie van de evaluatie-extensie zet de Python-tests van het voorbeeld niet om en maakt niet automatisch een evaluatieconfiguratie aan.

Voor een afzonderlijke oefening met een **door GA gehoste agent**, gebruikt u een lege map buiten het voorbeeld van deze workshop en volgt u de [Foundry-walkthrough van lokaal naar de cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Hiervoor zijn AZD 1.37.0+, de `microsoft.foundry` bundel, Python 3.13+ en de actuele versie van uv vereist. U inspecteert `azure.yaml`, test lokaal met Agent Inspector, implementeert de broncode voor een externe Foundry-build en genereert/en beoordeelt een dataset en rubric voordat u `azd ai eval init --name quality`configureert. Vervang de tests van dit voorbeeld niet en ga er niet van uit dat de installatie van de bundel het hostingmodel wijzigt.

## 5.5 AI-red teaming en doorlopende evaluatie

Het huidige voorbeeld biedt [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Voltooi de vereisten en controleer het beoogde doel en de kosten voordat u de scan uitvoert:

```bash
pytest tests/test_red_teaming.py -s
```

Gebruik een geautoriseerde testimplementatie en synthetische gegevens. Controleer de gegenereerde aanvallen en resultaten; deze scan toont niet aan dat een toepassing veilig of conform de regelgeving is.

De [observability-gids](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) beschrijft ook doorlopende evaluatie die bij het opstarten van de container wordt geconfigureerd. Deze evalueert echte gebruikersinteracties, geen gegenereerd testverkeer, en de ondersteuning voor evaluators verschilt per regio. Zonder interacties zijn er geen evaluatie-items. Controleer de geïnstalleerde versie van het voorbeeld en de configuratie van de evaluator in plaats van ervan uit te gaan dat elke implementatie dezelfde standaardinstellingen heeft.

Verificatie is iets anders dan evaluatie. Volg de gedocumenteerde identiteits- en/toegangsconfiguratie van het voorbeeld. Er is geen gedocumenteerde ‘fallback voor basisverificatie’ waarop u kunt vertrouwen om een openbaar eindpunt te beveiligen.

## 5.6 Ontwerpoefening: aanpassing voor de detailhandel

> [!WARNING]
> **Ontwerpoefening, geen voltooide implementatie**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Schrijf een kort plan waarin u het volgende behandelt:

| Onderdeel | Beslissing en te verzamelen bewijs |
|------|----------------------------------|
| Verantwoordelijkheden van agents | Begin met één agent of motiveer afzonderlijke Shopper- en Loyalty-agents en routeringslogica |
| Gegevens | Definieer een synthetische catalogus/en een dataset met beloningen, en leg vast wie verantwoordelijk is voor updates |
| Tools | Implementeer eerst alleen-lezen handlers; specificeer autorisatie en validatie voor schrijfbewerkingen |
| Modellen | Kies een beschikbaar model/versie/en SKU-combinaties en controleer het quotum; voorkom dat u ongebruikte modellen implementeert |
| Informatie ophalen | Definieer indexering, embeddingdimensies, citaten en toegangsbeheer op documentniveau |
| Evaluatie | Voeg gevallen toe voor verwachte antwoorden, niet-ondersteunde vragen, toolgebruik en veiligheid, met expliciete drempelwaarden |
| Gebruik en beheer | Definieer telemetrie, latentie/foutbudgetten, kostenlimieten en verantwoordelijkheid voor opruimen |

Opslaan `custom-agents/shopper-agent-instructions.md` zorgt er niet voor dat het voorbeeld dit laadt. Zoek de toepassingscode die/de agent bijwerkt, sluit daar uw gecontroleerde instructies op aan en controleer de resulterende agentversie voordat u gaat testen. Instructies kunnen geen toegang verlenen tot gegevens of tools die u niet hebt geïmplementeerd.

Pas één wijziging tegelijk toe, implementeer de betrokken onderdelen opnieuw en voer uw basislijnvragen en evaluaties opnieuw uit. Bewaar een werkende revisie om mee te vergelijken. Zie voor inspiratie voor de architectuur de [retailblauwdruk](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), die evenmin een complete retailtoepassing is.

> [!NOTE]
> **NA AFLOOP VAN DIT PRACTICUM MOET U HET VOLGENDE HEBBEN**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Ga verder met [Infrastructuur afbreken](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->