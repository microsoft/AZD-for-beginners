# AZD voor beginners: een gestructureerd leertraject

![AZD voor beginners](../../translated_images/nl/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-volgers](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-sterren](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatische vertalingen (Altijd bijgewerkt)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengaals](../bn/README.md) | [Bulgaars](../bg/README.md) | [Birmees (Myanmar)](../my/README.md) | [Chinees (Vereenvoudigd)](../zh-CN/README.md) | [Chinees (Traditioneel, Hongkong)](../zh-HK/README.md) | [Chinees (Traditioneel, Macau)](../zh-MO/README.md) | [Chinees (Traditioneel, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tsjechisch](../cs/README.md) | [Deens](../da/README.md) | [Nederlands](./README.md) | [Ests](../et/README.md) | [Fins](../fi/README.md) | [Frans](../fr/README.md) | [Duits](../de/README.md) | [Grieks](../el/README.md) | [Hebreeuws](../he/README.md) | [Hindi](../hi/README.md) | [Hongaars](../hu/README.md) | [Indonesisch](../id/README.md) | [Italiaans](../it/README.md) | [Japans](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreaans](../ko/README.md) | [Litouws](../lt/README.md) | [Maleis](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalees](../ne/README.md) | [Nigeriaans Pidgin](../pcm/README.md) | [Noors](../no/README.md) | [Perzisch (Farsi)](../fa/README.md) | [Pools](../pl/README.md) | [Portugees (Brazilië)](../pt-BR/README.md) | [Portugees (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Roemeens](../ro/README.md) | [Russisch](../ru/README.md) | [Servisch (Cyrillisch)](../sr/README.md) | [Slowaaks](../sk/README.md) | [Sloveens](../sl/README.md) | [Spaans](../es/README.md) | [Swahili](../sw/README.md) | [Zweeds](../sv/README.md) | [Tagalog (Filipijns)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turks](../tr/README.md) | [Oekraïens](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamees](../vi/README.md)

> **Liever lokaal klonen??**
>
> Deze repository bevat vertalingen in meer dan 50 talen, waardoor de download aanzienlijk groter wordt. Gebruik sparse checkout om zonder vertalingen te klonen:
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
> Zo beschik je over alles wat je nodig hebt om de cursus te voltooien, met een veel snellere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Wat is er nieuw in azd vandaag

> **Basislijn voor voorbeeldvalidatie (2026-12-10):** De nieuwste stabiele kernrelease is
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Deze release past de vervanging van omgevingsvariabelen aan, zodat aanhalingstekens, backslashes
> en regeleinden in Bicep- en Terraform-parameters behouden blijven. Bestaande pipelines moeten opnieuw worden uitgevoerd/en de gegenereerde wijzigingen moeten worden gecontroleerd. De nieuwe ondersteuning voor
> `azd pipeline config` extensieproviders blijft een
> `azd infra generate` previewfunctie **preview**.
> Bekijk het [validatierecord van het voorbeeld](examples/VALIDATION.md) voor wat daadwerkelijk
> is gecontroleerd; een releasebeoordeling bewijst niet dat een cloudimplementatie succesvol is.

### Wat de voorbeeldcontroles van december betekenen voor je leertraject

Begin met de [vier lokale toepassingsvoorbeelden](examples/README.md), waarvoor
gedateerd verificatiebewijs op basis van Azure beschikbaar is. De retailinventaris en de embeddingaanroepen
zijn ook geslaagd, maar de volledige retailimplementatie in meerdere regio's blijft geblokkeerd;
de containers zijn tijdelijke placeholders, geen werkende toepassing met meerdere agents.

De volledige Bookworm- [dev-containerimage](docs/chapter-01-foundation/dev-containers.md)
wordt gebouwd. De standaardinstellingen voor post-create liepen op het validatienetwerk tegen TLS-fouten van openbare PyPI aan;
een expliciete, op certificaten geverifieerde mirror voltooide de installatie. Van tien vastgezette
externe repositories zijn 11 van de 20 controles voor componentbuilds/geslaagd en negen
blijven geblokkeerd. Deze resultaten certificeren geen externe Azure-implementaties.
Gebruik de [studiegids](resources/study-guide.md) voor een oefentraject en het
[validatierecord](examples/VALIDATION.md) voor het exacte bewijs en de beperkingen.

> 📌 **Update over Foundry GA (2026-11-09):** De **`microsoft.foundry` 1.0-bundel is algemeen beschikbaar**, aangekondigd op [5 november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gebruik **`azd >= 1.37.0`** en installeer deze met `azd ext install microsoft.foundry`. Volg de [stapsgewijze handleiding voor de gehoste agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) voor installatie, lokaal testen en implementatie. Deze update is gebaseerd op gepubliceerde richtlijnen, niet op een live Azure-implementatie; de GA-status van de bundel betekent niet dat elke optionele functie, extensie of SDK algemeen beschikbaar is.

Azure Developer CLI ondersteunt veel soorten toepassingen, waaronder webapps, API's en AI-agents, via ondersteunde hosts, sjablonen en extensies.

Dit betekent het volgende voor jou:

- **Een GA-bundel voor Foundry-ontwikkeling.** `microsoft.foundry` installeert zeven kerne extensies, waaronder agents, projecten en Agent Inspector. De agentcode en implementatie-instellingen blijven bij elkaar in `azure.yaml`.
- **Test lokaal en implementeer daarna je code.** Gebruik `azd ai agent init --deploy-mode code`, `azd provision`, en `azd ai agent run` om lokale aanvragen en antwoorden te inspecteren. Gebruik daarna `azd deploy` voor een externe build in Foundry, zonder lokaal een containerbuild uit te voeren.
- **Meet de kwaliteit afzonderlijk.** Installeer **`azure.ai.evaluations`** voor `azd ai eval generate`, `init`, en `run start`; dit is niet inbegrepen in de bundel. Bewaar beoordeelde datasets en rubrieken bij je code. Volg voor oudere projecten de [migratiehandleiding voor evaluatie en optimalisatie](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Configuratie hergebruiken in CI/CD.** Configureer na een geslaagde `azd up`een pipeline met `azd pipeline config`. Installeer de bundel op de runner en behoud de gegenereerde verificatie- en omgevingsinstellingen.
- **Soepeler dagelijks gebruik.** Recente releases hebben `azd init` idempotent gemaakt (veilig opnieuw uit te voeren), hebben `azd auth login` verouderde tokens automatisch verwijderd en een gebruiksvriendelijke `azd tool` installatieprompt voor de eerste keer toegevoegd.
- **De kernworkflow is niet veranderd.** Of je nu een todo-app, een microservice of een AI-oplossing met meerdere agents implementeert, de opdrachten zijn hetzelfde.

> **Opmerking voor Aspire-gebruikers:** Microsoft verwijst nu naar het product simpelweg als **Aspire** (voorheen ".NET Aspire"). De ondersteuning van azd voor Aspire is ongewijzigd; alleen de naam is aangepast.

Als je azd al eerder hebt gebruikt, is AI-ondersteuning een vanzelfsprekende uitbreiding—geen afzonderlijke tool of geavanceerd leertraject. Begin je helemaal opnieuw, dan leer je één workflow die voor alles werkt.

---

## 🚀 Wat is Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** is een gebruiksvriendelijke opdrachtregeltool voor ontwikkelaars waarmee je eenvoudig toepassingen naar Azure implementeert. In plaats van handmatig tientallen Azure-resources te maken en met elkaar te verbinden, kun je complete toepassingen met één opdracht implementeren.

### De magie van `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

De sjabloon bevat de configuratie voor de toepassing en de infrastructuur. Voor een geslaagde implementatie zijn nog steeds ondersteunde services/modellen, voldoende quota en machtigingen, de juiste invoer en verificatie van de geïmplementeerde toepassing vereist. `azd up` zorgt er niet automatisch voor dat een sjabloon veilig, compliant of klaar voor productie is.

---

## ❓ Azure Developer CLI versus Azure CLI: wat is het verschil?

Dit is de vraag die beginners het vaakst stellen. Het eenvoudige antwoord is:

| Functie | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Doel** | Afzonderlijke Azure-resources beheren | Complete toepassingen implementeren |
| **Insteek** | Gericht op infrastructuur | Gericht op toepassingen |
| **Voorbeeld** | `az webapp create --name myapp...` | `azd up` |
| **Leercurve** | Je moet Azure-services kennen | Je hoeft alleen je app te kennen |
| **Het meest geschikt voor** | DevOps, infrastructuur | Ontwikkelaars, prototyping |

### Eenvoudige vergelijking

- **Azure CLI** is alsof je al het gereedschap hebt om een huis te bouwen: hamers, zagen en spijkers. Je kunt alles bouwen, maar je moet wel verstand hebben van bouwen.
- **Azure Developer CLI** is alsof je een aannemer inhuurt: jij beschrijft wat je wilt en zij regelen de bouw.

### Wanneer gebruik je welke?

| Scenario | Gebruik dit |
|----------|----------|
| "Ik wil mijn webapp snel implementeren" | `azd up` |
| "Ik hoef alleen een opslagaccount te maken" | `az storage account create` |
| "Ik bouw een volledige AI-toepassing" | `azd init --template azure-search-openai-demo` |
| "Ik moet een specifieke Azure-resource debuggen" | `az resource show` |
| "Ik wil implementeren naar mijn geconfigureerde productieomgeving" | Controleer de configuratie, toegang, kosten en operationele voorwaarden voordat je `azd up --environment production` |

### Ze werken samen!

AZD en Azure CLI hebben afzonderlijke verificatie en configuratie. Gebruik `azd auth login` voor AZD en `az login` wanneer een hook of diagnostische opdracht expliciet Azure CLI nodig heeft. Je kunt beide gebruiken:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Sjablonen vinden in Awesome AZD

Begin niet vanaf nul! **Awesome AZD** is de verzameling kant-en-klare sjablonen van de community:

| Bron | Beschrijving |
|----------|-------------|
| 🔗 [**Awesome AZD-galerie**](https://azure.github.io/awesome-azd/) | Bekijk meer dan 200 sjablonen die je met één klik kunt implementeren |
| 🔗 [**Een sjabloon indienen**](https://github.com/Azure/awesome-azd/issues) | Draag je eigen sjabloon bij aan de community |
| 🔗 [**GitHub-repository**](https://github.com/Azure/awesome-azd) | Geef de bron een ster en bekijk deze |

### Populaire AI-sjablonen uit Awesome AZD

Kies één sjabloon in een eigen lege map; de onderstaande opdrachten zijn alternatieven. De afsluitende `.` initialiseert die map.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Aan de slag in 3 stappen

Controleer voordat je begint of je machine klaar is voor de sjabloon die je wilt implementeren:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Als een vereiste controle mislukt, los dat dan eerst op en ga daarna verder met de snelle start.

### Stap 1: AZD installeren (2 minuten)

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

### Stap 2: Verifiëren voor AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Als je niet zeker weet welke je nodig hebt, volg dan de volledige installatiestappen in [Installatie en configuratie](docs/chapter-01-foundation/installation.md#authentication-setup).

### Stap 3: Implementeer je eerste app

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Verwacht: HTTP 200 met `"status": "healthy"`. Een melding dat de implementatie is voltooid
is op zichzelf geen bewijs dat de toepassing werkt. De oudere `todo-nodejs-mongo`
sjabloon is gearchiveerd; gebruik voor deze snelstart het onderhouden lokale voorbeeld.

### Opschonen (Vergeet dit niet!)

```bash
# Review the resources before confirming their removal
azd down
```

Voer de opschoning uit vanuit de geselecteerde voorbeeldmap en controleer vóór bevestiging de exacte omgevings-
en resourcegroep. Controleer in Azure of de resources zijn verwijderd; een ingediende
verwijdering is nog geen voltooide verwijdering. Hergebruikte Foundry-resources en retail-ARM-
implementaties vereisen een eigen [controle van de opschoning](examples/README.md#cleanup).
Neem referenties, privéaccount-/resource-id's en omgevingsdumps niet op
in commits, issues en pull-aanvragen.

---

## 📚 Deze cursus gebruiken

Deze cursus is ontworpen voor **stapsgewijs leren** - begin waar je je prettig bij voelt en werk van daaruit verder:

| Je ervaring | Begin hier |
|-----------------|------------|
| **Nieuw bij Azure** | [Hoofdstuk 1: De basis](#-chapter-1-foundation--quick-start) |
| **Ken je Azure, maar ben je nieuw met AZD** | [Hoofdstuk 1: De basis](#-chapter-1-foundation--quick-start) |
| **AI-apps implementeren** | [Hoofdstuk 2: AI-first-ontwikkeling](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Praktisch aan de slag** | [🎓 Interactieve workshop](workshop/README.md) - begeleid practicum van 3-4 uur |
| **Productiepatronen nodig** | [Hoofdstuk 8: Productie en enterprise](#-chapter-8-production--enterprise-patterns) |

### Snelle installatie

1. **Fork deze repository**: [![GitHub-forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Kloon de repository**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Hulp nodig**: [Azure Discord-community](https://discord.com/invite/ByRwuEEgH4)

> **Liever lokaal klonen??**

> Deze repository bevat meer dan 50 taalvertalingen, waardoor de download aanzienlijk groter wordt. Gebruik sparse checkout om de repository zonder vertalingen te klonen:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Zo krijg je alles wat je nodig hebt om de cursus te volgen, maar is de download veel sneller.


## Cursusoverzicht

Beheers de Azure Developer CLI (azd) aan de hand van gestructureerde hoofdstukken die zijn ontworpen om stapsgewijs te leren. **Speciale aandacht voor het implementeren van AI-toepassingen met Microsoft Foundry-integratie.**

### Waarom deze cursus essentieel is voor moderne ontwikkelaars

Ontwikkelaars die AI-workloads implementeren, hebben vaak begeleiding nodig bij:
- Complexe AI-architecturen met meerdere services
- Best practices voor AI-implementatie in productie  
- Integratie en configuratie van Azure AI-services
- Kostenoptimalisatie voor AI-workloads
- Problemen met AI-specifieke implementaties oplossen

### Leerdoelen

Na het voltooien van deze gestructureerde cursus kun je:
- **De basisprincipes van AZD beheersen**: Basisconcepten, installatie en configuratie
- **AI-toepassingen implementeren**: AZD gebruiken met Microsoft Foundry-services
- **Infrastructure as Code implementeren**: Azure-resources beheren met Bicep-sjablonen
- **Implementaties oplossen**: Veelvoorkomende problemen verhelpen en fouten opsporen
- **Optimaliseren voor productie**: Beveiliging, schaling, bewaking en kostenbeheer
- **Oplossingen met meerdere agents bouwen**: Complexe AI-architecturen implementeren

## Voordat je begint: accounts, toegang en aannames

Zorg dat je het volgende geregeld hebt voordat je aan hoofdstuk 1 begint. Bij de installatiestappen verderop in deze handleiding wordt ervan uitgegaan dat deze basiszaken al zijn afgehandeld.

- **Een Azure-abonnement**: Je kunt een bestaand werkabonnement of je eigen account gebruiken, of een [gratis proefversie](https://aka.ms/azurefreetrial) aanmaken om aan de slag te gaan.
- **Machtiging om Azure-resources aan te maken**: Voor de meeste oefeningen heb je ten minste **Contributor** toegang tot het doelabonnement of de doelresourcegroep nodig. In sommige hoofdstukken wordt er ook van uitgegaan dat je resourcegroepen, beheerde identiteiten en RBAC-toewijzingen kunt aanmaken.
- [**Een GitHub-account**](https://github.com): Dit is handig om de repository te forken, je eigen wijzigingen bij te houden en GitHub Codespaces voor de workshop te gebruiken.
- **Vereisten voor de runtime van sjablonen**: Voor sommige sjablonen zijn lokale hulpprogramma's nodig, zoals Node.js, Python, Java of Docker. Voer de installatievalidator uit voordat je begint, zodat je ontbrekende hulpprogramma's tijdig ontdekt.
- **Basiskennis van de terminal**: Je hoeft geen expert te zijn, maar je moet wel vertrouwd zijn met het uitvoeren van opdrachten zoals `git clone`, `azd auth login`en `azd up`.

> **Werken met een enterprise-abonnement?**
> Als je Azure-omgeving door een beheerder wordt beheerd, controleer dan van tevoren of je resources kunt implementeren in het abonnement of de resourcegroep die je wilt gebruiken. Zo niet, vraag dan om een sandbox-abonnement of Contributor-toegang voordat je begint.

> **Nieuw bij Azure?**
> Begin met je eigen Azure-proefabonnement of een abonnement met betalen naar gebruik op https://aka.ms/azurefreetrial zodat je de oefeningen van begin tot eind kunt uitvoeren zonder te hoeven wachten op goedkeuringen op tenantniveau.

## 🗺️ Cursusoverzicht: snel navigeren per hoofdstuk

Elk hoofdstuk heeft een eigen README met leerdoelen, snelstarts en oefeningen:

| Hoofdstuk | Onderwerp | Lessen | Duur | Moeilijkheidsgraad |
|---------|-------|---------|----------|------------|
| **[Hfdst. 1: De basis](docs/chapter-01-foundation/README.md)** | Aan de slag | [AZD-basisprincipes](docs/chapter-01-foundation/azd-basics.md) &#124; [Installatie](docs/chapter-01-foundation/installation.md) &#124; [Eerste project](docs/chapter-01-foundation/first-project.md) | 30-45 min | ⭐ |
| **[Hfdst. 2: AI-ontwikkeling](docs/chapter-02-ai-development/README.md)** | AI-first-apps | [Foundry-integratie](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agents](docs/chapter-02-ai-development/agents.md) &#124; [Modelimplementatie](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 uur | ⭐⭐ |
| **[Hfdst. 3: Configuratie](docs/chapter-03-configuration/README.md)** | Verificatie en beveiliging | [Configuratie](docs/chapter-03-configuration/configuration.md) &#124; [Verificatie en beveiliging](docs/chapter-03-configuration/authsecurity.md) | 45-60 min | ⭐⭐ |
| **[Hfdst. 4: Infrastructuur](docs/chapter-04-infrastructure/README.md)** | IaC en implementatie | [Implementatiehandleiding](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Inrichten](docs/chapter-04-infrastructure/provisioning.md) | 1-1,5 uur | ⭐⭐⭐ |
| **[Hfdst. 5: Meerdere agents](docs/chapter-05-multi-agent/README.md)** | AI-agentoplossingen | [Retailscenario](examples/retail-scenario.md) &#124; [Coördinatiepatronen](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 uur | ⭐⭐⭐⭐ |
| **[Hfdst. 6: Voorbereiding op implementatie](docs/chapter-06-pre-deployment/README.md)** | Planning en validatie | [Controles vooraf](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Capaciteitsplanning](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU-selectie](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 uur | ⭐⭐ |
| **[Hfdst. 7: Problemen oplossen](docs/chapter-07-troubleshooting/README.md)** | Fouten opsporen en verhelpen | [Veelvoorkomende problemen](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Foutopsporing](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-problemen](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1,5 uur | ⭐⭐ |
| **[Hfdst. 8: Productie](docs/chapter-08-production/README.md)** | Enterprise-patronen | [Praktijken voor productie](docs/chapter-08-production/production-ai-practices.md) | 2-3 uur | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktisch practicum | [Inleiding](workshop/docs/instructions/0-Introduction.md) &#124; [Selectie](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validatie](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Ontleding](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuratie](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Aanpassing](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Afbreken](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Afsluiting](workshop/docs/instructions/7-Wrap-up.md) | 3-4 uur | ⭐⭐ |

**Totale cursusduur:** ~10-14 uur | **Vaardigheidsontwikkeling:** Beginner → klaar voor productie

---

## 📚 Leerhoofdstukken

*Kies je leertraject op basis van je ervaringsniveau en doelen*

### 🚀 Hoofdstuk 1: De basis en snel aan de slag
**Vereisten**: Azure-abonnement, basiskennis van de opdrachtregel  
**Duur**: 30-45 minuten  
**Moeilijkheidsgraad**: ⭐

#### Wat je leert
- De basisprincipes van de Azure Developer CLI begrijpen
- AZD installeren op jouw platform
- Je eerste geslaagde implementatie

#### Leermateriaal
- **🎯 Begin hier**: [Wat is de Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Theorie**: [AZD-basisprincipes](docs/chapter-01-foundation/azd-basics.md) - Basisconcepten en terminologie
- **⚙️ Installatie**: [Installatie en configuratie](docs/chapter-01-foundation/installation.md) - Handleidingen per platform
- **🛠️ Praktisch aan de slag**: [Je eerste project](docs/chapter-01-foundation/first-project.md) - Stapsgewijze zelfstudie
- **📋 Naslaggids**: [Spiekbriefje met opdrachten](resources/cheat-sheet.md)

#### Praktische oefeningen
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultaat van het hoofdstuk**: Implementeer met AZD met succes een eenvoudige webtoepassing in Azure

**✅ Succes controleren:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tijdsinvestering:** 30-45 minuten  
**📈 Vaardigheidsniveau na afloop:** Kan zelfstandig basisapplicaties implementeren

---

### 🤖 Hoofdstuk 2: AI-first-ontwikkeling (Aanbevolen voor AI-ontwikkelaars)
**Vereisten**: Hoofdstuk 1 afgerond  
**Duur**: 1-2 uur  
**Moeilijkheidsgraad**: ⭐⭐

#### Wat je leert
- Microsoft Foundry integreren met AZD
- AI-aangedreven toepassingen implementeren
- Configuraties van AI-services begrijpen

#### Leermateriaal
- **🎯 Begin hier**: [Microsoft Foundry-integratie](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-agents**: [Handleiding voor AI-agents](docs/chapter-02-ai-development/agents.md) - Implementeer intelligente agents met AZD
- **📖 Patronen**: [AI-modelimplementatie](docs/chapter-02-ai-development/ai-model-deployment.md) - AI-modellen implementeren en beheren
- **🛠️ Workshop**: [Practicum voor de AI-workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) - Maak je AI-oplossingen geschikt voor AZD
- **🎥 Interactieve handleiding**: [Workshopmateriaal](workshop/README.md) - Browsergebaseerd leren met MkDocs * DevContainer-omgeving
- **📋 Sjablonen**: [Microsoft Foundry-sjablonen](#featured-microsoft-foundry-templates)
- **📝 Voorbeelden**: [Voorbeelden van AZD-implementaties](examples/README.md)

#### Praktische oefeningen
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultaat van het hoofdstuk**: Implementeer en configureer een AI-aangedreven chattoepassing met RAG-mogelijkheden

**✅ Succes controleren:**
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

**📊 Tijdsinvestering:** 1-2 uur  
**📈 Vaardigheidsniveau na afloop:** Kan AI-leertoepassingen implementeren en aanvullende vereisten voor productiegereedheid herkennen
**💰 Kostenbewustzijn:** Inzicht hebben in $80-150/maandelijkse ontwikkelkosten, $300-3500/maandelijkse productiekosten

#### 💰 Kostenoverwegingen voor AI-implementaties

**Ontwikkelomgeving (Geschat $80-150/maand):**
- Microsoft Foundry-modellen (Betalen naar gebruik): $0-50/maand (op basis van tokengebruik)
- AI Search (Basistarief): $75/maand
- Container Apps (Verbruik): $0-20/maand
- Opslag (Standaard): $1-5/maand

**Productieomgeving (Geschat $300-3,500+/maand):**
- Microsoft Foundry-modellen (PTU voor consistente prestaties): $3,000+/maand OF betalen naar gebruik bij een hoog volume
- AI Search (Standaardtarief): $250/maand
- Container Apps (Toegewezen): $50-100/maand
- Application Insights: $5-50/maand
- Opslag (Premium): $10-50/maand

**💡 Tips voor kostenoptimalisatie:**
- Controleer de kosten voor modelinferentie en de tegoeden die specifiek voor je account gelden; Azure OpenAI biedt geen universele gratis maandelijkse tegoedlimiet van 50.000 tokens
- Voer `azd down` uit om resources te verwijderen wanneer je ze niet meer nodig hebt, nadat je de geselecteerde omgeving hebt gecontroleerd
- Begin met facturering op basis van verbruik en stap alleen voor productie over op PTU
- Gebruik `azd provision --preview` om de geplande infrastructuur te inspecteren en bereken vervolgens de kosten van de resulterende resources met de Azure-prijscalculator
- Schakel automatisch schalen in: betaal alleen voor daadwerkelijk gebruik

**Kosten bewaken:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Hoofdstuk 3: Configuratie en verificatie
**Vereisten**: Hoofdstuk 1 afgerond  
**Duur**: 45-60 minuten  
**Complexiteit**: ⭐⭐

#### Wat je leert
- Omgevingen configureren en beheren
- Aanbevolen werkwijzen voor verificatie en beveiliging
- Resources benoemen en organiseren

#### Leermaterialen
- **📖 Configuratie**: [Configuratiehandleiding](docs/chapter-03-configuration/configuration.md) - Omgeving instellen
- **🔐 Beveiliging**: [Verificatiepatronen en beheerde identiteit](docs/chapter-03-configuration/authsecurity.md) - Verificatiepatronen
- **📝 Voorbeelden**: [Voorbeeld van een database-app](examples/database-app/README.md) - AZD-databasevoorbeelden

#### Praktische oefeningen
- Meerdere omgevingen configureren (dev, staging, prod)
- Verificatie met beheerde identiteit instellen
- Omgevingsspecifieke configuraties implementeren

**💡 Resultaat van dit hoofdstuk**: Meerdere omgevingen beheren met de juiste verificatie en beveiliging

---

### 🏗️ Hoofdstuk 4: Infrastructuur als code en implementatie
**Vereisten**: Hoofdstukken 1-3 afgerond  
**Duur**: 1-1,5 uur  
**Complexiteit**: ⭐⭐⭐

#### Wat je leert
- Geavanceerde implementatiepatronen
- Infrastructuur als code met Bicep
- Strategieën voor het beschikbaar stellen van resources

#### Leermaterialen
- **📖 Implementatie**: [Implementatiehandleiding](docs/chapter-04-infrastructure/deployment-guide.md) - Complete workflows
- **🏗️ Inrichting**: [Resources inrichten](docs/chapter-04-infrastructure/provisioning.md) - Azure-resourcebeheer
- **📝 Voorbeelden**: [Voorbeeld van een Container App](../../examples/container-app) - Implementaties met containers

#### Praktische oefeningen
- Aangepaste Bicep-sjablonen maken
- Applicaties met meerdere services implementeren
- Blauw-groene implementatiestrategieën implementeren

**💡 Resultaat van dit hoofdstuk**: Complexe applicaties met meerdere services implementeren met aangepaste infrastructuursjablonen

---

### 🎯 Hoofdstuk 5: AI-oplossingen met meerdere agents (Gevorderd)
**Vereisten**: Hoofdstukken 1-2 afgerond  
**Duur**: 2-3 uur  
**Complexiteit**: ⭐⭐⭐⭐

#### Wat je leert
- Architectuurpatronen voor meerdere agents
- Orkestratie en coördinatie van agents
- AI-implementaties die klaar zijn voor productie

#### Leermaterialen
- **🤖 Uitgelicht ontwerp**: [Retailoplossing met meerdere agents](examples/retail-scenario.md) - Architectuurblauwdruk, geen complete applicatie
- **🛠️ ARM-sjablonen**: [ARM-sjabloonpakket](../../examples/retail-multiagent-arm-template) - Infrastructuurskelet; controleer de vereisten en ontbrekende applicatieonderdelen
- **📖 Architectuur**: [Coördinatiepatronen voor meerdere agents](docs/chapter-06-pre-deployment/coordination-patterns.md) - Patronen

#### Praktische oefeningen
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultaat van dit hoofdstuk**: Inzicht krijgen in het ontwerp van oplossingen met meerdere agents en vaststellen welke implementatie-, validatie- en operationele werkzaamheden nodig zijn naast een infrastructuurskelet

---

### 🔍 Hoofdstuk 6: Validatie en planning vóór implementatie
**Vereisten**: Hoofdstuk 4 afgerond  
**Duur**: 1 uur  
**Complexiteit**: ⭐⭐

#### Wat je leert
- Capaciteitsplanning en resourcevalidatie
- Strategieën voor SKU-selectie
- Controles vooraf en automatisering

#### Leermaterialen
- **📊 Planning**: [Capaciteitsplanning](docs/chapter-06-pre-deployment/capacity-planning.md) - Resourcevalidatie
- **💰 Selectie**: [SKU-selectie](docs/chapter-06-pre-deployment/sku-selection.md) - Kosteneffectieve keuzes
- **✅ Validatie**: [Controles vooraf](docs/chapter-06-pre-deployment/preflight-checks.md) - Geautomatiseerde scripts

#### Praktische oefeningen
- Scripts voor capaciteitsvalidatie uitvoeren
- SKU-selecties optimaliseren om kosten te besparen
- Geautomatiseerde controles vóór implementatie uitvoeren

**💡 Resultaat van dit hoofdstuk**: Implementaties valideren en optimaliseren voordat ze worden uitgevoerd

---

### 🚨 Hoofdstuk 7: Problemen oplossen en debuggen
**Vereisten**: Een hoofdstuk over implementatie afgerond  
**Duur**: 1-1,5 uur  
**Complexiteit**: ⭐⭐

#### Wat je leert
- Systematische aanpakken voor foutopsporing
- Veelvoorkomende problemen en oplossingen
- Problemen met AI oplossen

#### Leermaterialen
- **🔧 Veelvoorkomende problemen**: [Veelvoorkomende problemen](docs/chapter-07-troubleshooting/common-issues.md) - Veelgestelde vragen en oplossingen
- **🕵️ Foutopsporing**: [Handleiding voor foutopsporing](docs/chapter-07-troubleshooting/debugging.md) - Stapsgewijze strategieën
- **🤖 AI-problemen**: [Problemen met AI oplossen](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemen met AI-services

#### Praktische oefeningen
- Mislukte implementaties diagnosticeren
- Verificatieproblemen oplossen
- Connectiviteitsproblemen met AI-services opsporen

**💡 Resultaat van dit hoofdstuk**: Veelvoorkomende implementatieproblemen zelfstandig diagnosticeren en oplossen

---

### 🏢 Hoofdstuk 8: Patronen voor productie en ondernemingen
**Vereisten**: Hoofdstukken 1-4 afgerond  
**Duur**: 2-3 uur  
**Complexiteit**: ⭐⭐⭐⭐

#### Wat je leert
- Strategieën voor productie-implementaties
- Beveiligingspatronen voor ondernemingen
- Bewaking en kostenoptimalisatie

#### Leermaterialen
- **🏭 Productie**: [Aanbevolen werkwijzen voor AI in productie](docs/chapter-08-production/production-ai-practices.md) - Patronen voor ondernemingen
- **📝 Voorbeelden**: [Voorbeeld van microservices](../../examples/microservices) - Complexe architecturen
- **📊 Bewaking**: [Integratie met Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Bewaking

#### Praktische oefeningen
- Beveiligingspatronen voor ondernemingen implementeren
- Uitgebreide bewaking instellen
- Implementeren in productie met passend beheer

**💡 Resultaat van dit hoofdstuk**: Applicaties implementeren die klaar zijn voor ondernemingen, met volledige productiemogelijkheden

---

## 🎓 Overzicht van de workshop: praktisch leren

> **⚠️ WORKSHOPSTATUS: In ontwikkeling**  
> Het workshopmateriaal wordt momenteel ontwikkeld en verfijnd. De kernmodules werken, maar sommige geavanceerde onderdelen zijn nog niet compleet. We werken actief aan het voltooien van alle inhoud. [Voortgang bekijken →](workshop/README.md)

### Interactief workshopmateriaal
**Uitgebreid praktijkgericht leren met browsergebaseerde hulpmiddelen en begeleide oefeningen**

Ons workshopmateriaal biedt een gestructureerde, interactieve leerervaring als aanvulling op het hoofdstukgerichte curriculum hierboven. De workshop is ontworpen voor zelfstandig leren en sessies onder leiding van een docent.

#### 🛠️ Workshopfuncties
- **Browsergebaseerde interface**: Complete workshop op basis van MkDocs, met zoek-, kopieer- en themafuncties
- **Integratie met GitHub Codespaces**: Ontwikkelomgeving met één klik instellen
- **Gestructureerd leertraject**: Begeleide oefeningen in 8 modules (In totaal 3-4 uur)
- **Progressieve methode**: Introductie → Selectie → Validatie → Ontleding → Configuratie → Aanpassing → Afbreken → Afronding
- **Interactieve DevContainer-omgeving**: Vooraf geconfigureerde hulpprogramma's en afhankelijkheden

#### 📚 Opbouw van de workshopmodules
De workshop volgt een **progressieve methode met 8 modules** die je van ontdekking naar beheersing van implementaties brengt:

| Module | Onderwerp | Wat je gaat doen | Duur |
|--------|-------|----------------|----------|
| **0. Introductie** | Workshopoverzicht | Leerdoelen, vereisten en de opbouw van de workshop begrijpen | 15 min |
| **1. Selectie** | Sjablonen ontdekken | AZD-sjablonen verkennen en het juiste AI-sjabloon voor jouw scenario kiezen | 20 min |
| **2. Validatie** | Implementeren en controleren | Het sjabloon implementeren met `azd up` en controleren of de infrastructuur werkt | 30 min |
| **3. Ontleding** | De structuur begrijpen | GitHub Copilot gebruiken om de sjabloonarchitectuur, Bicep-bestanden en codeorganisatie te verkennen | 30 min |
| **4. Configuratie** | azure.yaml grondig bekijken | De `azure.yaml` configuratie, lifecycle-hooks en omgevingsvariabelen beheersen | 30 min |
| **5. Aanpassing** | Maak het eigen | AI Search, tracering en evaluatie inschakelen en het geheel aanpassen aan jouw scenario | 45 min |
| **6. Afbreken** | Opruimen | Resources veilig buiten gebruik stellen met `azd down --purge` | 15 min |
| **7. Afronding** | Volgende stappen | Resultaten en kernbegrippen doornemen en je leertraject voortzetten | 15 min |

**Workshopverloop:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Aan de slag met de workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Leerresultaten van de workshop
Na afloop van de workshop kunnen deelnemers:
- **AI-applicaties voor productie implementeren**: AZD gebruiken met Microsoft Foundry-services
- **Architecturen met meerdere agents beheersen**: Gecoördineerde AI-agentoplossingen implementeren
- **Aanbevolen beveiligingsprocedures implementeren**: Verificatie en toegangsbeheer configureren
- **Optimaliseren voor schaal**: Kosteneffectieve, goed presterende implementaties ontwerpen
- **Problemen met implementaties oplossen**: Veelvoorkomende problemen zelfstandig oplossen

#### 📖 Workshopbronnen
- **🎥 Interactieve handleiding**: [Workshopmateriaal](workshop/README.md) - Browsergebaseerde leeromgeving
- **📋 Instructies per module**:
  - [0. Introductie](workshop/docs/instructions/0-Introduction.md) - Workshopoverzicht en doelstellingen
  - [1. Selectie](workshop/docs/instructions/1-Select-AI-Template.md) - AI-sjablonen vinden en selecteren
  - [2. Validatie](workshop/docs/instructions/2-Validate-AI-Template.md) - Sjablonen implementeren en controleren
  - [3. Ontleding](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - De sjabloonarchitectuur verkennen
  - [4. Configuratie](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml beheersen
  - [5. Aanpassing](workshop/docs/instructions/5-Customize-AI-Template.md) - Aanpassen aan jouw scenario
  - [6. Afbreken](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Resources opruimen
  - [7. Afronding](workshop/docs/instructions/7-Wrap-up.md) - Terugblik en volgende stappen
- **🛠️ AI Workshop Lab**: [AI Workshop Lab](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-gerichte oefeningen
- **💡 Snel aan de slag**: [Handleiding voor het instellen van de workshop](workshop/README.md#browser-based-guide) - Omgeving configureren

**Ideaal voor**: Bedrijfstrainingen, universitaire cursussen, zelfstandig leren en bootcamps voor ontwikkelaars.

---

## 📖 Diepgaande verkenning: AZD-mogelijkheden

Naast de basis biedt AZD krachtige functies voor productie-implementaties:

- **Implementaties op basis van sjablonen** - Voorgebouwde sjablonen gebruiken voor veelvoorkomende toepassingspatronen
- **Infrastructuur als code** - Azure-resources beheren met Bicep of Terraform  
- **Geïntegreerde workflows** - Applicaties naadloos inrichten, implementeren en bewaken
- **Ontwikkelaarsvriendelijk** - Geoptimaliseerd voor de productiviteit en ervaring van ontwikkelaars

### **AZD + Microsoft Foundry: ideaal voor AI-implementaties**

**Waarom AZD voor AI-oplossingen?** AZD biedt oplossingen voor de belangrijkste uitdagingen waar AI-ontwikkelaars mee te maken krijgen:

- **Sjablonen geschikt voor AI** - Vooraf geconfigureerde sjablonen voor Microsoft Foundry Models, Azure AI Services en ML-workloads
- **Veilige AI-implementaties** - Ingebouwde beveiligingspatronen voor AI-services, API-sleutels en modeleindpunten  
- **AI-patronen voor productie** - Aanbevolen werkwijzen voor schaalbare, kosteneffectieve implementaties van AI-applicaties
- **AI-workflows van begin tot eind** - Van modelontwikkeling tot implementatie in productie, met passende bewaking
- **Kostenoptimalisatie** - Slimme strategieën voor resourcetoewijzing en schaling van AI-workloads
- **Integratie met Microsoft Foundry** - Naadloze verbinding met de modelcatalogus en eindpunten van Microsoft Foundry

---

## 🎯 Bibliotheek met sjablonen en voorbeelden

### Uitgelicht: Microsoft Foundry-sjablonen
**Begin hier als je AI-applicaties implementeert!**

> **Opmerking:** Deze sjablonen laten verschillende AI-patronen zien. Sommige zijn afkomstig uit externe Azure Samples; andere zijn lokaal geïmplementeerd.

| Sjabloon | Hoofdstuk | Complexiteit | Services | Type |
|----------|---------|------------|----------|------|
| [**Aan de slag met AI-chat**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Hoofdstuk 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Extern |
| [**Aan de slag met AI-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Hoofdstuk 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Extern |
| [**Azure Search + OpenAI-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Hoofdstuk 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (standaard) + Storage | Extern |
| [**Snelstart voor OpenAI-chatapp**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Hoofdstuk 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Extern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Hoofdstuk 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Extern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Hoofdstuk 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Extern |
| [**Retailoplossing met meerdere agents**](examples/retail-scenario.md) | Hoofdstuk 5 | ⭐⭐⭐⭐ | Voorgestelde architectuur en infrastructuurskelet; applicatie moet nog worden geïmplementeerd | **Lokale blauwdruk** |

### Uitgelicht: complete leerscenario's
**Leersjablonen gekoppeld aan hoofdstukken; controleer de status van elk upstream-project**

De `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, en `contoso-chat` repositories zijn **gearchiveerd**
toen dit op 10 december 2026 werd gecontroleerd. De onderstaande koppelingen zijn historische verwijzingen,
geen actuele aanbevelingen voor implementaties. Gebruik de
[lokale applicaties](examples/README.md) of een actief sjabloon waarvan je de vereisten
hebt gecontroleerd. Geen enkel extern sjabloon is hier gecertificeerd als klaar voor productie.

| Sjabloon | Leerhoofdstuk | Complexiteit | Belangrijkste leerpunt |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Hoofdstuk 2 | ⭐ | Basispatronen voor AI-implementatie |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Hoofdstuk 2 | ⭐⭐ | RAG-implementatie met Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Hoofdstuk 2 | ⭐⭐ | Agentgestuurde chat en evaluatietests voor specifieke voorbeelden |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Hoofdstuk 5 | ⭐⭐⭐ | Agentframework en functieaanroepen |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Hoofdstuk 8 | ⭐⭐⭐ | Orkestratie van bedrijfs-AI |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Hoofdstuk 5 | ⭐⭐⭐⭐ | Multi-agentarchitectuur met klant- en voorraadagents |

### Leren aan de hand van voorbeeldtypen

> **📌 Lokale versus externe voorbeelden:**  
> **Lokale voorbeelden** (in deze repo) = Bekijk de README van het voorbeeld voor de implementatiestatus en vereisten
> **Externe voorbeelden** (Azure-voorbeelden) = Kloon vanuit de gekoppelde repositories

#### Lokale voorbeelden (Klaar voor gebruik)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Architectuurblauwdruk met een ARM-infrastructuursjabloon
  - Voorgestelde rollen voor klant- en voorraadagents
  - Bewaking, evaluatie en toepassingscode moeten worden geïmplementeerd en gecontroleerd
  - Alleen resources inrichten levert geen werkende retailtoepassing op

#### Lokale voorbeelden - containertoepassingen (Hoofdstukken 2-5)
**Uitgebreide voorbeelden van containerimplementaties in deze repository:**
- [**Voorbeelden van Container Apps**](examples/container-app/README.md) - Volledige handleiding voor implementaties in containers
  - [Eenvoudige Flask-API](../../examples/container-app/simple-flask-api) - Basis-REST-API met schalen naar nul
  - [Microservicesarchitectuur](../../examples/container-app/microservices) - Voorbeeld met twee services om te leren; aanvullende werkzaamheden zijn nodig om dit geschikt te maken voor productie
  - Implementatiepatronen voor Quick Start, productie en geavanceerd gebruik
  - Richtlijnen voor bewaking, beveiliging en kostenoptimalisatie

#### Externe voorbeelden - eenvoudige toepassingen (Hoofdstukken 1-2)
**Historische verwijzingen en een actief container voorbeeld (controleer de status voordat je het gebruikt):**
- [Eenvoudige web-app - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Basispatronen voor implementatie
- [Statische website - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementatie van statische inhoud
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API-implementatie

#### Externe voorbeelden - database-integratie (Hoofdstuk 3-4)  
- [Database-app - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Patronen voor databaseconnectiviteit
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverloze gegevensworkflow

#### Externe voorbeelden - geavanceerde patronen (Hoofdstukken 4-8)
- [Java-microservices](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architecturen met meerdere services
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Achtergrondverwerking  
- [Enterprise ML Pipeline](https://github.com/Azure/mlops-v2) - MLOps-referentiepatronen; geen kant-en-klaar AZD-sjabloon

### Collecties met externe sjablonen
- [**Officiële AZD-sjabloongalerie**](https://azure.github.io/awesome-azd/) - Samengestelde collectie van officiële en communitysjablonen
- [**Azure Developer CLI-sjablonen**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn-documentatie over sjablonen
- [**Voorbeeldenmap**](examples/README.md) - Lokale leervoorbeelden met gedetailleerde uitleg

---

## 📚 Leermiddelen en referenties

### Naslaggidsen
- [**Spiekbriefje met opdrachten**](resources/cheat-sheet.md) - Essentiële azd-opdrachten, geordend per hoofdstuk
- [**Woordenlijst**](resources/glossary.md) - Terminologie van Azure en azd  
- [**Veelgestelde vragen**](resources/faq.md) - Veelgestelde vragen, geordend per leerhoofdstuk
- [**Studiegids**](resources/study-guide.md) - Uitgebreide oefenopgaven

### Praktijkworkshops
- [**AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Maak je AI-oplossingen implementeerbaar met AZD (2-3 uur)
- [**Interactieve workshop**](workshop/README.md) - Oefeningen met begeleiding in 8 modules, met MkDocs en GitHub Codespaces
  - Volgt: Introductie → Selectie → Validatie → Ontleding → Configuratie → Aanpassing → Afbouw → Afronding

### Externe leermiddelen
- [Documentatie van Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-prijscalculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure-status](https://status.azure.com/)

### AI-agentvaardigheden voor je editor
- [**Microsoft Azure Skills op skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 open agentvaardigheden voor Azure AI, Foundry, implementatie, diagnostiek, kostenoptimalisatie en meer. Installeer ze in GitHub Copilot, Cursor, Claude Code of een andere ondersteunde agent:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Beknopte gids voor probleemoplossing

**Veelvoorkomende problemen voor beginners en directe oplossingen:**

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
<summary><strong>❌ "No subscription found" of "Subscription not set"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" of "Quota exceeded"</strong></summary>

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
<summary><strong>❌ "azd up" mislukt halverwege</strong></summary>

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
<summary><strong>❌ "Authentication failed" of "Token expired"</strong></summary>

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
<summary><strong>❌ "Resource already exists" of naamgevingsconflicten</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ De implementatie van de sjabloon duurt te lang</strong></summary>

**Normale wachttijden:**
- Eenvoudige web-app: 5-10 minuten
- App met database: 10-15 minuten
- AI-toepassingen: 15-25 minuten (Het inrichten van OpenAI duurt lang)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" of "Forbidden"</strong></summary>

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
<summary><strong>❌ De URL van de geïmplementeerde toepassing is niet te vinden</strong></summary>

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

### 📚 Uitgebreide bronnen voor probleemoplossing

- **Gids voor veelvoorkomende problemen:** [Gedetailleerde oplossingen](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemen specifiek voor AI:** [Probleemoplossing voor AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Gids voor foutopsporing:** [Stapsgewijze foutopsporing](docs/chapter-07-troubleshooting/debugging.md)
- **Hulp krijgen:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Cursus afronden en certificering

### Voortgang bijhouden
Houd je leerproces bij voor elk hoofdstuk:

- [ ] **Hoofdstuk 1**: Basis en snelle start ✅
- [ ] **Hoofdstuk 2**: AI-gerichte ontwikkeling ✅  
- [ ] **Hoofdstuk 3**: Configuratie en verificatie ✅
- [ ] **Hoofdstuk 4**: Infrastructuur als code en implementatie ✅
- [ ] **Hoofdstuk 5**: AI-oplossingen met meerdere agents ✅
- [ ] **Hoofdstuk 6**: Validatie en planning vóór implementatie ✅
- [ ] **Hoofdstuk 7**: Probleemoplossing en foutopsporing ✅
- [ ] **Hoofdstuk 8**: Patronen voor productie en ondernemingen ✅

### Kennis toetsen
Controleer na elk hoofdstuk je kennis door:
1. **Praktische oefening**: De praktijkimplementatie van het hoofdstuk uit te voeren
2. **Kennistoets**: De veelgestelde vragen voor je hoofdstuk door te nemen
3. **Communitygesprek**: Je ervaring te delen op Azure Discord
4. **Volgend hoofdstuk**: Door te gaan naar het volgende complexiteitsniveau

### Voordelen van het afronden van de cursus
Na afronding van alle hoofdstukken heb je:
- **Productie-ervaring**: Echte AI-toepassingen op Azure geïmplementeerd
- **Professionele vaardigheden**: Implementatiemogelijkheden die geschikt zijn voor ondernemingen  
- **Erkenning in de community**: Actief lid van de Azure-ontwikkelaarscommunity
- **Carrièreontwikkeling**: Veelgevraagde expertise in AZD en AI-implementatie

---

## 🤝 Community en ondersteuning

### Hulp en ondersteuning krijgen
- **Technische problemen**: [Bugs melden en functies aanvragen](https://github.com/microsoft/azd-for-beginners/issues)
- **Vragen over leren**: [Microsoft Azure Discord-community](https://discord.gg/microsoft-azure) en [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Hulp specifiek voor AI**: Word lid van [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentatie**: [Officiële documentatie van Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Inzichten van de community op Microsoft Foundry Discord

**Onderwerpen die de community bespreekt:**
- Implementaties met meerdere services, referentiegegevensbeheer en gereedheid voor productie
- AI-specifieke sjablonen, handleidingen voor probleemoplossing en best practices

**Word lid van onze community om:**
- Je AZD- en AI-ervaringen te delen en hulp te krijgen
- Vroege previews van nieuwe AI-sjablonen te bekijken
- Bij te dragen aan best practices voor AI-implementatie
- Invloed uit te oefenen op toekomstige AI- en AZD-functies

### Bijdragen aan de cursus
Bijdragen zijn welkom! Lees onze [Handleiding voor bijdragen](CONTRIBUTING.md) voor meer informatie over:
- **Verbeteringen aan de inhoud**: Bestaande hoofdstukken en voorbeelden verbeteren
- **Nieuwe voorbeelden**: Praktijkscenario's en sjablonen toevoegen  
- **Vertaling**: Meertalige ondersteuning helpen onderhouden
- **Bugmeldingen**: De nauwkeurigheid en duidelijkheid verbeteren
- **Communityrichtlijnen**: Onze inclusieve communityrichtlijnen volgen

---

## 📄 Cursusinformatie

### Licentie
Dit project is gelicentieerd onder de MIT-licentie. Zie het bestand [LICENSE](../../LICENSE) voor meer informatie.

### Gerelateerde Microsoft-leermiddelen

Ons team maakt ook andere uitgebreide leercursussen:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j voor beginners](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js voor beginners](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain voor beginners](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD voor beginners](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI voor beginners](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP voor beginners](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agents voor beginners](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatieve AI-reeks
[![Generatieve AI voor beginners](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Kernonderwerpen
[![ML voor beginners](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datawetenschap voor beginners](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI voor beginners](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cyberbeveiliging voor beginners](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webontwikkeling voor beginners](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT voor beginners](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-ontwikkeling voor beginners](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-reeks
[![Copilot voor AI-programmeren in duo's](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot voor C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-avontuur](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Cursusnavigatie

**🚀 Klaar om te beginnen met leren?**

**Beginners**: Begin met [Hoofdstuk 1: Fundament en snelle start](#-chapter-1-foundation--quick-start)  
**AI-ontwikkelaars**: Ga naar [Hoofdstuk 2: AI-firstontwikkeling](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Ervaren ontwikkelaars**: Begin met [Hoofdstuk 3: Configuratie en authenticatie](#️-chapter-3-configuration--authentication)

**Volgende stappen**: [Begin aan hoofdstuk 1 - AZD-basisbeginselen](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->