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
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Tradisjonell, Hongkong)](../zh-HK/README.md) | [Kinesisk (Tradisjonell, Macao)](../zh-MO/README.md) | [Kinesisk (Tradisjonell, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tsjekkisk](../cs/README.md) | [Dansk](../da/README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Gresk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malayisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](./README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasil)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumensk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrekker å klone lokalt?**
>
> Dette repositoriet inneholder oversettelser til over 50 språk, noe som øker nedlastingsstørrelsen betydelig. Hvis du vil klone uten oversettelsene, bruker du sparse checkout:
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

## 🆕 Nyheter i azd i dag

> **Valideringsgrunnlag for eksempler (2026-12-10):** Den nyeste stabile kjerneversjonen er
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Denne versjonen endrer miljøsubstitusjon slik at anførselstegn og omvendte skråstreker bevares,
> og linjeskift i Bicep/Terraform-parametere. Eksisterende pipelines bør kjøres på nytt
> `azd pipeline config` og de genererte endringene gjennomgås. Den nye
> `azd infra generate` støtten for utvidelsesleverandører er fortsatt **i forhåndsvisning**.
> Se [valideringsloggen for eksemplene](examples/VALIDATION.md) for å finne ut hva som faktisk
> er kontrollert; en gjennomgang av en versjon er ikke et bevis på vellykket distribusjon til skyen.

### Hva desemberkontrollene av eksemplene betyr for læringen din

Begynn med [de fire lokale applikasjonseksemplene](examples/README.md), som har
datert dokumentasjon på verifisering mot Azure. Kall for lagerbeholdning i detaljhandel og embedding-kall
ble også godkjent, men den komplette distribusjonen av detaljhandelsløsningen i flere regioner er fortsatt blokkert;
beholderne er plassholdere, ikke en fungerende applikasjon med flere agenter.

Hele Bookworm- [dev-container-imaget](docs/chapter-01-foundation/dev-containers.md)
bygges. Standardoppsettet etter opprettelse støtte på TLS-feil fra offentlig PyPI på valideringsnettverket;
et eksplisitt speil med verifisert sertifikat fullførte oppsettet. Blant ti låste
eksterne repositorier ble 11 av 20 kontroller for komponentbygging/fullført, mens ni
fortsatt er blokkert. Disse resultatene sertifiserer ikke eksterne Azure-distribusjoner.
Bruk [studieveiledningen](resources/study-guide.md) for et øvingsløp og
[valideringsloggen](examples/VALIDATION.md) for nøyaktig dokumentasjon og begrensninger.

> 📌 **Oppdatering om Foundry GA (2026-11-09):** Pakken **`microsoft.foundry` 1.0 er nå generelt tilgjengelig**, kunngjorde [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Bruk **`azd >= 1.37.0`** og installer den med `azd ext install microsoft.foundry`. Følg [gjennomgangen av vertsagenten](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) for oppsett, lokal testing og distribusjon. Denne oppdateringen er basert på publisert veiledning, ikke en aktiv Azure-distribusjon; at pakken er GA betyr ikke at alle valgfrie funksjoner, utvidelser eller SDK-er er generelt tilgjengelige.

Azure Developer CLI støtter mange applikasjonstyper, blant annet nettapper, API-er og AI-agenter, via støttede verter, maler og utvidelser.

Dette betyr følgende for deg:

- **En GA-pakke for Foundry-utvikling.** `microsoft.foundry` installerer sju kjerneutvidelser, blant annet for agenter, prosjekter og Agent Inspector. Agentkode og distribusjonsinnstillinger holdes samlet i `azure.yaml`.
- **Test lokalt, og distribuer deretter koden.** Bruk `azd ai agent init --deploy-mode code`, `azd provision`, og `azd ai agent run` til å undersøke lokale forespørsler og svar. Bruk deretter `azd deploy` for et eksternt bygg i Foundry, uten å bygge en container lokalt.
- **Mål kvalitet separat.** Installer **`azure.ai.evaluations`** for `azd ai eval generate`, `init`, og `run start`; den er ikke inkludert i pakken. Oppbevar gjennomgåtte datasett og vurderingskriterier sammen med koden. Eldre prosjekter bør følge [veiledningen for migrering av evaluering og optimalisering](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Gjenbruk konfigurasjonen i CI/CD.** Etter en vellykket `azd up`konfigurerer du en pipeline med `azd pipeline config`. Installer pakken på kjøreagenten og behold de genererte innstillingene for autentisering og miljø.
- **Enklere grunnleggende funksjoner i hverdagen.** Nyere versjoner har gjort `azd init` idempotent (trygt å kjøre på nytt), gjort at `azd auth login` utdaterte tokener fjernes automatisk, og lagt til en hjelpsom `azd tool` førstegangsveiviser for oppsett.
- **Kjernearbeidsflyten er uendret.** Enten du distribuerer en gjøremålsapp, en mikrotjeneste eller en AI-løsning med flere agenter, er kommandoene de samme.

> **Merknad for Aspire-brukere:** Microsoft omtaler nå produktet ganske enkelt som **Aspire** (tidligere «.NET Aspire»). Støtten for Aspire i azd er uendret – bare navnet er oppdatert.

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

Malen inneholder applikasjonen og infrastrukturkonfigurasjonen. En vellykket distribusjon krever fortsatt støttede tjenester/modeller, tilstrekkelig kvote og tillatelser, riktige inndata og verifisering av den distribuerte applikasjonen. `azd up` gjør ikke automatisk en mal sikker, forskriftsmessig eller produksjonsklar.

---

## ❓ Azure Developer CLI vs. Azure CLI: Hva er forskjellen?

Dette er det vanligste spørsmålet nybegynnere stiller. Her er det enkle svaret:

| Funksjon | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Formål** | Administrere individuelle Azure-ressurser | Distribuere komplette applikasjoner |
| **Tankegang** | Fokus på infrastruktur | Fokus på applikasjoner |
| **Eksempel** | `az webapp create --name myapp...` | `azd up` |
| **Læringskurve** | Du må kjenne Azure-tjenester | Du trenger bare å kjenne appen din |
| **Best egnet for** | DevOps, infrastruktur | Utviklere, prototyping |

### En enkel sammenligning

- **Azure CLI** er som å ha alle verktøyene for å bygge et hus – hammere, sager og spiker. Du kan bygge hva som helst, men du må kunne byggearbeid.
- **Azure Developer CLI** er som å leie inn en entreprenør – du beskriver hva du vil ha, og entreprenøren tar seg av byggingen.

### Når bør du bruke hver av dem?

| Scenario | Bruk dette |
|----------|----------|
| «Jeg vil distribuere nettappen min raskt» | `azd up` |
| «Jeg trenger bare å opprette en lagringskonto» | `az storage account create` |
| «Jeg bygger en komplett AI-applikasjon» | `azd init --template azure-search-openai-demo` |
| «Jeg må feilsøke en bestemt Azure-ressurs» | `az resource show` |
| «Jeg vil distribuere til produksjonsmiljøet jeg har konfigurert» | Gå gjennom konfigurasjon, tilgang, kostnader og driftsmessige krav før `azd up --environment production` |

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

Ikke begynn fra grunnen av! **Awesome AZD** er fellesskapets samling av ferdige maler som kan distribueres:

| Ressurs | Beskrivelse |
|----------|-------------|
| 🔗 [**Awesome AZD-galleri**](https://azure.github.io/awesome-azd/) | Bla gjennom over 200 maler med distribusjon med ett klikk |
| 🔗 [**Send inn en mal**](https://github.com/Azure/awesome-azd/issues) | Bidra med din egen mal til fellesskapet |
| 🔗 [**GitHub-repositorium**](https://github.com/Azure/awesome-azd) | Gi prosjektet en stjerne og utforsk kildekoden |

### Populære AI-maler fra Awesome AZD

Velg én mal i sin egen tomme katalog; kommandoene nedenfor er alternativer. Avsluttende `.` oppretter denne katalogen.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Kom i gang på tre trinn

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

Hvis du er usikker på hvilken du trenger, følger du hele oppsettet i [Installasjon og oppsett](docs/chapter-01-foundation/installation.md#authentication-setup).

### Trinn 3: Distribuer den første appen din

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 med `"status": "healthy"`. En melding om at distribusjonen er fullført
alene er ikke bevis på at programmet fungerer. Den eldre `todo-nodejs-mongo`
malen er arkivert; bruk det vedlikeholdte lokale eksempelet for denne hurtigstarten.

### Rydd opp (Ikke glem!)

```bash
# Review the resources before confirming their removal
azd down
```

Kjør oppryddingen fra den valgte eksempel-katalogen, og kontroller det nøyaktige miljøet
og den nøyaktige ressursgruppen før du bekrefter. Kontroller at ressursene er fjernet i Azure. En forespørsel om
sletting betyr ikke at slettingen er fullført. Gjenbrukte Foundry-ressurser og ARM-distribusjoner for detaljhandel
krever sin egen [gjennomgang av oppryddingen](examples/README.md#cleanup).
Hold legitimasjon, private konto/ressursidentifikatorer og miljøutskrifter
utenfor innsendte commits, saker og pull-forespørsler.

---

## 📚 Slik bruker du dette kurset

Dette kurset er utformet for **trinnvis læring** – start der du føler deg komfortabel, og jobb deg videre:

| Erfaringen din | Start her |
|-----------------|------------|
| **Helt ny til Azure** | [Kapittel 1: Grunnleggende](#-chapter-1-foundation--quick-start) |
| **Kjenner Azure, ny til AZD** | [Kapittel 1: Grunnleggende](#-chapter-1-foundation--quick-start) |
| **Vil distribuere AI-apper** | [Kapittel 2: AI-først-utvikling](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Vil ha praktisk øvelse** | [🎓 Interaktiv workshop](workshop/README.md) – veiledet lab på 3–4 timer |
| **Trenger mønstre for produksjon** | [Kapittel 8: Produksjon og virksomheter](#-chapter-8-production--enterprise-patterns) |

### Raskt oppsett

1. **Fork dette repositoriet**: [![GitHub-forker](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klone det**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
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

Bli ekspert på Azure Developer CLI (azd) gjennom strukturerte kapitler som er utformet for trinnvis læring. **Særlig fokus på distribusjon av AI-applikasjoner med integrering av Microsoft Foundry.**

### Derfor er dette kurset viktig for moderne utviklere

Utviklere som distribuerer AI-arbeidsbelastninger, trenger ofte veiledning om:
- Komplekse AI-arkitekturer med flere tjenester
- Beste praksis for AI-distribusjon i produksjon  
- Integrering og konfigurering av Azure AI-tjenester
- Kostnadsoptimalisering for AI-arbeidsbelastninger
- Feilsøking av distribusjonsproblemer som er spesifikke for AI

### Læringsmål

Når du har fullført dette strukturerte kurset, kan du:
- **Mestre AZD-grunnleggende**: Kjernebegreper, installasjon og konfigurering
- **Distribuere AI-applikasjoner**: Bruke AZD med Microsoft Foundry-tjenester
- **Implementere infrastruktur som kode**: Administrere Azure-ressurser med Bicep-maler
- **Feilsøke distribusjoner**: Løse vanlige problemer og feilsøke feil
- **Optimalisere for produksjon**: Sikkerhet, skalering, overvåking og kostnadsstyring
- **Bygge løsninger med flere agenter**: Distribuere komplekse AI-arkitekturer

## Før du begynner: kontoer, tilgang og forutsetninger

Før du begynner på kapittel 1, må du sørge for at følgende er på plass. Installasjonstrinnene senere i denne veiledningen forutsetter at dette grunnleggende allerede er ordnet.

- **Et Azure-abonnement**: Du kan bruke et eksisterende arbeidsabonnement eller din egen konto, eller opprette en [gratis prøveversjon](https://aka.ms/azurefreetrial) for å komme i gang.
- **Tillatelse til å opprette Azure-ressurser**: For de fleste øvelsene bør du minst ha **Contributor** tilgang til mål-abonnementet eller ressursgruppen. Enkelte kapitler kan også forutsette at du kan opprette ressursgrupper, administrerte identiteter og RBAC-tildelinger.
- [**En GitHub-konto**](https://github.com): Den er nyttig når du skal forke repositoriet, holde oversikt over egne endringer og bruke GitHub Codespaces til workshopen.
- **Forutsetninger for malenes kjøremiljø**: Noen maler krever lokale verktøy som Node.js, Python, Java eller Docker. Kjør oppsettsvalidatoren før du begynner, slik at du oppdager manglende verktøy tidlig.
- **Grunnleggende kjennskap til terminalen**: Du trenger ikke å være ekspert, men du bør være komfortabel med å kjøre kommandoer som `git clone`, `azd auth login`, og `azd up`.

> **Arbeid i et virksomhetsabonnement?**
> Hvis Azure-miljøet ditt administreres av en administrator, må du på forhånd bekrefte at du kan distribuere ressurser i abonnementet eller ressursgruppen du planlegger å bruke. Hvis ikke, ber du om et sandkasseabonnement eller Contributor-tilgang før du begynner.

> **Ny til Azure?**
> Start med din egen Azure-prøveversjon eller et abonnement med betal-etter-bruk på https://aka.ms/azurefreetrial slik at du kan fullføre øvelsene fra start til slutt uten å vente på godkjenninger på leietakernivå.

## 🗺️ Kurskart: rask navigering etter kapittel

Hvert kapittel har en egen README med læringsmål, hurtigstarter og øvelser:

| Kapittel | Emne | Leksjoner | Varighet | Vanskelighetsgrad |
|---------|-------|---------|----------|------------|
| **[Kap. 1: Grunnleggende](docs/chapter-01-foundation/README.md)** | Kom i gang | [Grunnleggende AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Installasjon](docs/chapter-01-foundation/installation.md) &#124; [Første prosjekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Kap. 2: AI-utvikling](docs/chapter-02-ai-development/README.md)** | AI-først-apper | [Foundry-integrering](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agenter](docs/chapter-02-ai-development/agents.md) &#124; [Modell-distribusjon](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 timer | ⭐⭐ |
| **[Kap. 3: Konfigurering](docs/chapter-03-configuration/README.md)** | Autentisering og sikkerhet | [Konfigurering](docs/chapter-03-configuration/configuration.md) &#124; [Autentisering og sikkerhet](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Kap. 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC og distribusjon | [Distribusjonsveiledning](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Klargjøring](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 timer | ⭐⭐⭐ |
| **[Kap. 5: Flere agenter](docs/chapter-05-multi-agent/README.md)** | AI-agentløsninger | [Detaljhandelsscenario](examples/retail-scenario.md) &#124; [Koordineringsmønstre](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 timer | ⭐⭐⭐⭐ |
| **[Kap. 6: Før distribusjon](docs/chapter-06-pre-deployment/README.md)** | Planlegging og validering | [Forhåndskontroller](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapasitetsplanlegging](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU-valg](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 time | ⭐⭐ |
| **[Kap. 7: Feilsøking](docs/chapter-07-troubleshooting/README.md)** | Feilsøk og rett | [Vanlige problemer](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Feilsøking](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-problemer](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 timer | ⭐⭐ |
| **[Kap. 8: Produksjon](docs/chapter-08-production/README.md)** | Virksomhetsmønstre | [Praksis for produksjon](docs/chapter-08-production/production-ai-practices.md) | 2–3 timer | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktisk lab | [Introduksjon](workshop/docs/instructions/0-Introduction.md) &#124; [Utvalg](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validering](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Demontering](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurering](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Tilpasning](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Nedrigging](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Oppsummering](workshop/docs/instructions/7-Wrap-up.md) | 3–4 timer | ⭐⭐ |

**Total kursvarighet:** ~10–14 timer | **Ferdighetsutvikling:** Nybegynner → klar for produksjon

---

## 📚 Læringskapitler

*Velg læringsløp basert på erfaringsnivå og mål*

### 🚀 Kapittel 1: Grunnleggende og hurtigstart
**Forutsetninger**: Azure-abonnement, grunnleggende kunnskap om kommandolinjen  
**Varighet**: 30–45 minutter  
**Vanskelighetsgrad**: ⭐

#### Dette lærer du
- Forstå det grunnleggende i Azure Developer CLI
- Installere AZD på plattformen din
- Din første vellykkede distribusjon

#### Læringsressurser
- **🎯 Start her**: [Hva er Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [Grunnleggende AZD](docs/chapter-01-foundation/azd-basics.md) – Kjernebegreper og terminologi
- **⚙️ Oppsett**: [Installasjon og oppsett](docs/chapter-01-foundation/installation.md) – Plattformspesifikke veiledninger
- **🛠️ Praktisk øvelse**: [Ditt første prosjekt](docs/chapter-01-foundation/first-project.md) – Trinnvis veiledning
- **📋 Hurtigreferanse**: [Hurtigreferanse for kommandoer](resources/cheat-sheet.md)

#### Praktiske øvelser
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultat av kapittelet**: Distribuer en enkel nettapplikasjon til Azure med AZD

**✅ Validering av at du lykkes:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tidsbruk:** 30–45 minutter  
**📈 Ferdighetsnivå etterpå:** Kan distribuere grunnleggende applikasjoner på egen hånd

---

### 🤖 Kapittel 2: AI-først-utvikling (Anbefales for AI-utviklere)
**Forutsetninger**: Kapittel 1 fullført  
**Varighet**: 1–2 timer  
**Vanskelighetsgrad**: ⭐⭐

#### Dette lærer du
- Integrering av Microsoft Foundry med AZD
- Distribusjon av AI-drevne applikasjoner
- Forstå konfigurering av AI-tjenester

#### Læringsressurser
- **🎯 Start her**: [Microsoft Foundry-integrering](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-agenter**: [Veiledning for AI-agenter](docs/chapter-02-ai-development/agents.md) – Distribuer intelligente agenter med AZD
- **📖 Mønstre**: [Distribusjon av AI-modeller](docs/chapter-02-ai-development/ai-model-deployment.md) – Distribuer og administrer AI-modeller
- **🛠️ Workshop**: [AI-workshoplab](docs/chapter-02-ai-development/ai-workshop-lab.md) – Gjør AI-løsningene dine klare for AZD
- **🎥 Interaktiv veiledning**: [Workshopmateriell](workshop/README.md) – Nettleserbasert læring med MkDocs * DevContainer-miljø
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

**💡 Resultat av kapittelet**: Distribuer og konfigurer en AI-drevet chatapplikasjon med RAG-funksjoner

**✅ Validering av at du lykkes:**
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
**📈 Ferdighetsnivå etterpå:** Kan distribuere AI-læringsapplikasjoner og identifisere ytterligere krav for produksjonsberedskap
**💰 Kostnadsbevissthet:** Forstå $80-150/månedlige utviklingskostnader, $300-3500/månedlige produksjonskostnader

#### 💰 Kostnadshensyn ved AI-distribusjoner

**Utviklingsmiljø (Anslått $80-150/måned):**
- Microsoft Foundry-modeller (Betal etter bruk): $0-50/måned (basert på tokenbruk)
- AI Search (Grunnleggende nivå): $75/måned
- Container Apps (Forbruksbasert): $0-20/måned
- Lagring (Standard): $1-5/måned

**Produksjonsmiljø (Anslått $300-3,500+/måned):**
- Microsoft Foundry-modeller (PTU for jevn ytelse): $3,000+/måned ELLER betal etter bruk ved høyt volum
- AI Search (Standardnivå): $250/måned
- Container Apps (Dedikert): $50-100/måned
- Application Insights: $5-50/måned
- Lagring (Premium): $10-50/måned

**💡 Tips for kostnadsoptimalisering:**
- Sjekk prisen for modellinferens og kontoens egne kreditter. Azure OpenAI inkluderer ikke en universell gratis månedlig kvote på 50 000 token
- Kjør `azd down` for å slette ressurser når de ikke lenger trengs, etter at du har kontrollert det valgte miljøet
- Start med forbruksbasert fakturering, og oppgrader til PTU bare for produksjon
- Bruk `azd provision --preview` for å undersøke den planlagte infrastrukturen, og beregn deretter prisen på ressursene med Azure-priskalkulatoren
- Aktiver automatisk skalering: betal bare for faktisk bruk

**Kostnadsovervåking:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapittel 3: Konfigurering og autentisering
**Forutsetninger**: Kapittel 1 fullført  
**Varighet**: 45–60 minutter  
**Kompleksitet**: ⭐⭐

#### Dette lærer du
- Konfigurering og administrasjon av miljøer
- Beste praksis for autentisering og sikkerhet
- Navngiving og organisering av ressurser

#### Læringsressurser
- **📖 Konfigurasjon**: [Konfigurasjonsveiledning](docs/chapter-03-configuration/configuration.md) - Oppsett av miljø
- **🔐 Sikkerhet**: [Autentiseringsmønstre og administrert identitet](docs/chapter-03-configuration/authsecurity.md) - Autentiseringsmønstre
- **📝 Eksempler**: [Databaseappeksempel](examples/database-app/README.md) - AZD-databaseeksempler

#### Praktiske øvelser
- Konfigurer flere miljøer (utvikling, staging, produksjon)
- Konfigurer autentisering med administrert identitet
- Implementer miljøspesifikke konfigurasjoner

**💡 Resultat av kapittelet**: Administrer flere miljøer med riktig autentisering og sikkerhet

---

### 🏗️ Kapittel 4: Infrastruktur som kode og distribusjon
**Forutsetninger**: Kapittel 1–3 fullført  
**Varighet**: 1–1,5 timer  
**Kompleksitet**: ⭐⭐⭐

#### Dette lærer du
- Avanserte distribusjonsmønstre
- Infrastruktur som kode med Bicep
- Strategier for klargjøring av ressurser

#### Læringsressurser
- **📖 Distribusjon**: [Distribusjonsveiledning](docs/chapter-04-infrastructure/deployment-guide.md) - Fullstendige arbeidsflyter
- **🏗Klargjøring**: [Klargjøring av ressurser](docs/chapter-04-infrastructure/provisioning.md) - Administrasjon av Azure-ressurser
- **📝 Eksempler**: [Container App-eksempel](../../examples/container-app) - Containerbaserte distribusjoner

#### Praktiske øvelser
- Opprett egendefinerte Bicep-maler
- Distribuer applikasjoner med flere tjenester
- Implementer strategier for blå/grønn-distribusjon

**💡 Resultat av kapittelet**: Distribuer komplekse applikasjoner med flere tjenester ved hjelp av egendefinerte infrastrukturmaler

---

### 🎯 Kapittel 5: AI-løsninger med flere agenter (Avansert)
**Forutsetninger**: Kapittel 1–2 fullført  
**Varighet**: 2–3 timer  
**Kompleksitet**: ⭐⭐⭐⭐

#### Dette lærer du
- Arkitekturmønstre for flere agenter
- Orkestrering og koordinering av agenter
- Produksjonsklare AI-distribusjoner

#### Læringsressurser
- **🤖 Utvalgt design**: [Fleragentsløsning for detaljhandel](examples/retail-scenario.md) - Arkitekturplan, ikke en komplett applikasjon
- **🛠ARM-maler**: [ARM-malpakke](../../examples/retail-multiagent-arm-template) - Infrastrukturskjelett; gå gjennom forutsetningene og manglende applikasjonskomponenter
- **📖 Arkitektur**: [Koordineringsmønstre for flere agenter](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mønstre

#### Praktiske øvelser
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultat av kapittelet**: Forstå design av løsninger med flere agenter, og identifiser implementerings-, validerings- og driftsarbeidet som kreves utover et infrastrukturskjelett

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

**💡 Resultat av kapittelet**: Valider og optimaliser distribusjoner før de gjennomføres

---

### 🚨 Kapittel 7: Feilsøking og debugging
**Forutsetninger**: Et hvilket som helst distribusjonskapittel fullført  
**Varighet**: 1–1,5 timer  
**Kompleksitet**: ⭐⭐

#### Dette lærer du
- Systematiske feilsøkingsmetoder
- Vanlige problemer og løsninger
- Feilsøking av AI-spesifikke problemer

#### Læringsressurser
- **🔧 Vanlige problemer**: [Vanlige problemer](docs/chapter-07-troubleshooting/common-issues.md) - Vanlige spørsmål og løsninger
- **🕵Feilsøking**: [Feilsøkingsveiledning](docs/chapter-07-troubleshooting/debugging.md) - Trinnvise strategier
- **🤖 AI-problemer**: [Feilsøking av AI-spesifikke problemer](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemer med AI-tjenester

#### Praktiske øvelser
- Diagnostiser distribusjonsfeil
- Løs autentiseringsproblemer
- Feilsøk tilkobling til AI-tjenester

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
- **🏭 Produksjon**: [Beste praksis for AI i produksjon](docs/chapter-08-production/production-ai-practices.md) - Mønstre for virksomheter
- **📝 Eksempler**: [Mikrotjenesteeksempel](../../examples/microservices) - Komplekse arkitekturer
- **📊 Overvåking**: [Integrasjon med Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Overvåking

#### Praktiske øvelser
- Implementer sikkerhetsmønstre for virksomheter
- Konfigurer omfattende overvåking
- Distribuer til produksjon med riktig styring

**💡 Resultat av kapittelet**: Distribuer applikasjoner som er klare for virksomhetsbruk, med full produksjonsfunksjonalitet

---

## 🎓 Workshopoversikt: Praktisk læring

> **⚠Workshopstatus: Under aktiv utvikling**  
> Workshopmaterialet utvikles og forbedres for tiden. Kjernemodulene fungerer, men noen avanserte deler er ufullstendige. Vi arbeider aktivt med å ferdigstille alt innholdet. [Følg fremdriften →](workshop/README.md)

### Interaktivt workshopmateriale
**Omfattende praktisk læring med nettleserbaserte verktøy og veiledede øvelser**

Workshopmaterialet vårt gir en strukturert, interaktiv læringsopplevelse som supplerer den kapittelbaserte læreplanen ovenfor. Workshopen er laget for både selvstudium og instruktørledede økter.

#### 🛠️ Workshopfunksjoner
- **Nettleserbasert grensesnitt**: Komplett MkDocs-basert workshop med søk, kopiering og temafunksjoner
- **Integrasjon med GitHub Codespaces**: Konfigurer utviklingsmiljøet med ett klikk
- **Strukturert læringsløp**: Veiledede øvelser i 8 moduler (3–4 timer totalt)
- **Trinnvis metode**: Introduksjon → Valg → Validering → Gjennomgang → Konfigurasjon → Tilpasning → Opprydding → Oppsummering
- **Interaktivt DevContainer-miljø**: Forhåndskonfigurerte verktøy og avhengigheter

#### 📚 Workshopens modulstruktur
Workshopen følger en **trinnvis metode med 8 moduler** som tar deg fra utforsking til å mestre distribusjon:

| Modul | Emne | Dette skal du gjøre | Varighet |
|--------|-------|----------------|----------|
| **0. Introduksjon** | Workshopoversikt | Forstå læringsmål, forutsetninger og workshopens struktur | 15 min |
| **1. Valg** | Utforsking av maler | Utforsk AZD-maler, og velg riktig AI-mal for ditt scenario | 20 min |
| **2. Validering** | Distribuer og bekreft | Distribuer malen med `azd up` og bekreft at infrastrukturen fungerer | 30 min |
| **3. Gjennomgang** | Forstå strukturen | Bruk GitHub Copilot til å utforske malens arkitektur, Bicep-filer og kodeorganisering | 30 min |
| **4. Konfigurasjon** | Grundig gjennomgang av azure.yaml | Mestre `azure.yaml` konfigurasjon, livssykluskroker og miljøvariabler | 30 min |
| **5. Tilpasning** | Gjør det til ditt eget | Aktiver AI Search, sporing og evaluering, og tilpass løsningen til ditt scenario | 45 min |
| **6. Opprydding** | Rydd opp | Avprovisjoner ressurser på en trygg måte med `azd down --purge` | 15 min |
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
Når deltakerne har fullført workshopen, vil de kunne:
- **Distribuere AI-applikasjoner klare for produksjon**: Bruke AZD med Microsoft Foundry-tjenester
- **Mestre arkitekturer med flere agenter**: Implementere koordinerte AI-agentløsninger
- **Implementere beste praksis for sikkerhet**: Konfigurere autentisering og tilgangskontroll
- **Optimalisere for skalering**: Utforme kostnadseffektive distribusjoner med høy ytelse
- **Feilsøke distribusjoner**: Løse vanlige problemer på egen hånd

#### 📖 Workshopressurser
- **🎥 Interaktiv veiledning**: [Workshopmateriale](workshop/README.md) - Nettleserbasert læringsmiljø
- **📋 Instruksjoner modul for modul**:
  - [0. Introduksjon](workshop/docs/instructions/0-Introduction.md) - Workshopoversikt og mål
  - [1. Valg](workshop/docs/instructions/1-Select-AI-Template.md) - Finn og velg AI-maler
  - [2. Validering](workshop/docs/instructions/2-Validate-AI-Template.md) - Distribuer og bekreft maler
  - [3. Gjennomgang](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Utforsk malens arkitektur
  - [4. Konfigurasjon](workshop/docs/instructions/4-Configure-AI-Template.md) - Mestre azure.yaml
  - [5. Tilpasning](workshop/docs/instructions/5-Customize-AI-Template.md) - Tilpass til ditt scenario
  - [6. Opprydding](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Rydd opp i ressurser
  - [7. Oppsummering](workshop/docs/instructions/7-Wrap-up.md) - Gjennomgang og neste steg
- **🛠AI-workshoplaboratorium**: [AI-workshoplaboratorium](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-fokuserte øvelser
- **💡 Hurtigstart**: [Oppsettveiledning for workshopen](workshop/README.md#browser-based-guide) - Konfigurasjon av miljø

**Passer perfekt for**: Bedriftsopplæring, universitetskurs, selvstudium og utviklerkurs.

---

## 📖 Fordypning: AZD-funksjoner

I tillegg til grunnleggende funksjoner tilbyr AZD kraftige muligheter for produksjonsdistribusjoner:

- **Malbaserte distribusjoner** - Bruk ferdigbygde maler for vanlige applikasjonsmønstre
- **Infrastruktur som kode** - Administrer Azure-ressurser med Bicep eller Terraform  
- **Integrerte arbeidsflyter** - Klargjør, distribuer og overvåk applikasjoner på en sømløs måte
- **Utviklervennlig** - Optimalisert for utviklerproduktivitet og brukeropplevelse

### **AZD + Microsoft Foundry: Perfekt for AI-distribusjoner**

**Hvorfor bruke AZD til AI-løsninger?** AZD håndterer de største utfordringene AI-utviklere står overfor:

- **Maler klare for AI** - Forhåndskonfigurerte maler for Microsoft Foundry Models, Azure AI Services og ML-arbeidsbelastninger
- **Sikre AI-distribusjoner** - Innebygde sikkerhetsmønstre for AI-tjenester, API-nøkler og modellendepunkter  
- **AI-mønstre for produksjon** - Beste praksis for skalerbare og kostnadseffektive distribusjoner av AI-applikasjoner
- **AI-arbeidsflyter fra start til slutt** - Fra modellutvikling til produksjonsdistribusjon med riktig overvåking
- **Kostnadsoptimalisering** - Smart ressursallokering og skaleringsstrategier for AI-arbeidsbelastninger
- **Microsoft Foundry-integrasjon** - Sømløs tilkobling til modellkatalogen og endepunktene i Microsoft Foundry

---

## 🎯 Bibliotek med maler og eksempler

### Utvalgt: Microsoft Foundry-maler
**Start her hvis du skal distribuere AI-applikasjoner!**

> **Merk:** Disse malene viser ulike AI-mønstre. Noen er eksterne Azure Samples, mens andre er lokale implementeringer.

| Mal | Kapittel | Kompleksitet | Tjenester | Type |
|----------|---------|------------|----------|------|
| [**Kom i gang med AI-chat**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapittel 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Ekstern |
| [**Kom i gang med AI-agenter**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapittel 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Ekstern |
| [**Azure Search + OpenAI-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapittel 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (standard) + Storage | Ekstern |
| [**Hurtigstart for OpenAI-chatapp**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapittel 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Ekstern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapittel 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Ekstern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapittel 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Ekstern |
| [**Fleragentsløsning for detaljhandel**](examples/retail-scenario.md) | Kapittel 5 | ⭐⭐⭐⭐ | Foreslått arkitektur og infrastrukturskjelett; applikasjonen må implementeres | **Lokal arkitekturplan** |

### Utvalgt: Komplette læringsscenarioer
**Læringsmaler knyttet til kapitler; kontroller statusen til hvert enkelt oppstrømsprosjekt**

De `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, og `contoso-chat` arkivert **ble**
da de ble kontrollert 10. desember 2026. Koblingene nedenfor er historiske referanser,
ikke anbefalinger for distribusjon som vedlikeholdes. Bruk
[lokale applikasjoner](examples/README.md) eller en aktiv mal der du har gått gjennom forutsetningene
. Ingen ekstern mal er sertifisert som produksjonsklar her.

| Mal | Læringskapittel | Kompleksitet | Viktig læringspunkt |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapittel 2 | ⭐ | Grunnleggende mønstre for AI-distribusjon |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapittel 2 | ⭐⭐ | RAG-implementering med Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapittel 2 | ⭐⭐ | Agentbasert chat og evaluerings tester som er spesifikke for eksemplet |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapittel 5 | ⭐⭐⭐ | Agentrammeverk og funksjonskall |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapittel 8 | ⭐⭐⭐ | Orkestrering av bedrifts-AI |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapittel 5 | ⭐⭐⭐⭐ | Multiagentarkitektur med kunde- og lageragenter |

### Læring gjennom eksempler

> **📌 Lokale kontra eksterne eksempler:**  
> **Lokale eksempler** (i dette repoet) = Se gjennom eksempelprosjektets README for implementeringsstatus og forutsetninger
> **Eksterne eksempler** (Azure Samples) = Klon fra de lenkede repositoriene

#### Lokale eksempler (Klare til bruk)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Arkitekturplan med et ARM-infrastrukturskjelett
  - Foreslåtte roller for kunde- og lageragenter
  - Overvåking, evaluering og applikasjonskode må implementeres og verifiseres
  - Å klargjøre ressurser alene gir ikke en fungerende detaljhandelsapplikasjon

#### Lokale eksempler – containerapper (Kapittel 2–5)
**Omfattende eksempler på containerdistribusjon i dette repositoriet:**
- [**Eksempler på containerapper**](examples/container-app/README.md) - Komplett veiledning for containerbaserte distribusjoner
  - [Enkelt Flask-API](../../examples/container-app/simple-flask-api) - Grunnleggende REST-API med skalering til null
  - [Mikrotjenestearkitektur](../../examples/container-app/microservices) - Læringseksempel med to tjenester; ekstra arbeid kreves for å gjøre det produksjonsklart
  - Hurtigstart-, produksjons- og avanserte distribusjonsmønstre
  - Veiledning om overvåking, sikkerhet og kostnadsoptimalisering

#### Eksterne eksempler – enkle applikasjoner (Kapittel 1–2)
**Historiske referanser og et aktivt containereksempel (sjekk status før bruk):**
- [Enkelt webprogram – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Grunnleggende distribusjonsmønstre
- [Statisk nettsted – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Distribusjon av statisk innhold
- [Container App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Distribusjon av REST-API

#### Eksterne eksempler – databaseintegrasjon (Kapittel 3–4)  
- [Databaseapp – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Mønstre for databasetilkobling
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverløs dataflyt

#### Eksterne eksempler – avanserte mønstre (Kapittel 4–8)
- [Java-mikrotjenester](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arkitekturer med flere tjenester
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Bakgrunnsbehandling  
- [Enterprise ML Pipeline](https://github.com/Azure/mlops-v2) - Referansemønstre for MLOps; ikke en AZD-mal som kan brukes direkte

### Samlinger med eksterne maler
- [**Offisielt AZD-malgalleri**](https://azure.github.io/awesome-azd/) - Utvalgt samling av offisielle maler og fellesskapsmaler
- [**Azure Developer CLI-maler**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn-dokumentasjon for maler
- [**Eksempelkatalog**](examples/README.md) - Lokale læringseksempler med detaljerte forklaringer

---

## 📚 Læringsressurser og referanser

### Hurtigreferanser
- [**Kommandooversikt**](resources/cheat-sheet.md) - Viktige azd-kommandoer sortert etter kapittel
- [**Ordliste**](resources/glossary.md) - Azure- og azd-terminologi  
- [**Vanlige spørsmål**](resources/faq.md) - Vanlige spørsmål sortert etter læringskapittel
- [**Studieveiledning**](resources/study-guide.md) - Omfattende øvingsoppgaver

### Praktiske verksteder
- [**AI-verksted**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gjør AI-løsningene dine klare for AZD-distribusjon (2–3 timer)
- [**Interaktivt verksted**](workshop/README.md) - Veiledede øvelser i 8 moduler med MkDocs og GitHub Codespaces
  - Følger: Introduksjon → Valg → Validering → Nedbryting → Konfigurasjon → Tilpasning → Nedrigging → Oppsummering

### Eksterne læringsressurser
- [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-priskalkulator](https://azure.microsoft.com/pricing/calculator/)
- [Azure-status](https://status.azure.com/)

### AI-agentferdigheter for redigeringsprogrammet ditt
- [**Microsoft Azure-ferdigheter på skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 åpne agentferdigheter for Azure AI, Foundry, distribusjon, diagnostikk, kostnadsoptimalisering og mer. Installer dem i GitHub Copilot, Cursor, Claude Code eller en annen støttet agent:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Hurtigveiledning for feilsøking

**Vanlige problemer nybegynnere møter, og umiddelbare løsninger:**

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

**Normale ventetider:**
- Enkelt webprogram: 5–10 minutter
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

- **Veiledning om vanlige problemer:** [Detaljerte løsninger](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-spesifikke problemer:** [Feilsøking av AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Feilsøkingsveiledning:** [Trinnvis feilsøking](docs/chapter-07-troubleshooting/debugging.md)
- **Få hjelp:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursfullføring og sertifisering

### Fremdriftssporing
Følg med på læringsfremdriften din gjennom hvert kapittel:

- [ ] **Kapittel 1**: Grunnlag og hurtigstart ✅
- [ ] **Kapittel 2**: AI-først-utvikling ✅  
- [ ] **Kapittel 3**: Konfigurasjon og autentisering ✅
- [ ] **Kapittel 4**: Infrastruktur som kode og distribusjon ✅
- [ ] **Kapittel 5**: AI-løsninger med flere agenter ✅
- [ ] **Kapittel 6**: Validering og planlegging før distribusjon ✅
- [ ] **Kapittel 7**: Feilsøking og debugging ✅
- [ ] **Kapittel 8**: Mønstre for produksjon og virksomheter ✅

### Kontroll av læringsutbytte
Når du har fullført hvert kapittel, kan du kontrollere kunnskapen din ved å:
1. **Praktisk øvelse**: Fullføre kapittelets praktiske distribusjon
2. **Kunnskapstest**: Gå gjennom delen med vanlige spørsmål for kapittelet ditt
3. **Diskusjon i fellesskapet**: Del erfaringene dine i Azure Discord
4. **Neste kapittel**: Gå videre til neste kompleksitetsnivå

### Fordeler ved å fullføre kurset
Når du har fullført alle kapitlene, vil du ha:
- **Produksjonserfaring**: Distribuert ekte AI-applikasjoner til Azure
- **Profesjonelle ferdigheter**: Distribusjonskompetanse som er klar for virksomhetsbruk  
- **Anerkjennelse i fellesskapet**: Aktivt medlemskap i Azure-utviklerfellesskapet
- **Karriereutvikling**: Etterspurt ekspertise innen AZD og AI-distribusjon

---

## 🤝 Fellesskap og støtte

### Få hjelp og støtte
- **Tekniske problemer**: [Rapporter feil og foreslå funksjoner](https://github.com/microsoft/azd-for-beginners/issues)
- **Spørsmål om læring**: [Microsoft Azure Discord-fellesskapet](https://discord.gg/microsoft-azure) og [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-spesifikk hjelp**: Bli med i [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentasjon**: [Offisiell dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Innsikt fra fellesskapet i Microsoft Foundry Discord

**Temaer fellesskapet diskuterer:**
- Distribusjoner med flere tjenester, håndtering av legitimasjon og produksjonsberedskap
- AI-spesifikke maler, feilsøkingsveiledninger og anbefalte fremgangsmåter

**Bli med i fellesskapet vårt for å:**
- dele erfaringer med AZD + AI og få hjelp
- få tidlig tilgang til forhåndsversjoner av nye AI-maler
- bidra til anbefalte fremgangsmåter for AI-distribusjon
- påvirke framtidig utvikling av AI + AZD-funksjoner

### Bidra til kurset
Vi ønsker bidrag velkommen! Les gjerne [veiledningen for bidragsytere](CONTRIBUTING.md) for mer informasjon om:
- **Innholdsforbedringer**: Forbedre eksisterende kapitler og eksempler
- **Nye eksempler**: Legg til scenarioer og maler fra virkeligheten  
- **Oversettelse**: Hjelp til med å vedlikeholde støtte for flere språk
- **Feilrapporter**: Forbedre nøyaktighet og tydelighet
- **Retningslinjer for fellesskapet**: Følg retningslinjene våre for et inkluderende fellesskap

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
 
### Generativ AI-serie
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
[![Copilot for AI-assistert programmering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursnavigering

**🚀 Klar til å begynne å lære?**

**Nybegynnere**: Begynn med [Kapittel 1: Grunnlag og hurtigstart](#-chapter-1-foundation--quick-start)  
**AI-utviklere**: Gå til [Kapittel 2: AI-først-utvikling](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Erfarne utviklere**: Begynn med [Kapittel 3: Konfigurasjon og autentisering](#️-chapter-3-configuration--authentication)

**Neste steg**: [Begynn kapittel 1 – AZD-grunnleggende](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->