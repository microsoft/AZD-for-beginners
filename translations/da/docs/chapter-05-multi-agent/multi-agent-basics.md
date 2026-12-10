# Grundlæggende om multiagent-systemer – udrul dit første koordinerede AI-system

**Kapitelnavigation:**
- **📚 Kursusoversigt**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 5 – Multiagent-AI-løsninger
- **⬅️ Forrige**: [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md)
- **➡️ Næste**: [Koordinationsmønstre](../chapter-06-pre-deployment/coordination-patterns.md)

> Kommandoerne er gennemgået i forhold til den udgivne `azd 1.37.2` reference. Cloud-udrulninger blev ikke udført.

## Introduktion

I de foregående kapitler udrullede du en enkelt applikation – og i kapitel 2 udrullede du en enkelt AI-agent. I denne lektion tager vi det næste skridt: at udrulle et **multiagent-system**, hvor flere specialiserede agenter arbejder sammen om at løse et problem, som ingen enkelt agent kunne håndtere godt alene.

Den gode nyhed for begyndere: **du behøver ikke nye kommandoer.** En multiagent-løsning er stadig et azd-projekt. Du vil `azd init`, `azd up`, teste og `azd down`— præcis den arbejdsgang, du allerede kender. Det, der ændrer sig, er *formen* på appen indeni.

## Læringsmål

Når du er færdig med denne lektion, kan du:
- Forstå, hvad "multiagent" betyder, og hvornår den ekstra kompleksitet er det værd
- Genkende de almindelige roller i et multiagent-system (orkestrator + specialister)
- Udrulle en fungerende skabelon til flere agenter med `azd up`
- Forstå de Azure-ressourcer, der understøtter en multiagent-app
- Vide, hvordan du verificerer, tilpasser og sikkert fjerner løsningen

## Læringsudbytte

Når du har gennemført denne lektion, kan du:
- Forklare forskellen mellem en enkelt agent og et multiagent-system
- Vælge mellem en enkelt agent med værktøjer og et egentligt multiagent-design
- Udrulle og teste en multiagent-skabelon fra start til slut med azd
- Identificere, hvor hver agent kører, og hvordan de kommunikerer
- Rydde op i alle ressourcer for at undgå løbende omkostninger

---

## Hvad er et multiagent-system?

En enkelt AI-agent er én model med et sæt instruktioner og (eventuelt) nogle værktøjer. Det fungerer godt til afgrænsede opgaver. Men når en opgave vokser – først research, så skrivning, derefter redigering og til sidst faktatjek – gør det agenten langsommere, mindre pålidelig og sværere at fejlfinde, hvis alt presses ind i én prompt.

Et **multiagent-system** opdeler arbejdet mellem specialister, der hver især udfører én opgave godt, koordineret af en orkestrator:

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

### De to roller, du altid vil se

| Rolle | Opgave | Eksempel |
|------|-----|---------|
| **Orkestrator** | Afgør *hvad der skal ske som det næste* og fordeler arbejdet mellem agenterne | "Først research, så skrivning og derefter redigering" |
| **Specialist** | Udfører én afgrænset opgave og returnerer et resultat | En "researcher", der kun indsamler fakta |

### Har du faktisk brug for flere agenter?

Begynd enkelt. Vælg multiagent **kun** når ét af følgende gælder:

- ✅ Opgaven har **tydeligt adskilte faser** der har gavn af forskellige instruktioner (research kontra skrivning kontra gennemgang)
- ✅ Du vil have specialister til at køre **parallelt** for at spare tid
- ✅ Forskellige trin kræver **forskellige værktøjer eller datakilder**
- ✅ Du har brug for, at hvert trin kan **testes og fejlfindes uafhængigt**

Hvis din opgave er et enkelt spørgsmål og svar eller et simpelt værktøjskald, er en **enkelt agent med værktøjer** (Kapitel 2) enklere, billigere og lettere at drifte.

> **Tip til begyndere:** "Flere agenter" er ikke det samme som "bedre". Hver agent øger svartiden og omkostningerne og tilføjer noget nyt, der skal overvåges. Tilføj kun agenter, når problemet tydeligt kan opdeles i dele.

---

## To måder at bygge multiagent-løsninger på Azure

| Tilgang | Hvad det er | Bedst til |
|----------|-----------|----------|
| **Enkelt agent + værktøjer** | Én Foundry-agent, der kalder funktioner/værktøjer | Enkle arbejdsgange, at komme i gang |
| **Flere koordinerede agenter** | Flere agenter med en orkestrator | Adskilte faser, parallelt arbejde, specialisering |

Denne lektion fokuserer på den anden tilgang ved hjælp af en **færdiglavet skabelon**, så du kan se et ægte multiagent-system køre, før du bygger dit eget.

---

## Praktisk øvelse: Udrul en fungerende multiagent-app

Vi udruller **Contoso Creative Writer**, et officielt Azure-eksempel, der koordinerer research-, produkt-, skrive- og redigeringsagenter for at udarbejde en artikel. Før du fortsætter, skal du kontrollere [forudsætninger og omkostninger for eksemplet](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements): det kræver modelkvote, Azure AI Search, adgang til Bing Grounding, Python, Docker og Bash-kompatible hooks. Tilgængeligheden af modeller og regioner afhænger af dit abonnement; det er ikke garanteret, at udrulningen lykkes, blot fordi du vælger en bestemt region.

### Trin 1: Initialiser skabelonen

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> Du kan altid finde flere multiagent-skabeloner i [Awesome AZD AI-galleriet](https://azure.github.io/awesome-azd/?tags=ai). Andre begyndervenlige muligheder omfatter `get-started-with-ai-agents` og `azure-ai-travel-agents`.

### Trin 2: Godkend

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### Trin 3: Kontrollér miljøet

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### Trin 4: Forhåndsvis, og udrul derefter

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` beder om manglende indstillinger for abonnement og region og klargør derefter ressourcer og udruller applikationen. Forhåndsvisningen reserverer ikke kvote og garanterer ikke, at det lykkes; skabelonens hooks kan stadig køre under en forhåndsvisning af klargøringen, så undersøg dem først. Hvis du vil forlænge den tid, azd venter på hver **tjenesteudrulning** (ikke modelklargøring):

```bash
azd deploy --timeout 1800
```

En timeout får azd til at holde op med at vente; den annullerer ikke udrulningen i Azure. Undersøg ressourcens tilstand, før du prøver igen.

> **Vær opmærksom på omkostninger og kapacitet:** Multiagent-apps udruller AI-modeller, der bruger kvote og medfører omkostninger. Hvis `azd up` mislykkes på grund af modelkvote, kan du se [Fejlfinding af AI](../chapter-07-troubleshooting/ai-troubleshooting.md) for løsninger på problemer med regioner og kvoter samt kapitel 6 [Kapacitetsplanlægning](../chapter-06-pre-deployment/capacity-planning.md).

---

## Forstå, hvad du har udrullet

En typisk multiagent-app som denne klargør et sæt Azure-ressourcer, der direkte svarer til ansvarsområderne i diagrammet ovenfor:

| Ressource | Hvorfor den er der |
|----------|----------------|
| **Microsoft Foundry / Modeller** | Er vært for de sprogmodeller, hver agent bruger |
| **Azure AI Search** | Giver researcher-agenten grundede data at søge i |
| **Container Apps** (eller App Service) | Er vært for orkestratoren og agentkoden |
| **Cosmos DB** (i nogle eksempler) | Lagrer delt tilstand/hukommelse, der videregives mellem agenter |
| **Application Insights** | Sporer anmodninger *på tværs af* agenter, så du kan fejlfinde forløbet |

### Sådan kommunikerer agenterne med hinanden

I de fleste azd-eksempler med flere agenter **kører orkestratoren i din applikationskode** (for eksempel ved hjælp af et framework som Semantic Kernel eller Microsoft Agent Framework). Orkestratoren kalder hver specialistagent efter tur, videregiver resultaterne og sammensætter det endelige svar. Agenterne deler kontekst via:

- **Funktions-//værktøjskald** — orkestratoren kalder en specialist og får et resultat tilbage
- **Delt hukommelse** — en database (ofte Cosmos DB) indeholder tilstand, som begge agenter kan læse
- **Beskeder//hændelser** — ved løsere kobling kommunikerer agenterne via en kø eller Service Bus

> **Derfor er det vigtigt ved fejlfinding:** da hvert trin er separat, viser Application Insights dig *hvilken* agent der var langsom eller fejlede. Det er en af hovedårsagerne til overhovedet at opdele arbejdet mellem agenter.

---

## Verificér udrulningen

Bekræft, at systemet faktisk fungerer, før du går videre:

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

Åbn derefter appens URL fra `azd show` og bed den om at skrive en kort artikel. Brug eksemplets fejlfindingsvisning til at undersøge agenternes arbejdsgang. Application Insights' transaktionssøgning kan kun vise de enkelte trin, hvis eksemplet instrumenterer og korrelerer dem; azd tilføjer ikke automatisk sporingsspænd for agenter.

**Succeskriterier:**
- ✅ `azd show` viser et tilgængeligt slutpunkt
- ✅ En anmodning giver et resultat, der tydeligt er gået igennem flere faser
- ✅ Fejlfindingsvisningen viser flere agenttrin; hvis sporing er aktiveret, skal du kontrollere den tilsvarende telemetri, efter den er indlæst

---

## Tilpas: Tilføj eller justér en agent

Da hver agent blot består af instruktioner og værktøjer, er det overskueligt at tilpasse den:

1. **Find agentdefinitionerne** i skabelonen (ofte en `prompts/`, `agents/`eller `*.prompty` samling filer).
2. **Justér en agents instruktioner** — fortæl for eksempel redigeringsagenten, at den skal håndhæve en bestemt tone eller ordgrænse.
3. **Udrul kun koden igen** (infrastrukturen er uændret):

   ```bash
   azd deploy
   ```

Hvis du vil arbejde videre med dit *eget* Foundry-agentprojekt, skal du bruge GA-pakken med AZD 1.37.0+ i en separat, tom mappe:

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

Se [vejledningen til GA-hostede agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) for lokal test med Agent Inspector, fjernudrulning af kode og ansvar for oprydning. Referencen til [AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) dækker også den separate udvidelse til evaluering, optimering og sletning af agenter.

---

## Ryd op

Multiagent-apps kører flere tjenester, der faktureres. Fjern alt, når du er færdig:

```bash
# Review the resources and confirm deletion interactively
azd down
```

Sletning er destruktiv. I et midlertidigt testmiljø `azd down --force --purge` springer sletning og bekræftelser på understøttet fjernelse af soft-deleted ressourcer over; permanent fjernelse kan ikke fortrydes, hvor den understøttes, og kan være blokeret af beskyttelse mod permanent fjernelse. Soft deletion giver anledning til bekymring om genbrug af/navne, men er ikke i sig selv bevis på løbende omkostninger. Kontrollér, om der stadig findes ressourcer, og gennemgå faktureringen efter oprydningen.

Hvis du også har initialiseret en hostet agent i et eksisterende Foundry-projekt, `azd down` lader det projektets agent og øvrige ressourcer blive. Fjern kun uønskede ressourcer, som du selv ejer separat. For et nyt Foundry-projekt, der er oprettet af dets AZD-miljø, `azd down` sletter det ressourcegruppen og alt indhold i den.

---

## Bemærkning om multiagent-systemer i produktion

Den [Retail Multi-Agent Solution](../../examples/retail-scenario.md) i dette repo er en **arkitekturplan**, ikke en skabelon, der kan udrulles med én kommando – den beskriver, hvordan et detailhandelssystem i produktion *ville* blive bygget (og gør det klart, at en komplet implementering er en betydelig opgave). Brug den som designreference *efter* at du har udrullet et fungerende eksempel her. Hvis du vil se på forhold vedrørende produktion (robusthed, omkostninger, overvågning og styring), kan du fortsætte til [Kapitel 8: AI-praksis til produktion](../chapter-08-production/production-ai-practices.md).

---

## Opsummering

- Et multiagent-system fordeler arbejdet mellem specialister, der koordineres af en orkestrator.
- Brug det kun, når opgaven har adskilte faser, mulighed for parallel udførelse eller forskellige værktøjer til hvert trin – ellers bør du foretrække en enkelt agent.
- azd-arbejdsgangen er uændret: `azd init` → `azd up` → test → `azd down`.
- Med en rigtig skabelon som `contoso-creative-writer` kan du allerede nu se og tilpasse en fungerende multiagent-app.
- Sporing på tværs af agenter i Application Insights er en af de største praktiske fordele ved multiagent-designet.

---

## 🔗 Navigation

| Retning | Lektion |
|-----------|--------|
| **Forrige** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Næste** | [Koordinationsmønstre](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 Relaterede ressourcer

- [Guide til AI-agenter](../chapter-02-ai-development/agents.md)
- [Koordinationsmønstre](../chapter-06-pre-deployment/coordination-patterns.md)
- [AI-praksis til produktion](../chapter-08-production/production-ai-practices.md)
- [Fejlfinding af AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->