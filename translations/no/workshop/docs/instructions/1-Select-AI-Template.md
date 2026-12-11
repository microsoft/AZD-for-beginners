# 1. Velg en mal

> [!TIP]
> **Når du er ferdig med denne modulen, kan du:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. En analogi med bygging

Det kan være krevende å bygge en moderne KI-applikasjon som er klar for bedriftsbruk _fra grunnen av_ Det er litt som å bygge et nytt hus på egen hånd, murstein for murstein. Ja, det lar seg gjøre! Men det er ikke den mest effektive måten å oppnå ønsket resultat på! 

I stedet starter vi ofte med en eksisterende _designskisse_, og samarbeider med en arkitekt for å tilpasse den til våre personlige behov. Og det er nettopp denne tilnærmingen vi bør bruke når vi bygger intelligente applikasjoner. Først finner vi en god arkitektur som passer til problemområdet. Deretter samarbeider vi med en løsningsarkitekt for å tilpasse og utvikle løsningen for vårt spesifikke scenario.

Men hvor finner vi disse designskissene? Og hvordan finner vi en arkitekt som vil lære oss å tilpasse og distribuere disse skissene på egen hånd? I denne workshopen besvarer vi disse spørsmålene ved å introdusere deg for tre teknologier:

1. [Azure Developer CLI](https://aka.ms/azd) – et åpen kildekode-verktøy som effektiviserer utviklerreisen fra lokal utvikling (bygging) til distribusjon i skyen (levering).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) – standardiserte repositorier med åpen kildekode som inneholder eksempelkode, infrastruktur- og konfigurasjonsfiler for distribusjon av en KI-løsningsarkitektur.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – en kodeagent med forankring i Azure-kunnskap, som kan veilede oss når vi navigerer i kodebasen og gjør endringer ved hjelp av naturlig språk.

Med disse verktøyene kan vi nå _finne_ den rette malen, _distribuere_ den for å kontrollere at den fungerer, og _tilpasse_ den til våre spesifikke scenarioer. La oss sette i gang og lære hvordan dette fungerer.


---

## 2. Azure Developer CLI

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (eller `azd`) er et åpen kildekode-kommandolinjeverktøy som kan gjøre reisen fra kode til sky raskere, med et sett utviklervennlige kommandoer som fungerer på samme måte på tvers av IDE- (utviklings-) og CI-/CD- (DevOps-) miljøer.

Med `azd`kan distribusjonsreisen din være så enkel som dette:

- `azd init` – Initialiserer et nytt KI-prosjekt fra en eksisterende AZD-mal.
- `azd up` – Klargjør infrastrukturen og distribuerer applikasjonen i ett trinn.
- `azd monitor` – Gir sanntidsovervåking og diagnostikk for den distribuerte applikasjonen.
- `azd pipeline config` – Sett opp CI-/CD-pipelines for å automatisere distribusjon til Azure.

**🎯 | ØVELSE**: <br/> Utforsk `azd` kommandolinjeverktøyet i det gjeldende workshopmiljøet ditt. Dette kan være GitHub Codespaces, en dev-container eller en lokal klone med nødvendige forutsetninger installert. Begynn med å skrive inn denne kommandoen for å se hva verktøyet kan gjøre:

```bash title="" linenums="0"
azd help
```

![Flyt](../../../../../translated_images/no/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD-malen

For at `azd` skal kunne gjøre dette, må den vite hvilken infrastruktur som skal klargjøres, hvilke konfigurasjonsinnstillinger som skal håndheves, og hvilken applikasjon som skal distribueres. Det er her [AZD-maler](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) kommer inn. 

AZD-maler er repositorier med åpen kildekode som kombinerer eksempelkode med infrastruktur- og konfigurasjonsfiler som trengs for å distribuere løsningsarkitekturen.
Ved å bruke en _infrastruktur som kode-_ ((IaC-)) tilnærming kan ressursdefinisjoner for maler og konfigurasjonsinnstillinger versjonskontrolleres (akkurat som programmets kildekode) – noe som skaper gjenbrukbare og konsistente arbeidsflyter for brukerne av prosjektet.

Når du oppretter eller gjenbruker en AZD-mal for _ditt_ scenario, bør du stille deg disse spørsmålene:

1. Hva bygger du? → Finnes det en mal med startkode for dette scenarioet?
1. Hvordan er løsningen arkitektert? → Finnes det en mal med de nødvendige ressursene?
1. Hvordan distribueres løsningen? → Tenk på `azd deploy` før-/og etterbehandlingskroker!
1. Hvordan kan du optimalisere den ytterligere? → Tenk på innebygd overvåking og automatiseringspipelines!

**🎯 | ØVELSE**: <br/> 
Gå til [Awesome AZD](https://azure.github.io/awesome-azd/) galleriet, og bruk filtrene til å utforske de over 250 malene som er tilgjengelige nå. Se om du finner en som passer til _dine_ scenariokrav.

![Kode](../../../../../translated_images/no/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. KI-applikasjonsmaler

For KI-drevne applikasjoner tilbyr Microsoft spesialiserte maler med **Microsoft Foundry** og **Foundry Agents**. Disse malene gjør det raskere å bygge intelligente applikasjoner som er klare for produksjon.

### Maler for Microsoft Foundry og Foundry Agents

Velg en mal nedenfor for å distribuere den. Hver mal er tilgjengelig i [Awesome AZD](https://azure.github.io/awesome-azd/) og kan initialiseres med én enkelt kommando.

| Mal | Beskrivelse | Distribusjonskommando |
|----------|-------------|----------------|
| **[KI-chat med RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chatapplikasjon med søkeforankring | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Kom i gang med KI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agentbasert chatapplikasjon; brukes gjennom hele denne workshopen | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Kom i gang med KI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | En enkel KI-chatapplikasjon | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Dette er alternativer: initialiser **én** mal i sin egen tomme katalog. Det etterfølgende `.` velger den katalogen; hvis du utelater dette i gjeldende AZD-versjoner, opprettes det en underkatalog med malens navn. Initialisering laster ned et prosjekt; `azd up` utfører den fakturerbare distribusjonen etter at du har gjennomgått forutsetningene, ressursene, regionstøtten og kvoten.

### Hurtigstart

1. **Bla gjennom maler**: Gå til [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) og filtrer etter `AI`, `Agents`eller `Microsoft Foundry`
2. **Velg malen din**: Velg en som passer til bruksområdet ditt
3. **Initialiser**: Kjør `azd init` kommandoen for malen du har valgt
4. **Distribuer**: Kjør `azd up` for å klargjøre infrastrukturen og distribuere

**🎯 | ØVELSE**: <br/>
Velg en av malene ovenfor ut fra scenarioet ditt:

- **Fortsett denne workshopen?** → Velg **Kom i gang med KI-agenter**
- **Bygge en chat med søkeforankring?** → Utforsk **KI-chat med RAG** separat
- **Trenger du en annen arkitektur?** → Søk i galleriet, og kontroller det faktiske repositoriet, implementeringsstatusen og forutsetningene

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Utforsk flere maler**
> Den [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) inneholder over 250 maler. Bruk filtrene til å finne maler som oppfyller de spesifikke kravene dine til språk, rammeverk og Azure-tjenester.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->