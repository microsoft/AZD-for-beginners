# Váš prvý projekt – praktický návod

**Navigácia v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../../README.md)
- **📖 Aktuálna kapitola**: Kapitola 1 – Základy a rýchly štart
- **⬅️ Predchádzajúca**: [Inštalácia a nastavenie](installation.md)
- **➡️ Ďalšia**: [Použite vlastnú aplikáciu](bring-your-own-app.md)
- **🚀 Nasledujúca kapitola**: [Kapitola 2: Vývoj s AI na prvom mieste](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Úvod

Vitajte pri svojom prvom projekte Azure Developer CLI! Nasadíte aplikáciu úloh s frontendom v Reacte, rozhraním API v Node.js a Azure Cosmos DB. Šablóna si zachováva historický názov `todo-nodejs-mongo`; jej aktuálna infraštruktúra používa Cosmos DB for NoSQL, preto si pozrite stiahnutý súbor README a `infra/` namiesto odvodzovania databázového rozhrania API z názvu.

> Skontrolované podľa `azd 1.37.2` a verejnej šablóny v novembri 2026. Nasledujúce príklady používajú Bash; extrakcia JSON vyžaduje aj `jq`. Nasadenie do Azure je spoplatnené a počas tejto kontroly sa nevykonalo.

> **Upozornenie k archivovanej šablóne (2026-12-10):** Externé `todo-*` úložiská
> použité v tomto historickom návode sú teraz archivované. Ich závislosti a/kompatibilita s runtime prostredím
> nie sú overené aktuálnymi ukážkovými testami tohto kurzu. Ak chcete vykonať
> udržiavané prvé nasadenie, postupujte podľa návodu na
> [lokálne rozhranie API Flask](../../examples/container-app/simple-flask-api/README.md).
> Nižšie uvedené staršie príkazy šablóny nepovažujte za aktuálne odporúčaný postup.

## Ciele vzdelávania

Po dokončení tohto návodu budete vedieť:
- Ovládať pracovný postup inicializácie projektu azd pomocou šablón
- Rozumieť štruktúre projektu Azure Developer CLI a konfiguračným súborom
- Vykonať úplné nasadenie aplikácie do Azure vrátane zriadenia infraštruktúry
- Implementovať aktualizácie aplikácie a stratégie opätovného nasadenia
- Spravovať viaceré prostredia na vývoj a prípravu
- Uplatňovať postupy čistenia prostriedkov a správy nákladov

## Výsledky vzdelávania

Po dokončení budete vedieť:
- Samostatne inicializovať a konfigurovať projekty azd zo šablón
- Efektívne prechádzať štruktúrami projektov azd a upravovať ich
- Nasadzovať do Azure full-stack aplikácie pomocou jediného príkazu
- Riešiť bežné problémy s nasadením a autentifikáciou
- Spravovať viaceré prostredia Azure pre rôzne fázy nasadenia
- Implementovať pracovné postupy priebežného nasadzovania aktualizácií aplikácií

## Začíname

### Kontrolný zoznam predpokladov
- ✅ Nainštalované Azure Developer CLI ([Sprievodca inštaláciou](installation.md))
- ✅ Dokončená autentifikácia AZD pomocou `azd auth login`
- ✅ V systéme je nainštalovaný Git
- ✅ Node.js 22 LTS (alebo podporovaná verzia vyžadovaná stiahnutou šablónou)
- ✅ Visual Studio Code (odporúča sa)

Skôr než budete pokračovať, spustite validátor nastavenia z koreňového adresára úložiska:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Overenie nastavenia
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Overenie voliteľnej autentifikácie Azure CLI

```bash
az account show
```

### Kontrola verzie Node.js
```bash
node --version
```

## Krok 1: Výber a inicializácia šablóny

Začnime obľúbenou šablónou aplikácie úloh, ktorá obsahuje frontend v Reacte a backendové rozhranie API v Node.js.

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

### Čo sa práve stalo?
- Kód šablóny sa stiahol do vášho lokálneho adresára
- Vytvoril sa súbor `azure.yaml` s definíciami služieb
- Nastavil sa kód infraštruktúry v adresári `infra/` adresár
- Vytvorila sa konfigurácia prostredia

## Krok 2: Preskúmanie štruktúry projektu

Pozrime sa, čo pre nás azd vytvoril:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Mali by ste vidieť:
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

### Dôležité súbory, ktorým treba rozumieť

**azure.yaml** – jadro vášho projektu azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – definícia infraštruktúry:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Krok 3: Prispôsobenie projektu (Voliteľné)

Pred nasadením si môžete aplikáciu prispôsobiť:

### Úprava frontendu
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Vykonajte jednoduchú zmenu:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurácia premenných prostredia
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Tieto dve vlastné hodnoty slúžia len na ukážku lokálneho ukladania. Predvolená šablóna ich nepoužíva `WEBSITE_TITLE` ani `API_VERSION`, takže aplikáciu nemenia. Vyššie uvedená výslovná úprava zdrojového kódu mení zobrazený názov.

## Krok 4: Nasadenie do Azure

A teraz tá vzrušujúca časť – nasadenie všetkého do Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Čo sa deje počas nasadenia?

Pracovný postup zriaďuje infraštruktúru a balí/nasadzuje kód. Presné poradie možno prispôsobiť pomocou `workflows.up` v `azure.yaml`; táto šablóna určuje najprv zriadenie a potom nasadenie. Nepredpokladajte, že každá šablóna používa rovnaké univerzálne poradie fáz.

### Očakávaný výstup
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Krok 5: Testovanie aplikácie

### Prístup k aplikácii
Kliknite na URL adresu uvedenú vo výstupe nasadenia alebo si ju kedykoľvek zobrazte:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testovanie aplikácie úloh
1. **Pridanie úlohy** – Kliknite na „Add Todo“ a zadajte úlohu
2. **Označenie ako dokončené** – Začiarknite dokončené položky
3. **Odstránenie položiek** – Odstráňte úlohy, ktoré už nepotrebujete

### Monitorovanie aplikácie
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Overenie nasadenia

Skôr než budete pokračovať, prejdite si tento rýchly kontrolný zoznam a potvrďte, že všetko naozaj funguje – nepredpokladajte, že „nasadenie bolo úspešné“ znamená „aplikácia funguje“:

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

**Nasadenie je overené, keď:**
- ✅ `azd show` zobrazí dostupnú URL adresu koncového bodu
- ✅ URL adresa sa otvorí v prehliadači bez chýb
- ✅ Základné funkcie fungujú (pridanie/dokončenie/odstránenie úlohy)
- ✅ `azd monitor --logs` zobrazuje prichádzajúce požiadavky bez neočakávaných chýb

Ak niektorá kontrola zlyhá, prejdite na [Kapitola 7: Riešenie problémov](../chapter-07-troubleshooting/README.md).

## Krok 6: Vykonanie zmien a opätovné nasadenie

Urobme zmenu a pozrime sa, aké jednoduché je aktualizovať aplikáciu:

### Úprava rozhrania API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Pridanie vlastnej hlavičky odpovede:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Nasadenie iba zmien kódu
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Krok 7: Správa viacerých prostredí

Vytvorte prípravné prostredie na testovanie zmien pred produkčným nasadením:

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

### Porovnanie prostredí
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Krok 8: Vyčistenie prostriedkov

Po skončení experimentovania vyčistite prostriedky, aby ste sa vyhli priebežným poplatkom:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klasická aplikácia vs. aplikácia s AI: rovnaký pracovný postup

Práve ste nasadili tradičnú webovú aplikáciu. Čo ak by ste však chceli nasadiť aplikáciu s AI – napríklad chatovaciu aplikáciu využívajúcu modely Microsoft Foundry?

Dobrá správa: **pracovný postup je totožný.**

| Krok | Klasická aplikácia úloh | Chatovacia aplikácia s AI |
|------|-----------------|-------------|
| Inicializácia (prázdny adresár) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentifikácia | `azd auth login` | `azd auth login` |
| Nasadenie | `azd up` | `azd up` |
| Monitorovanie | `azd monitor` | `azd monitor` |
| Čistenie | `azd down --force --purge` | `azd down --force --purge` |

Príkazy životného cyklu sú rovnaké, no predpoklady sa líšia. Šablóna AI môže vyžadovať prístup k modelom, regionálnu kvótu, príjem údajov a ďalšiu konfiguráciu. Pred nasadením si prečítajte jej súbor README; `azd up` nedokáže zabezpečiť chýbajúce povolenia ani kvótu.

Toto je základný princíp azd: **jeden pracovný postup pre akúkoľvek úlohu.** Zručnosti, ktoré ste si precvičili v tomto návode – inicializáciu, nasadzovanie, monitorovanie, opätovné nasadzovanie a čistenie – sa rovnako uplatnia pri aplikáciách a agentoch AI.

---

## Čo ste sa naučili

Blahoželáme! Úspešne ste:
- ✅ Inicializovali projekt azd zo šablóny
- ✅ Preskúmali štruktúru projektu a kľúčové súbory
- ✅ Nasadili full-stack aplikáciu do Azure
- ✅ Zmenili kód a aplikáciu opätovne nasadili
- ✅ Spravovali viaceré prostredia
- ✅ Vyčistili prostriedky

## 🎯 Cvičenia na overenie zručností

### Cvičenie 1: Nasadenie inej šablóny (15 minút)
**Cieľ**: Preukázať zvládnutie pracovného postupu azd init a nasadenia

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

**Kritériá úspechu:**
- [ ] Aplikácia sa nasadí bez chýb
- [ ] K URL adrese aplikácie možno pristupovať v prehliadači
- [ ] Aplikácia funguje správne (pridávanie/odstraňovanie úloh)
- [ ] Všetky prostriedky boli úspešne vyčistené

### Cvičenie 2: Prispôsobenie konfigurácie (20 minút)
**Cieľ**: Precvičiť ukladanie hodnôt lokálneho prostredia bez toho, aby ste si ho pomýlili s konfiguráciou runtime prostredia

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

**Kritériá úspechu:**
- [ ] Vlastné prostredie bolo úspešne vytvorené
- [ ] Premenné prostredia sú nastavené a možno ich načítať
- [ ] `azd env get-value APP_TITLE` vypíše `My Custom Todo App`
- [ ] Dokážete vysvetliť, prečo tieto hodnoty nemenia predvolenú aplikáciu, pokiaľ ich kód/alebo infraštruktúra nepoužíva

### Cvičenie 3: Pracovný postup s viacerými prostrediami (25 minút)
**Cieľ**: Zvládnuť správu prostredí a stratégie nasadzovania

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

**Kritériá úspechu:**
- [ ] Vytvorené dve prostredia s odlišnými konfiguráciami
- [ ] Obe prostredia boli úspešne nasadené
- [ ] Dokážete prepínať medzi prostrediami pomocou `azd env select`
- [ ] Premenné prostredia sa medzi prostrediami líšia
- [ ] Obe prostredia boli úspešne vyčistené

## 📊 Váš pokrok

**Investovaný čas**: ~60 – 90 minút  
**Získané zručnosti**:
- ✅ Inicializácia projektov pomocou šablón
- ✅ Zriaďovanie prostriedkov Azure
- ✅ Pracovné postupy nasadzovania aplikácií
- ✅ Správa prostredí
- ✅ Správa konfigurácie
- ✅ Čistenie prostriedkov a správa nákladov

**Ďalšia úroveň**: Ste pripravení na [Sprievodca konfiguráciou](../chapter-03-configuration/configuration.md) a osvojenie pokročilých vzorov konfigurácie!

## Riešenie bežných problémov

### Chyby autentifikácie
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Zlyhania nasadenia
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikty názvov prostriedkov
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Porty/Problémy so sieťou
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Ďalšie kroky

Po dokončení svojho prvého projektu preskúmajte tieto pokročilé témy:

### 1. Prispôsobenie infraštruktúry
- [Infraštruktúra ako kód](../chapter-04-infrastructure/provisioning.md)
- [Pridanie databázovej infraštruktúry](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Nastavenie CI/CD
- [Sprievodca nasadením](../chapter-04-infrastructure/deployment-guide.md) – Kompletné pracovné postupy CI/CD
- [Dokumentácia Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – Konfigurácia kanála

### 3. Osvedčené postupy pre produkčné prostredie
- [Sprievodca nasadením](../chapter-04-infrastructure/deployment-guide.md) – Zabezpečenie, výkon a monitorovanie

### 4. Preskúmanie ďalších šablón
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

## Ďalšie zdroje

### Vzdelávacie materiály
- [Dokumentácia Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrum architektúry Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Rámec Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Komunita a podpora
- [Azure Developer CLI na GitHube](https://github.com/Azure/azure-dev)
- [Komunita vývojárov Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Šablóny a príklady
- [Oficiálna galéria šablón](https://azure.github.io/awesome-azd/)
- [Príspevky komunity k šablónam](https://github.com/Azure/awesome-azd)
- [Zdrojový kód šablóny aplikácie úloh](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Blahoželáme k dokončeniu prvého projektu azd!** Teraz ste pripravení s istotou vytvárať a nasadzovať úžasné aplikácie v Azure.

---

**Navigácia v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../../README.md)
- **📖 Aktuálna kapitola**: Kapitola 1 – Základy a rýchly štart
- **⬅️ Predchádzajúca**: [Inštalácia a nastavenie](installation.md)
- **➡️ Ďalšia**: [Použite vlastnú aplikáciu](bring-your-own-app.md)
- **🚀 Nasledujúca kapitola**: [Kapitola 2: Vývoj s AI na prvom mieste](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->