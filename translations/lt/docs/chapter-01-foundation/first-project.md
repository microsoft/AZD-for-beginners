# Pirmasis jūsų projektas – praktinė pamoka

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 1 skyrius – pagrindai ir greita pradžia
- **⬅️ Ankstesnis**: [Diegimas ir sąranka](installation.md)
- **➡️ Kitas**: [Naudokite savo programą](bring-your-own-app.md)
- **🚀 Kitas skyrius**: [2 skyrius: DI pirmiausia grindžiamas kūrimas](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Įvadas

Sveiki atvykę į pirmąjį „Azure Developer CLI“ projektą! Įdiegsite užduočių programą su „React“ sąsaja, „Node.js“ API ir „Azure Cosmos DB“. Šablonas išsaugo istorinį pavadinimą `todo-nodejs-mongo`; dabartinėje infrastruktūroje naudojama „Cosmos DB for NoSQL“, todėl peržiūrėkite atsisiųstą README ir `infra/` nebandykite spręsti apie duomenų bazės API pagal pavadinimą.

> Peržiūrėta pagal `azd 1.37.2` ir viešą šabloną 2026 m. lapkritį. Toliau pateikiamuose pavyzdžiuose naudojamas „Bash“; JSON ištraukimui taip pat reikia `jq`. Už „Azure“ diegimus taikomi mokesčiai, o šios peržiūros metu diegimai nebuvo vykdomi.

> **Pranešimas apie archyvuotą šabloną (2026-12-10):** Išorinės `todo-*` saugyklos
> naudotos šiame istoriniame vadove, dabar yra archyvuotos. Jų priklausomybių/vykdymo aplinkų
> suderinamumas nepatvirtintas dabartiniais šio kurso pavyzdžių testais. Jei norite
> naudoti prižiūrimą pirmojo diegimo būdą, vadovaukitės
> [vietinio Flask API vadovu](../../examples/container-app/simple-flask-api/README.md).
> Senesnių šablonų komandų toliau nelaikykite šiuo metu rekomenduojamu būdu.

## Mokymosi tikslai

Baigę šią pamoką galėsite:
- įvaldyti „azd“ projekto inicijavimo eigą naudojant šablonus
- suprasti „Azure Developer CLI“ projekto struktūrą ir konfigūracijos failus
- įdiegti visą programą „Azure“ aplinkoje kartu parengdami infrastruktūrą
- įgyvendinti programos atnaujinimo ir pakartotinio diegimo strategijas
- valdyti kelias kūrimo ir parengimo aplinkas
- taikyti išteklių valymo ir išlaidų valdymo praktiką

## Mokymosi rezultatai

Baigę galėsite:
- savarankiškai inicijuoti ir konfigūruoti „azd“ projektus iš šablonų
- veiksmingai naršyti „azd“ projektų struktūrose ir jas keisti
- viena komanda diegti visas programas „Azure“ aplinkoje
- šalinti dažnas diegimo ir autentifikavimo problemas
- valdyti kelias „Azure“ aplinkas skirtingiems diegimo etapams
- įgyvendinti nuolatinio diegimo darbo eigas programoms atnaujinti

## Darbo pradžia

### Būtinų sąlygų kontrolinis sąrašas
- ✅ Įdiegtas „Azure Developer CLI“ ([Diegimo vadovas](installation.md))
- ✅ Užbaigtas AZD autentifikavimas naudojant `azd auth login`
- ✅ Sistemoje įdiegtas „Git“
- ✅ „Node.js 22 LTS“ (arba atsisiųsto šablono palaikoma versija)
- ✅ „Visual Studio Code“ (rekomenduojama)

Prieš tęsdami paleiskite sąrankos tikrintuvą iš saugyklos šakninio katalogo:

**„Windows“:** `./validate-setup.ps1`

**„macOS“ / „Linux“:** `bash ./validate-setup.sh`

### Patikrinkite sąranką
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Patikrinkite pasirenkamą „Azure CLI“ autentifikavimą

```bash
az account show
```

### Patikrinkite „Node.js“ versiją
```bash
node --version
```

## 1 veiksmas: pasirinkite ir inicijuokite šabloną

Pradėkime nuo populiaraus užduočių programos šablono, kuriame yra „React“ sąsaja ir „Node.js“ API serverio dalis.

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

### Kas ką tik įvyko?
- Šablono kodas atsisiųstas į vietinį katalogą
- Sukurtas `azure.yaml` failas su paslaugų aprašais
- Infrastruktūros kodas parengtas kataloge `infra/` katalogas
- Sukurta aplinkos konfigūracija

## 2 veiksmas: peržiūrėkite projekto struktūrą

Panagrinėkime, ką „azd“ mums sukūrė:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Turėtumėte matyti:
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

### Svarbiausi failai, kuriuos reikia suprasti

**azure.yaml** – jūsų „azd“ projekto pagrindas:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – infrastruktūros aprašas:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3 veiksmas: tinkinkite projektą (Pasirenkama)

Prieš diegdami galite tinkinti programą:

### Keiskite sąsają
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Atlikite paprastą pakeitimą:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigūruokite aplinkos kintamuosius
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Šios dvi tinkintos reikšmės parodo tik vietinį saugojimą. Standartinis šablonas jų nenaudoja `WEBSITE_TITLE` ar `API_VERSION`, todėl jos programos nekeičia. Aiškiai nurodytas pirminio kodo pakeitimas aukščiau keičia rodomą pavadinimą.

## 4 veiksmas: diekite „Azure“ aplinkoje

O dabar – įdomioji dalis: įdiekime viską „Azure“ aplinkoje!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Kas vyksta diegiant?

Darbo eiga parengia infrastruktūrą ir supakuoja/kodą. Tikslią tvarką galima tinkinti naudojant `workflows.up` faile `azure.yaml`; šiame šablone pirmiausia parengiama infrastruktūra, o tada atliekamas diegimas. Nesitikėkite, kad visuose šablonuose etapai vyks ta pačia tvarka.

### Numatoma išvestis
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5 veiksmas: išbandykite programą

### Atverkite programą
Spustelėkite diegimo išvestyje pateiktą URL arba bet kada jį gaukite:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Išbandykite užduočių programą
1. **Pridėkite užduotį** – spustelėkite „Add Todo“ ir įveskite užduotį
2. **Pažymėkite kaip atliktą** – pažymėkite atliktas užduotis
3. **Šalinkite užduotis** – pašalinkite nebereikalingas užduotis

### Stebėkite programą
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Patikrinkite diegimą

Prieš tęsdami peržiūrėkite šį trumpą kontrolinį sąrašą ir įsitikinkite, kad viskas iš tikrųjų veikia – nemanykite, jog „diegimas pavyko“ reiškia „programa veikia“:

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

**Diegimas patvirtintas, kai:**
- ✅ `azd show` pateikia pasiekiamo galinio punkto URL
- ✅ URL atidaromas naršyklėje be klaidų
- ✅ Pagrindinės funkcijos veikia (pridėti/atlikti/pašalinti užduotį)
- ✅ `azd monitor --logs` rodo gaunamas užklausas be netikėtų klaidų

Jei kuris nors patikrinimas nepavyksta, pereikite prie [7 skyriaus „Trikčių šalinimas“](../chapter-07-troubleshooting/README.md).

## 6 veiksmas: atlikite pakeitimus ir diekite iš naujo

Atlikime pakeitimą ir pažiūrėkime, kaip paprasta jį atnaujinti:

### Keiskite API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Pridėkite tinkintą atsakymo antraštę:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Diekite tik kodo pakeitimus
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7 veiksmas: valdykite kelias aplinkas

Sukurkite parengimo aplinką pakeitimams išbandyti prieš perkeldami juos į gamybinę aplinką:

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

### Aplinkų palyginimas
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8 veiksmas: išvalykite išteklius

Baigę eksperimentuoti, išvalykite išteklius, kad išvengtumėte nuolatinių išlaidų:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Tradicinė programa ir DI pagrįsta programa: ta pati darbo eiga

Ką tik įdiegėte tradicinę žiniatinklio programą. O jei norėtumėte įdiegti DI pagrįstą programą, pavyzdžiui, pokalbių programą, naudojančią „Microsoft Foundry Models“?

Gera žinia: **darbo eiga yra tokia pati.**

| Veiksmas | Tradicinė užduočių programa | DI pokalbių programa |
|------|-----------------|-------------|
| Inicijavimas (tuščias katalogas) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentifikavimas | `azd auth login` | `azd auth login` |
| Diegimas | `azd up` | `azd up` |
| Stebėjimas | `azd monitor` | `azd monitor` |
| Valymas | `azd down --force --purge` | `azd down --force --purge` |

Gyvavimo ciklo komandos yra tos pačios, tačiau būtinosios sąlygos skiriasi. DI šablonui gali reikėti prieigos prie modelio, regioninės kvotos, duomenų įtraukimo ir papildomos konfigūracijos. Prieš diegdami perskaitykite jo README; `azd up` negali suteikti trūkstamų teisių ar kvotos.

Tai pagrindinis „azd“ principas: **viena darbo eiga – bet koks krūvis.** Šioje pamokoje įgyti įgūdžiai – inicijavimas, diegimas, stebėjimas, pakartotinis diegimas ir valymas – taip pat tinka DI programoms ir agentams.

---

## Ką išmokote

Sveikiname! Jums pavyko:
- ✅ inicijuoti „azd“ projektą iš šablono
- ✅ išnagrinėti projekto struktūrą ir pagrindinius failus
- ✅ įdiegti visą programą „Azure“ aplinkoje
- ✅ pakeisti kodą ir įdiegti jį iš naujo
- ✅ valdyti kelias aplinkas
- ✅ išvalyti išteklius

## 🎯 Įgūdžių patikrinimo užduotys

### 1 užduotis: įdiekite kitą šabloną (15 minučių)
**Tikslas**: Pademonstruoti „azd init“ ir diegimo darbo eigos įvaldymą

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

**Sėkmės kriterijai:**
- [ ] Programa įdiegiama be klaidų
- [ ] Programos URL pasiekiamas naršyklėje
- [ ] Programa veikia tinkamai (pridėti/pašalinti užduotis)
- [ ] Visi ištekliai sėkmingai išvalyti

### 2 užduotis: tinkinkite konfigūraciją (20 minučių)
**Tikslas**: Praktikuotis saugoti vietines aplinkos reikšmes ir nepainioti jų su vykdymo laiko konfigūracija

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

**Sėkmės kriterijai:**
- [ ] Tinkinta aplinka sėkmingai sukurta
- [ ] Aplinkos kintamieji nustatyti ir nuskaitomi
- [ ] `azd env get-value APP_TITLE` išveda `My Custom Todo App`
- [ ] Galite paaiškinti, kodėl šios reikšmės nekeičia standartinės programos, nebent kodas/arba infrastruktūra jas naudoja

### 3 užduotis: kelių aplinkų darbo eiga (25 minutės)
**Tikslas**: Įvaldyti aplinkų valdymą ir diegimo strategijas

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

**Sėkmės kriterijai:**
- [ ] Sukurtos dvi skirtingos konfigūracijos aplinkos
- [ ] Abi aplinkos sėkmingai įdiegtos
- [ ] Galite perjungti aplinkas naudodami `azd env select`
- [ ] Aplinkose skiriasi aplinkos kintamieji
- [ ] Abi aplinkos sėkmingai išvalytos

## 📊 Jūsų pažanga

**Skirtas laikas**: ~60–90 minučių  
**Įgyti įgūdžiai**:
- ✅ Projektų inicijavimas pagal šablonus
- ✅ „Azure“ išteklių parengimas
- ✅ Programų diegimo darbo eigos
- ✅ Aplinkų valdymas
- ✅ Konfigūracijos valdymas
- ✅ Išteklių valymas ir išlaidų valdymas

**Kitas lygis**: Esate pasirengę peržiūrėti [Konfigūracijos vadovą](../chapter-03-configuration/configuration.md) ir išmokti pažangių konfigūravimo metodų!

## Dažnų problemų šalinimas

### Autentifikavimo klaidos
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Diegimo triktis
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Išteklių pavadinimų konfliktai
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Prievado/tinklo problemos
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Tolesni veiksmai

Baigę pirmąjį projektą, susipažinkite su šiomis pažangiomis temomis:

### 1. Tinkinkite infrastruktūrą
- [Infrastruktūra kaip kodas](../chapter-04-infrastructure/provisioning.md)
- [Pridėkite duomenų bazės infrastruktūrą](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Nustatykite CI/CD
- [Diegimo vadovas](../chapter-04-infrastructure/deployment-guide.md) – išsamios CI/CD darbo eigos
- [„Azure Developer CLI“ dokumentacija](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – konvejerio konfigūracija

### 3. Gamybinės aplinkos geriausios praktikos
- [Diegimo vadovas](../chapter-04-infrastructure/deployment-guide.md) – sauga, našumas ir stebėjimas

### 4. Išbandykite daugiau šablonų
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

## Papildomi ištekliai

### Mokymosi medžiaga
- [„Azure Developer CLI“ dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [„Azure“ architektūros centras](https://learn.microsoft.com/en-us/azure/architecture/)
- [„Azure Well-Architected Framework“](https://learn.microsoft.com/en-us/azure/well-architected/)

### Bendruomenė ir palaikymas
- [„Azure Developer CLI“ sistemoje „GitHub“](https://github.com/Azure/azure-dev)
- [„Azure“ kūrėjų bendruomenė](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [„Stack Overflow“ – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Šablonai ir pavyzdžiai
- [Oficialių šablonų galerija](https://azure.github.io/awesome-azd/)
- [Bendruomenės pateikti šablonai](https://github.com/Azure/awesome-azd)
- [Užduočių šablono šaltinis](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Sveikiname užbaigus pirmąjį „azd“ projektą!** Dabar esate pasirengę užtikrintai kurti ir diegti puikias programas „Azure“ aplinkoje.

---

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 1 skyrius – pagrindai ir greita pradžia
- **⬅️ Ankstesnis**: [Diegimas ir sąranka](installation.md)
- **➡️ Kitas**: [Naudokite savo programą](bring-your-own-app.md)
- **🚀 Kitas skyrius**: [2 skyrius: DI pirmiausia grindžiamas kūrimas](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->