# 1. Välj en mall

> [!TIP]
> **När du är klar med den här modulen kommer du att kunna:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. En liknelse med en byggare

Att bygga en modern, företagsanpassad AI-applikation _från grunden_ kan kännas överväldigande. Det är lite som att bygga ditt nya hem på egen hand, tegelsten för tegelsten. Ja, det går! Men det är inte det mest effektiva sättet att nå det önskade slutresultatet!

I stället utgår vi ofta från en befintlig _designritning_ och samarbetar med en arkitekt för att anpassa den efter våra personliga krav. Och det är precis det tillvägagångssättet vi bör använda när vi bygger intelligenta applikationer. Börja med att hitta en bra designarkitektur som passar ditt problemområde. Samarbeta sedan med en lösningsarkitekt för att anpassa och utveckla lösningen för ditt specifika scenario.

Men var hittar vi de här designritningarna? Och hur hittar vi en arkitekt som är villig att lära oss hur vi anpassar och distribuerar ritningarna på egen hand? I den här workshopen besvarar vi de frågorna genom att introducera dig till tre tekniker:

1. [Azure Developer CLI](https://aka.ms/azd) - ett verktyg med öppen källkod som snabbar upp utvecklarens resa från lokal utveckling (build) till distribution i molnet (ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - standardiserade databaser med öppen källkod som innehåller exempelkod, infrastruktur- och konfigurationsfiler för att distribuera en AI-lösningsarkitektur.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - en kodningsagent med förankring i Azure-kunskap, som kan vägleda oss när vi navigerar i kodbasen och gör ändringar med naturligt språk.

Med de här verktygen kan vi nu _hitta_ rätt mall, _distribuera_ den för att verifiera att den fungerar och _anpassa_ den efter våra specifika scenarier. Nu sätter vi igång och lär oss hur de fungerar.


---

## 2. Azure Developer CLI

[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (eller `azd`) är ett kommandoradsverktyg med öppen källkod som kan snabba upp din resa från kod till moln med en uppsättning utvecklarvänliga kommandon som fungerar enhetligt i din IDE-miljö (utveckling) och dina CI/CD-miljöer (devops).

Med `azd` kan din distributionsprocess vara så enkel som:

- `azd init` - Initierar ett nytt AI-projekt från en befintlig AZD-mall.
- `azd up` - Tillhandahåller infrastruktur och distribuerar din applikation i ett steg.
- `azd monitor` - Få övervakning och diagnostik i realtid för din distribuerade applikation.
- `azd pipeline config` - Konfigurera CI/CD-pipelines för att automatisera distributionen till Azure.

**🎯 | ÖVNING**: <br/> Utforska kommandoradsverktyget `azd` i din nuvarande workshopmiljö. Det kan vara GitHub Codespaces, en dev container eller en lokal klon med de nödvändiga förutsättningarna installerade. Börja med att skriva det här kommandot för att se vad verktyget kan göra:

```bash title="" linenums="0"
azd help
```

![Flöde](../../../../../translated_images/sv/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD-mallen

För att `azd` ska kunna göra det här behöver verktyget känna till infrastrukturen som ska tillhandahållas, konfigurationsinställningarna som ska tillämpas och applikationen som ska distribueras. Det är här [AZD-mallar](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) kommer in.

AZD-mallar är databaser med öppen källkod som kombinerar exempelkod med de infrastruktur- och konfigurationsfiler som krävs för att distribuera lösningsarkitekturen.
Genom att använda ett _Infrastructure-as-Code_- (IaC) -tillvägagångssätt kan de göra mallens resursdefinitioner och konfigurationsinställningar versionshanterade (precis som appens källkod) och därmed skapa återanvändbara och enhetliga arbetsflöden för projektets användare.

Tänk på följande frågor när du skapar eller återanvänder en AZD-mall för _ditt_ scenario:

1. Vad bygger du? → Finns det en mall med startkod för det scenariot?
1. Hur är din lösning arkitekterad? → Finns det en mall med de nödvändiga resurserna?
1. Hur distribueras din lösning? → Tänk på `azd deploy` med krokar för för- och efterbearbetning!
1. Hur kan du optimera den ytterligare? → Tänk på inbyggd övervakning och automatiseringspipelines!

**🎯 | ÖVNING**: <br/>
Besök galleriet [Awesome AZD](https://azure.github.io/awesome-azd/) och använd filtren för att utforska de över 250 mallar som finns tillgängliga just nu. Se om du kan hitta en som passar _dina_ scenariokrav.

![Kod](../../../../../translated_images/sv/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI-applikationsmallar

För AI-drivna applikationer erbjuder Microsoft specialiserade mallar med **Microsoft Foundry** och **Foundry Agents**. Mallarna snabbar upp din väg mot att bygga intelligenta applikationer som är redo för produktion.

### Mallar för Microsoft Foundry och Foundry Agents

Välj en mall nedan att distribuera. Varje mall finns på [Awesome AZD](https://azure.github.io/awesome-azd/) och kan initieras med ett enda kommando.

| Mall | Beskrivning | Distributionskommando |
|----------|-------------|----------------|
| **[AI-chatt med RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chattapplikation med sökbaserat underlag | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Kom igång med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agentbaserad chattapplikation; används genom hela den här workshopen | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Kom igång med AI-chatt](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Grundläggande AI-chattapplikation | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Det här är alternativ: initiera **en** mall i en egen tom katalog. Det avslutande `.` väljer den katalogen; om du utelämnar det i aktuella AZD-versioner skapas en underkatalog med mallens namn. Initieringen laddar ned ett projekt; `azd up` utför den kostnadspliktiga distributionen efter att du har granskat förutsättningarna, resurserna, regionstödet och kvoten.

### Snabbstart

1. **Bläddra bland mallar**: Besök [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) och filtrera efter `AI`, `Agents` eller `Microsoft Foundry`
2. **Välj en mall**: Välj en som passar ditt användningsfall
3. **Initiera**: Kör kommandot `azd init` för den mall du valt
4. **Distribuera**: Kör `azd up` för att tillhandahålla resurser och distribuera

**🎯 | ÖVNING**: <br/>
Välj en av mallarna ovan utifrån ditt scenario:

- **Fortsätter du den här workshopen?** → Välj **Kom igång med AI-agenter**
- **Bygger du en chatt med sökbaserat underlag?** → Utforska **AI-chatt med RAG** separat
- **Behöver du en annan arkitektur?** → Sök i galleriet och kontrollera den faktiska databasen, implementeringsstatusen och förutsättningarna

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Utforska fler mallar**
> Galleriet [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) innehåller över 250 mallar. Använd filtren för att hitta mallar som motsvarar dina specifika krav på språk, ramverk och Azure-tjänster.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->