# 1. Een sjabloon selecteren

> [!TIP]
> **Aan het einde van deze module kun je:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Een vergelijking met bouwen

Een moderne AI-applicatie bouwen die klaar is voor bedrijven _vanaf nul_ kan ontmoedigend zijn. Het is een beetje alsof je zelf je nieuwe huis steen voor steen bouwt. Ja, het kan! Maar het is niet de meest effectieve manier om het gewenste eindresultaat te bereiken! 

In plaats daarvan beginnen we vaak met een bestaand _ontwerpblauwdruk_, en werken we met een architect om deze aan onze persoonlijke vereisten aan te passen. En dat is precies de aanpak die je moet volgen bij het bouwen van intelligente applicaties. Zoek eerst een goede ontwerparchitectuur die bij je probleem past. Werk daarna samen met een oplossingsarchitect om de oplossing aan te passen en te ontwikkelen voor jouw specifieke scenario.

Maar waar vinden we deze ontwerpblauwdrukken? En hoe vinden we een architect die ons wil leren hoe we deze blauwdrukken zelf kunnen aanpassen en implementeren? In deze workshop beantwoorden we die vragen door drie technologieën te introduceren:

1. [Azure Developer CLI](https://aka.ms/azd) - een opensourcetool die het ontwikkeltraject versnelt, van lokale ontwikkeling (bouwen) tot implementatie in de cloud (opleveren).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - gestandaardiseerde opensourcerepositories met voorbeeldcode, infrastructuur- en configuratiebestanden voor het implementeren van een AI-oplossingsarchitectuur.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - een codeeragent met kennis van Azure, die ons met natuurlijke taal kan begeleiden bij het verkennen van de codebase en het aanbrengen van wijzigingen.

Met deze hulpmiddelen kunnen we nu _het juiste sjabloon_ ontdekken, _het_ implementeren om te controleren of het werkt, en het _aanpassen_ aan onze specifieke scenario's. Laten we erin duiken en ontdekken hoe dit werkt.


---

## 2. Azure Developer CLI

De [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (of `azd`) is een opensource-opdrachtregelprogramma dat je traject van code naar cloud kan versnellen met een reeks ontwikkelaarsvriendelijke opdrachten die consistent werken in je IDE-, (ontwikkel-) en CI-/CD- (DevOps-) omgevingen.

Met `azd`kan je implementatietraject zo eenvoudig zijn als:

- `azd init` - Een nieuw AI-project initialiseren op basis van een bestaand AZD-sjabloon.
- `azd up` - Infrastructuur inrichten en je toepassing in één stap implementeren.
- `azd monitor` - Realtime bewaking en diagnostische gegevens voor je geïmplementeerde toepassing ophalen.
- `azd pipeline config` - CI-/CD-pijplijnen instellen om de implementatie naar Azure te automatiseren.

**🎯 | OEFENING**: <br/> Verken nu het `azd` opdrachtregelprogramma in je huidige workshopomgeving. Dit kan GitHub Codespaces, een devcontainer of een lokale kloon zijn waarop de vereiste onderdelen zijn geïnstalleerd. Begin met het typen van deze opdracht om te zien wat het programma kan:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/nl/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Het AZD-sjabloon

Om `azd` dit te bereiken, moet het weten welke infrastructuur moet worden ingericht, welke configuratie-instellingen moeten worden afgedwongen en welke toepassing moet worden geïmplementeerd. Daar komen [AZD-sjablonen](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) van pas. 

AZD-sjablonen zijn opensourcerepositories die voorbeeldcode combineren met de infrastructuur- en configuratiebestanden die nodig zijn om de oplossingsarchitectuur te implementeren.
Met een aanpak op basis van _Infrastructuur als code_ (IaC) kun je resourcedefinities en configuratie-instellingen van sjablonen in versiebeheer opslaan (net als de broncode van de toepassing) - waardoor gebruikers van dat project herbruikbare en consistente werkstromen krijgen.

Houd bij het maken of hergebruiken van een AZD-sjabloon voor _jouw_ scenario rekening met de volgende vragen:

1. Wat bouw je? → Is er een sjabloon met startcode voor dat scenario?
1. Hoe is je oplossing opgebouwd? → Is er een sjabloon met de benodigde resources?
1. Hoe wordt je oplossing geïmplementeerd? → Denk aan `azd deploy` voor-/en nabewerkingshooks!
1. Hoe kun je de oplossing verder optimaliseren? → Denk aan ingebouwde bewaking en automatiseringspijplijnen!

**🎯 | OEFENING**: <br/> 
Bezoek de [Awesome AZD](https://azure.github.io/awesome-azd/) galerij en gebruik de filters om de meer dan 250 beschikbare sjablonen te verkennen. Kijk of je er een kunt vinden die aansluit bij _jouw_ scenariobehoeften.

![Code](../../../../../translated_images/nl/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI-appsjablonen

Voor AI-toepassingen biedt Microsoft gespecialiseerde sjablonen met **Microsoft Foundry** en **Foundry Agents**. Deze sjablonen versnellen je traject naar het bouwen van intelligente toepassingen die klaar zijn voor productie.

### Sjablonen voor Microsoft Foundry en Foundry Agents

Selecteer hieronder een sjabloon om het te implementeren. Elk sjabloon is beschikbaar op [Awesome AZD](https://azure.github.io/awesome-azd/) en kan met één opdracht worden geïnitialiseerd.

| Sjabloon | Beschrijving | Implementatieopdracht |
|----------|-------------|----------------|
| **[AI-chat met RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chattoepassing met zoekresultaten als basis | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Aan de slag met AI-agents](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Chattoepassing met agents; gebruikt in deze hele workshop | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Aan de slag met AI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Eenvoudige AI-chattoepassing | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Dit zijn alternatieven: initialiseer **één** sjabloon in een eigen lege map. Het laatste `.` selecteert die map; als je dit weglaat in huidige AZD-versies, wordt er een submap met de naam van het sjabloon gemaakt. Met de initialisatie wordt een project gedownload; `azd up` voert de betaalde implementatie uit nadat je de vereisten, resources, regiobeschikbaarheid en quota hebt gecontroleerd.

### Snel aan de slag

1. **Sjablonen doorbladeren**: Ga naar [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) en filter op `AI`, `Agents`, of `Microsoft Foundry`
2. **Je sjabloon selecteren**: Kies er een die bij je gebruikssituatie past
3. **Initialiseren**: Voer de `azd init` opdracht voor het door jou gekozen sjabloon uit
4. **Implementeren**: Voer `azd up` uit om de resources in te richten en de toepassing te implementeren

**🎯 | OEFENING**: <br/>
Selecteer een van de bovenstaande sjablonen op basis van jouw scenario:

- **Deze workshop voortzetten?** → Kies **Aan de slag met AI-agents**
- **Chat met zoekresultaten als basis bouwen?** → Verken **AI-chat met RAG** afzonderlijk
- **Een andere architectuur nodig?** → Zoek in de galerie en controleer de daadwerkelijke repository, implementatiestatus en vereisten

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Meer sjablonen verkennen**
> De [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) bevat meer dan 250 sjablonen. Gebruik de filters om sjablonen te vinden die aansluiten op je specifieke vereisten voor taal, framework en Azure-services.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->