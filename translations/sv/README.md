# AZD för nybörjare: En strukturerad läranderesa

![AZD för nybörjare](../../translated_images/sv/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-bevakare](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-förgreningar](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-stjärnor](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatiska översättningar (Alltid uppdaterad)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabiska](../ar/README.md) | [Bengaliska](../bn/README.md) | [Bulgariska](../bg/README.md) | [Burmesiska (Myanmar)](../my/README.md) | [Kinesiska (Förenklad)](../zh-CN/README.md) | [Kinesiska (Traditionell, Hongkong)](../zh-HK/README.md) | [Kinesiska (Traditionell, Macao)](../zh-MO/README.md) | [Kinesiska (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatiska](../hr/README.md) | [Tjeckiska](../cs/README.md) | [Danska](../da/README.md) | [Nederländska](../nl/README.md) | [Estniska](../et/README.md) | [Finska](../fi/README.md) | [Franska](../fr/README.md) | [Tyska](../de/README.md) | [Grekiska](../el/README.md) | [Hebreiska](../he/README.md) | [Hindi](../hi/README.md) | [Ungerska](../hu/README.md) | [Indonesiska](../id/README.md) | [Italienska](../it/README.md) | [Japanska](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanska](../ko/README.md) | [Litauiska](../lt/README.md) | [Malajiska](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norska](../no/README.md) | [Persiska (Farsi)](../fa/README.md) | [Polska](../pl/README.md) | [Portugisiska (Brasilien)](../pt-BR/README.md) | [Portugisiska (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänska](../ro/README.md) | [Ryska](../ru/README.md) | [Serbiska (Kyrilliska)](../sr/README.md) | [Slovakiska](../sk/README.md) | [Slovenska](../sl/README.md) | [Spanska](../es/README.md) | [Swahili](../sw/README.md) | [Svenska](./README.md) | [Tagalog (Filippinska)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändska](../th/README.md) | [Turkiska](../tr/README.md) | [Ukrainska](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesiska](../vi/README.md)

> **Föredrar du att klona lokalt?**
>
> Det här arkivet innehåller översättningar till fler än 50 språk, vilket ökar nedladdningsstorleken avsevärt. Klona utan översättningar genom att använda en begränsad utcheckning:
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
> Det här ger dig allt du behöver för att slutföra kursen, med en mycket snabbare nedladdning.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Nyheter i azd just nu

> **Baslinje för exempelvalidering (2026-12-10):** Den senaste stabila kärnversionen är
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Den här versionen ändrar miljösubstitutionen så att citattecken, omvända snedstreck,
> och radbrytningar bevaras i Bicep/och Terraform-parametrar. Befintliga pipelines bör köras igen
> `azd pipeline config` och granska de genererade ändringarna. Det nya
> `azd infra generate` stödet för tilläggsleverantörer är fortfarande **en förhandsversion**.
> Se [valideringsposten för exemplet](examples/VALIDATION.md) för att se vad som faktiskt
> har kontrollerats; en versionsgranskning är inget bevis på en lyckad molndistribution.

### Vad decemberexemplens kontroller innebär för ditt lärande

Börja med [de fyra lokala programexemplen](examples/README.md), som har
daterade verifieringsunderlag baserade på Azure. Anrop till lagerinventering och inbäddningar
godkändes också, men den fullständiga detaljhandelsdistributionen över flera regioner är fortfarande blockerad;
dess containrar är platshållare, inte ett fungerande program med flera agenter.

Den fullständiga Bookworm-avbildningen för [utvecklingscontainern](docs/chapter-01-foundation/dev-containers.md)
byggs. Standardinställningen för åtgärder efter skapandet drabbades av TLS-fel från offentliga PyPI i valideringsnätverket;
en uttrycklig spegel med verifierade certifikat slutförde konfigurationen. Bland tio låsta
externa arkiv slutfördes 11 av 20 komponentbyggets/testkontroller och nio
är fortfarande blockerade. Resultaten intygar inte att externa Azure-distributioner fungerar.
Använd [studieguiden](resources/study-guide.md) för en övningsplan och
[valideringsposten](examples/VALIDATION.md) för exakta belägg och begränsningar.

> 📌 **Uppdatering om Foundry GA (2026-11-09):** Paketet **`microsoft.foundry` 1.0 är allmänt tillgängligt**, meddelades den [5 november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Använd **`azd >= 1.37.0`** och installera det med `azd ext install microsoft.foundry`. Följ [genomgången av den värdbaserade agenten](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) för konfiguration, lokala tester och distribution. Den här uppdateringen bygger på publicerad vägledning, inte på en aktiv Azure-distribution; paketets GA-status innebär inte att alla valfria funktioner, tillägg eller SDK:er är allmänt tillgängliga.

Azure Developer CLI stöder många typer av program, bland annat webbappar, API:er och AI-agenter, via stödda värdar, mallar och tillägg.

Det här innebär följande för dig:

- **Ett GA-paket för Foundry-utveckling.** `microsoft.foundry` installerar sju centrala tillägg, inklusive agenter, projekt och Agent Inspector. Agentkod och distributionsinställningar hålls samlade i `azure.yaml`.
- **Testa lokalt och distribuera sedan koden.** Använd `azd ai agent init --deploy-mode code`, `azd provision`, och `azd ai agent run` för att granska lokala förfrågningar och svar. Använd sedan `azd deploy` för ett fjärrbygge i Foundry, utan att bygga en container lokalt.
- **Mät kvaliteten separat.** Installera **`azure.ai.evaluations`** för `azd ai eval generate`, `init`, och `run start`; det ingår inte i paketet. Förvara granskade datauppsättningar och bedömningskriterier tillsammans med koden. Äldre projekt bör följa [migreringsguiden för utvärdering och optimering](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Återanvänd konfigurationen i CI/CD.** Efter en lyckad `azd up`, konfigurera en pipeline med `azd pipeline config`. Installera paketet på körmiljön och behåll de genererade autentiserings- och miljöinställningarna.
- **Smidigare grundfunktioner i vardagen.** Nyliga versioner har gjort `azd init` idempotenta (och säkra att köra igen), gjort att `azd auth login` inaktuella token rensas automatiskt och lagt till en användarvänlig `azd tool` konfigurationsfråga vid första körningen.
- **Det grundläggande arbetsflödet har inte ändrats.** Oavsett om du distribuerar en att göra-app, en mikrotjänst eller en AI-lösning med flera agenter är kommandona desamma.

> **Meddelande till Aspire-användare:** Microsoft benämner nu produkten helt enkelt **Aspire** (tidigare ".NET Aspire"). azd:s Aspire-stöd är oförändrat – endast namnet har uppdaterats.

Om du har använt azd tidigare är AI-stödet en naturlig utökning – inte ett separat verktyg eller ett avancerat spår. Om du börjar från början får du lära dig ett arbetsflöde som fungerar för allt.

---

## 🚀 Vad är Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** är ett utvecklarvänligt kommandoradsverktyg som gör det enkelt att distribuera program till Azure. I stället för att manuellt skapa och koppla samman dussintals Azure-resurser kan du distribuera hela program med ett enda kommando.

### Magin med `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Mallen tillhandahåller programmet och infrastrukturkonfigurationen. En lyckad distribution kräver fortfarande stödda tjänster/modeller, tillräckliga kvoter och behörigheter, korrekta indata samt verifiering av det distribuerade programmet. `azd up` gör inte automatiskt en mall säker, regelriktig eller produktionsklar.

---

## ❓ Azure Developer CLI jämfört med Azure CLI: Vad är skillnaden?

Det här är den vanligaste frågan bland nybörjare. Här är det enkla svaret:

| Funktion | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Syfte** | Hantera enskilda Azure-resurser | Distribuera kompletta program |
| **Fokus** | Infrastrukturfokuserat | Programfokuserat |
| **Exempel** | `az webapp create --name myapp...` | `azd up` |
| **Inlärningskurva** | Du måste känna till Azure-tjänster | Du behöver bara känna till din app |
| **Passar bäst för** | DevOps, infrastruktur | Utvecklare, prototyputveckling |

### Enkel liknelse

- **Azure CLI** är som att ha alla verktyg för att bygga ett hus – hammare, sågar och spikar. Du kan bygga vad som helst, men du måste kunna byggteknik.
- **Azure Developer CLI** är som att anlita en entreprenör – du beskriver vad du vill ha, så sköter de byggandet.

### När ska du använda respektive verktyg?

| Scenario | Använd det här |
|----------|----------|
| ”Jag vill snabbt distribuera min webbapp” | `azd up` |
| ”Jag behöver bara skapa ett lagringskonto” | `az storage account create` |
| ”Jag bygger ett komplett AI-program” | `azd init --template azure-search-openai-demo` |
| ”Jag behöver felsöka en specifik Azure-resurs” | `az resource show` |
| ”Jag vill distribuera till min konfigurerade produktionsmiljö” | Granska konfiguration, åtkomst, kostnader och driftsmässiga kontrollpunkter innan `azd up --environment production` |

### De fungerar tillsammans!

AZD och Azure CLI har separata autentiserings- och konfigurationsinställningar. Använd `azd auth login` för AZD och `az login` när en hook eller ett diagnostikkommando uttryckligen behöver Azure CLI. Du kan använda båda:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Hitta mallar i Awesome AZD

Börja inte från noll! **Awesome AZD** är communityns samling av färdiga mallar för distribution:

| Resurs | Beskrivning |
|----------|-------------|
| 🔗 [**Awesome AZD Gallery**](https://azure.github.io/awesome-azd/) | Bläddra bland över 200 mallar med distribution med ett klick |
| 🔗 [**Skicka in en mall**](https://github.com/Azure/awesome-azd/issues) | Bidra med en egen mall till communityn |
| 🔗 [**GitHub-arkiv**](https://github.com/Azure/awesome-azd) | Ge projektet en stjärna och utforska källkoden |

### Populära AI-mallar från Awesome AZD

Välj en mall i en egen tom katalog; kommandona nedan är alternativ. Det avslutande `.` initierar den katalogen.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Kom igång i 3 steg

Innan du börjar bör du kontrollera att datorn är redo för mallen du vill distribuera:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Om någon obligatorisk kontroll misslyckas åtgärdar du det först och fortsätter sedan med snabbstarten.

### Steg 1: Installera AZD (2 minuter)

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

### Steg 2: Autentisera för AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Om du är osäker på vilken du behöver följer du hela konfigurationsflödet i [Installation och konfiguration](docs/chapter-01-foundation/installation.md#authentication-setup).

### Steg 3: Distribuera din första app

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Förväntat: HTTP 200 med `"status": "healthy"`. Ett meddelande om slutförd distribution
är inte i sig ett bevis på att programmet fungerar. Den äldre `todo-nodejs-mongo`
mallen är arkiverad; använd det underhållna lokala exemplet för den här snabbstarten.

### Rensa upp (Glöm inte!)

```bash
# Review the resources before confirming their removal
azd down
```

Kör rensningen från den valda exempelkatalogen och granska den exakta miljön
och resursgruppen innan du bekräftar. Kontrollera att resurserna har tagits bort i Azure; en inskickad
begäran om borttagning innebär inte att borttagningen är slutförd. Återanvända Foundry-resurser och ARM-distributioner för detaljhandel
kräver en separat [granskning av rensningen](examples/README.md#cleanup).
Lägg inte autentiseringsuppgifter, privata konto-/resursidentifierare eller miljödumpar
i incheckningar, ärenden eller pull-begäranden.

---

## 📚 Så här använder du kursen

Kursen är utformad för **progressivt lärande** – börja där du känner dig bekväm och arbeta dig vidare:

| Din erfarenhet | Börja här |
|-----------------|------------|
| **Helt ny på Azure** | [Kapitel 1: Grunderna](#-chapter-1-foundation--quick-start) |
| **Kan Azure, ny på AZD** | [Kapitel 1: Grunderna](#-chapter-1-foundation--quick-start) |
| **Vill distribuera AI-appar** | [Kapitel 2: AI-fokuserad utveckling](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Vill öva praktiskt** | [🎓 Interaktiv workshop](workshop/README.md) – guidad labb på 3–4 timmar |
| **Behöver produktionsmönster** | [Kapitel 8: Produktion och företag](#-chapter-8-production--enterprise-patterns) |

### Snabb konfiguration

1. **Skapa en fork av det här kodförrådet**: [![GitHub-forkar](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klona det**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Få hjälp**: [Azure Discord-communityn](https://discord.com/invite/ByRwuEEgH4)

> **Föredrar du att klona lokalt??**

> Det här kodförrådet innehåller över 50 språkversioner, vilket ökar nedladdningsstorleken avsevärt. Klona utan översättningar genom att använda sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Då får du allt du behöver för att slutföra kursen, med en mycket snabbare nedladdning.


## Kursöversikt

Bemästra Azure Developer CLI (azd) genom strukturerade kapitel som utformats för progressivt lärande. **Särskilt fokus på distribution av AI-program med integrering av Microsoft Foundry.**

### Varför den här kursen är viktig för dagens utvecklare

Utvecklare som distribuerar AI-arbetsbelastningar behöver ofta vägledning om:
- Komplexa AI-arkitekturer med flera tjänster
- Bästa praxis för AI-distribution i produktion  
- Integrering och konfiguration av Azure AI-tjänster
- Kostnadsoptimering för AI-arbetsbelastningar
- Felsökning av distributionsproblem som är specifika för AI

### Lärandemål

När du har slutfört den här strukturerade kursen kan du:
- **Bemästra grunderna i AZD**: Grundläggande koncept, installation och konfiguration
- **Distribuera AI-program**: Använda AZD med Microsoft Foundry-tjänster
- **Implementera infrastruktur som kod**: Hantera Azure-resurser med Bicep-mallar
- **Felsöka distributioner**: Lösa vanliga problem och felsöka
- **Optimera för produktion**: Säkerhet, skalning, övervakning och kostnadshantering
- **Skapa lösningar med flera agenter**: Distribuera komplexa AI-arkitekturer

## Innan du börjar: konton, åtkomst och förutsättningar

Innan du börjar med kapitel 1 bör du se till att följande är på plats. Installationsstegen längre fram i den här guiden förutsätter att du redan har ordnat det här grundläggande.

- **En Azure-prenumeration**: Du kan använda en befintlig prenumeration från jobbet eller ditt eget konto, eller skapa en [kostnadsfri provperiod](https://aka.ms/azurefreetrial) för att komma igång.
- **Behörighet att skapa Azure-resurser**: För de flesta övningar bör du ha minst **Contributor-** åtkomst till målprenumerationen eller resursgruppen. Vissa kapitel förutsätter också att du kan skapa resursgrupper, hanterade identiteter och RBAC-tilldelningar.
- [**Ett GitHub-konto**](https://github.com): Det är användbart när du vill skapa en fork av kodförrådet, hålla reda på dina egna ändringar och använda GitHub Codespaces för workshopen.
- **Förutsättningar för mallarnas körningsmiljö**: Vissa mallar kräver lokala verktyg som Node.js, Python, Java eller Docker. Kör konfigurationsvalidatorn innan du börjar så att du upptäcker saknade verktyg i god tid.
- **Grundläggande vana vid terminalen**: Du behöver inte vara expert, men du bör känna dig bekväm med att köra kommandon som `git clone`, `azd auth login`och `azd up`.

> **Arbeta med en företagsprenumeration?**
> Om Azure-miljön hanteras av en administratör bör du i förväg bekräfta att du kan distribuera resurser i prenumerationen eller resursgruppen du planerar att använda. Be annars om en sandlådeprenumeration eller Contributor-åtkomst innan du börjar.

> **Ny på Azure?**
> Kom igång med en egen Azure-provprenumeration eller en prenumeration med betalning efter användning på https://aka.ms/azurefreetrial så att du kan genomföra övningarna från början till slut utan att behöva vänta på godkännanden på klientorganisationsnivå.

## 🗺️ Kursöversikt: snabb navigering per kapitel

Varje kapitel har en egen README med lärandemål, snabbstart och övningar:

| Kapitel | Ämne | Lektioner | Tidsåtgång | Svårighetsgrad |
|---------|-------|---------|----------|------------|
| **[Kap. 1: Grunderna](docs/chapter-01-foundation/README.md)** | Kom igång | [Grunderna i AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Installation](docs/chapter-01-foundation/installation.md) &#124; [Första projektet](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Kap. 2: AI-utveckling](docs/chapter-02-ai-development/README.md)** | AI-fokuserade appar | [Foundry-integrering](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agenter](docs/chapter-02-ai-development/agents.md) &#124; [Modelldistribution](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 tim | ⭐⭐ |
| **[Kap. 3: Konfiguration](docs/chapter-03-configuration/README.md)** | Autentisering och säkerhet | [Konfiguration](docs/chapter-03-configuration/configuration.md) &#124; [Autentisering och säkerhet](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Kap. 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC och distribution | [Distributionsguide](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Etablering](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 tim | ⭐⭐⭐ |
| **[Kap. 5: Flera agenter](docs/chapter-05-multi-agent/README.md)** | AI-agentlösningar | [Detaljhandelsscenario](examples/retail-scenario.md) &#124; [Samordningsmönster](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 tim | ⭐⭐⭐⭐ |
| **[Kap. 6: Inför distribution](docs/chapter-06-pre-deployment/README.md)** | Planering och validering | [Förkontroller](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapacitetsplanering](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Val av SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 tim | ⭐⭐ |
| **[Kap. 7: Felsökning](docs/chapter-07-troubleshooting/README.md)** | Felsök och åtgärda | [Vanliga problem](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Felsökning](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-problem](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 tim | ⭐⭐ |
| **[Kap. 8: Produktion](docs/chapter-08-production/README.md)** | Företagsmönster | [Produktionsrutiner](docs/chapter-08-production/production-ai-practices.md) | 2–3 tim | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktisk labb | [Introduktion](workshop/docs/instructions/0-Introduction.md) &#124; [Urval](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validering](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Nedbrytning](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguration](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Anpassning](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Avveckling](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Avslutning](workshop/docs/instructions/7-Wrap-up.md) | 3–4 tim | ⭐⭐ |

**Kursens totala tidsåtgång:** ~10–14 timmar | **Färdighetsutveckling:** Nybörjare → redo för produktion

---

## 📚 Lärandekapitel

*Välj din lärväg utifrån erfarenhetsnivå och mål*

### 🚀 Kapitel 1: Grunderna och snabbstart
**Förutsättningar**: Azure-prenumeration, grundläggande kunskaper i kommandoraden  
**Tidsåtgång**: 30–45 minuter  
**Svårighetsgrad**: ⭐

#### Det här får du lära dig
- Förstå grunderna i Azure Developer CLI
- Installera AZD på din plattform
- Genomföra din första lyckade distribution

#### Lärresurser
- **🎯 Börja här**: [Vad är Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [Grunderna i AZD](docs/chapter-01-foundation/azd-basics.md) – grundläggande koncept och terminologi
- **⚙️ Konfiguration**: [Installation och konfiguration](docs/chapter-01-foundation/installation.md) – plattformsspecifika guider
- **🛠️ Praktiskt arbete**: [Ditt första projekt](docs/chapter-01-foundation/first-project.md) – stegvis handledning
- **📋 Snabbreferens**: [Kommandofusklapp](resources/cheat-sheet.md)

#### Praktiska övningar
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultat av kapitlet**: Distribuera ett enkelt webbprogram till Azure med AZD

**✅ Validering av resultat:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tidsåtgång:** 30–45 minuter  
**📈 Färdighetsnivå efteråt:** Kan distribuera grundläggande program på egen hand

---

### 🤖 Kapitel 2: AI-fokuserad utveckling (Rekommenderas för AI-utvecklare)
**Förutsättningar**: Kapitel 1 slutfört  
**Tidsåtgång**: 1–2 timmar  
**Svårighetsgrad**: ⭐⭐

#### Det här får du lära dig
- Integrering av Microsoft Foundry med AZD
- Distribuera AI-drivna program
- Förstå konfigurationer av AI-tjänster

#### Lärresurser
- **🎯 Börja här**: [Integrering av Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-agenter**: [Guide till AI-agenter](docs/chapter-02-ai-development/agents.md) – distribuera intelligenta agenter med AZD
- **📖 Mönster**: [Distribution av AI-modeller](docs/chapter-02-ai-development/ai-model-deployment.md) – distribuera och hantera AI-modeller
- **🛠️ Workshop**: [AI-workshoplabb](docs/chapter-02-ai-development/ai-workshop-lab.md) – gör dina AI-lösningar redo för AZD
- **🎥 Interaktiv guide**: [Workshopmaterial](workshop/README.md) – webbläsarbaserat lärande med MkDocs * DevContainer-miljö
- **📋 Mallar**: [Microsoft Foundry-mallar](#featured-microsoft-foundry-templates)
- **📝 Exempel**: [Exempel på AZD-distributioner](examples/README.md)

#### Praktiska övningar
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultat av kapitlet**: Distribuera och konfigurera ett AI-drivet chattprogram med RAG-funktioner

**✅ Validering av resultat:**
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

**📊 Tidsåtgång:** 1–2 timmar  
**📈 Färdighetsnivå efteråt:** Kan distribuera AI-lärprogram och identifiera ytterligare krav för produktionsberedskap
**💰 Kostnadsmedvetenhet:** Förstå $80-150/utvecklingskostnader per månad, $300-3500/produktionskostnader per månad

#### 💰 Kostnadsöverväganden för AI-distributioner

**Utvecklingsmiljö (Beräknat $80-150/månad):**
- Microsoft Foundry-modeller (Betala efter användning): $0-50/månad (baserat på tokenanvändning)
- AI Search (Grundläggande nivå): $75/månad
- Container Apps (Förbrukning): $0-20/månad
- Lagring (Standard): $1-5/månad

**Produktionsmiljö (Beräknat $300-3,500+/månad):**
- Microsoft Foundry-modeller (PTU för jämn prestanda): $3,000+/månad ELLER betalning efter användning vid hög volym
- AI Search (Standardnivå): $250/månad
- Container Apps (Dedikerad): $50-100/månad
- Application Insights: $5-50/månad
- Lagring (Premium): $10-50/månad

**💡 Tips för kostnadsoptimering:**
- Kontrollera prissättningen för modellinferens och krediter som gäller för ditt konto; Azure OpenAI har ingen universell kostnadsfri månadskvot på 50 000 token
- Kör `azd down` för att ta bort resurser när de inte längre behövs, efter att ha granskat den valda miljön
- Börja med förbrukningsbaserad fakturering och uppgradera till PTU endast för produktion
- Använd `azd provision --preview` för att granska den planerade infrastrukturen och beräkna sedan kostnaden för resurserna med Azure-priskalkylatorn
- Aktivera automatisk skalning: betala bara för den faktiska användningen

**Kostnadsövervakning:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapitel 3: Konfiguration och autentisering
**Förutsättningar**: Kapitel 1 slutfört  
**Tidsåtgång**: 45–60 minuter  
**Svårighetsgrad**: ⭐⭐

#### Det här får du lära dig
- Konfigurera och hantera miljöer
- Bästa praxis för autentisering och säkerhet
- Namnge och organisera resurser

#### Lärresurser
- **📖 Konfiguration**: [Konfigurationsguide](docs/chapter-03-configuration/configuration.md) - Konfigurera miljön
- **🔐 Säkerhet**: [Autentiseringsmönster och hanterad identitet](docs/chapter-03-configuration/authsecurity.md) - Autentiseringsmönster
- **📝 Exempel**: [Exempel på databasapp](examples/database-app/README.md) - AZD-databassupport

#### Praktiska övningar
- Konfigurera flera miljöer (utveckling, test, produktion)
- Konfigurera autentisering med hanterad identitet
- Implementera miljöspecifika konfigurationer

**💡 Mål för kapitlet**: Hantera flera miljöer med lämplig autentisering och säkerhet

---

### 🏗️ Kapitel 4: Infrastruktur som kod och distribution
**Förkunskaper**: Kapitel 1–3 slutförda  
**Varaktighet**: 1–1,5 timmar  
**Svårighetsgrad**: ⭐⭐⭐

#### Det här får du lära dig
- Avancerade distributionsmönster
- Infrastruktur som kod med Bicep
- Strategier för etablering av resurser

#### Lärresurser
- **📖 Distribution**: [Distributionsguide](docs/chapter-04-infrastructure/deployment-guide.md) - Fullständiga arbetsflöden
- **🏗️ Etablering**: [Etablera resurser](docs/chapter-04-infrastructure/provisioning.md) - Hantering av Azure-resurser
- **📝 Exempel**: [Exempel på containerapp](../../examples/container-app) - Containerbaserade distributioner

#### Praktiska övningar
- Skapa anpassade Bicep-mallar
- Distribuera program med flera tjänster
- Implementera strategier för blue-green-distribution

**💡 Mål för kapitlet**: Distribuera komplexa program med flera tjänster med hjälp av anpassade infrastruktursmallar

---

### 🎯 Kapitel 5: AI-lösningar med flera agenter (Avancerad)
**Förkunskaper**: Kapitel 1–2 slutförda  
**Varaktighet**: 2–3 timmar  
**Svårighetsgrad**: ⭐⭐⭐⭐

#### Det här får du lära dig
- Arkitekturmönster för flera agenter
- Orkestrering och samordning av agenter
- Produktionsklara AI-distributioner

#### Lärresurser
- **🤖 Utvald design**: [AI-lösning med flera agenter för detaljhandel](examples/retail-scenario.md) - Arkitekturritning, inte ett komplett program
- **🛠️ ARM-mallar**: [ARM-mallpaket](../../examples/retail-multiagent-arm-template) - Infrastrukturskal; granska förkunskaper och saknade programkomponenter
- **📖 Arkitektur**: [Samordningsmönster för flera agenter](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mönster

#### Praktiska övningar
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Mål för kapitlet**: Förstå design av lösningar med flera agenter och identifiera det implementerings-, validerings- och driftsarbete som behövs utöver ett infrastrukturskal

---

### 🔍 Kapitel 6: Validering och planering före distribution
**Förkunskaper**: Kapitel 4 slutfört  
**Varaktighet**: 1 timme  
**Svårighetsgrad**: ⭐⭐

#### Det här får du lära dig
- Kapacitetsplanering och resursvalidering
- Strategier för val av SKU
- Kontroller före distribution och automatisering

#### Lärresurser
- **📊 Planering**: [Kapacitetsplanering](docs/chapter-06-pre-deployment/capacity-planning.md) - Resursvalidering
- **💰 Val**: [Val av SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Kostnadseffektiva val
- **✅ Validering**: [Kontroller före distribution](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatiserade skript

#### Praktiska övningar
- Köra skript för kapacitetsvalidering
- Optimera SKU-val utifrån kostnad
- Implementera automatiserade kontroller före distribution

**💡 Mål för kapitlet**: Validera och optimera distributioner innan de genomförs

---

### 🚨 Kapitel 7: Felsökning och avlusning
**Förkunskaper**: Valfritt distributionskapitel slutfört  
**Varaktighet**: 1–1,5 timmar  
**Svårighetsgrad**: ⭐⭐

#### Det här får du lära dig
- Systematiska felsökningsmetoder
- Vanliga problem och lösningar
- Felsökning av AI-specifika problem

#### Lärresurser
- **🔧 Vanliga problem**: [Vanliga problem](docs/chapter-07-troubleshooting/common-issues.md) - Vanliga frågor och lösningar
- **🕵️ Felsökning**: [Felsökningsguide](docs/chapter-07-troubleshooting/debugging.md) - Strategier steg för steg
- **🤖 AI-problem**: [Felsökning av AI-specifika problem](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problem med AI-tjänster

#### Praktiska övningar
- Diagnostisera distributionsfel
- Lösa autentiseringsproblem
- Felsöka anslutningen till AI-tjänster

**💡 Mål för kapitlet**: Självständigt diagnostisera och lösa vanliga distributionsproblem

---

### 🏢 Kapitel 8: Produktions- och företagsmönster
**Förkunskaper**: Kapitel 1–4 slutförda  
**Varaktighet**: 2–3 timmar  
**Svårighetsgrad**: ⭐⭐⭐⭐

#### Det här får du lära dig
- Strategier för produktionsdistribution
- Säkerhetsmönster för företag
- Övervakning och kostnadsoptimering

#### Lärresurser
- **🏭 Produktion**: [Bästa praxis för AI i produktion](docs/chapter-08-production/production-ai-practices.md) - Företagsmönster
- **📝 Exempel**: [Exempel på mikrotjänster](../../examples/microservices) - Komplexa arkitekturer
- **📊 Övervakning**: [Integrering med Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Övervakning

#### Praktiska övningar
- Implementera säkerhetsmönster för företag
- Konfigurera omfattande övervakning
- Distribuera till produktion med lämplig styrning

**💡 Mål för kapitlet**: Distribuera företagsanpassade program med fullständiga produktionsfunktioner

---

## 🎓 Workshopöversikt: Praktiskt lärande

> **⚠️ WORKSHOPSTATUS: Aktiv utveckling**  
> Workshopmaterialet utvecklas och förfinas för närvarande. Kärnmodulerna fungerar, men vissa avancerade avsnitt är ofullständiga. Vi arbetar aktivt med att färdigställa allt innehåll. [Följ utvecklingen →](workshop/README.md)

### Interaktivt workshopmaterial
**Omfattande praktiskt lärande med webbläsarbaserade verktyg och guidade övningar**

Vårt workshopmaterial ger en strukturerad, interaktiv lärandeupplevelse som kompletterar den kapitelbaserade kursplanen ovan. Workshopen är utformad för både lärande i egen takt och instruktörsledda sessioner.

#### 🛠️ Workshopfunktioner
- **Webbläsarbaserat gränssnitt**: Komplett MkDocs-baserad workshop med sök-, kopierings- och temafunktioner
- **Integrering med GitHub Codespaces**: Konfigurera utvecklingsmiljön med ett klick
- **Strukturerad lärväg**: Guidade övningar i 8 moduler (Totalt 3–4 timmar)
- **Stegvis metodik**: Introduktion → Val → Validering → Nedbrytning → Konfiguration → Anpassning → Nedmontering → Avslutning
- **Interaktiv DevContainer-miljö**: Förkonfigurerade verktyg och beroenden

#### 📚 Workshopens modulstruktur
Workshopen följer en **stegvis metodik i 8 moduler** som tar dig från upptäckt till full kontroll över distribution:

| Modul | Ämne | Vad du får göra | Varaktighet |
|--------|-------|----------------|----------|
| **0. Introduktion** | Workshopöversikt | Förstå lärandemål, förkunskaper och workshopens struktur | 15 min |
| **1. Val** | Mallupptäckt | Utforska AZD-mallar och välj rätt AI-mall för ditt scenario | 20 min |
| **2. Validering** | Distribuera och verifiera | Distribuera mallen med `azd up` och validera att infrastrukturen fungerar | 30 min |
| **3. Nedbrytning** | Förstå strukturen | Använd GitHub Copilot för att utforska mallens arkitektur, Bicep-filer och kodorganisation | 30 min |
| **4. Konfiguration** | Fördjupning i azure.yaml | Bemästra `azure.yaml` konfiguration, livscykelhakar och miljövariabler | 30 min |
| **5. Anpassning** | Gör den till din egen | Aktivera AI-sökning, spårning och utvärdering och anpassa efter ditt scenario | 45 min |
| **6. Nedmontering** | Rensa upp | Avetablera resurser på ett säkert sätt med `azd down --purge` | 15 min |
| **7. Avslutning** | Nästa steg | Gå igenom vad du har åstadkommit och de viktigaste begreppen, och fortsätt din läranderesa | 15 min |

**Workshopflöde:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Kom igång med workshopen
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Workshopens lärandemål
När deltagarna har slutfört workshopen kommer de att kunna:
- **Distribuera AI-program i produktion**: Använda AZD med Microsoft Foundry-tjänster
- **Bemästra arkitekturer med flera agenter**: Implementera samordnade AI-agentlösningar
- **Implementera bästa praxis för säkerhet**: Konfigurera autentisering och åtkomstkontroll
- **Optimera för skalning**: Utforma kostnadseffektiva distributioner med hög prestanda
- **Felsöka distributioner**: Lösa vanliga problem på egen hand

#### 📖 Workshopresurser
- **🎥 Interaktiv guide**: [Workshopmaterial](workshop/README.md) - Webbläsarbaserad lärmiljö
- **📋 Instruktioner modul för modul**:
  - [0. Introduktion](workshop/docs/instructions/0-Introduction.md) - Workshopöversikt och mål
  - [1. Val](workshop/docs/instructions/1-Select-AI-Template.md) - Hitta och välj AI-mallar
  - [2. Validering](workshop/docs/instructions/2-Validate-AI-Template.md) - Distribuera och verifiera mallar
  - [3. Nedbrytning](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Utforska mallens arkitektur
  - [4. Konfiguration](workshop/docs/instructions/4-Configure-AI-Template.md) - Bemästra azure.yaml
  - [5. Anpassning](workshop/docs/instructions/5-Customize-AI-Template.md) - Anpassa efter ditt scenario
  - [6. Nedmontering](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Rensa upp resurser
  - [7. Avslutning](workshop/docs/instructions/7-Wrap-up.md) - Återblick och nästa steg
- **🛠️ AI-workshopslabb**: [AI-workshopslabb](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-inriktade övningar
- **💡 Snabbstart**: [Guide för att konfigurera workshopen](workshop/README.md#browser-based-guide) - Miljökonfiguration

**Passar perfekt för**: Företagsutbildningar, universitetskurser, självstudier och intensivkurser för utvecklare.

---

## 📖 Fördjupning: AZD-funktioner

Utöver grunderna erbjuder AZD kraftfulla funktioner för produktionsdistributioner:

- **Mallbaserade distributioner** - Använd färdiga mallar för vanliga programvarumönster
- **Infrastruktur som kod** - Hantera Azure-resurser med Bicep eller Terraform  
- **Integrerade arbetsflöden** - Etablera, distribuera och övervaka program sömlöst
- **Utvecklarvänligt** - Optimerat för utvecklares produktivitet och användarupplevelse

### **AZD + Microsoft Foundry: perfekt för AI-distributioner**

**Varför AZD för AI-lösningar?** AZD hanterar de största utmaningarna som AI-utvecklare ställs inför:

- **Mallar redo för AI** - Förkonfigurerade mallar för Microsoft Foundry Models, Azure AI Services och maskininlärningsarbetsbelastningar
- **Säkra AI-distributioner** - Inbyggda säkerhetsmönster för AI-tjänster, API-nycklar och modelldistributioner  
- **AI-mönster för produktion** - Bästa praxis för skalbara och kostnadseffektiva distributioner av AI-program
- **AI-arbetsflöden från början till slut** - Från modellutveckling till produktionsdistribution med lämplig övervakning
- **Kostnadsoptimering** - Smart resursallokering och skalningsstrategier för AI-arbetsbelastningar
- **Integrering med Microsoft Foundry** - Sömlös anslutning till Microsoft Foundrys modellkatalog och slutpunkter

---

## 🎯 Bibliotek med mallar och exempel

### Utvalt: Microsoft Foundry-mallar
**Börja här om du distribuerar AI-program!**

> **Obs!:** Dessa mallar visar olika AI-mönster. Vissa är externa Azure Samples, andra är lokala implementationer.

| Mall | Kapitel | Svårighetsgrad | Tjänster | Typ |
|----------|---------|------------|----------|------|
| [**Kom igång med AI-chatt**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapitel 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Extern |
| [**Kom igång med AI-agenter**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitel 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Extern |
| [**Demo med Azure Search och OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitel 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (standard) + Storage | Extern |
| [**Snabbstart för OpenAI-chattapp**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitel 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Extern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitel 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Extern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapitel 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Extern |
| [**Lösning med flera agenter för detaljhandel**](examples/retail-scenario.md) | Kapitel 5 | ⭐⭐⭐⭐ | Föreslagen arkitektur och infrastrukturskal; programmet måste implementeras | **Lokal arkitekturritning** |

### Utvalt: kompletta inlärningsscenarier
**Inlärningsmallar kopplade till kapitel; kontrollera statusen för varje uppströmsprojekt**

De `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, och `contoso-chat` har **arkiverats**
när statusen kontrollerades den 10 december 2026. Länkarna nedan är historiska referenser,
inte rekommendationer för distribution som underhålls. Använd
[lokala program](examples/README.md) eller en aktiv mall vars förkunskaper
du har granskat. Ingen extern mall är här certifierad som produktionsklar.

| Mall | Inlärningskapitel | Svårighetsgrad | Viktiga lärdomar |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitel 2 | ⭐ | Grundläggande mönster för AI-distribution |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitel 2 | ⭐⭐ | RAG-implementering med Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitel 2 | ⭐⭐ | Agentbaserad chatt och utvärderingstester specifika för exemplet |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitel 5 | ⭐⭐⭐ | Agentramverk och funktionsanrop |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapitel 8 | ⭐⭐⭐ | Orkestrering av AI för företag |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapitel 5 | ⭐⭐⭐⭐ | Arkitektur med flera agenter och kund- och lageragenter |

### Lärande genom exempel

> **📌 Lokala kontra externa exempel:**  
> **Lokala exempel** (i det här repot) = Läs igenom exempelprojektets README för information om implementeringsstatus och förutsättningar
> **Externa exempel** (Azure-exempel) = Klona från länkade lagringsplatser

#### Lokala exempel (Klart att använda)
- [**Lösning med flera agenter för detaljhandel**](examples/retail-scenario.md) - Arkitekturplan med ett ARM-infrastrukturskelett
  - Föreslagna roller för kund- och lageragenter
  - Övervakning, utvärdering och programkod måste implementeras och verifieras
  - Att bara etablera resurser skapar inte ett fungerande detaljhandelsprogram

#### Lokala exempel – containerappar (Kapitel 2–5)
**Omfattande exempel på containerdistribution i det här repot:**
- [**Exempel på Container Apps**](examples/container-app/README.md) - Komplett guide till distribution av containeriserade lösningar
  - [Enkel Flask-API](../../examples/container-app/simple-flask-api) - Grundläggande REST-API med skalning till noll
  - [Mikrotjänstarkitektur](../../examples/container-app/microservices) - Exempel för att lära sig om tjänster i samverkan; ytterligare arbete krävs för produktionshärdning
  - Snabbstart, produktion och avancerade distributionsmönster
  - Vägledning om övervakning, säkerhet och kostnadsoptimering

#### Externa exempel – enkla program (Kapitel 1–2)
**Historiska referenser och ett aktivt containerexempel (kontrollera statusen före användning):**
- [Enkel webbapp – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Grundläggande distributionsmönster
- [Statisk webbplats – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Distribution av statiskt innehåll
- [Container App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API-distribution

#### Externa exempel – databasintegration (Kapitel 3–4)  
- [Databasapp – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Mönster för databasanslutning
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverlöst dataflöde

#### Externa exempel – avancerade mönster (Kapitel 4–8)
- [Mikrotjänster i Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arkitekturer med flera tjänster
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Bakgrundsbearbetning  
- [Enterprise ML-pipeline](https://github.com/Azure/mlops-v2) - Referensmönster för MLOps; inte en färdig AZD-mall

### Samlingar av externa mallar
- [**Officiellt AZD-mallgalleri**](https://azure.github.io/awesome-azd/) - Kurerad samling av officiella mallar och communitymallar
- [**Azure Developer CLI-mallar**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn-dokumentation om mallar
- [**Exempelkatalog**](examples/README.md) - Lokala inlärningsexempel med detaljerade förklaringar

---

## 📚 Lärresurser och referenser

### Snabbreferenser
- [**Kommandofusklapp**](resources/cheat-sheet.md) - Viktiga azd-kommandon ordnade efter kapitel
- [**Ordlista**](resources/glossary.md) - Terminologi för Azure och azd  
- [**Vanliga frågor**](resources/faq.md) - Vanliga frågor ordnade efter inlärningskapitel
- [**Studiehandledning**](resources/study-guide.md) - Omfattande övningar

### Praktiska workshops
- [**AI-workshoplabb**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gör dina AI-lösningar möjliga att distribuera med AZD (2–3 timmar)
- [**Interaktiv workshop**](workshop/README.md) - Vägledda övningar i 8 moduler med MkDocs och GitHub Codespaces
  - Följer: Introduktion → Val → Validering → Nedbrytning → Konfiguration → Anpassning → Nedmontering → Avslutning

### Externa lärresurser
- [Dokumentation för Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-priskalkylator](https://azure.microsoft.com/pricing/calculator/)
- [Azure-status](https://status.azure.com/)

### AI-agentfärdigheter för din redigerare
- [**Microsoft Azure-färdigheter på skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 öppna agentfärdigheter för Azure AI, Foundry, distribution, diagnostik, kostnadsoptimering med mera. Installera dem i GitHub Copilot, Cursor, Claude Code eller någon annan agent som stöds:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Snabbguide för felsökning

**Vanliga problem som nybörjare stöter på och omedelbara lösningar:**

<details>
<summary><strong>❌ "azd: kommandot hittades inte"</strong></summary>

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
<summary><strong>❌ "Ingen prenumeration hittades" eller "Prenumeration har inte angetts"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" eller "Kvoten har överskridits"</strong></summary>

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
<summary><strong>❌ "azd up" misslyckas halvvägs</strong></summary>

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
<summary><strong>❌ "Autentiseringen misslyckades" eller "Token har upphört att gälla"</strong></summary>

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
<summary><strong>❌ "Resursen finns redan" eller namnkonflikter</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Mallens distribution tar för lång tid</strong></summary>

**Normala väntetider:**
- Enkel webbapp: 5–10 minuter
- App med databas: 10–15 minuter
- AI-program: 15–25 minuter (OpenAI-etableringen är långsam)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Åtkomst nekad" eller "Förbjudet"</strong></summary>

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
<summary><strong>❌ Det går inte att hitta URL:en till det distribuerade programmet</strong></summary>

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

### 📚 Fullständiga felsökningsresurser

- **Guide till vanliga problem:** [Detaljerade lösningar](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-specifika problem:** [Felsökning av AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Felsökningsguide:** [Felsökning steg för steg](docs/chapter-07-troubleshooting/debugging.md)
- **Få hjälp:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Slutföra kursen och certifiering

### Följa dina framsteg
Följ dina inlärningsframsteg genom varje kapitel:

- [ ] **Kapitel 1**: Grunder och snabbstart ✅
- [ ] **Kapitel 2**: AI-först-utveckling ✅  
- [ ] **Kapitel 3**: Konfiguration och autentisering ✅
- [ ] **Kapitel 4**: Infrastruktur som kod och distribution ✅
- [ ] **Kapitel 5**: AI-lösningar med flera agenter ✅
- [ ] **Kapitel 6**: Validering och planering före distribution ✅
- [ ] **Kapitel 7**: Felsökning och debuggning ✅
- [ ] **Kapitel 8**: Produktions- och företagsmönster ✅

### Verifiera dina kunskaper
Verifiera dina kunskaper efter varje kapitel genom att:
1. **Praktisk övning**: Genomföra kapitlets praktiska distributionsövning
2. **Kunskapskontroll**: Läsa igenom avsnittet med vanliga frågor för ditt kapitel
3. **Diskussion i communityn**: Dela dina erfarenheter i Azure Discord
4. **Nästa kapitel**: Gå vidare till nästa komplexitetsnivå

### Fördelar med att slutföra kursen
När du har slutfört alla kapitel har du:
- **Produktionserfarenhet**: Distribuerat riktiga AI-program till Azure
- **Yrkeskunskaper**: Distributionsförmåga redo för företagsbruk  
- **Erkännande i communityn**: Aktiv medlem i Azure-utvecklargemenskapen
- **Karriärutveckling**: Efterfrågad expertis inom AZD och AI-distribution

---

## 🤝 Community och support

### Få hjälp och support
- **Tekniska problem**: [Rapportera buggar och begär nya funktioner](https://github.com/microsoft/azd-for-beginners/issues)
- **Frågor om lärandet**: [Microsoft Azure Discord-community](https://discord.gg/microsoft-azure) och [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-specifik hjälp**: Gå med i [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentation**: [Officiell dokumentation för Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Insikter från communityn i Microsoft Foundry Discord

**Ämnen som communityn diskuterar:**
- Distributioner med flera tjänster, hantering av autentiseringsuppgifter och produktionsberedskap
- AI-specifika mallar, felsökningsguider och bästa praxis

**Gå med i vår community för att:**
- Dela dina AZD- och AI-erfarenheter och få hjälp
- Få tidig åtkomst till förhandsversioner av nya AI-mallar
- Bidra till bästa praxis för AI-distribution
- Påverka framtida utveckling av AI- och AZD-funktioner

### Bidra till kursen
Vi välkomnar bidrag! Läs vår [Bidragsguide](CONTRIBUTING.md) för mer information om:
- **Innehållsförbättringar**: Förbättra befintliga kapitel och exempel
- **Nya exempel**: Lägg till verkliga scenarier och mallar  
- **Översättning**: Hjälp till att upprätthålla stöd för flera språk
- **Felrapporter**: Förbättra korrektheten och tydligheten
- **Communitystandarder**: Följ våra riktlinjer för en inkluderande community

---

## 📄 Kursinformation

### Licens
Det här projektet är licensierat under MIT-licensen – se filen [LICENSE](../../LICENSE) för mer information.

### Relaterade Microsoft-lärresurser

Vårt team tar fram andra omfattande utbildningskurser:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j för nybörjare](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js för nybörjare](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain för nybörjare](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD för nybörjare](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI för nybörjare](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP för nybörjare](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter för nybörjare](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serien
[![Generativ AI för nybörjare](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundläggande lärande
[![Maskininlärning för nybörjare](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavetenskap för nybörjare](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI för nybörjare](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersäkerhet för nybörjare](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webbutveckling för nybörjare](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT för nybörjare](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-utveckling för nybörjare](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot för AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot för C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-äventyret](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursnavigering

**🚀 Redo att börja lära dig?**

**Nybörjare**: Börja med [Kapitel 1: Grunder och snabbstart](#-chapter-1-foundation--quick-start)  
**AI-utvecklare**: Gå till [Kapitel 2: AI-först-utveckling](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Erfarna utvecklare**: Börja med [Kapitel 3: Konfiguration och autentisering](#️-chapter-3-configuration--authentication)

**Nästa steg**: [Börja kapitel 1 – grunderna i AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->