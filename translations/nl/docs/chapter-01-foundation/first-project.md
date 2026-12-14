# Je eerste project - Praktische zelfstudie

**Hoofdstuknavigatie:**
- **📚 Cursusstartpagina**: [AZD voor beginners](../../README.md)
- **📖 Huidig hoofdstuk**: Hoofdstuk 1 - Basis en snelle start
- **⬅️ Vorige**: [Installatie en configuratie](installation.md)
- **➡️ Volgende**: [Je eigen app gebruiken](bring-your-own-app.md)
- **🚀 Volgend hoofdstuk**: [Hoofdstuk 2: AI-eerst ontwikkelen](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Inleiding

Welkom bij je eerste Azure Developer CLI-project! Je gaat een todo-app implementeren met een React-frontend, een Node.js-API en Azure Cosmos DB. De sjabloon heeft nog steeds de historische naam `todo-nodejs-mongo`; de huidige infrastructuur gebruikt Cosmos DB voor NoSQL. Bekijk daarom de gedownloade README en `infra/` in plaats van op basis van de naam de database-API af te leiden.

> Beoordeeld aan de hand van `azd 1.37.2` en de openbare sjabloon in november 2026. De voorbeelden hieronder gebruiken Bash; voor JSON-extractie is ook `jq`vereist. Aan Azure-implementaties zijn kosten verbonden; deze zijn tijdens deze beoordeling niet uitgevoerd.

> **Melding over gearchiveerde sjabloon (2026-12-10):** De externe `todo-*` repositories
> die in deze historische rondleiding worden gebruikt, zijn inmiddels gearchiveerd. De compatibiliteit van hun afhankelijkheden en/runtime
> is niet geverifieerd door de huidige voorbeeldtests van deze cursus. Volg voor een
> onderhouden eerste implementatie de
> [rondleiding van de lokale Flask-API](../../examples/container-app/simple-flask-api/README.md).
> Beschouw de oudere sjabloonopdrachten hieronder niet als de huidige aanbevolen aanpak.

## Leerdoelen

Na het voltooien van deze zelfstudie kun je:
- De initialisatieworkflow voor azd-projecten met sjablonen beheersen
- De projectstructuur en configuratiebestanden van Azure Developer CLI begrijpen
- Een volledige applicatie implementeren in Azure, inclusief het inrichten van infrastructuur
- Strategieën voor applicatie-updates en nieuwe implementaties toepassen
- Meerdere omgevingen beheren voor ontwikkeling en staging
- Praktijken toepassen voor het opruimen van resources en kostenbeheer

## Leerresultaten

Na afloop kun je:
- Zelfstandig azd-projecten vanuit sjablonen initialiseren en configureren
- AzD-projectstructuren effectief doorlopen en aanpassen
- Full-stack-applicaties met één opdracht in Azure implementeren
- Veelvoorkomende implementatieproblemen en authenticatieproblemen oplossen
- Meerdere Azure-omgevingen beheren voor verschillende implementatiefasen
- Workflows voor continue implementatie van applicatie-updates toepassen

## Aan de slag

### Checklist met vereisten
- ✅ Azure Developer CLI geïnstalleerd ([Installatiehandleiding](installation.md))
- ✅ AZD-authenticatie voltooid met `azd auth login`
- ✅ Git geïnstalleerd op je systeem
- ✅ Node.js 22 LTS (of een ondersteunde versie die vereist is door de gedownloade sjabloon)
- ✅ Visual Studio Code (aanbevolen)

Voer voordat je verdergaat de configuratievalidator uit vanuit de hoofdmap van de repository:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Je configuratie controleren
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Optionele Azure CLI-authenticatie controleren

```bash
az account show
```

### Node.js-versie controleren
```bash
node --version
```

## Stap 1: Kies een sjabloon en initialiseer deze

We beginnen met een populaire sjabloon voor een todo-app met een React-frontend en een Node.js-API-backend.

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

### Wat is er zojuist gebeurd?
- De sjablooncode is gedownload naar je lokale map
- Er is een bestand `azure.yaml` gemaakt met servicedefinities
- Infrastructuurcode is ingesteld in de map `infra/` directory
- Er is een omgevingsconfiguratie gemaakt

## Stap 2: De projectstructuur verkennen

Laten we bekijken wat azd voor ons heeft gemaakt:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Je zou het volgende moeten zien:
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

### Belangrijke bestanden om te begrijpen

**azure.yaml** - Het hart van je azd-project:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Infrastructuurdefinitie:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Stap 3: Je project aanpassen (Optioneel)

Voordat je implementeert, kun je de applicatie aanpassen:

### De frontend aanpassen
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Breng een eenvoudige wijziging aan:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Omgevingsvariabelen configureren
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Deze twee aangepaste waarden laten alleen lokale opslag zien. De standaardsjabloon gebruikt `WEBSITE_TITLE` of `API_VERSION`niet; ze veranderen de app dus niet. De expliciete broncodewijziging hierboven verandert de weergegeven titel.

## Stap 4: Implementeren in Azure

Nu komt het spannende deel: alles implementeren in Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Wat gebeurt er tijdens de implementatie?

De workflow richt de infrastructuur in en verpakt de/code en implementeert deze. De exacte volgorde kan worden aangepast via `workflows.up` in `azure.yaml`; deze sjabloon geeft aan dat eerst de infrastructuur wordt ingericht en daarna de implementatie plaatsvindt. Ga er niet van uit dat elke sjabloon dezelfde fasenvolgorde gebruikt.

### Verwachte uitvoer
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Stap 5: Je applicatie testen

### Je applicatie openen
Klik op de URL in de implementatie-uitvoer of haal deze op wanneer je maar wilt:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### De todo-app testen
1. **Een todo-item toevoegen** - Klik op 'Add Todo' en voer een taak in
2. **Als voltooid markeren** - Vink voltooide items aan
3. **Items verwijderen** - Verwijder todo-items die je niet meer nodig hebt

### Je applicatie controleren
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Je implementatie verifiëren

Loop deze korte checklist na voordat je verdergaat om te controleren of alles echt werkt—ga er niet van uit dat 'implementatie geslaagd' betekent dat 'de app werkt':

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

**De implementatie is geverifieerd wanneer:**
- ✅ `azd show` een bereikbare eindpunt-URL vermeldt
- ✅ De URL wordt zonder fouten geopend in je browser
- ✅ De belangrijkste functies werken (toevoegen/voltooien/een todo verwijderen)
- ✅ `azd monitor --logs` aangeeft dat er verzoeken binnenkomen zonder onverwachte fouten

Als een controle mislukt, ga dan naar [Hoofdstuk 7: Problemen oplossen](../chapter-07-troubleshooting/README.md).

## Stap 6: Wijzigingen aanbrengen en opnieuw implementeren

Laten we een wijziging aanbrengen en bekijken hoe eenvoudig je de app kunt bijwerken:

### De API aanpassen
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Voeg een aangepaste antwoordheader toe:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Alleen de codewijzigingen implementeren
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Stap 7: Meerdere omgevingen beheren

Maak een stagingomgeving om wijzigingen te testen voordat je ze in productie neemt:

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

### Omgevingen vergelijken
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Stap 8: Resources opruimen

Ruim alles op wanneer je klaar bent met experimenteren, zodat er geen doorlopende kosten ontstaan:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klassieke app versus AI-app: dezelfde workflow

Je hebt zojuist een traditionele webapplicatie geïmplementeerd. Maar wat als je in plaats daarvan een AI-app wilde implementeren, bijvoorbeeld een chatapp die wordt aangedreven door Microsoft Foundry Models?

Het goede nieuws: **de workflow is identiek.**

| Stap | Klassieke todo-app | AI-chatapp |
|------|-----------------|-------------|
| Initialiseren (lege map) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Authenticeren | `azd auth login` | `azd auth login` |
| Implementeren | `azd up` | `azd up` |
| Controleren | `azd monitor` | `azd monitor` |
| Opruimen | `azd down --force --purge` | `azd down --force --purge` |

De lifecycle-opdrachten zijn hetzelfde, maar de vereisten verschillen. Voor een AI-sjabloon kunnen toegang tot modellen, regionale quota, gegevensinvoer en aanvullende configuratie nodig zijn. Lees de README voordat je implementeert; `azd up` kan ontbrekende machtigingen of quota niet leveren.

Dit is het kernprincipe van azd: **één workflow, elke workload.** De vaardigheden die je in deze zelfstudie hebt geoefend—initialiseren, implementeren, controleren, opnieuw implementeren en opruimen—zijn net zo goed van toepassing op AI-applicaties en agents.

---

## Wat je hebt geleerd

Gefeliciteerd! Je hebt met succes:
- ✅ Een azd-project vanuit een sjabloon geïnitialiseerd
- ✅ De projectstructuur en belangrijke bestanden verkend
- ✅ Een full-stack-applicatie in Azure geïmplementeerd
- ✅ Codewijzigingen aangebracht en opnieuw geïmplementeerd
- ✅ Meerdere omgevingen beheerd
- ✅ Resources opgeruimd

## 🎯 Vaardigheden valideren met oefeningen

### Oefening 1: Een andere sjabloon implementeren (15 minuten)
**Doel**: Aantonen dat je de workflow voor azd-initialisatie en -implementatie beheerst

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

**Succescriteria:**
- [ ] De applicatie wordt zonder fouten geïmplementeerd
- [ ] Je kunt de URL van de applicatie openen in een browser
- [ ] De applicatie werkt correct (toevoegen/todo-items verwijderen)
- [ ] Alle resources zijn met succes opgeruimd

### Oefening 2: Configuratie aanpassen (20 minuten)
**Doel**: Oefenen met het lokaal opslaan van omgevingswaarden zonder dit te verwarren met runtimeconfiguratie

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

**Succescriteria:**
- [ ] De aangepaste omgeving is gemaakt
- [ ] Omgevingsvariabelen zijn ingesteld en kunnen worden opgehaald
- [ ] `azd env get-value APP_TITLE` toont `My Custom Todo App`
- [ ] Je kunt uitleggen waarom deze waarden de standaardsjabloon niet wijzigen, tenzij de code of/infrastructuur ze gebruikt

### Oefening 3: Workflow met meerdere omgevingen (25 minuten)
**Doel**: Omgevingsbeheer en implementatiestrategieën beheersen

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

**Succescriteria:**
- [ ] Er zijn twee omgevingen gemaakt met verschillende configuraties
- [ ] Beide omgevingen zijn met succes geïmplementeerd
- [ ] Je kunt met `azd env select`
- [ ] tussen omgevingen schakelen
- [ ] Omgevingsvariabelen verschillen per omgeving

## 📊 Je voortgang

**Bestede tijd**: ~60–90 minuten  
**Verworven vaardigheden**:
- ✅ Projecten initialiseren op basis van sjablonen
- ✅ Azure-resources inrichten
- ✅ Workflows voor applicatie-implementatie
- ✅ Omgevingen beheren
- ✅ Configuratie beheren
- ✅ Resources opruimen en kosten beheren

**Volgende niveau**: Je bent klaar voor [Configuratiehandleiding](../chapter-03-configuration/configuration.md) om geavanceerde configuratiepatronen te leren!

## Veelvoorkomende problemen oplossen

### Authenticatiefouten
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Implementatiefouten
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Conflicten met resourcenamen
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Poort/Netwerkproblemen
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Volgende stappen

Nu je je eerste project hebt voltooid, kun je deze geavanceerde onderwerpen verkennen:

### 1. Infrastructuur aanpassen
- [Infrastructuur als code](../chapter-04-infrastructure/provisioning.md)
- [Database-infrastructuur toevoegen](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI/CD instellen
- [Implementatiehandleiding](../chapter-04-infrastructure/deployment-guide.md) - Volledige CI/CD-workflows
- [Documentatie van Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Pipelineconfiguratie

### 3. Best practices voor productie
- [Implementatiehandleiding](../chapter-04-infrastructure/deployment-guide.md) - Beveiliging, prestaties en bewaking

### 4. Meer sjablonen verkennen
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

## Aanvullende bronnen

### Leermateriaal
- [Documentatie van Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Community en ondersteuning
- [Azure Developer CLI op GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer-community](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Sjablonen en voorbeelden
- [Officiële sjabloongalerie](https://azure.github.io/awesome-azd/)
- [Bijdragen van de community aan sjablonen](https://github.com/Azure/awesome-azd)
- [Broncode van de todo-sjabloon](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Gefeliciteerd met het voltooien van je eerste azd-project!** Je bent nu klaar om vol vertrouwen geweldige applicaties op Azure te bouwen en te implementeren.

---

**Hoofdstuknavigatie:**
- **📚 Cursusstartpagina**: [AZD voor beginners](../../README.md)
- **📖 Huidig hoofdstuk**: Hoofdstuk 1 - Basis en snelle start
- **⬅️ Vorige**: [Installatie en configuratie](installation.md)
- **➡️ Volgende**: [Je eigen app gebruiken](bring-your-own-app.md)
- **🚀 Volgend hoofdstuk**: [Hoofdstuk 2: AI-eerst ontwikkelen](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->