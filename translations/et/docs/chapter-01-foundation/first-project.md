# Sinu esimene projekt – praktiline õpetus

**Peatükkide vahel liikumine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: 1. peatükk – Alused ja kiire alustamine
- **⬅️ Eelmine**: [Paigaldamine ja seadistamine](installation.md)
- **➡️ Järgmine**: [Kasuta oma rakendust](bring-your-own-app.md)
- **🚀 Järgmine peatükk**: [2. peatükk: tehisintellekt esikohal arendus](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Sissejuhatus

Tere tulemast oma esimese Azure Developer CLI projektiga alustama! Juurutad ülesannete rakenduse, millel on Reacti kasutajaliides, Node.js-i API ja Azure Cosmos DB. Mallil on ajalooline nimi `todo-nodejs-mongo`; praeguses taristus kasutatakse Cosmos DB-d NoSQL-i jaoks, seega vaata allalaaditud README-faili ja `infra/` selle asemel, et andmebaasi API nime põhjal oletada.

> Üle vaadatud versioonide `azd 1.37.2` ja avaliku malli põhjal 2026. aasta novembris. Alltoodud näited kasutavad Bashi; JSON-i andmete eraldamiseks on vaja ka `jq`. Azure'i juurutused on tasulised ja neid selle ülevaatuse käigus ei tehtud.

> **Teade arhiveeritud malli kohta (2026-12-10):** Välised `todo-*` hoidlad
> mida selles ajaloolises juhendis kasutatakse, on nüüd arhiveeritud. Nende sõltuvuste/käituskeskkonna
> ühilduvust selle kursuse praegused näidistestid ei kontrolli. Esimese juurutuse jaoks, mida
> endiselt toetatakse, järgi
> [Flaski kohaliku API juhendit](../../examples/container-app/simple-flask-api/README.md).
> Ära käsitle allpool olevaid vanema malli käske praegu soovitatud lahendusena.

## Õpieesmärgid

Selle õpetuse läbimise järel oskad:
- mallide abil hallata azd projekti lähtestamise töövoogu
- mõista Azure Developer CLI projekti struktuuri ja konfiguratsioonifaile
- juurutada rakenduse täielikult Azure'i koos taristu ettevalmistamisega
- rakendada rakenduse uuendusi ja uuesti juurutamise strateegiaid
- hallata arendus- ja testimiskeskkondi
- rakendada ressursside puhastamise ja kulude haldamise tavasid

## Õpitulemused

Pärast kursuse läbimist oskad:
- iseseisvalt lähtestada ja konfigureerida mallidest azd projekte
- tõhusalt navigeerida azd projektide struktuurides ja neid muuta
- juurutada täisvirnrakendusi Azure'i ühe käsuga
- lahendada levinud juurutusprobleeme ja autentimistõrkeid
- hallata Azure'i keskkondi juurutuse eri etappide jaoks
- rakendada rakenduse uuendamiseks pideva juurutamise töövooge

## Alustamine

### Eeltingimuste kontroll-loend
- ✅ Azure Developer CLI on installitud ([Paigaldusjuhend](installation.md))
- ✅ AZD autentimine on lõpetatud käsuga `azd auth login`
- ✅ Git on sinu süsteemi installitud
- ✅ Node.js 22 LTS (või allalaaditud malli nõutav toetatud versioon)
- ✅ Visual Studio Code (soovitatav)

Enne jätkamist käivita hoidla juurkataloogis seadistuse valideerija:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Kontrolli seadistust
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Kontrolli valikulist Azure CLI autentimist

```bash
az account show
```

### Kontrolli Node.js-i versiooni
```bash
node --version
```

## 1. samm: vali mall ja lähtesta see

Alustame populaarsest ülesannete rakenduse mallist, mis sisaldab Reacti kasutajaliidest ja Node.js-i API tagarakendust.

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

### Mis just juhtus?
- Malli kood laaditi alla sinu kohalikku kataloogi
- Loodi `azure.yaml` fail teenuste määratlustega
- Taristu kood seati üles kataloogis `infra/` kataloog
- Loodi keskkonna konfiguratsioon

## 2. samm: tutvu projekti struktuuriga

Vaatame, mille azd meie jaoks lõi:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Sa peaksid nägema järgmist:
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

### Olulised failid

**azure.yaml** – sinu azd projekti keskne fail:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – taristu määratlus:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3. samm: kohanda projekti (Valikuline)

Enne juurutamist saad rakendust kohandada:

### Muuda kasutajaliidest
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Tee lihtne muudatus:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Keskkonnamuutujate konfigureerimine
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Need kaks kohandatud väärtust näitavad üksnes kohalikku salvestamist. Algne mall ei kasuta `WEBSITE_TITLE` ega `API_VERSION`, seega need rakendust ei muuda. Eespool tehtud selgesõnaline lähtekoodi muudatus muudab kuvatavat pealkirja.

## 4. samm: juuruta Azure'i

Nüüd tuleb põnev osa – juuruta kõik Azure'i!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Mis juurutamise ajal toimub?

Töövoog loob taristu ja pakib/koodi juurutamiseks. Täpset järjestust saab kohandada faili `workflows.up` abil `azure.yaml`; see mall määrab esmalt taristu ettevalmistamise ja seejärel juurutamise. Ära eelda, et kõigi mallide etappide järjestus on sama.

### Oodatav väljund
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5. samm: testi rakendust

### Ava rakendus
Klõpsa juurutuse väljundis oleval URL-il või küsi seda igal ajal käsuga:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testi ülesannete rakendust
1. **Lisa ülesanne** – klõpsa „Lisa ülesanne“ ja sisesta ülesanne
2. **Märgi lõpetatuks** – märgi lõpetatud ülesanded
3. **Kustuta ülesanded** – eemalda ülesanded, mida sa enam ei vaja

### Jälgi oma rakendust
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Kontrolli juurutust

Enne jätkamist vaata üle see kiire kontroll-loend ja veendu, et kõik tõesti töötab – ära eelda, et „juurutamine õnnestus“ tähendab „rakendus töötab“:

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

**Juurutus on kontrollitud, kui:**
- ✅ `azd show` näitab URL-i, mille kaudu saab teenuse kätte
- ✅ URL avaneb brauseris tõrgeteta
- ✅ Põhifunktsioonid töötavad (lisamine/lõpetatuks märkimine/ülesande kustutamine)
- ✅ `azd monitor --logs` näitab saabuvaid päringuid ilma ootamatute tõrgeteta

Kui mõni kontroll ebaõnnestub, vaata [7. peatükk: tõrkeotsing](../chapter-07-troubleshooting/README.md).

## 6. samm: tee muudatusi ja juuruta uuesti

Teeme muudatuse ja vaatame, kui lihtne seda on värskendada:

### Muuda API-t
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Lisa kohandatud vastuse päis:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Juuruta ainult koodimuudatused
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7. samm: halda mitut keskkonda

Loo testimiskeskkond, kus muudatusi enne tootmiskeskkonda viimist kontrollida:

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

### Keskkondade võrdlus
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8. samm: puhasta ressursid

Kui oled katsetamise lõpetanud, puhasta ressursid, et vältida jooksvaid kulusid:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Tavaline rakendus ja tehisintellektil põhinev rakendus: sama töövoog

Juurutasid just traditsioonilise veebirakenduse. Aga mis siis, kui sooviksid juurutada hoopis tehisintellektil põhineva rakenduse, näiteks Microsoft Foundry mudelitel põhineva vestlusrakenduse?

Hea uudis: **töövoog on sama.**

| Samm | Tavaline ülesannete rakendus | Tehisintellekti vestlusrakendus |
|------|-----------------|-------------|
| Lähtestamine (tühi kataloog) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentimine | `azd auth login` | `azd auth login` |
| Juurutamine | `azd up` | `azd up` |
| Jälgimine | `azd monitor` | `azd monitor` |
| Puhastamine | `azd down --force --purge` | `azd down --force --purge` |

Elutsükli käsud on samad, kuid eeltingimused erinevad. Tehisintellekti mall võib nõuda mudelile juurdepääsu, piirkondlikku kvooti, andmete sisestamist ja täiendavat konfiguratsiooni. Enne juurutamist loe selle README-faili; `azd up` ei saa puuduvate õiguste ega kvoodiga aidata.

See on azd põhiprintsiip: **üks töövoog, mis tahes töökoormus.** Selles õpetuses harjutatud oskused – lähtestamine, juurutamine, jälgimine, uuesti juurutamine ja puhastamine – kehtivad samamoodi ka tehisintellekti rakenduste ja agentide puhul.

---

## Mida õppisid

Palju õnne! Oled edukalt:
- ✅ lähtestanud malli põhjal azd projekti
- ✅ tutvunud projekti struktuuri ja oluliste failidega
- ✅ juurutanud Azure'i täisvirnrakenduse
- ✅ muutnud koodi ja juurutanud selle uuesti
- ✅ hallanud mitut keskkonda
- ✅ puhastanud ressursid

## 🎯 Oskuste valideerimise ülesanded

### Ülesanne 1: juuruta teistsugune mall (15 minutit)
**Eesmärk**: Näita, et valdad azd init-käsku ja juurutuse töövoogu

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

**Edukriteeriumid:**
- [ ] Rakendus juurutatakse tõrgeteta
- [ ] Rakenduse URL-ile pääseb brauseris ligi
- [ ] Rakendus töötab õigesti (lisada/ülesandeid eemaldada)
- [ ] Kõik ressursid on edukalt puhastatud

### Ülesanne 2: kohanda konfiguratsiooni (20 minutit)
**Eesmärk**: Harjuta kohalike keskkonnaväärtuste salvestamist, ajamata seda segi käitusaja konfiguratsiooniga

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

**Edukriteeriumid:**
- [ ] Kohandatud keskkond on edukalt loodud
- [ ] Keskkonnamuutujad on määratud ja loetavad
- [ ] `azd env get-value APP_TITLE` prindib `My Custom Todo App`
- [ ] Oskad selgitada, miks need väärtused algset rakendust ei muuda, kui kood või/taristu neid ei kasuta

### Ülesanne 3: mitme keskkonna töövoog (25 minutit)
**Eesmärk**: Valda keskkondade haldamist ja juurutusstrateegiaid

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

**Edukriteeriumid:**
- [ ] Loodud on kaks erineva konfiguratsiooniga keskkonda
- [ ] Mõlemad keskkonnad on edukalt juurutatud
- [ ] Oskad keskkondade vahel vahetada käsuga `azd env select`
- [ ] Keskkonnamuutujad on keskkonniti erinevad
- [ ] Mõlemad keskkonnad on edukalt puhastatud

## 📊 Sinu edenemine

**Panustatud aeg**: ~60–90 minutit  
**Omandatud oskused**:
- ✅ Mallipõhise projekti lähtestamine
- ✅ Azure'i ressursside ettevalmistamine
- ✅ Rakenduse juurutamise töövood
- ✅ Keskkondade haldamine
- ✅ Konfiguratsiooni haldamine
- ✅ Ressursside puhastamine ja kulude haldamine

**Järgmine tase**: Oled valmis tutvuma juhendiga [Konfigureerimisjuhend](../chapter-03-configuration/configuration.md) täpsemate konfiguratsioonimustrite õppimiseks!

## Levinud probleemide tõrkeotsing

### Autentimistõrked
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Juurutamise tõrked
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Ressursinimede konfliktid
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Pordi- ja/võrguprobleemid
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Järgmised sammud

Nüüd, kui oled oma esimese projekti lõpetanud, tutvu nende edasijõudnute teemadega:

### 1. Kohanda taristut
- [Taristu koodina](../chapter-04-infrastructure/provisioning.md)
- [Lisa andmebaasi taristu](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Seadista CI/ja CD
- [Juurutusjuhend](../chapter-04-infrastructure/deployment-guide.md) – täielikud CI-/ja CD-töövood
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – konveieri konfiguratsioon

### 3. Tootmiskeskkonna head tavad
- [Juurutusjuhend](../chapter-04-infrastructure/deployment-guide.md) – turve, jõudlus ja jälgimine

### 4. Tutvu teiste mallidega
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

## Lisaressursid

### Õppematerjalid
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure'i arhitektuurikeskus](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Kogukond ja tugi
- [Azure Developer CLI GitHubis](https://github.com/Azure/azure-dev)
- [Azure'i arendajate kogukond](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Mallid ja näited
- [Ametlik malligalerii](https://azure.github.io/awesome-azd/)
- [Kogukonna panustatud mallid](https://github.com/Azure/awesome-azd)
- [Ülesannete malli lähtekood](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Palju õnne, oled oma esimese azd projekti lõpetanud!** Nüüd oled valmis Azure'is enesekindlalt suurepäraseid rakendusi looma ja juurutama.

---

**Peatükkide vahel liikumine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: 1. peatükk – Alused ja kiire alustamine
- **⬅️ Eelmine**: [Paigaldamine ja seadistamine](installation.md)
- **➡️ Järgmine**: [Kasuta oma rakendust](bring-your-own-app.md)
- **🚀 Järgmine peatükk**: [2. peatükk: tehisintellekt esikohal arendus](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->