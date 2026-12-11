# Grunnleggende om multiagentløsninger – distribuer ditt første koordinerte AI-system

**Kapittelnavigasjon:**
- **📚 Kursoversikt**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 5 – AI-løsninger med flere agenter
- **⬅️ Forrige**: [Kapittel 4: Infrastruktur](../chapter-04-infrastructure/README.md)
- **➡️ Neste**: [Koordineringsmønstre](../chapter-06-pre-deployment/coordination-patterns.md)

> Kommandoanvisningene er kontrollert mot den utgitte `azd 1.37.2` referansen. Skybaserte distribusjoner ble ikke kjørt.

## Innledning

I de foregående kapitlene distribuerte du én enkelt applikasjon – og i kapittel 2 distribuerte du én enkelt AI-agent. Denne leksjonen tar neste steg: å distribuere et **multiagentsystem**, der flere spesialiserte agenter samarbeider om å løse et problem som ingen enkelt agent kunne håndtert godt alene.

Den gode nyheten for nybegynnere: **du trenger ingen nye kommandoer.** En løsning med flere agenter er fortsatt et azd-prosjekt. Du vil `azd init`, `azd up`, teste og `azd down`– nøyaktig den samme arbeidsflyten som du allerede kjenner. Det som endrer seg, er *formen* på appen inni.

## Læringsmål

Når du er ferdig med denne leksjonen, vil du kunne:
- Forstå hva «multiagent» betyr, og når den ekstra kompleksiteten er verdt det
- Gjenkjenne de vanlige rollene i et multiagentsystem (orkestrator + spesialister)
- Distribuere en fungerende mal for flere agenter med `azd up`
- Forstå Azure-ressursene som støtter en app med flere agenter
- Vite hvordan du verifiserer, tilpasser og trygt fjerner løsningen

## Læringsutbytte

Når du har fullført denne leksjonen, vil du kunne:
- Forklare forskjellen mellom én enkelt agent og et multiagentsystem
- Velge mellom én enkelt agent med verktøy og en ekte multiagentutforming
- Distribuere og teste en mal for flere agenter fra ende til ende med azd
- Identifisere hvor hver agent kjører, og hvordan de kommuniserer
- Rydde opp alle ressursene for å unngå løpende kostnader

---

## Hva er et multiagentsystem?

En enkelt AI-agent er én modell med et sett instruksjoner og (eventuelt) noen verktøy. Dette fungerer godt for avgrensede oppgaver. Men når en oppgave vokser – først research, deretter skriving, redigering og faktasjekking – gjør det agenten tregere, mindre pålitelig og vanskeligere å feilsøke hvis alt presses inn i én instruksjon.

Et **multiagentsystem** deler opp arbeidet mellom spesialister som hver gjør én jobb godt, koordinert av en orkestrator:

```mermaid
graph TD
    User([User request]) --> Orchestrator[Orchestrator Agent<br/>Plans and routes the work]
    Orchestrator --> Researcher[Researcher Agent<br/>Gathers facts]
    Orchestrator --> Writer[Writer Agent<br/>Drafts content]
    Orchestrator --> Editor[Editor Agent<br/>Reviews and refines]
    Researcher --> Orchestrator
    Writer --> Orchestrator
    Editor --> Orchestrator
    Orchestrator --> Result([Final answer])
```

### De to rollene du alltid vil se

| Rolle | Oppgave | Eksempel |
|------|-----|---------|
| **Orkestrator** | Avgjør *hva som skjer videre* og fordeler arbeidet mellom agentene | «Først research, så skriving, deretter redigering» |
| **Spesialist** | Utfører én avgrenset oppgave og returnerer et resultat | En «researcher» som bare samler inn fakta |

### Trenger du faktisk flere agenter?

Begynn enkelt. Velg multiagentløsninger **bare** når ett av følgende stemmer:

- ✅ Oppgaven har **tydelig atskilte trinn** som har nytte av ulike instruksjoner (research kontra skriving kontra gjennomgang)
- ✅ Du vil at spesialistene skal kjøre **parallelt** for å spare tid
- ✅ Ulike trinn trenger **ulike verktøy eller datakilder**
- ✅ Du trenger at hvert trinn kan **testes og feilsøkes uavhengig**

Hvis oppgaven består av ett enkelt spørsmål og svar eller et enkelt verktøykall, er én **agent med verktøy** (kapittel 2) enklere, billigere og lettere å drifte.

> **Tips for nybegynnere:** «Flere agenter» betyr ikke «bedre». Hver agent gir ekstra forsinkelse og kostnader, og tilfører noe nytt som må overvåkes. Legg bare til agenter når problemet tydelig kan deles opp.

---

## To måter å bygge multiagentløsninger på Azure

| Tilnærming | Hva det er | Passer best til |
|----------|-----------|----------|
| **Én agent + verktøy** | Én Foundry-agent som kaller funksjoner/verktøy | Enkle arbeidsflyter, komme i gang |
| **Flere koordinerte agenter** | Flere agenter med en orkestrator | Tydelig atskilte trinn, parallelt arbeid, spesialisering |

Denne leksjonen fokuserer på den andre tilnærmingen ved hjelp av en **ferdiglaget mal**, slik at du kan se et ekte multiagentsystem i drift før du bygger ditt eget.

---

## Praktisk øvelse: Distribuer en fungerende app med flere agenter

Vi distribuerer **Contoso Creative Writer**, et offisielt Azure-eksempel som koordinerer research-, produkt-, skrive- og redigeringsagenter for å lage en artikkel. Før du fortsetter, bør du sjekke [forutsetningene og kostnadene for eksemplet](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements): Det krever modellkvote, Azure AI Search, tilgang til Bing Grounding, Python, Docker og Bash-kompatible hooks. Tilgjengeligheten av modeller og regioner avhenger av abonnementet ditt; det er ingen garanti for at distribusjonen lykkes selv om du velger en bestemt region.

### Trinn 1: Initialiser malen

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> Du kan når som helst se flere maler for flere agenter i [Awesome AZD AI-galleriet](https://azure.github.io/awesome-azd/?tags=ai). Andre alternativer som passer for nybegynnere, omfatter `get-started-with-ai-agents` og `azure-ai-travel-agents`.

### Trinn 2: Autentiser

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### Trinn 3: Kontroller miljøet

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### Trinn 4: Forhåndsvis, og distribuer deretter

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` vil be deg angi manglende abonnements- og regioninnstillinger, og deretter klargjøre ressurser og distribuere applikasjonen. Forhåndsvisningen reserverer ikke kvote og garanterer ikke at operasjonen lykkes; malens hooks kan fortsatt kjøre under en forhåndsvisning av klargjøringen, så undersøk dem først. Hvis du vil forlenge hvor lenge azd venter på hver **tjenestedistribusjon** (ikke modellklargjøring):

```bash
azd deploy --timeout 1800
```

Et tidsavbrudd gjør at azd slutter å vente; det avbryter ikke distribusjonen i Azure. Undersøk ressursens tilstand før du prøver på nytt.

> **Viktig om kostnader og kapasitet:** Apper med flere agenter distribuerer AI-modeller som bruker kvote og medfører kostnader. Hvis `azd up` mislykkes på grunn av modellkvote, kan du se [Feilsøking av AI](../chapter-07-troubleshooting/ai-troubleshooting.md) for hjelp med regioner og kvoter, og kapittel 6 [Kapasitetsplanlegging](../chapter-06-pre-deployment/capacity-planning.md).

---

## Forstå hva du har distribuert

En typisk app med flere agenter, som denne, klargjør et sett Azure-ressurser som samsvarer direkte med ansvarsområdene i diagrammet ovenfor:

| Ressurs | Hvorfor den er der |
|----------|----------------|
| **Microsoft Foundry / Models** | Er vert for språkmodellene som hver agent bruker |
| **Azure AI Search** | Gir researcher-agenten forankrede data den kan søke i |
| **Container Apps** (eller App Service) | Er vert for orkestratoren og agentkoden |
| **Cosmos DB** (i enkelte eksempler) | Lagrer delt tilstand/minne som deles mellom agentene |
| **Application Insights** | Sporer forespørsler *på tvers av* agenter, slik at du kan feilsøke flyten |

### Slik kommuniserer agentene

I de fleste azd-eksempler med flere agenter kjører **orkestratoren i applikasjonskoden** (for eksempel ved hjelp av et rammeverk som Semantic Kernel eller Microsoft Agent Framework). Orkestratoren kaller hver spesialistagent etter tur, sender videre resultatene og setter sammen det endelige svaret. Agentene deler kontekst gjennom:

- **Funksjons-/verktøykall** – orkestratoren kaller en spesialist og får et resultat tilbake
- **Delt minne** – en database (ofte Cosmos DB) lagrer tilstand som begge agentene kan lese
- **Meldinger/hendelser** – for løsere kobling kommuniserer agentene via en kø eller Service Bus

> **Hvorfor dette er viktig ved feilsøking:** Fordi hvert trinn er separat, viser Application Insights deg *hvilken* agent som var treg eller mislyktes. Dette er en viktig grunn til å dele opp arbeidet mellom agenter.

---

## Verifiser distribusjonen

Bekreft at systemet faktisk fungerer før du går videre:

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

Åpne deretter appens URL fra `azd show` og be om en kort artikkel. Bruk eksempelets feilsøkingsvisning til å undersøke agentarbeidsflyten. Transaksjonssøk i Application Insights kan vise de enkelte trinnene bare hvis eksempelet instrumenterer og korrelerer dem; azd legger ikke automatisk til agent-spenn.

**Suksesskriterier:**
- ✅ `azd show` viser et endepunkt som kan nås
- ✅ En forespørsel gir et resultat som tydelig har gått gjennom flere trinn
- ✅ Feilsøkingsvisningen viser flere agenttrinn; hvis sporing er aktivert, må du kontrollere at de tilhørende telemetridataene er tilgjengelige etter innsamling

---

## Tilpass: Legg til eller juster en agent

Siden hver agent bare består av instruksjoner og verktøy, er det overkommelig å tilpasse dem:

1. **Finn agentdefinisjonene** i malen (ofte en `prompts/`, `agents/`eller `*.prompty` samling filer).
2. **Juster instruksjonene til en agent** – for eksempel ved å be redigeringsagenten håndheve en bestemt tone eller ordgrense.
3. **Distribuer bare koden på nytt** (infrastrukturen er uendret):

   ```bash
   azd deploy
   ```

Hvis du vil gå videre med ditt *eget* Foundry-agentprosjekt, kan du bruke GA-pakken med AZD 1.37.0+ i en separat, tom mappe:

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

Se [gjennomgangen av GA-vertsbaserte agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) for lokal testing med Agent Inspector, ekstern kodeutrulling og ansvar for opprydding. [Referansen for AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) dekker også den separate utvidelsen for evalueringer, optimalisering og sletting av agenter.

---

## Rydd opp

Apper med flere agenter kjører flere tjenester som faktureres. Fjern alt når du er ferdig:

```bash
# Review the resources and confirm deletion interactively
azd down
```

Sletting er destruktivt. For et testmiljø du kan kaste, `azd down --force --purge` hopper over sletting og bekreftelser for støttet sletting av mykt slettede ressurser; permanent sletting kan ikke angres der det støttes, og kan være blokkert av slettebeskyttelse. Myk sletting er et spørsmål om gjenoppretting/og gjenbruk av navn, ikke i seg selv et bevis på løpende kostnader. Kontroller at ingen ressurser er beholdt, og sjekk faktureringen etter oppryddingen.

Hvis du også initialiserte en vertsbasert agent mot et eksisterende Foundry-prosjekt, `azd down` blir agenten og de andre ressursene i prosjektet værende. Fjern bare uønskede ressurser du selv eier. For et nytt Foundry-prosjekt som er opprettet av AZD-miljøet, `azd down` sletter ressursgruppen og alt i den.

---

## En merknad om multiagentsystemer i produksjon

Løsningen [Retail Multi-Agent Solution](../../examples/retail-scenario.md) i dette repoet er en **arkitekturplan**, ikke en mal som kan kjøres med én kommando – den beskriver hvordan et produksjonssystem for detaljhandel *ville* blitt bygget (og understreker at en fullstendig implementering krever betydelig innsats). Bruk den som referanse for utformingen *etter at* du har distribuert et fungerende eksempel her. Hvis du vil lære om produksjonshensyn (robusthet, kostnader, overvåking, styring), kan du fortsette til [Kapittel 8: AI-praksis for produksjon](../chapter-08-production/production-ai-practices.md).

---

## Sammendrag

- Et multiagentsystem deler arbeidet mellom spesialister som koordineres av en orkestrator.
- Bruk det bare når oppgaven har tydelig atskilte trinn, krever parallell kjøring eller trenger ulike verktøy i hvert trinn – ellers bør du foretrekke én enkelt agent.
- Arbeidsflyten i azd er uendret: `azd init` → `azd up` → test → `azd down`.
- En ekte mal som `contoso-creative-writer` lar deg se og tilpasse en fungerende app med flere agenter allerede i dag.
- Sporing på tvers av agenter i Application Insights er en av de største praktiske fordelene med multiagentutformingen.

---

## 🔗 Navigasjon

| Retning | Leksjon |
|-----------|--------|
| **Forrige** | [Kapittel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Neste** | [Koordineringsmønstre](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 Relaterte ressurser

- [Veiledning for AI-agenter](../chapter-02-ai-development/agents.md)
- [Koordineringsmønstre](../chapter-06-pre-deployment/coordination-patterns.md)
- [AI-praksis for produksjon](../chapter-08-production/production-ai-practices.md)
- [Feilsøking av AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->