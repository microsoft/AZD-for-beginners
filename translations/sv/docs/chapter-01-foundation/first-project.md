# Ditt första projekt – praktisk handledning

**Kapitelnavigering:**
- **📚 Kursens startsida**: [AZD For Beginners](../../README.md)
- **📖 Aktuellt kapitel**: Kapitel 1 – Grunder och snabbstart
- **⬅️ Föregående**: [Installation och konfiguration](installation.md)
- **➡️ Nästa**: [Ta med din egen app](bring-your-own-app.md)
- **🚀 Nästa kapitel**: [Kapitel 2: AI-först-utveckling](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introduktion

Välkommen till ditt första Azure Developer CLI-projekt! Du distribuerar ett todo-program med ett React-gränssnitt, ett Node.js-API och Azure Cosmos DB. Mallen har kvar sitt historiska namn `todo-nodejs-mongo`; den aktuella infrastrukturen använder Cosmos DB for NoSQL, så läs README-filen som laddats ned och `infra/` i stället för att dra slutsatser om databas-API:t utifrån namnet.

> Granskad mot `azd 1.37.2` och den offentliga mallen i november 2026. Exemplen nedan använder Bash; JSON-extrahering kräver också `jq`. Azure-distributioner medför kostnader och utfördes inte under den här granskningen.

> **Meddelande om arkiverade mallar (2026-12-10):** De externa `todo-*` arkiven
> som används i den här historiska genomgången är nu arkiverade. Deras beroende-/och körningsmiljöernas
> kompatibilitet har inte verifierats med kursens aktuella exempeltester. För en
> underhållen första distribution följer du
> [genomgången av det lokala Flask-API:t](../../examples/container-app/simple-flask-api/README.md).
> Se inte de äldre mallkommandona nedan som den aktuella rekommenderade metoden.

## Lärandemål

När du har slutfört den här handledningen kommer du att kunna:
- Bemästra arbetsflödet för att initiera azd-projekt med mallar
- Förstå Azure Developer CLI-projektstrukturen och konfigurationsfilerna
- Genomföra fullständig programdistribution till Azure med infrastrukturetablering
- Implementera strategier för programuppdateringar och omdistribution
- Hantera flera miljöer för utveckling och mellanlagring
- Använda metoder för resursrensning och kostnadshantering

## Läranderesultat

När du är klar kommer du att kunna:
- Självständigt initiera och konfigurera azd-projekt från mallar
- Effektivt navigera i och ändra azd-projektstrukturer
- Distribuera fullstackprogram till Azure med enstaka kommandon
- Felsöka vanliga distributionsproblem och autentiseringsfel
- Hantera flera Azure-miljöer för olika distributionsfaser
- Implementera arbetsflöden för kontinuerlig distribution av programuppdateringar

## Kom igång

### Checklista över förutsättningar
- ✅ Azure Developer CLI är installerat ([Installationsguide](installation.md))
- ✅ AZD-autentisering har slutförts med `azd auth login`
- ✅ Git är installerat på ditt system
- ✅ Node.js 22 LTS (eller en version som stöds av den nedladdade mallen)
- ✅ Visual Studio Code (rekommenderas)

Innan du fortsätter kör du installationsvalideraren från lagringsplatsens rotkatalog:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Verifiera konfigurationen
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Verifiera valfri Azure CLI-autentisering

```bash
az account show
```

### Kontrollera Node.js-versionen
```bash
node --version
```

## Steg 1: Välj och initiera en mall

Vi börjar med en populär mall för en todo-app som innehåller ett React-gränssnitt och en Node.js-API-serverdel.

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

### Vad hände nyss?
- Hämtade mallkoden till din lokala katalog
- Skapade en `azure.yaml` fil med tjänstdefinitioner
- Konfigurerade infrastrukturskod i katalogen `infra/` katalogen
- Skapade en miljökonfiguration

## Steg 2: Utforska projektstrukturen

Vi undersöker vad azd skapade åt oss:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Du bör se:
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

### Viktiga filer att känna till

**azure.yaml** – hjärtat i ditt azd-projekt:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – infrastrukturdefinition:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Steg 3: Anpassa projektet (Valfritt)

Innan du distribuerar kan du anpassa programmet:

### Ändra gränssnittet
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Gör en enkel ändring:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurera miljövariabler
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

De här två anpassade värdena visar endast lokal lagring. Standardmallen använder inte `WEBSITE_TITLE` eller `API_VERSION`, så de påverkar inte appen. Den uttryckliga källkodsändringen ovan ändrar den visade titeln.

## Steg 4: Distribuera till Azure

Nu till det spännande – distribuera allt till Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Vad händer under distributionen?

Arbetsflödet etablerar infrastrukturen och paketerar/distribuerar kod. Den exakta ordningen kan anpassas via `workflows.up` i `azure.yaml`; den här mallen anger etablering följt av distribution. Utgå inte från att alla mallar har samma fasordning.

### Förväntat resultat
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Steg 5: Testa programmet

### Öppna programmet
Klicka på URL:en i distributionsresultatet, eller hämta den när som helst:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testa todo-appen
1. **Lägg till en todo-uppgift** – klicka på ”Add Todo” och ange en uppgift
2. **Markera som slutförd** – markera slutförda uppgifter
3. **Ta bort uppgifter** – ta bort todo-uppgifter som du inte längre behöver

### Övervaka programmet
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Verifiera distributionen

Innan du går vidare kör du den här snabba checklistan för att bekräfta att allt verkligen fungerar – anta inte att ”distributionen lyckades” betyder att ”appen fungerar”:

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

**Distributionen är verifierad när:**
- ✅ `azd show` visar en tillgänglig slutpunkts-URL
- ✅ URL:en öppnas i webbläsaren utan fel
- ✅ Kärnfunktionerna fungerar (lägga till/slutföra/ta bort en todo-uppgift)
- ✅ `azd monitor --logs` visar att förfrågningar kommer in utan oväntade fel

Om något test misslyckas går du till [Kapitel 7: Felsökning](../chapter-07-troubleshooting/README.md).

## Steg 6: Gör ändringar och distribuera igen

Vi gör en ändring och ser hur enkelt det är att uppdatera:

### Ändra API:t
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Lägg till en anpassad svarsrubrik:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Distribuera endast kodändringarna
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Steg 7: Hantera flera miljöer

Skapa en mellanlagringsmiljö för att testa ändringar före produktion:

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

### Jämförelse mellan miljöer
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Steg 8: Rensa resurser

När du är klar med experimenterandet rensar du resurserna för att undvika löpande kostnader:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klassisk app jämfört med AI-app: samma arbetsflöde

Du har just distribuerat ett traditionellt webbprogram. Men tänk om du i stället ville distribuera en AI-app – till exempel en chattapp som bygger på Microsoft Foundry Models?

Det goda är att **arbetsflödet är identiskt.**

| Steg | Klassisk todo-app | AI-chattapp |
|------|-----------------|-------------|
| Initiera (tom katalog) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentisera | `azd auth login` | `azd auth login` |
| Distribuera | `azd up` | `azd up` |
| Övervaka | `azd monitor` | `azd monitor` |
| Rensa | `azd down --force --purge` | `azd down --force --purge` |

Livscykelkommandona är desamma, men förutsättningarna skiljer sig åt. En AI-mall kan kräva modellåtkomst, regional kvot, datainmatning och ytterligare konfiguration. Läs README-filen innan du distribuerar; `azd up` kan inte ge dig saknade behörigheter eller kvoter.

Det här är azd:s grundprincip: **ett arbetsflöde, alla arbetsbelastningar.** Färdigheterna du övade på i den här handledningen – initiering, distribution, övervakning, omdistribution och rensning – gäller lika mycket för AI-program och agenter.

---

## Det här har du lärt dig

Grattis! Du har nu lyckats:
- ✅ Initiera ett azd-projekt från en mall
- ✅ Utforska projektstrukturen och viktiga filer
- ✅ Distribuera ett fullstackprogram till Azure
- ✅ Göra kodändringar och distribuera igen
- ✅ Hantera flera miljöer
- ✅ Rensa resurser

## 🎯 Övningar för att validera färdigheter

### Övning 1: Distribuera en annan mall (15 minuter)
**Mål**: Visa att du behärskar azd init och distributionsarbetsflödet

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

**Godkännandekriterier:**
- [ ] Programmet distribueras utan fel
- [ ] Det går att öppna programmets URL i webbläsaren
- [ ] Programmet fungerar som det ska (lägga till/ta bort todo-uppgifter)
- [ ] Alla resurser har rensats bort

### Övning 2: Anpassa konfigurationen (20 minuter)
**Mål**: Öva på att lagra miljövärden lokalt utan att förväxla det med körningskonfiguration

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

**Godkännandekriterier:**
- [ ] Anpassad miljö har skapats
- [ ] Miljövariabler har angetts och kan hämtas
- [ ] `azd env get-value APP_TITLE` skriver ut `My Custom Todo App`
- [ ] Kan förklara varför dessa värden inte ändrar standardappen om inte koden/eller infrastrukturen använder dem

### Övning 3: Arbetsflöde för flera miljöer (25 minuter)
**Mål**: Bemästra miljöhantering och distributionsstrategier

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

**Godkännandekriterier:**
- [ ] Två miljöer har skapats med olika konfigurationer
- [ ] Båda miljöerna har distribuerats
- [ ] Kan växla mellan miljöer med `azd env select`
- [ ] Miljövariablerna skiljer sig åt mellan miljöerna
- [ ] Båda miljöerna har rensats bort

## 📊 Dina framsteg

**Nedlagd tid**: ~60–90 minuter  
**Förvärvade färdigheter**:
- ✅ Initiering av projekt från mallar
- ✅ Etablering av Azure-resurser
- ✅ Arbetsflöden för programdistribution
- ✅ Miljöhantering
- ✅ Konfigurationshantering
- ✅ Resursrensning och kostnadshantering

**Nästa nivå**: Du är redo för [Konfigurationsguide](../chapter-03-configuration/configuration.md) för att lära dig avancerade konfigurationsmönster!

## Felsökning av vanliga problem

### Autentiseringsfel
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Distributionsfel
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikter mellan resursnamn
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port-/Nätverksproblem
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Nästa steg

Nu när du har slutfört ditt första projekt kan du utforska följande avancerade ämnen:

### 1. Anpassa infrastrukturen
- [Infrastruktur som kod](../chapter-04-infrastructure/provisioning.md)
- [Lägg till databasinfrastruktur](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Konfigurera CI/CD
- [Distributionsguide](../chapter-04-infrastructure/deployment-guide.md) – fullständiga CI-/CD-arbetsflöden
- [Dokumentation för Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – konfiguration av pipeline

### 3. Bästa praxis för produktion
- [Distributionsguide](../chapter-04-infrastructure/deployment-guide.md) – säkerhet, prestanda och övervakning

### 4. Utforska fler mallar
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

## Ytterligare resurser

### Lärmaterial
- [Dokumentation för Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Gemenskap och support
- [Azure Developer CLI på GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer Community](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Mallar och exempel
- [Officiellt mallgalleri](https://azure.github.io/awesome-azd/)
- [Bidrag från gemenskapsmallar](https://github.com/Azure/awesome-azd)
- [Källkod för Todo-mallen](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Grattis till att du har slutfört ditt första azd-projekt!** Nu är du redo att tryggt bygga och distribuera fantastiska program på Azure.

---

**Kapitelnavigering:**
- **📚 Kursens startsida**: [AZD For Beginners](../../README.md)
- **📖 Aktuellt kapitel**: Kapitel 1 – Grunder och snabbstart
- **⬅️ Föregående**: [Installation och konfiguration](installation.md)
- **➡️ Nästa**: [Ta med din egen app](bring-your-own-app.md)
- **🚀 Nästa kapitel**: [Kapitel 2: AI-först-utveckling](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->