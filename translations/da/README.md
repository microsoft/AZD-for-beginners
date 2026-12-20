# AZD for begyndere: En struktureret læringsrejse

![AZD for begyndere](../../translated_images/da/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-følgere](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-stjerner](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatiserede oversættelser (Altid opdateret)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Traditionelt, Hongkong)](../zh-HK/README.md) | [Kinesisk (Traditionelt, Macao)](../zh-MO/README.md) | [Kinesisk (Traditionelt, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tjekkisk](../cs/README.md) | [Dansk](./README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Græsk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malajisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisk](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](../no/README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasilien)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumænsk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrækker du at klone lokalt??**
>
> Dette lager indeholder oversættelser til mere end 50 sprog, hvilket øger downloadstørrelsen betydeligt. Hvis du vil klone uden oversættelser, skal du bruge sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Så får du alt, hvad du skal bruge for at gennemføre kurset, med en meget hurtigere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Nyt i azd i dag

> **Baseline for eksempelvalidering (2026-12-10):** Den seneste stabile kerneudgivelse er
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Denne udgivelse ændrer miljøsubstitution, så anførselstegn, omvendte skråstreger
> og linjeskift bevares i Bicep/- og Terraform-parametre. Eksisterende pipelines bør køres igen
> `azd pipeline config` og gennemgå de genererede ændringer. Den nye
> `azd infra generate` understøttelse af udvidelsesudbydere er stadig **en forhåndsversion**.
> Se [valideringsregistreringen for eksemplet](examples/VALIDATION.md) for at se, hvad der faktisk
> er blevet kontrolleret; en gennemgang af en udgivelse er ikke bevis på en vellykket cloudinstallation.

### Hvad decemberkontrollerne af eksempler betyder for din læring

Start med [de fire lokale applikationseksempler](examples/README.md), som har
dateret valideringsdokumentation baseret på Azure. Lagerbeholdning for detailhandel og embedding-kald
bestod også, men den komplette detailhandelsinstallation på tværs af flere regioner er stadig blokeret;
dens containere er pladsholdere, ikke en fungerende multiagentapplikation.

Den fulde Bookworm [dev-container-afbildning](docs/chapter-01-foundation/dev-containers.md)
bygges. Standardhandlingen efter oprettelse stødte på TLS-fejl fra offentlige PyPI på valideringsnetværket;
et eksplicit certifikatverificeret spejl fuldførte opsætningen. På tværs af ti fastlåste
eksterne lagre blev 11 af 20 komponentbygge-/testkontroller gennemført, mens ni
fortsat er blokeret. Disse resultater bekræfter ikke eksterne Azure-installationer.
Brug [studievejledningen](resources/study-guide.md) til en øvelsesplan og
[valideringsregistreringen](examples/VALIDATION.md) for præcis dokumentation og begrænsninger.

> 📌 **Foundry GA-opdatering (2026-11-09):** Pakken **`microsoft.foundry` 1.0 er generelt tilgængelig**, annonceret den [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Brug **`azd >= 1.37.0`** og installér den med `azd ext install microsoft.foundry`. Følg [gennemgangen af den hostede agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) for opsætning, lokal test og installation. Denne opdatering er baseret på offentliggjort vejledning, ikke en aktiv Azure-installation; at pakken er GA betyder ikke, at alle valgfrie funktioner, udvidelser eller SDK'er er generelt tilgængelige.

Azure Developer CLI understøtter mange applikationstyper, herunder webapps, API'er og AI-agenter, via understøttede værter, skabeloner og udvidelser.

Her er, hvad det betyder for dig:

- **En GA-pakke til Foundry-udvikling.** `microsoft.foundry` installerer syv kerneudvidelser, herunder agenter, projekter og Agent Inspector. Agentkode og installationsindstillinger forbliver samlet i `azure.yaml`.
- **Test lokalt, og installér derefter din kode.** Brug `azd ai agent init --deploy-mode code`, `azd provision`, og `azd ai agent run` til at inspicere lokale anmodninger og svar. Brug derefter `azd deploy` til en fjernbygning i Foundry uden en lokal containerbygning.
- **Mål kvalitet separat.** Installér **`azure.ai.evaluations`** til `azd ai eval generate`, `init`, og `run start`; det er ikke inkluderet i pakken. Opbevar gennemgåede datasæt og vurderingskriterier sammen med din kode. Ældre projekter bør følge [migrationsvejledningen til evaluering og optimering](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Genbrug konfigurationen i CI/CD.** Efter en vellykket `azd up`skal du konfigurere en pipeline med `azd pipeline config`. Installér pakken på runneren, og behold de genererede indstillinger for godkendelse og miljø.
- **Enklere daglige arbejdsgange.** Nylige udgivelser har gjort `azd init` idempotente (sikre at køre igen), fået `azd auth login` til automatisk at rydde forældede tokens og tilføjet en brugervenlig `azd tool` førstegangsopsætningsprompt.
- **Den grundlæggende arbejdsgang er uændret.** Uanset om du installerer en todo-app, en mikrotjeneste eller en multiagent-AI-løsning, er kommandoerne de samme.

> **Bemærkning til Aspire-brugere:** Microsoft omtaler nu produktet blot som **Aspire** (tidligere ".NET Aspire"). azd's Aspire-understøttelse er uændret – kun navnet er blevet opdateret.

Hvis du har brugt azd før, er AI-understøttelse en naturlig udvidelse – ikke et separat værktøj eller et avanceret forløb. Hvis du er ny, lærer du én arbejdsgang, der fungerer til det hele.

---

## 🚀 Hvad er Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** er et udviklervenligt kommandolinjeværktøj, der gør det nemt at installere applikationer på Azure. I stedet for manuelt at oprette og forbinde dusinvis af Azure-ressourcer kan du installere komplette applikationer med én enkelt kommando.

### Magien ved `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Skabelonen leverer applikations- og infrastrukturkonfigurationen. En vellykket installation kræver stadig understøttede tjenester/modeller, tilstrækkelig kvote og tilladelser, korrekte input samt verificering af den installerede applikation. `azd up` gør ikke automatisk en skabelon sikker, kompatibel eller klar til produktion.

---

## ❓ Azure Developer CLI vs. Azure CLI: Hvad er forskellen?

Det er det mest almindelige spørgsmål, begyndere stiller. Her er det enkle svar:

| Funktion | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Formål** | Administrere individuelle Azure-ressourcer | Installere komplette applikationer |
| **Tankegang** | Fokus på infrastruktur | Fokus på applikationer |
| **Eksempel** | `az webapp create --name myapp...` | `azd up` |
| **Læringskurve** | Du skal kende Azure-tjenesterne | Du skal blot kende din app |
| **Bedst til** | DevOps, infrastruktur | Udviklere, prototyper |

### Enkel analogi

- **Azure CLI** er som at have alle værktøjerne til at bygge et hus – hamre, save, søm. Du kan bygge hvad som helst, men du skal kende til byggeri.
- **Azure Developer CLI** er som at hyre en entreprenør – du beskriver, hvad du vil have, og så står de for byggeriet.

### Hvornår skal du bruge hvad?

| Scenarie | Brug dette |
|----------|----------|
| "Jeg vil hurtigt installere min webapp" | `azd up` |
| "Jeg skal kun oprette en lagerkonto" | `az storage account create` |
| "Jeg bygger en komplet AI-applikation" | `azd init --template azure-search-openai-demo` |
| "Jeg skal fejlfinde en bestemt Azure-ressource" | `az resource show` |
| "Jeg vil installere i mit konfigurerede produktionsmiljø" | Gennemgå konfiguration, adgang, omkostninger og driftsmæssige kontrolpunkter, før `azd up --environment production` |

### De fungerer sammen!

AZD og Azure CLI har separate indstillinger for godkendelse og konfiguration. Brug `azd auth login` til AZD og `az login` når en hook eller diagnostisk kommando udtrykkeligt kræver Azure CLI. Du kan bruge begge dele:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Find skabeloner i Awesome AZD

Start ikke fra bunden! **Awesome AZD** er fællesskabets samling af skabeloner, der er klar til installation:

| Ressource | Beskrivelse |
|----------|-------------|
| 🔗 [**Awesome AZD-galleri**](https://azure.github.io/awesome-azd/) | Gennemse over 200 skabeloner med installation med ét klik |
| 🔗 [**Indsend en skabelon**](https://github.com/Azure/awesome-azd/issues) | Bidrag med din egen skabelon til fællesskabet |
| 🔗 [**GitHub-lager**](https://github.com/Azure/awesome-azd) | Giv projektet en stjerne, og udforsk kildekoden |

### Populære AI-skabeloner fra Awesome AZD

Vælg én skabelon i dens egen tomme mappe; kommandoerne nedenfor er alternativer. Det afsluttende `.` initialiserer den mappe.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Kom godt i gang i 3 trin

Før du begynder, skal du sikre dig, at din maskine er klar til den skabelon, du vil installere:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Hvis en påkrævet kontrol mislykkes, skal du først løse problemet og derefter fortsætte med hurtigstarten.

### Trin 1: Installér AZD (2 minutter)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Trin 2: Godkend til AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Hvis du er usikker på, hvilken du har brug for, skal du følge hele opsætningsforløbet i [Installation og opsætning](docs/chapter-01-foundation/installation.md#authentication-setup).

### Trin 3: Udrul din første app

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 med `"status": "healthy"`. En meddelelse om, at udrulningen er fuldført,
er ikke i sig selv bevis på, at programmet fungerer. Den ældre `todo-nodejs-mongo`
skabelon er arkiveret; brug det vedligeholdte lokale eksempel til denne hurtigstart.

### Ryd op (Husk det!)

```bash
# Review the resources before confirming their removal
azd down
```

Kør oprydningen fra den valgte eksempelmappe, og gennemgå det præcise miljø
og den præcise ressourcegruppe, før du bekræfter. Bekræft, at ressourcerne er fjernet i Azure; en indsendt
sletning er ikke en gennemført sletning. Genbrugte Foundry-ressourcer og ARM-udrulninger til detailhandel
kræver deres egen [gennemgang af oprydningen](examples/README.md#cleanup).
Hold legitimationsoplysninger, private konto-/ressourceidentifikatorer og miljødata
ude af commits, issues og pull requests.

---

## 📚 Sådan bruger du dette kursus

Dette kursus er designet til **progressiv læring** - start der, hvor du føler dig tryg, og arbejd dig frem:

| Din erfaring | Start her |
|-----------------|------------|
| **Helt ny inden for Azure** | [Kapitel 1: Grundlæggende](#-chapter-1-foundation--quick-start) |
| **Kender Azure, ny inden for AZD** | [Kapitel 1: Grundlæggende](#-chapter-1-foundation--quick-start) |
| **Vil udrulle AI-apps** | [Kapitel 2: AI-først-udvikling](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Vil have praktisk erfaring** | [🎓 Interaktiv workshop](workshop/README.md) - guidet laboratorium på 3-4 timer |
| **Har brug for produktionsmønstre** | [Kapitel 8: Produktion og virksomheder](#-chapter-8-production--enterprise-patterns) |

### Hurtig opsætning

1. **Fork dette repository**: [![GitHub-forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klon det**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Få hjælp**: [Azure Discord-fællesskabet](https://discord.com/invite/ByRwuEEgH4)

> **Foretrækker du at klone lokalt??**

> Dette repository indeholder oversættelser til mere end 50 sprog, hvilket øger downloadstørrelsen betydeligt. Hvis du vil klone uden oversættelser, skal du bruge sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Så får du alt, hvad du behøver for at gennemføre kurset, med en meget hurtigere download.


## Kursusoversigt

Bliv ekspert i Azure Developer CLI (azd) gennem strukturerede kapitler, der er designet til progressiv læring. **Særligt fokus på udrulning af AI-programmer med integration af Microsoft Foundry.**

### Derfor er dette kursus vigtigt for moderne udviklere

Udviklere, der udruller AI-arbejdsbelastninger, har ofte brug for vejledning om:
- Komplekse AI-arkitekturer med flere tjenester
- Bedste praksis for udrulning af AI i produktion  
- Integration og konfiguration af Azure AI-tjenester
- Omkostningsoptimering af AI-arbejdsbelastninger
- Fejlfinding af udrulningsproblemer, der er specifikke for AI

### Læringsmål

Når du har gennemført dette strukturerede kursus, kan du:
- **Blive ekspert i AZD-grundprincipper**: Grundlæggende begreber, installation og konfiguration
- **Udrulle AI-programmer**: Bruge AZD sammen med Microsoft Foundry-tjenester
- **Implementere infrastruktur som kode**: Administrere Azure-ressourcer med Bicep-skabeloner
- **Foretage fejlfinding af udrulninger**: Løse almindelige problemer og fejlfinde
- **Optimere til produktion**: Sikkerhed, skalering, overvågning og omkostningsstyring
- **Bygge løsninger med flere agenter**: Udrulle komplekse AI-arkitekturer

## Før du går i gang: Konti, adgang og forudsætninger

Før du begynder på kapitel 1, skal du sikre dig, at følgende er på plads. Installationstrinnene senere i denne vejledning forudsætter, at disse grundlæggende ting allerede er ordnet.

- **Et Azure-abonnement**: Du kan bruge et eksisterende arbejdsabonnement eller din egen konto, eller oprette en [gratis prøveversion](https://aka.ms/azurefreetrial) for at komme i gang.
- **Tilladelse til at oprette Azure-ressourcer**: Til de fleste øvelser skal du som minimum have **Contributor** adgang til mål-abonnementet eller ressourcegruppen. Nogle kapitler forudsætter muligvis også, at du kan oprette ressourcegrupper, administrerede identiteter og RBAC-tildelinger.
- [**En GitHub-konto**](https://github.com): Den er nyttig til at forke repository'et, holde styr på dine egne ændringer og bruge GitHub Codespaces til workshoppen.
- **Forudsætninger for skabelonernes kørselsmiljø**: Nogle skabeloner kræver lokale værktøjer som Node.js, Python, Java eller Docker. Kør valideringsværktøjet til opsætningen, før du begynder, så du opdager manglende værktøjer i god tid.
- **Grundlæggende kendskab til terminalen**: Du behøver ikke være ekspert, men du bør være tryg ved at køre kommandoer som `git clone`, `azd auth login`og `azd up`.

> **Arbejde med et virksomhedsabonnement?**
> Hvis din Azure-opsætning administreres af en administrator, skal du på forhånd bekræfte, at du kan udrulle ressourcer i det abonnement eller den ressourcegruppe, du vil bruge. Hvis ikke, skal du bede om et sandkasseabonnement eller Contributor-adgang, før du går i gang.

> **Ny inden for Azure?**
> Start med din egen Azure-prøveversion eller et abonnement med betaling efter forbrug på https://aka.ms/azurefreetrial så du kan gennemføre øvelserne fra start til slut uden at skulle vente på godkendelser på lejerniveau.

## 🗺️ Kursusoversigt: Hurtig navigation efter kapitel

Hvert kapitel har en dedikeret README med læringsmål, hurtigstarter og øvelser:

| Kapitel | Emne | Lektioner | Varighed | Sværhedsgrad |
|---------|-------|---------|----------|------------|
| **[Kap. 1: Grundlæggende](docs/chapter-01-foundation/README.md)** | Kom godt i gang | [AZD-grundprincipper](docs/chapter-01-foundation/azd-basics.md) &#124; [Installation](docs/chapter-01-foundation/installation.md) &#124; [Første projekt](docs/chapter-01-foundation/first-project.md) | 30-45 min. | ⭐ |
| **[Kap. 2: AI-udvikling](docs/chapter-02-ai-development/README.md)** | AI-først-apps | [Foundry-integration](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agenter](docs/chapter-02-ai-development/agents.md) &#124; [Modeludrulning](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 timer | ⭐⭐ |
| **[Kap. 3: Konfiguration](docs/chapter-03-configuration/README.md)** | Godkendelse og sikkerhed | [Konfiguration](docs/chapter-03-configuration/configuration.md) &#124; [Godkendelse og sikkerhed](docs/chapter-03-configuration/authsecurity.md) | 45-60 min. | ⭐⭐ |
| **[Kap. 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC og udrulning | [Udrulningsvejledning](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Klargøring](docs/chapter-04-infrastructure/provisioning.md) | 1-1,5 timer | ⭐⭐⭐ |
| **[Kap. 5: Flere agenter](docs/chapter-05-multi-agent/README.md)** | AI-agentløsninger | [Detailhandelsscenarie](examples/retail-scenario.md) &#124; [Koordineringsmønstre](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 timer | ⭐⭐⭐⭐ |
| **[Kap. 6: Før udrulning](docs/chapter-06-pre-deployment/README.md)** | Planlægning og validering | [Kontroller før udrulning](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapacitetsplanlægning](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Valg af SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 time | ⭐⭐ |
| **[Kap. 7: Fejlfinding](docs/chapter-07-troubleshooting/README.md)** | Fejlfind og ret | [Almindelige problemer](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Fejlfinding](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-problemer](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1,5 timer | ⭐⭐ |
| **[Kap. 8: Produktion](docs/chapter-08-production/README.md)** | Virksomhedsmønstre | [Produktionspraksis](docs/chapter-08-production/production-ai-practices.md) | 2-3 timer | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktisk laboratorium | [Introduktion](workshop/docs/instructions/0-Introduction.md) &#124; [Valg](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validering](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Gennemgang](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguration](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Tilpasning](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Nedlukning](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Afrunding](workshop/docs/instructions/7-Wrap-up.md) | 3-4 timer | ⭐⭐ |

**Kursets samlede varighed:** ~10-14 timer | **Færdighedsudvikling:** Begynder → Klar til produktion

---

## 📚 Læringskapitler

*Vælg din læringssti ud fra dit erfaringsniveau og dine mål*

### 🚀 Kapitel 1: Grundlæggende og hurtig start
**Forudsætninger**: Azure-abonnement, grundlæggende kendskab til kommandolinjen  
**Varighed**: 30-45 minutter  
**Sværhedsgrad**: ⭐

#### Det lærer du
- Forstå det grundlæggende i Azure Developer CLI
- Installere AZD på din platform
- Din første vellykkede udrulning

#### Læringsressourcer
- **🎯 Start her**: [Hvad er Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [AZD-grundprincipper](docs/chapter-01-foundation/azd-basics.md) - Grundlæggende begreber og terminologi
- **⚙️ Opsætning**: [Installation og opsætning](docs/chapter-01-foundation/installation.md) - Vejledninger til specifikke platforme
- **🛠️ Praktisk arbejde**: [Dit første projekt](docs/chapter-01-foundation/first-project.md) - Trinvis vejledning
- **📋 Hurtig reference**: [Kommandooversigt](resources/cheat-sheet.md)

#### Praktiske øvelser
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultat af kapitlet**: Udrul et enkelt webprogram til Azure med AZD

**✅ Validering af, at det lykkedes:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tidsforbrug:** 30-45 minutter  
**📈 Færdighedsniveau efter kapitlet:** Kan udrulle grundlæggende programmer på egen hånd

---

### 🤖 Kapitel 2: AI-først-udvikling (Anbefales til AI-udviklere)
**Forudsætninger**: Kapitel 1 gennemført  
**Varighed**: 1-2 timer  
**Sværhedsgrad**: ⭐⭐

#### Det lærer du
- Integration af Microsoft Foundry med AZD
- Udrulning af AI-drevne programmer
- Forståelse af konfigurationer for AI-tjenester

#### Læringsressourcer
- **🎯 Start her**: [Microsoft Foundry-integration](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-agenter**: [Vejledning til AI-agenter](docs/chapter-02-ai-development/agents.md) - Udrul intelligente agenter med AZD
- **📖 Mønstre**: [Udrulning af AI-modeller](docs/chapter-02-ai-development/ai-model-deployment.md) - Udrul og administrer AI-modeller
- **🛠️ Workshop**: [AI-workshoplaboratorium](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gør dine AI-løsninger klar til AZD
- **🎥 Interaktiv vejledning**: [Workshopmateriale](workshop/README.md) - Browserbaseret læring med MkDocs * DevContainer-miljø
- **📋 Skabeloner**: [Microsoft Foundry-skabeloner](#featured-microsoft-foundry-templates)
- **📝 Eksempler**: [Eksempler på AZD-udrulning](examples/README.md)

#### Praktiske øvelser
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultat af kapitlet**: Udrul og konfigurer et AI-drevet chatprogram med RAG-funktioner

**✅ Validering af, at det lykkedes:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Tidsforbrug:** 1-2 timer  
**📈 Færdighedsniveau efter kapitlet:** Kan udrulle AI-læringsprogrammer og identificere yderligere krav for at være klar til produktion
**💰 Omkostningsbevidsthed:** Forstå $80-150/månedlige udviklingsomkostninger, $300-3500/månedlige produktionsomkostninger

#### 💰 Omkostninger ved AI-udrulninger

**Udviklingsmiljø (Anslået $80-150/måned):**
- Microsoft Foundry-modeller (Betaling efter forbrug): $0-50/måned (baseret på tokenforbrug)
- AI Search (Basic-niveau): $75/måned
- Container Apps (Forbrug): $0-20/måned
- Lager (Standard): $1-5/måned

**Produktionsmiljø (Anslået $300-3,500+/måned):**
- Microsoft Foundry-modeller (PTU for ensartet ydeevne): $3,000+/måned ELLER betaling efter forbrug ved stor volumen
- AI Search (Standard-niveau): $250/måned
- Container Apps (Dedikeret): $50-100/måned
- Application Insights: $5-50/måned
- Lager (Premium): $10-50/måned

**💡 Tip til omkostningsoptimering:**
- Tjek priser på modelinferens og kreditter, der gælder for din konto; Azure OpenAI inkluderer ikke en universel gratis månedlig kvote på 50.000 tokens
- Kør `azd down` for at slette ressourcer, når de ikke længere er nødvendige, efter at du har gennemgået det valgte miljø
- Start med forbrugsbaseret fakturering, og opgrader kun til PTU til produktion
- Brug `azd provision --preview` til at undersøge den planlagte infrastruktur, og beregn derefter prisen på de resulterende ressourcer med Azure-prisberegneren
- Aktivér automatisk skalering: betal kun for det faktiske forbrug

**Omkostningsovervågning:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapitel 3: Konfiguration og godkendelse
**Forudsætninger**: Kapitel 1 gennemført  
**Varighed**: 45-60 minutter  
**Kompleksitet**: ⭐⭐

#### Det lærer du
- Konfiguration og administration af miljøer
- Bedste praksis for godkendelse og sikkerhed
- Navngivning og organisering af ressourcer

#### Læringsressourcer
- **📖 Konfiguration**: [Konfigurationsvejledning](docs/chapter-03-configuration/configuration.md) - Opsætning af miljø
- **🔐 Sikkerhed**: [Godkendelsesmønstre og administreret identitet](docs/chapter-03-configuration/authsecurity.md) - Godkendelsesmønstre
- **📝 Eksempler**: [Eksempel på databaseapp](examples/database-app/README.md) - AZD-databaseeksempler

#### Praktiske øvelser
- Konfigurer flere miljøer (dev, staging, prod)
- Konfigurer godkendelse med administreret identitet
- Implementer miljøspecifikke konfigurationer

**💡 Resultat af kapitlet**: Administrer flere miljøer med korrekt godkendelse og sikkerhed

---

### 🏗️ Kapitel 4: Infrastruktur som kode og udrulning
**Forudsætninger**: Kapitel 1-3 gennemført  
**Varighed**: 1-1,5 timer  
**Kompleksitet**: ⭐⭐⭐

#### Det lærer du
- Avancerede udrulningsmønstre
- Infrastruktur som kode med Bicep
- Strategier for klargøring af ressourcer

#### Læringsressourcer
- **📖 Udrulning**: [Udrulningsvejledning](docs/chapter-04-infrastructure/deployment-guide.md) - Komplette arbejdsgange
- **🏗Klargøring**: [Klargøring af ressourcer](docs/chapter-04-infrastructure/provisioning.md) - Administration af Azure-ressourcer
- **📝 Eksempler**: [Eksempel på Container App](../../examples/container-app) - Containerbaserede udrulninger

#### Praktiske øvelser
- Opret brugerdefinerede Bicep-skabeloner
- Udrul applikationer med flere tjenester
- Implementer blue-green-udrulningsstrategier

**💡 Resultat af kapitlet**: Udrul komplekse applikationer med flere tjenester ved hjælp af brugerdefinerede infrastrukturskabeloner

---

### 🎯 Kapitel 5: AI-løsninger med flere agenter (Avanceret)
**Forudsætninger**: Kapitel 1-2 gennemført  
**Varighed**: 2-3 timer  
**Kompleksitet**: ⭐⭐⭐⭐

#### Det lærer du
- Arkitekturmønstre med flere agenter
- Orkestrering og koordinering af agenter
- Produktionsklare AI-udrulninger

#### Læringsressourcer
- **🤖 Fremhævet design**: [Retail-løsning med flere agenter](examples/retail-scenario.md) - Arkitekturplan, ikke en komplet applikation
- **🛠ARM-skabeloner**: [ARM-skabelonpakke](../../examples/retail-multiagent-arm-template) - Infrastrukturskelet; gennemgå forudsætninger og manglende applikationskomponenter
- **📖 Arkitektur**: [Koordineringsmønstre for flere agenter](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mønstre

#### Praktiske øvelser
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultat af kapitlet**: Forstå design af løsninger med flere agenter, og identificer det implementerings-, validerings- og driftsarbejde, der er nødvendigt ud over et infrastrukturskelet

---

### 🔍 Kapitel 6: Validering og planlægning før udrulning
**Forudsætninger**: Kapitel 4 gennemført  
**Varighed**: 1 time  
**Kompleksitet**: ⭐⭐

#### Det lærer du
- Kapacitetsplanlægning og validering af ressourcer
- Strategier for valg af SKU
- Kontroller før udrulning og automatisering

#### Læringsressourcer
- **📊 Planlægning**: [Kapacitetsplanlægning](docs/chapter-06-pre-deployment/capacity-planning.md) - Validering af ressourcer
- **💰 Valg**: [Valg af SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Omkostningseffektive valg
- **✅ Validering**: [Kontroller før udrulning](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatiserede scripts

#### Praktiske øvelser
- Kør scripts til kapacitetsvalidering
- Optimer valget af SKU'er med henblik på omkostninger
- Implementer automatiserede kontroller før udrulning

**💡 Resultat af kapitlet**: Valider og optimer udrulninger før udførelse

---

### 🚨 Kapitel 7: Fejlfinding og debugging
**Forudsætninger**: Et vilkårligt udrulningskapitel gennemført  
**Varighed**: 1-1,5 timer  
**Kompleksitet**: ⭐⭐

#### Det lærer du
- Systematiske tilgange til debugging
- Almindelige problemer og løsninger
- Fejlfinding af AI-specifikke problemer

#### Læringsressourcer
- **🔧 Almindelige problemer**: [Almindelige problemer](docs/chapter-07-troubleshooting/common-issues.md) - Ofte stillede spørgsmål og løsninger
- **🕵Debugging**: [Vejledning til debugging](docs/chapter-07-troubleshooting/debugging.md) - Trinvise strategier
- **🤖 AI-problemer**: [Fejlfinding af AI-specifikke problemer](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemer med AI-tjenester

#### Praktiske øvelser
- Diagnosticer udrulningsfejl
- Løs problemer med godkendelse
- Fejlfind forbindelsen til AI-tjenester

**💡 Resultat af kapitlet**: Diagnosticer og løs almindelige udrulningsproblemer på egen hånd

---

### 🏢 Kapitel 8: Produktions- og virksomhedsmønstre
**Forudsætninger**: Kapitel 1-4 gennemført  
**Varighed**: 2-3 timer  
**Kompleksitet**: ⭐⭐⭐⭐

#### Det lærer du
- Strategier for produktionsudrulning
- Sikkerhedsmønstre til virksomheder
- Overvågning og omkostningsoptimering

#### Læringsressourcer
- **🏭 Produktion**: [Bedste praksis for AI i produktion](docs/chapter-08-production/production-ai-practices.md) - Mønstre til virksomheder
- **📝 Eksempler**: [Eksempel på mikrotjenester](../../examples/microservices) - Komplekse arkitekturer
- **📊 Overvågning**: [Integration med Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Overvågning

#### Praktiske øvelser
- Implementer virksomheders sikkerhedsmønstre
- Konfigurer omfattende overvågning
- Udrul til produktion med korrekt styring

**💡 Resultat af kapitlet**: Udrul virksomhedsklare applikationer med alle nødvendige produktionsfunktioner

---

## 🎓 Workshopoversigt: Praktisk læring

> **⚠WORKSHOPSTATUS: Under udvikling**  
> Workshopmaterialerne er under udvikling og finpudsning. Kernemodulerne fungerer, men nogle avancerede afsnit er ufuldstændige. Vi arbejder aktivt på at færdiggøre alt indhold. [Følg fremskridtene →](workshop/README.md)

### Interaktive workshopmaterialer
**Omfattende praktisk læring med browserbaserede værktøjer og guidede øvelser**

Vores workshopmaterialer giver en struktureret, interaktiv læringsoplevelse, der supplerer den kapitelbaserede læseplan ovenfor. Workshoppen er beregnet til både selvstudium og undervisning med instruktør.

#### 🛠️ Workshopfunktioner
- **Browserbaseret grænseflade**: Komplet MkDocs-baseret workshop med søge-, kopierings- og temafunktioner
- **Integration med GitHub Codespaces**: Opsætning af udviklingsmiljø med ét klik
- **Struktureret læringssti**: Guidede øvelser i 8 moduler (3-4 timer i alt)
- **Trinvis metode**: Introduktion → Valg → Validering → Gennemgang → Konfiguration → Tilpasning → Nedtagning → Afslutning
- **Interaktivt DevContainer-miljø**: Forudkonfigurerede værktøjer og afhængigheder

#### 📚 Workshopmodulernes struktur
Workshoppen følger en **trinvis metode i 8 moduler** der fører dig fra udforskning til mestring af udrulning:

| Modul | Emne | Det skal du gøre | Varighed |
|--------|-------|----------------|----------|
| **0. Introduktion** | Workshopoversigt | Forstå læringsmål, forudsætninger og workshopstruktur | 15 min. |
| **1. Valg** | Udforskning af skabeloner | Udforsk AZD-skabeloner, og vælg den rette AI-skabelon til dit scenarie | 20 min. |
| **2. Validering** | Udrul og verificer | Udrul skabelonen med `azd up` og valider, at infrastrukturen fungerer | 30 min. |
| **3. Gennemgang** | Forstå strukturen | Brug GitHub Copilot til at udforske skabelonens arkitektur, Bicep-filer og organisering af kode | 30 min. |
| **4. Konfiguration** | Grundig gennemgang af azure.yaml | Få styr på `azure.yaml` konfiguration, livscyklushooks og miljøvariabler | 30 min. |
| **5. Tilpasning** | Gør det til dit eget | Aktivér AI Search, sporing og evaluering, og tilpas til dit scenarie | 45 min. |
| **6. Nedtagning** | Ryd op | Fjern ressourcer sikkert med `azd down --purge` | 15 min. |
| **7. Afslutning** | Næste skridt | Gennemgå resultater, nøglebegreber, og fortsæt din læringsrejse | 15 min. |

**Workshopforløb:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Kom godt i gang med workshoppen
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Læringsmål for workshoppen
Når deltagerne har gennemført workshoppen, kan de:
- **Udrulle AI-applikationer til produktion**: Bruge AZD med Microsoft Foundry-tjenester
- **Få styr på arkitekturer med flere agenter**: Implementere koordinerede AI-agentløsninger
- **Implementere bedste praksis for sikkerhed**: Konfigurere godkendelse og adgangskontrol
- **Optimere med henblik på skalerbarhed**: Designe omkostningseffektive udrulninger med høj ydeevne
- **Fejlfinde udrulninger**: Løse almindelige problemer på egen hånd

#### 📖 Workshopressourcer
- **🎥 Interaktiv vejledning**: [Workshopmaterialer](workshop/README.md) - Browserbaseret læringsmiljø
- **📋 Vejledning modul for modul**:
  - [0. Introduktion](workshop/docs/instructions/0-Introduction.md) - Workshopoversigt og mål
  - [1. Valg](workshop/docs/instructions/1-Select-AI-Template.md) - Find og vælg AI-skabeloner
  - [2. Validering](workshop/docs/instructions/2-Validate-AI-Template.md) - Udrul og verificer skabeloner
  - [3. Gennemgang](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Udforsk skabelonarkitekturen
  - [4. Konfiguration](workshop/docs/instructions/4-Configure-AI-Template.md) - Få styr på azure.yaml
  - [5. Tilpasning](workshop/docs/instructions/5-Customize-AI-Template.md) - Tilpas til dit scenarie
  - [6. Nedtagning](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Ryd op i ressourcer
  - [7. Afslutning](workshop/docs/instructions/7-Wrap-up.md) - Gennemgang og næste skridt
- **🛠AI-workshoplaboratorium**: [AI-workshoplaboratorium](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-fokuserede øvelser
- **💡 Hurtig start**: [Opsætningsvejledning til workshoppen](workshop/README.md#browser-based-guide) - Konfiguration af miljø

**Ideel til**: Virksomhedstræning, universitetskurser, selvstudium og bootcamps for udviklere.

---

## 📖 Dybdegående gennemgang: AZD-funktioner

Ud over det grundlæggende har AZD effektive funktioner til udrulninger i produktion:

- **Skabelonbaserede udrulninger** - Brug færdigbyggede skabeloner til almindelige applikationsmønstre
- **Infrastruktur som kode** - Administrer Azure-ressourcer med Bicep eller Terraform  
- **Integrerede arbejdsgange** - Klargør, udrul og overvåg applikationer problemfrit
- **Udviklervenlig** - Optimeret til udviklerproduktivitet og -oplevelse

### **AZD + Microsoft Foundry: Perfekt til AI-udrulninger**

**Hvorfor vælge AZD til AI-løsninger?** AZD løser de største udfordringer, som AI-udviklere står over for:

- **Skabeloner klar til AI** - Forudkonfigurerede skabeloner til Microsoft Foundry Models, Azure AI Services og ML-arbejdsbelastninger
- **Sikre AI-udrulninger** - Indbyggede sikkerhedsmønstre til AI-tjenester, API-nøgler og modelendpoints  
- **AI-mønstre til produktion** - Bedste praksis for skalerbare og omkostningseffektive udrulninger af AI-applikationer
- **AI-arbejdsgange fra start til slut** - Fra modeludvikling til produktionsudrulning med passende overvågning
- **Omkostningsoptimering** - Intelligent ressourcetildeling og skaleringsstrategier til AI-arbejdsbelastninger
- **Integration med Microsoft Foundry** - Problemfri forbindelse til Microsoft Foundrys modelkatalog og endpoints

---

## 🎯 Bibliotek med skabeloner og eksempler

### Fremhævet: Microsoft Foundry-skabeloner
**Start her, hvis du udruller AI-applikationer!**

> **Bemærk:** Disse skabeloner viser forskellige AI-mønstre. Nogle er eksterne Azure Samples, mens andre er lokale implementeringer.

| Skabelon | Kapitel | Kompleksitet | Tjenester | Type |
|----------|---------|------------|----------|------|
| [**Kom godt i gang med AI-chat**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapitel 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Ekstern |
| [**Kom godt i gang med AI-agenter**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitel 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Ekstern |
| [**Azure Search + OpenAI-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitel 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (standard) + Storage | Ekstern |
| [**Hurtigstart til OpenAI-chatapp**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitel 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Ekstern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitel 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Ekstern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapitel 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Ekstern |
| [**Retail-løsning med flere agenter**](examples/retail-scenario.md) | Kapitel 5 | ⭐⭐⭐⭐ | Foreslået arkitektur og infrastrukturskelet; applikationen skal implementeres | **Lokal plan** |

### Fremhævet: Komplette læringsscenarier
**Læringsskabeloner knyttet til kapitler; kontrollér status for hvert upstream-projekt**

De `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, og `contoso-chat` arkiver blev **arkiveret**
da de blev kontrolleret den 10. december 2026. Linkene nedenfor er historiske referencer,
ikke anbefalinger til udrulninger, der vedligeholdes. Brug
[lokale applikationer](examples/README.md) eller en aktiv skabelon, hvis forudsætninger
du har gennemgået. Ingen ekstern skabelon er her certificeret som produktionsklar.

| Skabelon | Læringskapitel | Kompleksitet | Vigtig læring |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitel 2 | ⭐ | Grundlæggende mønstre for AI-implementering |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitel 2 | ⭐⭐ | RAG-implementering med Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitel 2 | ⭐⭐ | Agentbaseret chat og evalueringsforsøg, der er specifikke for eksemplet |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitel 5 | ⭐⭐⭐ | Agentframework og funktionskald |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapitel 8 | ⭐⭐⭐ | Orkestrering af virksomheds-AI |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapitel 5 | ⭐⭐⭐⭐ | Multiagentarkitektur med kunde- og lageragenter |

### Læring gennem eksempler

> **📌 Lokale vs. eksterne eksempler:**  
> **Lokale eksempler** (i dette repo) = Se eksemplets README for implementeringsstatus og forudsætninger
> **Eksterne eksempler** (Azure-eksempler) = Klon fra de tilknyttede repositories

#### Lokale eksempler (Klar til brug)
- [**Multiagentløsning til detailhandel**](examples/retail-scenario.md) - Arkitekturplan med et ARM-infrastrukturskelet
  - Foreslåede roller for kunde- og lageragenter
  - Overvågning, evaluering og programkode skal implementeres og verificeres
  - Klargøring af ressourcer alene giver ikke en fungerende detailhandelsapplikation

#### Lokale eksempler – containerprogrammer (Kapitel 2-5)
**Omfattende eksempler på containerimplementering i dette repository:**
- [**Eksempler på Container Apps**](examples/container-app/README.md) - Komplet vejledning til containeriserede implementeringer
  - [Enkel Flask-API](../../examples/container-app/simple-flask-api) - Grundlæggende REST-API med skalering til nul
  - [Mikrotjenestearkitektur](../../examples/container-app/microservices) - Eksempel til læring med to tjenester; produktionshærdning kræver yderligere arbejde
  - Mønstre for hurtig start, produktion og avanceret implementering
  - Vejledning om overvågning, sikkerhed og omkostningsoptimering

#### Eksterne eksempler – enkle applikationer (Kapitel 1-2)
**Historiske referencer og et aktivt containereksempel (kontrollér status før brug):**
- [Enkel webapp – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Grundlæggende implementeringsmønstre
- [Statisk websted – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementering af statisk indhold
- [Container App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Implementering af REST-API

#### Eksterne eksempler – databaseintegration (Kapitel 3-4)  
- [Databaseapp – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Mønstre for databaseforbindelse
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverløs dataarbejdsgang

#### Eksterne eksempler – avancerede mønstre (Kapitel 4-8)
- [Java-mikrotjenester](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arkitekturer med flere tjenester
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Baggrundsbehandling  
- [Enterprise ML-pipeline](https://github.com/Azure/mlops-v2) - Referencemønstre for MLOps; ikke en AZD-skabelon, der kan bruges direkte

### Eksterne skabelonsamlinger
- [**Det officielle AZD-skabelongalleri**](https://azure.github.io/awesome-azd/) - Udvalgt samling af officielle skabeloner og fællesskabsskabeloner
- [**Azure Developer CLI-skabeloner**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) Skabelondokumentation til Microsoft Learn
- [**Eksempelkatalog**](examples/README.md) - Lokale læringseksempler med detaljerede forklaringer

---

## 📚 Læringsressourcer og referencer

### Hurtige referencer
- [**Kommandosnydeark**](resources/cheat-sheet.md) - Vigtige azd-kommandoer organiseret efter kapitel
- [**Ordliste**](resources/glossary.md) - Azure- og azd-terminologi  
- [**FAQ**](resources/faq.md) - Almindelige spørgsmål organiseret efter læringskapitel
- [**Studievejledning**](resources/study-guide.md) - Omfattende øvelser

### Praktiske workshops
- [**AI-workshoplaboratorium**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gør dine AI-løsninger klar til AZD-implementering (2-3 timer)
- [**Interaktiv workshop**](workshop/README.md) - Guidede øvelser i 8 moduler med MkDocs og GitHub Codespaces
  - Følger: Introduktion → Valg → Validering → Dekonstruktion → Konfiguration → Tilpasning → Nedtagning → Afrunding

### Eksterne læringsressourcer
- [Dokumentation til Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-prisberegner](https://azure.microsoft.com/pricing/calculator/)
- [Azure-status](https://status.azure.com/)

### AI-agentfærdigheder til din editor
- [**Microsoft Azure-færdigheder på skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 åbne agentfærdigheder til Azure AI, Foundry, implementering, diagnosticering, omkostningsoptimering og meget mere. Installer dem i GitHub Copilot, Cursor, Claude Code eller en hvilken som helst understøttet agent:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Hurtig fejlfindingsvejledning

**Almindelige problemer, som begyndere støder på, og øjeblikkelige løsninger:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" eller "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" eller "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" mislykkes halvvejs</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" eller "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" eller navnekonflikter</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Skabelonimplementering tager for lang tid</strong></summary>

**Normale ventetider:**
- Enkel webapp: 5-10 minutter
- App med database: 10-15 minutter
- AI-applikationer: 15-25 minutter (Klargøring af OpenAI tager lang tid)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" eller "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Kan ikke finde URL'en til den implementerede applikation</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Omfattende fejlfindingsressourcer

- **Vejledning om almindelige problemer:** [Detaljerede løsninger](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemer specifikke for AI:** [Fejlfinding af AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Fejlfindingsvejledning:** [Trinvis fejlfinding](docs/chapter-07-troubleshooting/debugging.md)
- **Få hjælp:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursusafslutning og certificering

### Fremskridtssporing
Følg dine læringsfremskridt gennem hvert kapitel:

- [ ] **Kapitel 1**: Grundlag og hurtig start ✅
- [ ] **Kapitel 2**: AI-først-udvikling ✅  
- [ ] **Kapitel 3**: Konfiguration og godkendelse ✅
- [ ] **Kapitel 4**: Infrastruktur som kode og implementering ✅
- [ ] **Kapitel 5**: AI-løsninger med flere agenter ✅
- [ ] **Kapitel 6**: Validering og planlægning før implementering ✅
- [ ] **Kapitel 7**: Fejlfinding og debugging ✅
- [ ] **Kapitel 8**: Produktions- og virksomhedsmønstre ✅

### Verificering af læring
Når du har gennemført hvert kapitel, skal du verificere din viden ved at:
1. **Praktisk øvelse**: Gennemføre kapitlets praktiske implementering
2. **Vidensprøve**: Gennemgå FAQ-afsnittet for dit kapitel
3. **Fællesskabsdiskussion**: Dele din erfaring i Azure Discord
4. **Næste kapitel**: Gå videre til næste kompleksitetsniveau

### Fordele ved at gennemføre kurset
Når du har gennemført alle kapitler, har du:
- **Produktionserfaring**: Implementeret rigtige AI-applikationer på Azure
- **Professionelle færdigheder**: Implementeringskompetencer, der er klar til virksomheder  
- **Anerkendelse i fællesskabet**: Aktivt medlem af Azure-udviklerfællesskabet
- **Karriereudvikling**: Efterspurgte kompetencer inden for AZD og AI-implementering

---

## 🤝 Fællesskab og support

### Få hjælp og support
- **Tekniske problemer**: [Indrapportér fejl og anmod om funktioner](https://github.com/microsoft/azd-for-beginners/issues)
- **Spørgsmål om læring**: [Microsoft Azure Discord-fællesskabet](https://discord.gg/microsoft-azure) og [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Hjælp specifikt til AI**: Deltag i [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentation**: [Officiel dokumentation til Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Indblik i fællesskabet fra Microsoft Foundry Discord

**Emner, som fællesskabet diskuterer:**
- Implementeringer med flere tjenester, administration af legitimationsoplysninger og produktionsparathed
- AI-specifikke skabeloner, fejlfindingsvejledninger og bedste praksis

**Bliv en del af fællesskabet for at:**
- Dele dine AZD + AI-erfaringer og få hjælp
- Få tidlig adgang til forhåndsvisninger af nye AI-skabeloner
- Bidrage til bedste praksis for AI-implementering
- Påvirke den fremtidige udvikling af AI + AZD-funktioner

### Bidrag til kurset
Vi byder bidrag velkommen! Læs venligst vores [Bidragsvejledning](CONTRIBUTING.md) for at få oplysninger om:
- **Forbedringer af indhold**: Forbedr eksisterende kapitler og eksempler
- **Nye eksempler**: Tilføj scenarier fra den virkelige verden og skabeloner  
- **Oversættelse**: Hjælp med at vedligeholde understøttelse af flere sprog
- **Fejlrapporter**: Forbedr nøjagtighed og tydelighed
- **Fællesskabsstandarder**: Følg vores retningslinjer for et inkluderende fællesskab

---

## 📄 Kursusinformation

### Licens
Dette projekt er licenseret under MIT-licensen – se [LICENSE](../../LICENSE) filen for flere oplysninger.

### Relaterede læringsressourcer fra Microsoft

Vores team udarbejder andre omfattende læringskurser:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for begyndere](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for begyndere](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for begyndere](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD for begyndere](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for begyndere](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for begyndere](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter for begyndere](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serie
[![Generativ AI for begyndere](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundlæggende læring
[![ML for begyndere](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavidenskab for begyndere](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for begyndere](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersikkerhed for begyndere](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webudvikling for begyndere](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for begyndere](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-udvikling for begyndere](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot til AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot til C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursusnavigation

**🚀 Klar til at begynde at lære?**

**Begyndere**: Start med [Kapitel 1: Grundlag og hurtig start](#-chapter-1-foundation--quick-start)  
**AI-udviklere**: Gå til [AI-først-udvikling](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Erfarne udviklere**: Begynd med [Kapitel 3: Konfiguration og autentificering](#️-chapter-3-configuration--authentication)

**Næste trin**: [Begynd kapitel 1 – Grundlæggende om AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->