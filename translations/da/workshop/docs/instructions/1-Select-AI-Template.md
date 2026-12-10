# 1. Vælg en skabelon

> [!TIP]
> **Når du er færdig med dette modul, kan du:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. En analogi med byggeri

Det kan virke uoverskueligt at bygge en moderne AI-applikation, der er klar til virksomhedsbrug _fra bunden_ Det minder lidt om at bygge dit nye hus selv, mursten for mursten. Ja, det kan lade sig gøre! Men det er ikke den mest effektive måde at opnå det ønskede resultat på! 

I stedet starter vi ofte med en eksisterende _designskitse_, og samarbejder med en arkitekt om at tilpasse den til vores personlige behov. Og det er præcis den tilgang, vi skal bruge, når vi bygger intelligente applikationer. Find først en god designarkitektur, der passer til dit problemområde. Samarbejd derefter med en løsningsarkitekt om at tilpasse og udvikle løsningen til netop dit scenarie.

Men hvor finder vi disse designskitser? Og hvordan finder vi en arkitekt, der vil lære os selv at tilpasse og udrulle disse skitser? I denne workshop besvarer vi disse spørgsmål ved at introducere dig til tre teknologier:

1. [Azure Developer CLI](https://aka.ms/azd) – et open source-værktøj, der fremskynder udviklerens vej fra lokal udvikling (byg) til udrulning i skyen (udrul).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) – standardiserede open source-lagre med eksempelkode, infrastruktur- og konfigurationsfiler til udrulning af en AI-løsningsarkitektur.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – en kodningsagent med viden om Azure, der kan hjælpe os med at navigere i kodebasen og foretage ændringer ved hjælp af naturligt sprog.

Med disse værktøjer kan vi nu _finde_ den rette skabelon, _udrulle_ den for at kontrollere, at den virker, og _tilpasse_ den til vores specifikke scenarier. Lad os dykke ned i det og lære, hvordan det fungerer.


---

## 2. Azure Developer CLI

Azure Developer CLI er [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (eller `azd`) et open source-kommandolinjeværktøj, der kan fremskynde din rejse fra kode til skyen med et sæt udviklervenlige kommandoer, som fungerer ensartet på tværs af dit IDE (udviklings-) og CI/CD- (DevOps-) miljøer.

Med `azd`kan din udrulningsproces være så enkel som:

- `azd init` – Initialiserer et nyt AI-projekt ud fra en eksisterende AZD-skabelon.
- `azd up` – Klargør infrastrukturen og udruller din applikation i ét trin.
- `azd monitor` – Giver overvågning og diagnosticering i realtid af din udrullede applikation.
- `azd pipeline config` – Konfigurerer CI/CD-pipelines til at automatisere udrulning til Azure.

**🎯 | ØVELSE**: <br/> Udforsk `azd` kommandolinjeværktøjet i dit aktuelle workshopmiljø nu. Det kan være GitHub Codespaces, en dev-container eller en lokal klon med de nødvendige forudsætninger installeret. Start med at skrive denne kommando for at se, hvad værktøjet kan:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/da/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD-skabelonen

For `azd` at gøre dette skal den kende den infrastruktur, der skal klargøres, de konfigurationsindstillinger, der skal anvendes, og den applikation, der skal udrulles. Det er her, [AZD-skabeloner](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) kommer ind i billedet. 

AZD-skabeloner er open source-lagre, der kombinerer eksempelkode med de infrastruktur- og konfigurationsfiler, der er nødvendige for at udrulle løsningsarkitekturen.
Ved at bruge en tilgang med _infrastruktur som kode_ (IaC) kan skabelonens resourcedefinitioner og konfigurationsindstillinger versionsstyres (ligesom appens kildekode) – hvilket skaber genanvendelige og ensartede arbejdsgange for projektets brugere.

Når du opretter eller genbruger en AZD-skabelon til _dit_ scenarie, kan du overveje følgende spørgsmål:

1. Hvad bygger du? → Findes der en skabelon med startkode til det scenarie?
1. Hvordan er din løsning arkitektonisk opbygget? → Findes der en skabelon med de nødvendige ressourcer?
1. Hvordan udrulles din løsning? → Overvej `azd deploy` hooks før/og efter behandling!
1. Hvordan kan du optimere den yderligere? → Overvej indbygget overvågning og automatiseringspipelines!

**🎯 | ØVELSE**: <br/> 
Besøg [Awesome AZD](https://azure.github.io/awesome-azd/) galleriet, og brug filtrene til at udforske de mere end 250 skabeloner, der er tilgængelige i øjeblikket. Se, om du kan finde en, der passer til _dine_ scenariekrav.

![Kode](../../../../../translated_images/da/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI-appskabeloner

Til AI-drevne applikationer tilbyder Microsoft specialiserede skabeloner med **Microsoft Foundry** og **Foundry Agents**. Disse skabeloner fremskynder vejen til at bygge intelligente applikationer, der er klar til produktion.

### Skabeloner til Microsoft Foundry og Foundry Agents

Vælg en skabelon nedenfor for at udrulle den. Hver skabelon findes på [Awesome AZD](https://azure.github.io/awesome-azd/) og kan initialiseres med en enkelt kommando.

| Skabelon | Beskrivelse | Udrulningskommando |
|----------|-------------|----------------|
| **[AI-chat med RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chatapplikation med søgeforankring | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Kom godt i gang med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agentbaseret chatapplikation; bruges gennem hele denne workshop | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Kom godt i gang med AI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Grundlæggende AI-chatapplikation | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Dette er alternativer: Initialiser **én** skabelon i sin egen tomme mappe. Det sidste `.` vælger den mappe; hvis det udelades i aktuelle AZD-versioner, oprettes der en undermappe med skabelonens navn. Initialisering downloader et projekt; `azd up` udfører den fakturerbare udrulning, når du har gennemgået forudsætninger, ressourcer, regionsunderstøttelse og kvoter.

### Hurtig start

1. **Gennemse skabeloner**: Besøg [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) og filtrer efter `AI`, `Agents`, eller `Microsoft Foundry`
2. **Vælg din skabelon**: Vælg en, der passer til dit anvendelsestilfælde
3. **Initialiser**: Kør `azd init` kommandoen for den valgte skabelon
4. **Udrul**: Kør `azd up` for at klargøre og udrulle

**🎯 | ØVELSE**: <br/>
Vælg en af skabelonerne ovenfor ud fra dit scenarie:

- **Fortsæt med denne workshop?** → Vælg **Kom godt i gang med AI-agenter**
- **Byg chat med søgeforankring?** → Udforsk **AI-chat med RAG** separat
- **Har du brug for en anden arkitektur?** → Søg i galleriet, og kontrollér det faktiske lager, implementeringsstatus og forudsætninger

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Udforsk flere skabeloner**
> Det [Awesome AZD-galleri](https://azure.github.io/awesome-azd/) indeholder mere end 250 skabeloner. Brug filtrene til at finde skabeloner, der matcher dine specifikke krav til sprog, framework og Azure-tjenester.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->