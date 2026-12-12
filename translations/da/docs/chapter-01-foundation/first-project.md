# Dit første projekt – praktisk vejledning

**Kapitelnavigation:**
- **📚 Kursusforside**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 1 – Grundlag og hurtig start
- **⬅️ Forrige**: [Installation og konfiguration](installation.md)
- **➡️ Næste**: [Medbring din egen app](bring-your-own-app.md)
- **🚀 Næste kapitel**: [Kapitel 2: AI-først-udvikling](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introduktion

Velkommen til dit første Azure Developer CLI-projekt! Du implementerer en todo-applikation med en React-frontend, en Node.js-API og Azure Cosmos DB. Skabelonen har beholdt sit historiske navn `todo-nodejs-mongo`; dens aktuelle infrastruktur bruger Cosmos DB for NoSQL, så undersøg den downloadede README-fil og `infra/` i stedet for at udlede database-API'en ud fra navnet.

> Gennemgået i forhold til `azd 1.37.2` og den offentlige skabelon i november 2026. Eksemplerne nedenfor bruger Bash; JSON-udtræk kræver også `jq`. Azure-implementeringer medfører omkostninger og blev ikke udført under denne gennemgang.

> **Bemærkning om arkiverede skabeloner (2026-12-10):** De eksterne `todo-*` repositories
> brugt i denne historiske gennemgang er nu arkiveret. Deres afhængigheders/runtime-
> kompatibilitet er ikke verificeret af dette kursus' aktuelle eksempeltests. Følg
> for en vedligeholdt første implementering
> [den lokale Flask API-gennemgang](../../examples/container-app/simple-flask-api/README.md).
> Betragt ikke de ældre skabelonkommandoer nedenfor som den aktuelt anbefalede fremgangsmåde.

## Læringsmål

Når du har gennemført denne vejledning, kan du:
- Mestre arbejdsgangen for initialisering af et azd-projekt ved hjælp af skabeloner
- Forstå Azure Developer CLI-projektstrukturen og konfigurationsfilerne
- Udføre en komplet implementering af en applikation i Azure med klargøring af infrastruktur
- Implementere strategier for applikationsopdateringer og genimplementering
- Administrere flere miljøer til udvikling og test
- Anvende praksisser for oprydning af ressourcer og omkostningsstyring

## Læringsudbytte

Når du har gennemført forløbet, kan du:
- Initialisere og konfigurere azd-projekter fra skabeloner på egen hånd
- Navigere i og effektivt ændre azd-projektstrukturer
- Implementere full-stack-applikationer i Azure med enkeltkommandoer
- Fejlsøge almindelige implementeringsproblemer og godkendelsesproblemer
- Administrere flere Azure-miljøer til forskellige implementeringsfaser
- Implementere arbejdsgange for kontinuerlig implementering af applikationsopdateringer

## Kom godt i gang

### Tjekliste over forudsætninger
- ✅ Azure Developer CLI er installeret ([Installationsvejledning](installation.md))
- ✅ AZD-godkendelse er gennemført med `azd auth login`
- ✅ Git er installeret på dit system
- ✅ Node.js 22 LTS (eller en understøttet version, som den downloadede skabelon kræver)
- ✅ Visual Studio Code (anbefales)

Kør opsætningsvalidatoren fra repository-roden, før du fortsætter:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Kontrollér din opsætning
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Bekræft valgfri godkendelse med Azure CLI

```bash
az account show
```

### Kontrollér Node.js-versionen
```bash
node --version
```

## Trin 1: Vælg og initialisér en skabelon

Lad os begynde med en populær skabelon til en todo-applikation, der indeholder en React-frontend og en Node.js-API-backend.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Hvad skete der lige?
- Skabelonkoden blev downloadet til din lokale mappe
- Oprettede en `azure.yaml` fil med servicedefinitioner
- Konfigurerede infrastrukturkode i mappen `infra/` mappen
- Oprettede en miljøkonfiguration

## Trin 2: Udforsk projektstrukturen

Lad os undersøge, hvad azd oprettede for os:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Du bør se:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Vigtige filer at kende

**azure.yaml** – Hjertet i dit azd-projekt:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – Infrastrukturdefinition:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Trin 3: Tilpas dit projekt (Valgfrit)

Du kan tilpasse applikationen, før du implementerer den:

### Redigér frontend'en
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Foretag en enkel ændring:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurér miljøvariabler
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Disse to brugerdefinerede værdier demonstrerer kun lokal lagring. Standardskabelonen bruger ikke `WEBSITE_TITLE` eller `API_VERSION`, så de ændrer ikke appen. Den eksplicitte kildekodeændring ovenfor ændrer den viste titel.

## Trin 4: Implementér i Azure

Nu kommer den spændende del – implementér det hele i Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Hvad sker der under implementeringen?

Arbejdsgangen klargør infrastrukturen og pakker/implementerer kode. Den præcise rækkefølge kan tilpasses via `workflows.up` i `azure.yaml`; denne skabelon angiver klargøring efterfulgt af implementering. Gå ikke ud fra, at faserne altid følger samme rækkefølge i alle skabeloner.

### Forventet output
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Trin 5: Test din applikation

### Åbn din applikation
Klik på den URL, der vises i implementeringsoutputtet, eller hent den når som helst:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Test Todo-appen
1. **Tilføj et todo-element** – Klik på "Add Todo", og indtast en opgave
2. **Markér som fuldført** – Markér fuldførte elementer
3. **Slet elementer** – Fjern todos, du ikke længere har brug for

### Overvåg din applikation
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Bekræft din implementering

Gennemgå denne hurtige tjekliste, før du fortsætter, for at bekræfte, at alt faktisk virker – gå ikke ud fra, at "implementeringen lykkedes" betyder, at "appen virker":

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Implementeringen er verificeret, når:**
- ✅ `azd show` viser en URL til et tilgængeligt endpoint
- ✅ URL'en åbner i din browser uden fejl
- ✅ Kernefunktionerne virker (tilføj/fuldfør/slet et todo-element)
- ✅ `azd monitor --logs` viser, at forespørgsler modtages uden uventede fejl

Hvis en kontrol mislykkes, kan du gå direkte til [Kapitel 7: Fejlfinding](../chapter-07-troubleshooting/README.md).

## Trin 6: Foretag ændringer, og implementér igen

Lad os foretage en ændring og se, hvor nemt det er at opdatere:

### Redigér API'en
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Tilføj et brugerdefineret svarheader:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Implementér kun kodeændringerne
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Trin 7: Administrér flere miljøer

Opret et staging-miljø for at teste ændringer før produktion:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Sammenligning af miljøer
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Trin 8: Ryd op i ressourcerne

Når du er færdig med at eksperimentere, skal du rydde op for at undgå løbende omkostninger:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klassisk app kontra AI-drevet app: Samme arbejdsgang

Du har netop implementeret en traditionel webapplikation. Men hvad nu, hvis du i stedet ville implementere en AI-drevet app – for eksempel en chatapplikation baseret på Microsoft Foundry Models?

Den gode nyhed: **arbejdsgangen er identisk.**

| Trin | Klassisk Todo-app | AI-chatapp |
|------|-----------------|-------------|
| Initialisér (tom mappe) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Godkend | `azd auth login` | `azd auth login` |
| Implementér | `azd up` | `azd up` |
| Overvåg | `azd monitor` | `azd monitor` |
| Ryd op | `azd down --force --purge` | `azd down --force --purge` |

Livscykluskommandoerne er de samme, men forudsætningerne er forskellige. En AI-skabelon kan kræve modeladgang, regional kvote, dataindlæsning og yderligere konfiguration. Læs dens README før implementering; `azd up` kan ikke give manglende tilladelser eller kvote.

Dette er azd's grundprincip: **én arbejdsgang, enhver type arbejdsbelastning.** De færdigheder, du har øvet i denne vejledning – initialisering, implementering, overvågning, genimplementering og oprydning – gælder lige så godt for AI-applikationer og agenter.

---

## Det har du lært

Tillykke! Du har gennemført følgende:
- ✅ Initialiseret et azd-projekt fra en skabelon
- ✅ Udforsket projektstrukturen og de vigtigste filer
- ✅ Implementeret en full-stack-applikation i Azure
- ✅ Foretaget kodeændringer og implementeret igen
- ✅ Administreret flere miljøer
- ✅ Ryddet op i ressourcer

## 🎯 Øvelser til validering af færdigheder

### Øvelse 1: Implementér en anden skabelon (15 minutter)
**Mål**: Demonstrér, at du mestrer azd init og implementeringsarbejdsgangen

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Succeskriterier:**
- [ ] Applikationen implementeres uden fejl
- [ ] Du kan åbne applikationens URL i en browser
- [ ] Applikationen fungerer korrekt (tilføj/fjern todo-elementer)
- [ ] Alle ressourcer er ryddet op uden problemer

### Øvelse 2: Tilpas konfigurationen (20 minutter)
**Mål**: Øv dig i at gemme lokale miljøværdier uden at forveksle dem med runtime-konfiguration

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Succeskriterier:**
- [ ] Brugerdefineret miljø oprettet uden problemer
- [ ] Miljøvariabler angivet og kan hentes
- [ ] `azd env get-value APP_TITLE` udskriver `My Custom Todo App`
- [ ] Du kan forklare, hvorfor disse værdier ikke ændrer standardappen, medmindre kode eller infrastruktur/bruger dem

### Øvelse 3: Arbejdsgang med flere miljøer (25 minutter)
**Mål**: Mestre miljøstyring og implementeringsstrategier

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Succeskriterier:**
- [ ] To miljøer oprettet med forskellige konfigurationer
- [ ] Begge miljøer implementeret uden problemer
- [ ] Du kan skifte mellem miljøer ved hjælp af `azd env select`
- [ ] Miljøvariablerne er forskellige mellem miljøerne
- [ ] Begge miljøer ryddet op uden problemer

## 📊 Dit fremskridt

**Tidsforbrug**: ~60-90 minutter  
**Opnåede færdigheder**:
- ✅ Initialisering af projekter baseret på skabeloner
- ✅ Klargøring af Azure-ressourcer
- ✅ Arbejdsgange for applikationsimplementering
- ✅ Miljøstyring
- ✅ Konfigurationsstyring
- ✅ Oprydning af ressourcer og omkostningsstyring

**Næste niveau**: Du er klar til [Konfigurationsvejledning](../chapter-03-configuration/configuration.md) for at lære avancerede konfigurationsmønstre!

## Fejlfinding af almindelige problemer

### Godkendelsesfejl
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Implementeringsfejl
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikter om ressourcenavne
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port- og/netværksproblemer
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Næste trin

Nu, hvor du har gennemført dit første projekt, kan du udforske disse avancerede emner:

### 1. Tilpas infrastrukturen
- [Infrastruktur som kode](../chapter-04-infrastructure/provisioning.md)
- [Tilføj databaseinfrastruktur](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Konfigurér CI/CD
- [Implementeringsvejledning](../chapter-04-infrastructure/deployment-guide.md) – Komplette CI/CD-arbejdsgange
- [Azure Developer CLI-dokumentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – Konfiguration af pipelines

### 3. Bedste praksis for produktion
- [Implementeringsvejledning](../chapter-04-infrastructure/deployment-guide.md) – Sikkerhed, ydeevne og overvågning

### 4. Udforsk flere skabeloner
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Yderligere ressourcer

### Læringsmaterialer
- [Azure Developer CLI-dokumentation](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Fællesskab og support
- [Azure Developer CLI på GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer-fællesskabet](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Skabeloner og eksempler
- [Officielt skabelongalleri](https://azure.github.io/awesome-azd/)
- [Bidrag fra fællesskabet til skabeloner](https://github.com/Azure/awesome-azd)
- [Todo-skabelonens kildekode](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Tillykke med at have gennemført dit første azd-projekt!** Nu er du klar til trygt at bygge og implementere fantastiske applikationer i Azure.

---

**Kapitelnavigation:**
- **📚 Kursusforside**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 1 – Grundlag og hurtig start
- **⬅️ Forrige**: [Installation og konfiguration](installation.md)
- **➡️ Næste**: [Medbring din egen app](bring-your-own-app.md)
- **🚀 Næste kapitel**: [Kapitel 2: AI-først-udvikling](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->