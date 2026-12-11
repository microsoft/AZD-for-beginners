# AZD for nybegynnere: En strukturert læringsreise

![AZD-for-nybegynnere](../../translated_images/no/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-følgere](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-forgreininger](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-stjerner](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatiske oversettelser (Alltid oppdatert)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (forenklet)](../zh-CN/README.md) | [Kinesisk (tradisjonell, Hongkong)](../zh-HK/README.md) | [Kinesisk (tradisjonell, Macao)](../zh-MO/README.md) | [Kinesisk (tradisjonell, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tsjekkisk](../cs/README.md) | [Dansk](../da/README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Gresk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malayisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](./README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasil)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumensk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrekker å klone lokalt?**
>
> Dette repositoriet inneholder oversettelser til over 50 språk, noe som øker nedlastingsstørrelsen betydelig. Hvis du vil klone uten oversettelsene, kan du bruke sparse checkout:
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
> Da får du alt du trenger for å fullføre kurset, med en mye raskere nedlasting.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Hva er nytt i azd i dag

> 📌 **Foundry GA-oppdatering (2026-11-09):** Den **`microsoft.foundry` 1.0-pakken er generelt tilgjengelig**, kunngjort [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Bruk **`azd >= 1.37.0`** og installer den med `azd ext install microsoft.foundry`. Følg [veiledningen for hosted-agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) for oppsett, lokal testing og distribusjon. Denne oppdateringen bygger på publisert veiledning, ikke en direkte Azure-distribusjon. At pakken er GA, betyr ikke at alle valgfrie funksjoner, utvidelser eller SDK-er er generelt tilgjengelige.

Azure Developer CLI støtter mange typer applikasjoner, inkludert nettapper, API-er og AI-agenter, gjennom støttede vertsmiljøer, maler og utvidelser.

Dette betyr følgende for deg:

- **En GA-pakke for Foundry-utvikling.** `microsoft.foundry` installerer sju kjerneutvidelser, inkludert agenter, prosjekter og Agent Inspector. Agentkoden og distribusjonsinnstillingene holdes samlet i `azure.yaml`.
- **Test lokalt, og distribuer deretter koden.** Bruk `azd ai agent init --deploy-mode code`, `azd provision`, og `azd ai agent run` til å inspisere lokale forespørsler og svar. Bruk deretter `azd deploy` for et eksternt bygg i Foundry, uten å bygge en container lokalt.
- **Mål kvaliteten separat.** Installer **`azure.ai.evaluations`** for `azd ai eval generate`, `init`, og `run start`; den er ikke inkludert i pakken. Oppbevar gjennomgåtte datasett og vurderingskriterier sammen med koden. Eldre prosjekter bør følge [veiledningen for migrering av evaluering og optimalisering](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Gjenbruk konfigurasjonen i CI/CD.** Etter en vellykket `azd up`konfigurerer du en pipeline med `azd pipeline config`. Installer pakken på kjøreagenten, og ta vare på de genererte innstillingene for autentisering og miljø.
- **Smidigere grunnleggende arbeidsflyt i hverdagen.** Nylige utgivelser gjorde `azd init` idempotent (trygt å kjøre på nytt), gjorde at `azd auth login` utdaterte tokener slettes automatisk, og la til en brukervennlig `azd tool` førstegangsveiviser for oppsett.
- **Kjernearbeidsflyten er uendret.** Enten du distribuerer en gjøremålsapp, en mikrotjeneste eller en AI-løsning med flere agenter, er kommandoene de samme.

> **Merknad for Aspire-brukere:** Microsoft omtaler nå produktet ganske enkelt som **Aspire** (tidligere «.NET Aspire»). AZD-støtten for Aspire er uendret – bare navnet er oppdatert.

Hvis du har brukt azd før, er AI-støtte en naturlig utvidelse – ikke et separat verktøy eller et avansert spor. Hvis du begynner fra grunnen av, lærer du én arbeidsflyt som fungerer for alt.

---

## 🚀 Hva er Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** er et utviklervennlig kommandolinjeverktøy som gjør det enkelt å distribuere applikasjoner til Azure. I stedet for å opprette og koble sammen dusinvis av Azure-ressurser manuelt, kan du distribuere hele applikasjoner med én enkelt kommando.

### Magien med `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Malen inneholder konfigurasjonen for applikasjonen og infrastrukturen. En vellykket distribusjon krever fortsatt støttede tjenester/modeller, tilstrekkelig kvote og tillatelser, riktige inndata og verifisering av den distribuerte applikasjonen. `azd up` gjør ikke automatisk en mal sikker, regelverkskompatibel eller produksjonsklar.

---

## ❓ Azure Developer CLI kontra Azure CLI: Hva er forskjellen?

Dette er det vanligste spørsmålet nybegynnere stiller. Her er det enkle svaret:

| Funksjon | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Formål** | Administrere individuelle Azure-ressurser | Distribuere komplette applikasjoner |
| **Tankesett** | Fokus på infrastruktur | Fokus på applikasjoner |
| **Eksempel** | `az webapp create --name myapp...` | `azd up` |
| **Læringskurve** | Du må kjenne Azure-tjenestene | Du trenger bare å kjenne appen din |
| **Best egnet for** | DevOps, infrastruktur | Utviklere, prototyping |

### Enkel analogi

- **Azure CLI** er som å ha alle verktøyene for å bygge et hus – hammere, sager og spiker. Du kan bygge hva som helst, men du må kunne bygging.
- **Azure Developer CLI** er som å leie inn en entreprenør – du beskriver hva du ønsker, og entreprenøren tar seg av byggingen.

### Når du bør bruke de ulike verktøyene

| Scenario | Bruk dette |
|----------|----------|
| «Jeg vil distribuere nettappen min raskt» | `azd up` |
| «Jeg trenger bare å opprette en lagringskonto» | `az storage account create` |
| «Jeg bygger en komplett AI-applikasjon» | `azd init --template azure-search-openai-demo` |
| «Jeg må feilsøke en bestemt Azure-ressurs» | `az resource show` |
| «Jeg vil distribuere til produksjonsmiljøet jeg har konfigurert» | Gå gjennom konfigurasjon, tilgang, kostnader og driftsmessige godkjenningskrav før `azd up --environment production` |

### De fungerer sammen!

AZD og Azure CLI har separat autentisering og konfigurasjon. Bruk `azd auth login` for AZD, og `az login` når en hook eller diagnostikkkommando uttrykkelig trenger Azure CLI. Du kan bruke begge:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Finn maler i Awesome AZD

Ikke begynn fra bunnen av! **Awesome AZD** er fellesskapets samling av ferdige maler som kan distribueres:

| Ressurs | Beskrivelse |
|----------|-------------|
| 🔗 [**Awesome AZD-galleri**](https://azure.github.io/awesome-azd/) | Utforsk over 200 maler som kan distribueres med ett klikk |
| 🔗 [**Send inn en mal**](https://github.com/Azure/awesome-azd/issues) | Bidra med din egen mal til fellesskapet |
| 🔗 [**GitHub-repositorium**](https://github.com/Azure/awesome-azd) | Gi repositoriet en stjerne, og utforsk kildekoden |

### Populære AI-maler fra Awesome AZD

Velg én mal i sin egen tomme katalog; kommandoene nedenfor er alternativer. Avsluttende `.` initialiserer katalogen.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Kom i gang med tre trinn

Før du begynner, må du kontrollere at maskinen er klar for malen du vil distribuere:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Hvis en nødvendig kontroll mislykkes, må du løse problemet først og deretter fortsette med hurtigstarten.

### Trinn 1: Installer AZD (2 minutter)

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

### Trinn 2: Autentiser for AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Hvis du er usikker på hvilken du trenger, følger du hele oppsettprosessen i [Installasjon og oppsett](docs/chapter-01-foundation/installation.md#authentication-setup).

### Trinn 3: Distribuer din første app

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Det var alt!** Appen din er nå tilgjengelig i Azure.

### Rydd opp (Ikke glem!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Slik bruker du dette kurset

Dette kurset er utformet for **progressiv læring** – begynn der du føler deg komfortabel, og jobb deg videre:

| Erfaringen din | Begynn her |
|-----------------|------------|
| **Helt ny på Azure** | [Kapittel 1: Grunnlaget](#-chapter-1-foundation--quick-start) |
| **Kjenner Azure, ny med AZD** | [Kapittel 1: Grunnlaget](#-chapter-1-foundation--quick-start) |
| **Vil distribuere AI-apper** | [Kapittel 2: AI-først-utvikling](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Vil øve praktisk** | [🎓 Interaktiv workshop](workshop/README.md) – 3–4 timers veiledet lab |
| **Trenger produksjonsmønstre** | [Kapittel 8: Produksjon og virksomheter](#-chapter-8-production--enterprise-patterns) |

### Raskt oppsett

1. **Opprett en forgreining av dette repositoriet**: [![GitHub-forgreininger](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klon det**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Få hjelp**: [Azure Discord-fellesskapet](https://discord.com/invite/ByRwuEEgH4)

> **Foretrekker du å klone lokalt??**

> Dette repositoriet inneholder over 50 språkoversettelser, noe som øker nedlastingsstørrelsen betydelig. Hvis du vil klone uten oversettelsene, bruker du sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Da får du alt du trenger for å fullføre kurset, med en mye raskere nedlasting.


## Kursoversikt

Bli ekspert på Azure Developer CLI (azd) gjennom strukturerte kapitler som er utformet for gradvis læring. **Særlig fokus på utrulling av AI-applikasjoner med integrering av Microsoft Foundry.**

### Hvorfor dette kurset er viktig for moderne utviklere

Utviklere som distribuerer AI-arbeidsbelastninger, trenger ofte veiledning om:
- Komplekse AI-arkitekturer med flere tjenester
- Anbefalte fremgangsmåter for utrulling av AI i produksjon  
- Integrering og konfigurering av Azure AI-tjenester
- Kostnadsoptimalisering for AI-arbeidsbelastninger
- Feilsøking av problemer knyttet til AI-distribusjon

### Læringsmål

Når du har fullført dette strukturerte kurset, vil du kunne:
- **Bli ekspert på AZD-grunnleggende**: Kjernebegreper, installasjon og konfigurasjon
- **Distribuere AI-applikasjoner**: Bruke AZD med Microsoft Foundry-tjenester
- **Implementere infrastruktur som kode**: Administrere Azure-ressurser med Bicep-maler
- **Feilsøke distribusjoner**: Løse vanlige problemer og feilsøke
- **Optimalisere for produksjon**: Sikkerhet, skalering, overvåking og kostnadsadministrasjon
- **Bygge løsninger med flere agenter**: Distribuere komplekse AI-arkitekturer

## Før du starter: kontoer, tilgang og forutsetninger

Før du begynner på kapittel 1, må du sørge for at du har følgende på plass. Installasjonstrinnene senere i denne veiledningen forutsetter at dette grunnleggende allerede er ordnet.

- **Et Azure-abonnement**: Du kan bruke et eksisterende jobbabonnement eller din egen konto, eller opprette en [gratis prøveversjon](https://aka.ms/azurefreetrial) for å komme i gang.
- **Tillatelse til å opprette Azure-ressurser**: For de fleste øvelsene bør du ha minst **Contributor** tilgang til mål-abonnementet eller ressursgruppen. Noen kapitler kan også forutsette at du kan opprette ressursgrupper, administrerte identiteter og RBAC-tildelinger.
- [**En GitHub-konto**](https://github.com): Dette er nyttig når du skal forke repositoriet, holde oversikt over egne endringer og bruke GitHub Codespaces til workshopen.
- **Forutsetninger for malenes kjøretidsmiljø**: Noen maler krever lokale verktøy som Node.js, Python, Java eller Docker. Kjør valideringsverktøyet for oppsett før du starter, slik at du oppdager manglende verktøy tidlig.
- **Grunnleggende kjennskap til terminalen**: Du trenger ikke å være ekspert, men du bør være komfortabel med å kjøre kommandoer som `git clone`, `azd auth login`, og `azd up`.

> **Bruk av et bedriftsabonnement?**
> Hvis Azure-miljøet ditt administreres av en administrator, må du på forhånd bekrefte at du kan distribuere ressurser i abonnementet eller ressursgruppen du planlegger å bruke. Hvis ikke, bør du be om et sandkasseabonnement eller Contributor-tilgang før du starter.

> **Ny på Azure?**
> Begynn med din egen Azure-prøveversjon eller et abonnement med forbruksbasert betaling på https://aka.ms/azurefreetrial slik at du kan gjennomføre øvelsene fra start til slutt uten å måtte vente på godkjenninger på leiernivå.

## 🗺️ Kurskart: Rask navigering etter kapittel

Hvert kapittel har en egen README med læringsmål, hurtigstart og øvelser:

| Kapittel | Emne | Leksjoner | Varighet | Vanskelighetsgrad |
|---------|-------|---------|----------|------------|
| **[Kap. 1: Grunnlag](docs/chapter-01-foundation/README.md)** | Kom i gang | [AZD-grunnleggende](docs/chapter-01-foundation/azd-basics.md) &#124; [Installasjon](docs/chapter-01-foundation/installation.md) &#124; [Første prosjekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Kap. 2: AI-utvikling](docs/chapter-02-ai-development/README.md)** | AI-først-apper | [Foundry-integrering](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agenter](docs/chapter-02-ai-development/agents.md) &#124; [Modellutrulling](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 timer | ⭐⭐ |
| **[Kap. 3: Konfigurasjon](docs/chapter-03-configuration/README.md)** | Autentisering og sikkerhet | [Konfigurasjon](docs/chapter-03-configuration/configuration.md) &#124; [Autentisering og sikkerhet](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Kap. 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC og distribusjon | [Distribusjonsveiledning](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Klargjøring](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 timer | ⭐⭐⭐ |
| **[Kap. 5: Flere agenter](docs/chapter-05-multi-agent/README.md)** | AI-agentløsninger | [Detaljhandelsscenario](examples/retail-scenario.md) &#124; [Koordineringsmønstre](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 timer | ⭐⭐⭐⭐ |
| **[Kap. 6: Før distribusjon](docs/chapter-06-pre-deployment/README.md)** | Planlegging og validering | [Forhåndskontroller](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapasitetsplanlegging](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU-valg](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 time | ⭐⭐ |
| **[Kap. 7: Feilsøking](docs/chapter-07-troubleshooting/README.md)** | Feilsøk og rett | [Vanlige problemer](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Feilsøking](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-problemer](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 timer | ⭐⭐ |
| **[Kap. 8: Produksjon](docs/chapter-08-production/README.md)** | Bedriftsmønstre | [Produksjonspraksis](docs/chapter-08-production/production-ai-practices.md) | 2–3 timer | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktisk laboratorium | [Introduksjon](workshop/docs/instructions/0-Introduction.md) &#124; [Utvalg](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validering](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Dekomponering](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurasjon](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Tilpasning](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Nedrigging](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Oppsummering](workshop/docs/instructions/7-Wrap-up.md) | 3–4 timer | ⭐⭐ |

**Total kursvarighet:** ~10–14 timer | **Kompetanseutvikling:** Nybegynner → Klar for produksjon

---

## 📚 Læringskapitler

*Velg læringsløp ut fra erfaringsnivå og mål*

### 🚀 Kapittel 1: Grunnlag og hurtigstart
**Forutsetninger**: Azure-abonnement, grunnleggende kjennskap til kommandolinjen  
**Varighet**: 30–45 minutter  
**Vanskelighetsgrad**: ⭐

#### Dette lærer du
- Forstå det grunnleggende i Azure Developer CLI
- Installere AZD på plattformen din
- Gjennomføre din første vellykkede distribusjon

#### Læringsressurser
- **🎯 Start her**: [Hva er Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [AZD-grunnleggende](docs/chapter-01-foundation/azd-basics.md) - Kjernebegreper og terminologi
- **⚙️ Oppsett**: [Installasjon og oppsett](docs/chapter-01-foundation/installation.md) - Veiledninger for hver plattform
- **🛠️ Praktisk arbeid**: [Ditt første prosjekt](docs/chapter-01-foundation/first-project.md) - Trinnvis veiledning
- **📋 Hurtigreferanse**: [Kommandojukselapp](resources/cheat-sheet.md)

#### Praktiske øvelser
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Resultat av kapittelet**: Distribuer en enkel nettapplikasjon til Azure ved hjelp av AZD

**✅ Validering av måloppnåelse:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Tidsbruk:** 30–45 minutter  
**📈 Kompetansenivå etterpå:** Kan distribuere grunnleggende applikasjoner på egen hånd

---

### 🤖 Kapittel 2: AI-først-utvikling (Anbefales for AI-utviklere)
**Forutsetninger**: Kapittel 1 fullført  
**Varighet**: 1–2 timer  
**Vanskelighetsgrad**: ⭐⭐

#### Dette lærer du
- Integrering av Microsoft Foundry med AZD
- Distribuere AI-drevne applikasjoner
- Forstå konfigurasjoner av AI-tjenester

#### Læringsressurser
- **🎯 Start her**: [Integrering av Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-agenter**: [Veiledning for AI-agenter](docs/chapter-02-ai-development/agents.md) - Distribuer intelligente agenter med AZD
- **📖 Mønstre**: [Utrulling av AI-modeller](docs/chapter-02-ai-development/ai-model-deployment.md) - Distribuer og administrer AI-modeller
- **🛠️ Workshop**: [AI-workshoplaboratorium](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gjør AI-løsningene dine klare for AZD
- **🎥 Interaktiv veiledning**: [Workshopmateriell](workshop/README.md) - Nettleserbasert læring med MkDocs * DevContainer-miljø
- **📋 Maler**: [Microsoft Foundry-maler](#featured-microsoft-foundry-templates)
- **📝 Eksempler**: [Eksempler på AZD-distribusjon](examples/README.md)

#### Praktiske øvelser
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultat av kapittelet**: Distribuer og konfigurer en AI-drevet chatteapplikasjon med RAG-funksjoner

**✅ Validering av måloppnåelse:**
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

**📊 Tidsbruk:** 1–2 timer  
**📈 Kompetansenivå etterpå:** Kan distribuere AI-læringsapplikasjoner og identifisere ytterligere krav for produksjonsklargjøring
**💰 Kostnadsbevissthet:** Forstå $80-150/i månedlige utviklingskostnader, $300-3500/i månedlige produksjonskostnader

#### 💰 Kostnadshensyn ved AI-distribusjoner

**Utviklingsmiljø (Anslått $80-150/måned):**
- Microsoft Foundry-modeller (Betal etter forbruk): $0-50/måned (basert på tokenbruk)
- AI Search (Grunnleggende nivå): $75/måned
- Container Apps (Forbruksbasert): $0-20/måned
- Lagring (Standard): $1-5/måned

**Produksjonsmiljø (Anslått $300-3,500+/måned):**
- Microsoft Foundry-modeller (PTU for jevn ytelse): $3,000+/måned ELLER betal etter forbruk ved høyt volum
- AI Search (Standardnivå): $250/måned
- Container Apps (Dedikert): $50-100/måned
- Application Insights: $5-50/måned
- Lagring (Premium): $10-50/måned

**💡 Tips for kostnadsoptimalisering:**
- Sjekk priser for modellinferens og kreditter som gjelder for kontoen din; Azure OpenAI inkluderer ikke en universell gratis månedskvote på 50 000 token
- Kjør `azd down` for å slette ressurser når de ikke lenger trengs, etter at du har gjennomgått det valgte miljøet
- Start med forbruksbasert fakturering, og oppgrader til PTU bare for produksjon
- Bruk `azd provision --preview` for å undersøke den planlagte infrastrukturen, og beregn deretter prisen på de resulterende ressursene med Azure-priskalkulatoren
- Aktiver automatisk skalering: betal bare for faktisk bruk

**Kostnadsovervåking:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapittel 3: Konfigurasjon og autentisering
**Forutsetninger**: Kapittel 1 fullført  
**Varighet**: 45–60 minutter  
**Vanskelighetsgrad**: ⭐⭐

#### Dette lærer du
- Konfigurering og administrasjon av miljøer
- Anbefalte fremgangsmåter for autentisering og sikkerhet
- Navngiving og organisering av ressurser

#### Læringsressurser
- **📖 Konfigurasjon**: [Konfigurasjonsveiledning](docs/chapter-03-configuration/configuration.md) - Oppsett av miljø
- **🔐 Sikkerhet**: [Autentiseringsmønstre og administrert identitet](docs/chapter-03-configuration/authsecurity.md) - Autentiseringsmønstre
- **📝 Eksempler**: [Eksempel på databaseapp](examples/database-app/README.md) - AZD-databaseeksempler

#### Praktiske øvelser
- Konfigurer flere miljøer (utvikling, test, produksjon)
- Konfigurer autentisering med administrert identitet
- Implementer miljøspesifikke konfigurasjoner

**💡 Resultat av kapittelet**: Administrer flere miljøer med riktig autentisering og sikkerhet

---

### 🏗️ Kapittel 4: Infrastruktur som kode og distribusjon
**Forutsetninger**: Kapittel 1–3 fullført  
**Varighet**: 1–1,5 timer  
**Vanskelighetsgrad**: ⭐⭐⭐

#### Dette lærer du
- Avanserte distribusjonsmønstre
- Infrastruktur som kode med Bicep
- Strategier for klargjøring av ressurser

#### Læringsressurser
- **📖 Distribusjon**: [Distribusjonsveiledning](docs/chapter-04-infrastructure/deployment-guide.md) - Komplette arbeidsflyter
- **🏗️ Klargjøring**: [Klargjøring av ressurser](docs/chapter-04-infrastructure/provisioning.md) - Administrasjon av Azure-ressurser
- **📝 Eksempler**: [Eksempel på Container App](../../examples/container-app) - Containerbaserte distribusjoner

#### Praktiske øvelser
- Opprett egendefinerte Bicep-maler
- Distribuer applikasjoner med flere tjenester
- Implementer strategier for blågrønn distribusjon

**💡 Resultat av kapittelet**: Distribuer komplekse applikasjoner med flere tjenester ved hjelp av egendefinerte infrastrukturmaler

---

### 🎯 Kapittel 5: AI-løsninger med flere agenter (Avansert)
**Forutsetninger**: Kapittel 1–2 fullført  
**Varighet**: 2–3 timer  
**Vanskelighetsgrad**: ⭐⭐⭐⭐

#### Dette lærer du
- Arkitekturmønstre for flere agenter
- Orkestrering og koordinering av agenter
- AI-distribusjoner som er klare for produksjon

#### Læringsressurser
- **🤖 Utvalgt design**: [Retail Multi-Agent Solution](examples/retail-scenario.md) - Arkitekturplan, ikke en komplett applikasjon
- **🛠️ ARM-maler**: [ARM-malpakke](../../examples/retail-multiagent-arm-template) - Infrastrukturskjelett; gjennomgå forutsetninger og manglende applikasjonskomponenter
- **📖 Arkitektur**: [Koordineringsmønstre for flere agenter](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mønstre

#### Praktiske øvelser
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultat av kapittelet**: Forstå design av systemer med flere agenter, og identifiser implementerings-, validerings- og driftsarbeidet som kreves utover et infrastrukturskjelett

---

### 🔍 Kapittel 6: Validering og planlegging før distribusjon
**Forutsetninger**: Kapittel 4 fullført  
**Varighet**: 1 time  
**Kompleksitet**: ⭐⭐

#### Dette lærer du
- Kapasitetsplanlegging og ressursvalidering
- Strategier for valg av SKU
- Kontroller før distribusjon og automatisering

#### Læringsressurser
- **📊 Planlegging**: [Kapasitetsplanlegging](docs/chapter-06-pre-deployment/capacity-planning.md) - Ressursvalidering
- **💰 Valg**: [Valg av SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Kostnadseffektive valg
- **✅ Validering**: [Kontroller før distribusjon](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatiserte skript

#### Praktiske øvelser
- Kjør skript for kapasitetsvalidering
- Optimaliser SKU-valg med tanke på kostnader
- Implementer automatiserte kontroller før distribusjon

**💡 Resultat av kapittelet**: Valider og optimaliser distribusjoner før de kjøres

---

### 🚨 Kapittel 7: Feilsøking og feilsøking
**Forutsetninger**: Et valgfritt distribusjonskapittel fullført  
**Varighet**: 1–1,5 timer  
**Kompleksitet**: ⭐⭐

#### Dette lærer du
- Systematiske feilsøkingsmetoder
- Vanlige problemer og løsninger
- Feilsøking for kunstig intelligens

#### Læringsressurser
- **🔧 Vanlige problemer**: [Vanlige problemer](docs/chapter-07-troubleshooting/common-issues.md) - Vanlige spørsmål og løsninger
- **🕵️ Feilsøking**: [Feilsøkingsveiledning](docs/chapter-07-troubleshooting/debugging.md) - Trinnvise strategier
- **🤖 KI-problemer**: [Feilsøking for KI-spesifikke problemer](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemer med KI-tjenester

#### Praktiske øvelser
- Diagnostiser distribusjonsfeil
- Løs problemer med autentisering
- Feilsøk tilkobling til KI-tjenester

**💡 Resultat av kapittelet**: Diagnostiser og løs vanlige distribusjonsproblemer på egen hånd

---

### 🏢 Kapittel 8: Mønstre for produksjon og virksomheter
**Forutsetninger**: Kapittel 1–4 fullført  
**Varighet**: 2–3 timer  
**Kompleksitet**: ⭐⭐⭐⭐

#### Dette lærer du
- Strategier for produksjonsdistribusjon
- Sikkerhetsmønstre for virksomheter
- Overvåking og kostnadsoptimalisering

#### Læringsressurser
- **🏭 Produksjon**: [Anbefalte fremgangsmåter for KI i produksjon](docs/chapter-08-production/production-ai-practices.md) - Mønstre for virksomheter
- **📝 Eksempler**: [Eksempel på mikrotjenester](../../examples/microservices) - Komplekse arkitekturer
- **📊 Overvåking**: [Integrering med Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Overvåking

#### Praktiske øvelser
- Implementer sikkerhetsmønstre for virksomheter
- Konfigurer omfattende overvåking
- Distribuer til produksjon med riktig styring

**💡 Resultat av kapittelet**: Distribuer applikasjoner som er klare for virksomhetsbruk, med full produksjonsfunksjonalitet

---

## 🎓 Workshopoversikt: Praktisk læring

> **⚠️ WORKSHOPSTATUS: Under utvikling**  
> Workshopmateriellet utvikles og forbedres for tiden. Kjernemodulene fungerer, men enkelte avanserte deler er ufullstendige. Vi jobber aktivt med å ferdigstille alt innholdet. [Følg fremdriften →](workshop/README.md)

### Interaktive workshopressurser
**Omfattende praktisk læring med nettleserbaserte verktøy og veiledede øvelser**

Workshopressursene våre gir en strukturert, interaktiv læringsopplevelse som utfyller den kapittelbaserte læreplanen ovenfor. Workshopen er utviklet både for læring i eget tempo og instruktørledede økter.

#### 🛠️ Workshopfunksjoner
- **Nettleserbasert grensesnitt**: Komplett MkDocs-basert workshop med søke-, kopierings- og temafunksjoner
- **Integrering med GitHub Codespaces**: Konfigurer et utviklingsmiljø med ett klikk
- **Strukturert læringsløp**: Veiledede øvelser i 8 moduler (3–4 timer totalt)
- **Trinnvis metodikk**: Introduksjon → Valg → Validering → Nedbryting → Konfigurering → Tilpasning → Fjerning → Oppsummering
- **Interaktivt DevContainer-miljø**: Forhåndskonfigurerte verktøy og avhengigheter

#### 📚 Workshopens modulstruktur
Workshopen følger en **trinnvis metodikk med 8 moduler** som tar deg fra utforsking til mestring av distribusjon:

| Modul | Emne | Dette skal du gjøre | Varighet |
|--------|-------|----------------|----------|
| **0. Introduksjon** | Workshopoversikt | Forstå læringsmål, forutsetninger og workshopstruktur | 15 min |
| **1. Valg** | Utforsking av maler | Utforsk AZD-maler og velg riktig KI-mal for ditt scenario | 20 min |
| **2. Validering** | Distribuer og bekreft | Distribuer malen med `azd up` og bekreft at infrastrukturen fungerer | 30 min |
| **3. Nedbryting** | Forstå strukturen | Bruk GitHub Copilot til å utforske malarkitektur, Bicep-filer og kodeorganisering | 30 min |
| **4. Konfigurering** | Grundig gjennomgang av azure.yaml | Bli ekspert på `azure.yaml` konfigurering, livssykluskroker og miljøvariabler | 30 min |
| **5. Tilpasning** | Gjør den til din egen | Aktiver KI-søk, sporing og evaluering, og tilpass til ditt scenario | 45 min |
| **6. Fjerning** | Rydd opp | Fjern ressurser på en trygg måte med `azd down --purge` | 15 min |
| **7. Oppsummering** | Neste steg | Gå gjennom hva du har oppnådd og de viktigste konseptene, og fortsett læringsreisen | 15 min |

**Workshopforløp:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Kom i gang med workshopen
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Læringsutbytte fra workshopen
Når workshopen er fullført, vil deltakerne kunne:
- **Distribuere KI-applikasjoner for produksjon**: Bruke AZD med Microsoft Foundry-tjenester
- **Mestre arkitekturer med flere agenter**: Implementere koordinerte KI-agentløsninger
- **Implementere anbefalte sikkerhetsrutiner**: Konfigurere autentisering og tilgangskontroll
- **Optimalisere for skalering**: Utforme kostnadseffektive distribusjoner med høy ytelse
- **Feilsøke distribusjoner**: Løse vanlige problemer på egen hånd

#### 📖 Workshopressurser
- **🎥 Interaktiv veiledning**: [Workshopmateriell](workshop/README.md) - Nettleserbasert læringsmiljø
- **📋 Instruksjoner modul for modul**:
  - [0. Introduksjon](workshop/docs/instructions/0-Introduction.md) - Workshopoversikt og mål
  - [1. Valg](workshop/docs/instructions/1-Select-AI-Template.md) - Finn og velg KI-maler
  - [2. Validering](workshop/docs/instructions/2-Validate-AI-Template.md) - Distribuer og bekreft maler
  - [3. Nedbryting](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Utforsk malarkitekturen
  - [4. Konfigurering](workshop/docs/instructions/4-Configure-AI-Template.md) - Bli ekspert på azure.yaml
  - [5. Tilpasning](workshop/docs/instructions/5-Customize-AI-Template.md) - Tilpass til ditt scenario
  - [6. Fjerning](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Rydd opp i ressurser
  - [7. Oppsummering](workshop/docs/instructions/7-Wrap-up.md) - Gjennomgang og neste steg
- **🛠️ KI-workshoplaboratorium**: [KI-workshoplaboratorium](docs/chapter-02-ai-development/ai-workshop-lab.md) - Øvelser med fokus på KI
- **💡 Hurtigstart**: [Oppsettsveiledning for workshopen](workshop/README.md#browser-based-guide) - Konfigurering av miljøet

**Passer perfekt for**: Bedriftsopplæring, universitetskurs, læring i eget tempo og utvikleropplæringsprogrammer.

---

## 📖 Dypdykk: AZD-funksjoner

Utover det grunnleggende tilbyr AZD kraftige funksjoner for produksjonsdistribusjoner:

- **Malerbaserte distribusjoner** - Bruk ferdigbygde maler for vanlige applikasjonsmønstre
- **Infrastruktur som kode** - Administrer Azure-ressurser med Bicep eller Terraform  
- **Integrerte arbeidsflyter** - Klargjør, distribuer og overvåk applikasjoner sømløst
- **Utviklervennlig** - Optimalisert for utviklerproduktivitet og brukeropplevelse

### **AZD + Microsoft Foundry: Perfekt for KI-distribusjoner**

**Hvorfor bruke AZD for KI-løsninger?** AZD håndterer de største utfordringene KI-utviklere står overfor:

- **Maler klargjort for KI** - Forhåndskonfigurerte maler for Microsoft Foundry Models, Azure AI Services og arbeidsbelastninger for maskinlæring
- **Sikre KI-distribusjoner** - Innebygde sikkerhetsmønstre for KI-tjenester, API-nøkler og modellendepunkter  
- **KI-mønstre for produksjon** - Anbefalte fremgangsmåter for skalerbare og kostnadseffektive KI-applikasjonsdistribusjoner
- **KI-arbeidsflyter fra start til slutt** - Fra modellutvikling til produksjonsdistribusjon med riktig overvåking
- **Kostnadsoptimalisering** - Smart ressursallokering og skaleringsstrategier for KI-arbeidsbelastninger
- **Integrering med Microsoft Foundry** - Sømløs tilkobling til modellkatalogen og endepunktene i Microsoft Foundry

---

## 🎯 Bibliotek med maler og eksempler

### Utvalgt: Microsoft Foundry-maler
**Start her hvis du distribuerer KI-applikasjoner!**

> **Merk:** Disse malene viser ulike KI-mønstre. Noen er eksterne Azure Samples, andre er lokale implementeringer.

| Mal | Kapittel | Kompleksitet | Tjenester | Type |
|----------|---------|------------|----------|------|
| [**Kom i gang med KI-chat**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapittel 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Ekstern |
| [**Kom i gang med KI-agenter**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapittel 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Ekstern |
| [**Azure Search + OpenAI-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapittel 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (standard) + Storage | Ekstern |
| [**Hurtigstart for OpenAI-chatapp**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapittel 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Ekstern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapittel 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Ekstern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapittel 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Ekstern |
| [**Retail Multi-Agent Solution**](examples/retail-scenario.md) | Kapittel 5 | ⭐⭐⭐⭐ | Foreslått arkitektur og infrastrukturskjelett; applikasjonen må implementeres | **Lokal plan** |

### Utvalgt: Komplette læringsscenarioer
**Applikasjonsmaler klare for produksjon, knyttet til læringskapitlene**

| Mal | Læringskapittel | Kompleksitet | Viktig læringspunkt |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapittel 2 | ⭐ | Grunnleggende mønstre for KI-distribusjon |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapittel 2 | ⭐⭐ | RAG-implementering med Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapittel 2 | ⭐⭐ | Agentbasert chat og evalueringstester som er spesifikke for eksemplet |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapittel 5 | ⭐⭐⭐ | Agentrammeverk og funksjonskall |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapittel 8 | ⭐⭐⭐ | KI-orkestrering for virksomheter |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapittel 5 | ⭐⭐⭐⭐ | Arkitektur med flere agenter, med kunde- og lageragenter |

### Læring gjennom eksempeltype

> **📌 Lokale kontra eksterne eksempler:**  
> **Lokale eksempler** (i dette repoet) = Se README-filen for eksemplet for å kontrollere implementeringsstatus og forutsetninger
> **Eksterne eksempler** (Azure Samples) = Klon fra de tilknyttede repositoriene

#### Lokale eksempler (Klar til bruk)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Arkitekturplan med et ARM-infrastrukturskjelett
  - Foreslåtte roller for kunde- og lageragenter
  - Overvåking, evaluering og applikasjonskode må implementeres og verifiseres
  - Det å klargjøre ressurser alene gir ikke en fungerende detaljhandelsapplikasjon

#### Lokale eksempler – containerapplikasjoner (Kapittel 2–5)
**Omfattende eksempler på containerdistribusjon i dette repositoriet:**
- [**Eksempler på Container App**](examples/container-app/README.md) - Komplett veiledning i containerbaserte distribusjoner
  - [Enkel Flask-API](../../examples/container-app/simple-flask-api) - Grunnleggende REST-API med skalering til null
  - [Mikrotjenestearkitektur](../../examples/container-app/microservices) - Læringseksempel med to tjenester; produksjonsklargjøring krever ekstra arbeid
  - Mønstre for hurtigstart, produksjon og avansert distribusjon
  - Veiledning om overvåking, sikkerhet og kostnadsoptimalisering

#### Eksterne eksempler – enkle applikasjoner (Kapittel 1–2)
**Klon disse Azure Samples-repositoriene for å komme i gang:**
- [Enkel webapp – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Grunnleggende distribusjonsmønstre
- [Statisk nettsted – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Distribusjon av statisk innhold
- [Container-app – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API-distribusjon

#### Eksterne eksempler – databaseintegrering (Kapittel 3–4)  
- [Databaseapp – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Mønstre for databasetilkobling
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Arbeidsflyt for serverløse data

#### Eksterne eksempler – avanserte mønstre (Kapittel 4–8)
- [Java-mikrotjenester](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arkitekturer med flere tjenester
- [Container Apps-jobber](https://github.com/Azure-Samples/container-apps-jobs) - Bakgrunnsbehandling  
- [ML-pipeline for virksomheter](https://github.com/Azure/mlops-v2) - Referansemønstre for MLOps; ikke en AZD-mal som kan brukes direkte

### Eksterne malsamlinger
- [**Offisielt AZD-malgalleri**](https://azure.github.io/awesome-azd/) - Kuratert samling av offisielle maler og fellesskapsmaler
- [**Azure Developer CLI-maler**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Malldokumentasjon i Microsoft Learn
- [**Eksempelkatalog**](examples/README.md) - Lokale læringseksempler med detaljerte forklaringer

---

## 📚 Læringsressurser og referanser

### Hurtigreferanser
- [**Kommandofuskeark**](resources/cheat-sheet.md) - Viktige azd-kommandoer organisert etter kapittel
- [**Ordliste**](resources/glossary.md) - Azure- og azd-terminologi  
- [**Vanlige spørsmål**](resources/faq.md) - Vanlige spørsmål organisert etter læringskapittel
- [**Studieveiledning**](resources/study-guide.md) - Omfattende øvingsoppgaver

### Praktiske verksteder
- [**Verksted for AI-laboratoriet**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gjør AI-løsningene dine klare for AZD-distribusjon (2–3 timer)
- [**Interaktivt verksted**](workshop/README.md) - Veiledede øvelser i 8 moduler med MkDocs og GitHub Codespaces
  - Følger: Introduksjon → Valg → Validering → Nedbryting → Konfigurasjon → Tilpasning → Avvikling → Oppsummering

### Eksterne læringsressurser
- [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-priskalkulator](https://azure.microsoft.com/pricing/calculator/)
- [Azure-status](https://status.azure.com/)

### AI-agentferdigheter for redigeringsprogrammet ditt
- [**Microsoft Azure-ferdigheter på skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 åpne agentferdigheter for Azure AI, Foundry, distribusjon, diagnostikk, kostnadsoptimalisering og mer. Installer dem i GitHub Copilot, Cursor, Claude Code eller en hvilken som helst støttet agent:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Hurtigveiledning for feilsøking

**Vanlige problemer nybegynnere støter på, og umiddelbare løsninger:**

<details>
<summary><strong>❌ «azd: command not found»</strong></summary>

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
<summary><strong>❌ «No subscription found» eller «Subscription not set»</strong></summary>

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
<summary><strong>❌ «InsufficientQuota» eller «Quota exceeded»</strong></summary>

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
<summary><strong>❌ «azd up» mislykkes halvveis</strong></summary>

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
<summary><strong>❌ «Authentication failed» eller «Token expired»</strong></summary>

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
<summary><strong>❌ «Resource already exists» eller navnekonflikter</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Maldistribusjonen tar for lang tid</strong></summary>

**Vanlige ventetider:**
- Enkel nettapp: 5–10 minutter
- App med database: 10–15 minutter
- AI-applikasjoner: 15–25 minutter (Klargjøring av OpenAI tar lang tid)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ «Permission denied» eller «Forbidden»</strong></summary>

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
<summary><strong>❌ Finner ikke URL-en til den distribuerte applikasjonen</strong></summary>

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

### 📚 Fullstendige feilsøkingsressurser

- **Veiledning for vanlige problemer:** [Detaljerte løsninger](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-spesifikke problemer:** [Feilsøking for AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Feilsøkingsveiledning:** [Trinnvis feilsøking](docs/chapter-07-troubleshooting/debugging.md)
- **Få hjelp:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Fullføring av kurset og sertifisering

### Fremdriftssporing
Følg læringsfremdriften din gjennom hvert kapittel:

- [ ] **Kapittel 1**: Grunnlag og hurtigstart ✅
- [ ] **Kapittel 2**: AI-først-utvikling ✅  
- [ ] **Kapittel 3**: Konfigurasjon og autentisering ✅
- [ ] **Kapittel 4**: Infrastruktur som kode og distribusjon ✅
- [ ] **Kapittel 5**: AI-løsninger med flere agenter ✅
- [ ] **Kapittel 6**: Validering og planlegging før distribusjon ✅
- [ ] **Kapittel 7**: Feilsøking og avlusning ✅
- [ ] **Kapittel 8**: Mønstre for produksjon og virksomheter ✅

### Kontroll av læringsutbytte
Når du har fullført hvert kapittel, kan du kontrollere kunnskapen din ved å:
1. **Praktisk øvelse**: Gjennomføre kapittelets praktiske distribusjon
2. **Kunnskapstest**: Gå gjennom delen med vanlige spørsmål for kapittelet ditt
3. **Diskusjon i fellesskapet**: Del erfaringene dine i Azure Discord
4. **Neste kapittel**: Gå videre til neste vanskelighetsnivå

### Fordeler ved å fullføre kurset
Når du har fullført alle kapitlene, vil du ha:
- **Produksjonserfaring**: Distribuert ekte AI-applikasjoner til Azure
- **Profesjonelle ferdigheter**: Distribusjonsferdigheter klare for virksomheter  
- **Anerkjennelse i fellesskapet**: Aktivt medlem av Azure-utviklerfellesskapet
- **Karriereutvikling**: Etterspurt kompetanse innen AZD og AI-distribusjon

---

## 🤝 Fellesskap og støtte

### Få hjelp og støtte
- **Tekniske problemer**: [Rapporter feil og be om funksjoner](https://github.com/microsoft/azd-for-beginners/issues)
- **Spørsmål om læring**: [Microsoft Azure Discord-fellesskapet](https://discord.gg/microsoft-azure) og [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-spesifikk hjelp**: Bli med i [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentasjon**: [Offisiell dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Innsikt fra fellesskapet i Microsoft Foundry Discord

**Temaer fellesskapet diskuterer:**
- Distribusjoner med flere tjenester, håndtering av legitimasjon og klargjøring for produksjon
- AI-spesifikke maler, feilsøkingsveiledninger og anbefalte fremgangsmåter

**Bli med i fellesskapet vårt for å:**
- Dele AZD- og AI-erfaringene dine og få hjelp
- Få tidlig tilgang til forhåndsversjoner av nye AI-maler
- Bidra til anbefalte fremgangsmåter for AI-distribusjon
- Påvirke den framtidige utviklingen av AI- og AZD-funksjoner

### Bidra til kurset
Vi tar gjerne imot bidrag! Les gjerne [veiledningen for bidragsytere](CONTRIBUTING.md) for mer informasjon om:
- **Forbedringer av innhold**: Forbedre eksisterende kapitler og eksempler
- **Nye eksempler**: Legg til virkelige scenarioer og maler  
- **Oversettelse**: Bidra til å vedlikeholde støtte for flere språk
- **Feilrapporter**: Forbedre nøyaktighet og tydelighet
- **Standarder for fellesskapet**: Følg retningslinjene våre for et inkluderende fellesskap

---

## 📄 Kursinformasjon

### Lisens
Dette prosjektet er lisensiert under MIT-lisensen – se [LICENSE](../../LICENSE) filen for mer informasjon.

### Relaterte læringsressurser fra Microsoft

Teamet vårt lager også andre omfattende læringskurs:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for nybegynnere](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for nybegynnere](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for nybegynnere](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD for nybegynnere](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for nybegynnere](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for nybegynnere](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter for nybegynnere](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serien
[![Generativ AI for nybegynnere](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grunnleggende læring
[![Maskinlæring for nybegynnere](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavitenskap for nybegynnere](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for nybegynnere](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersikkerhet for nybegynnere](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webutvikling for nybegynnere](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for nybegynnere](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-utvikling for nybegynnere](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot for AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyret](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursnavigasjon

**🚀 Klar til å begynne å lære?**

**Nybegynnere**: Start med [Kapittel 1: Grunnlag og hurtigstart](#-chapter-1-foundation--quick-start)  
**AI-utviklere**: Gå til [Kapittel 2: AI-først-utvikling](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Erfarne utviklere**: Begynn med [Kapittel 3: Konfigurasjon og autentisering](#️-chapter-3-configuration--authentication)

**Neste steg**: [Begynn på kapittel 1 – AZD-grunnleggende](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->