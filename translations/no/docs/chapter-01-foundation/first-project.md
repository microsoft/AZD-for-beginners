# Ditt første prosjekt – praktisk veiledning

**Kapittelnavigasjon:**
- **📚 Kursets startside**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 1 – Grunnlag og hurtigstart
- **⬅️ Forrige**: [Installasjon og oppsett](installation.md)
- **➡️ Neste**: [Bruk din egen app](bring-your-own-app.md)
- **🚀 Neste kapittel**: [Kapittel 2: AI-først-utvikling](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Innledning

Velkommen til ditt første Azure Developer CLI-prosjekt! Du skal distribuere en todo-applikasjon med et React-grensesnitt, et Node.js-API og Azure Cosmos DB. Malen har beholdt sitt historiske navn `todo-nodejs-mongo`; den nåværende infrastrukturen bruker Cosmos DB for NoSQL, så se i README-filen du laster ned og `infra/` i stedet for å utlede database-API-et fra navnet.

> Gjennomgått mot `azd 1.37.2` og den offentlige malen i november 2026. Eksemplene nedenfor bruker Bash; JSON-uttrekk krever også `jq`. Azure-distribusjoner medfører kostnader og ble ikke kjørt under denne gjennomgangen.

> **Merknad om arkivert mal (2026-12-10):** De eksterne `todo-*` repositoriene
> som brukes i denne historiske veiledningen, er nå arkivert. Kompatibiliteten til avhengighetenes/kjøretider
> er ikke verifisert av kursets gjeldende eksempeltester. Hvis du vil ha en
> vedlikeholdt førstegangsdistribusjon, følger du veiledningen for
> [lokal Flask-API](../../examples/container-app/simple-flask-api/README.md).
> Ikke betrakt de eldre mal-kommandoene nedenfor som den nåværende anbefalte fremgangsmåten.

## Læringsmål

Når du har fullført denne veiledningen, kan du:
- Mestre arbeidsflyten for å initialisere azd-prosjekter ved hjelp av maler
- Forstå strukturen i Azure Developer CLI-prosjekter og konfigurasjonsfiler
- Gjennomføre en fullstendig applikasjonsdistribusjon til Azure med klargjøring av infrastruktur
- Ta i bruk strategier for oppdatering og ny distribusjon av applikasjoner
- Administrere flere miljøer for utvikling og staging
- Bruke praksiser for opprydding av ressurser og kostnadsstyring

## Læringsutbytte

Når du er ferdig, kan du:
- Initialisere og konfigurere azd-prosjekter fra maler på egen hånd
- Navigere effektivt i azd-prosjektstrukturer og endre dem
- Distribuere fullstack-applikasjoner til Azure med enkeltkommandoer
- Feilsøke vanlige distribusjonsproblemer og autentiseringsproblemer
- Administrere flere Azure-miljøer for ulike distribusjonstrinn
- Implementere arbeidsflyter for kontinuerlig distribusjon av applikasjonsoppdateringer

## Kom i gang

### Sjekkliste for forutsetninger
- ✅ Azure Developer CLI er installert ([Installasjonsveiledning](installation.md))
- ✅ AZD-autentisering er fullført med `azd auth login`
- ✅ Git er installert på systemet ditt
- ✅ Node.js 22 LTS (eller en støttet versjon som kreves av malen du lastet ned)
- ✅ Visual Studio Code (anbefales)

Før du fortsetter, kjører du oppsettsvalidatoren fra roten av repositoriet:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Kontroller oppsettet
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Kontroller valgfri Azure CLI-autentisering

```bash
az account show
```

### Kontroller Node.js-versjonen
```bash
node --version
```

## Trinn 1: Velg og initialiser en mal

La oss begynne med en populær mal for en todo-applikasjon med et React-grensesnitt og en Node.js-API-bakdel.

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

### Hva skjedde nå?
- Lastet ned malens kode til den lokale katalogen din
- Opprettet en `azure.yaml` fil med tjenestedefinisjoner
- Konfigurert infrastrukturkode i katalogen `infra/` katalogen
- Opprettet en miljøkonfigurasjon

## Trinn 2: Utforsk prosjektstrukturen

La oss se nærmere på det azd opprettet for oss:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Du skal se:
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

### Viktige filer du bør kjenne til

**azure.yaml** – kjernen i azd-prosjektet ditt:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – infrastrukturdefinisjon:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Trinn 3: Tilpass prosjektet ditt (Valgfritt)

Før distribusjonen kan du tilpasse applikasjonen:

### Endre grensesnittet
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Gjør en enkel endring:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurer miljøvariabler
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Disse to egendefinerte verdiene demonstrerer bare lokal lagring. Standardmalen bruker ikke `WEBSITE_TITLE` eller `API_VERSION`, så de endrer ikke appen. Kilderedigeringen ovenfor endrer tittelen som vises.

## Trinn 4: Distribuer til Azure

Nå kommer den spennende delen – distribuer alt til Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Hva skjer under distribusjonen?

Arbeidsflyten klargjør infrastrukturen og pakker/og distribuerer kode. Rekkefølgen kan tilpasses via `workflows.up` i `azure.yaml`; denne malen angir først klargjøring og deretter distribusjon. Ikke gå ut fra at alle maler bruker samme rekkefølge på fasene.

### Forventet utdata
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Trinn 5: Test applikasjonen

### Åpne applikasjonen
Klikk på URL-en i distribusjonsutdataene, eller hent den når som helst:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Test todo-appen
1. **Legg til et todo-element** – Klikk på «Add Todo» og skriv inn en oppgave
2. **Marker som fullført** – Kryss av fullførte oppgaver
3. **Slett elementer** – Fjern todo-elementer du ikke lenger trenger

### Overvåk applikasjonen
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Bekreft distribusjonen

Før du går videre, går du gjennom denne raske sjekklisten for å bekrefte at alt faktisk fungerer – ikke gå ut fra at «distribusjonen lyktes» betyr at «appen fungerer»:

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

**Distribusjonen er bekreftet når:**
- ✅ `azd show` viser en tilgjengelig endepunkt-URL
- ✅ URL-en åpnes i nettleseren uten feil
- ✅ Kjernefunksjonene fungerer (legg til/fullfør/slett et todo-element)
- ✅ `azd monitor --logs` viser at forespørsler mottas uten uventede feil

Hvis en kontroll mislykkes, går du til [Kapittel 7: Feilsøking](../chapter-07-troubleshooting/README.md).

## Trinn 6: Gjør endringer og distribuer på nytt

La oss gjøre en endring og se hvor enkelt det er å oppdatere:

### Endre API-et
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Legg til en egendefinert svarheader:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Distribuer bare kodeendringene
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Trinn 7: Administrer flere miljøer

Opprett et staging-miljø for å teste endringer før produksjonssetting:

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

### Sammenligning av miljøer
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Trinn 8: Rydd opp i ressurser

Når du er ferdig med å eksperimentere, rydder du opp for å unngå løpende kostnader:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klassisk app og AI-drevet app: Samme arbeidsflyt

Du har nettopp distribuert en tradisjonell webapplikasjon. Men hva om du i stedet ville distribuere en AI-drevet app – for eksempel en chatapplikasjon basert på Microsoft Foundry-modeller?

Den gode nyheten er: **arbeidsflyten er identisk.**

| Trinn | Klassisk todo-app | AI-chatapp |
|------|-----------------|-------------|
| Initialiser (tom katalog) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentiser | `azd auth login` | `azd auth login` |
| Distribuer | `azd up` | `azd up` |
| Overvåk | `azd monitor` | `azd monitor` |
| Rydd opp | `azd down --force --purge` | `azd down --force --purge` |

Livssykluskommandoene er de samme, men forutsetningene er forskjellige. En AI-mal kan kreve tilgang til modeller, regional kvote, dataimport og ekstra konfigurasjon. Les README-filen før distribusjon; `azd up` kan ikke gi deg manglende tillatelser eller kvote.

Dette er kjerneprinsippet i azd: **én arbeidsflyt, alle typer arbeidsbelastninger.** Ferdighetene du øvde på i denne veiledningen – initialisering, distribusjon, overvåking, ny distribusjon og opprydding – gjelder like mye for AI-applikasjoner og agenter.

---

## Dette har du lært

Gratulerer! Du har nå:
- ✅ Initialisert et azd-prosjekt fra en mal
- ✅ Utforsket prosjektstrukturen og viktige filer
- ✅ Distribuert en fullstack-applikasjon til Azure
- ✅ Gjort kodeendringer og distribuert på nytt
- ✅ Administrert flere miljøer
- ✅ Ryddet opp i ressurser

## 🎯 Øvelser for ferdighetsvalidering

### Øvelse 1: Distribuer en annen mal (15 minutter)
**Mål**: Vis at du behersker azd init og arbeidsflyten for distribusjon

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

**Suksesskriterier:**
- [ ] Applikasjonen distribueres uten feil
- [ ] Du får åpnet applikasjonens URL i nettleseren
- [ ] Applikasjonen fungerer som den skal (legge til/fjerne todo-elementer)
- [ ] Alle ressurser er ryddet opp

### Øvelse 2: Tilpass konfigurasjonen (20 minutter)
**Mål**: Øv på lokal lagring av miljøverdier uten å forveksle det med kjøretidskonfigurasjon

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

**Suksesskriterier:**
- [ ] Egendefinert miljø er opprettet
- [ ] Miljøvariabler er angitt og kan hentes
- [ ] `azd env get-value APP_TITLE` skriver ut `My Custom Todo App`
- [ ] Kan forklare hvorfor disse verdiene ikke endrer standardappen med mindre kode/eller infrastruktur bruker dem

### Øvelse 3: Arbeidsflyt med flere miljøer (25 minutter)
**Mål**: Behersk miljøadministrasjon og distribusjonsstrategier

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

**Suksesskriterier:**
- [ ] To miljøer er opprettet med ulike konfigurasjoner
- [ ] Begge miljøene er distribuert
- [ ] Kan bytte mellom miljøer ved hjelp av `azd env select`
- [ ] Miljøvariablene er forskjellige mellom miljøene
- [ ] Begge miljøene er ryddet opp

## 📊 Fremdriften din

**Tidsbruk**: ~60–90 minutter  
**Ferdigheter du har tilegnet deg**:
- ✅ Initialisering av prosjekter fra maler
- ✅ Klargjøring av Azure-ressurser
- ✅ Arbeidsflyter for applikasjonsdistribusjon
- ✅ Miljøadministrasjon
- ✅ Konfigurasjonsadministrasjon
- ✅ Opprydding i ressurser og kostnadsstyring

**Neste nivå**: Du er klar for [Konfigurasjonsveiledning](../chapter-03-configuration/configuration.md) for å lære avanserte konfigurasjonsmønstre!

## Feilsøking av vanlige problemer

### Autentiseringsfeil
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Distribusjonsfeil
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikter om ressursnavn
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port-/Nettverksproblemer
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Neste steg

Nå som du har fullført ditt første prosjekt, kan du utforske disse avanserte emnene:

### 1. Tilpass infrastrukturen
- [Infrastruktur som kode](../chapter-04-infrastructure/provisioning.md)
- [Legg til databaseinfrastruktur](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Sett opp CI/CD
- [Distribusjonsveiledning](../chapter-04-infrastructure/deployment-guide.md) – komplette CI-/CD-arbeidsflyter
- [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – konfigurasjon av pipelines

### 3. Beste praksis for produksjon
- [Distribusjonsveiledning](../chapter-04-infrastructure/deployment-guide.md) – sikkerhet, ytelse og overvåking

### 4. Utforsk flere maler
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

## Flere ressurser

### Læringsmateriell
- [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Fellesskap og brukerstøtte
- [Azure Developer CLI på GitHub](https://github.com/Azure/azure-dev)
- [Azure-utviklerfellesskapet](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Maler og eksempler
- [Offisielt malgalleri](https://azure.github.io/awesome-azd/)
- [Bidrag fra fellesskapet til maler](https://github.com/Azure/awesome-azd)
- [Kildekoden til todo-malen](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Gratulerer med å ha fullført ditt første azd-prosjekt!** Nå er du klar til å bygge og distribuere imponerende applikasjoner på Azure med trygghet.

---

**Kapittelnavigasjon:**
- **📚 Kursets startside**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 1 – Grunnlag og hurtigstart
- **⬅️ Forrige**: [Installasjon og oppsett](installation.md)
- **➡️ Neste**: [Bruk din egen app](bring-your-own-app.md)
- **🚀 Neste kapittel**: [Kapittel 2: AI-først-utvikling](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->