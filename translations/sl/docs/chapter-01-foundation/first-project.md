# Vaš prvi projekt – praktični vodič

**Krmarjenje po poglavjih:**
- **📚 Domača stran tečaja**: [AZD za začetnike](../../README.md)
- **📖 Trenutno poglavje**: 1. poglavje – osnove in hiter začetek
- **⬅️ Prejšnje**: [Namestitev in nastavitev](installation.md)
- **➡️ Naslednje**: [Uporabite svojo aplikacijo](bring-your-own-app.md)
- **🚀 Naslednje poglavje**: [2. poglavje: Razvoj z umetno inteligenco na prvem mestu](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Uvod

Dobrodošli pri svojem prvem projektu Azure Developer CLI! Razmestili boste aplikacijo za opravila s čelnim delom React, API-jem Node.js in Azure Cosmos DB. Predloga ohranja zgodovinsko ime `todo-nodejs-mongo`; njena trenutna infrastruktura uporablja Cosmos DB za NoSQL, zato preglejte preneseni README in `infra/` namesto da bi na podlagi imena sklepali o API-ju zbirke podatkov.

> Pregledano glede na `azd 1.37.2` in javno predlogo novembra 2026. Spodnji primeri uporabljajo Bash; za pridobivanje podatkov iz JSON-a potrebujete tudi `jq`. Uvajanje virov v Azure povzroča stroške, med tem pregledom pa uvajanje ni bilo izvedeno.

> **Obvestilo o arhivirani predlogi (2026-12-10):** Zunanja `todo-*` skladišča
> v tem zgodovinskem vodiču so zdaj arhivirana. Združljivost njihovih odvisnosti z okolji/izvajanja
> ni preverjena s trenutnimi vzorčnimi preizkusi tega tečaja. Za prvo uvajanje z vzdrževano predlogo
> sledite vodiču za
> [lokalni API Flask](../../examples/container-app/simple-flask-api/README.md).
> Spodnjih ukazov za starejšo predlogo ne obravnavajte kot trenutno priporočeno pot.

## Cilji učenja

Po zaključku tega vodiča boste znali:
- obvladati potek inicializacije projekta azd s predlogami
- razumeti strukturo projekta Azure Developer CLI in konfiguracijske datoteke
- izvesti celotno uvajanje aplikacije v Azure, vključno z zagotavljanjem infrastrukture
- izvajati posodobitve aplikacije in strategije ponovnega uvajanja
- upravljati več okolij za razvoj in pripravo
- uporabljati prakse čiščenja virov in upravljanja stroškov

## Učni izidi

Po zaključku boste znali:
- samostojno inicializirati in konfigurirati projekte azd iz predlog
- učinkovito krmariti po strukturah projektov azd in jih spreminjati
- z enojnimi ukazi uvajati aplikacije s čelnim in zalednim delom v Azure
- odpravljati pogoste težave pri uvajanju in preverjanju pristnosti
- upravljati več okolij Azure za različne faze uvajanja
- izvajati poteke neprekinjenega uvajanja za posodobitve aplikacij

## Začetek

### Kontrolni seznam predpogojev
- ✅ Nameščen Azure Developer CLI ([Navodila za namestitev](installation.md))
- ✅ Opravljeno preverjanje pristnosti AZD z `azd auth login`
- ✅ V sistemu je nameščen Git
- ✅ Node.js 22 LTS (ali podprta različica, ki jo zahteva prenesena predloga)
- ✅ Visual Studio Code (priporočeno)

Preden nadaljujete, zaženite preverjevalnik nastavitve iz korenske mape skladišča:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Preverite nastavitev
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Preverite izbirno preverjanje pristnosti Azure CLI

```bash
az account show
```

### Preverite različico Node.js
```bash
node --version
```

## 1. korak: Izberite in inicializirajte predlogo

Začnimo s priljubljeno predlogo aplikacije za opravila, ki vključuje čelni del React in zaledni API Node.js.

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

### Kaj se je pravkar zgodilo?
- Koda predloge je bila prenesena v lokalno mapo
- Ustvarjena je bila datoteka `azure.yaml` z definicijami storitev
- Koda infrastrukture je bila pripravljena v mapi `infra/` directory
- Ustvarjena je bila konfiguracija okolja

## 2. korak: Raziščite strukturo projekta

Oglejmo si, kaj je azd ustvaril za nas:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Videti bi morali:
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

### Pomembne datoteke, ki jih morate poznati

**azure.yaml** – jedro vašega projekta azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – definicija infrastrukture:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3. korak: Prilagodite projekt (Izbirno)

Pred uvajanjem lahko prilagodite aplikacijo:

### Spremenite čelni del
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Naredite preprosto spremembo:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurirajte spremenljivke okolja
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Ti dve vrednosti po meri dokazujeta samo lokalno shranjevanje. Osnovna predloga ne uporablja `WEBSITE_TITLE` niti `API_VERSION`, zato na aplikacijo ne vplivata. Zgoraj navedeno izrecno urejanje izvorne kode spremeni prikazani naslov.

## 4. korak: Uvedite v Azure

Zdaj pa še najzanimivejši del – uvedite vse v Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Kaj se dogaja med uvajanjem?

Potek zagotovi infrastrukturo in zapakira kodo ter jo/uvede. Natančno zaporedje je mogoče prilagoditi z nastavitvami `workflows.up` v `azure.yaml`; ta predloga določa najprej zagotavljanje virov, nato uvajanje. Ne predpostavljajte, da je vrstni red faz enak za vse predloge.

### Pričakovani rezultat
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5. korak: Preizkusite aplikacijo

### Odprite aplikacijo
Kliknite URL, prikazan v izhodu uvajanja, ali ga kadar koli pridobite z ukazom:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Preizkusite aplikacijo za opravila
1. **Dodajte opravilo** – kliknite »Add Todo« in vnesite opravilo
2. **Označite kot dokončano** – označite dokončana opravila
3. **Izbrišite opravila** – odstranite opravila, ki jih ne potrebujete več

### Spremljajte aplikacijo
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Preverite uvajanje

Pred nadaljevanjem preverite ta kratek seznam in se prepričajte, da vse res deluje – ne predpostavljajte, da »uvajanje je uspelo« pomeni tudi »aplikacija deluje«:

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

**Uvajanje je preverjeno, ko:**
- ✅ `azd show` izpiše dosegljiv URL končne točke
- ✅ URL se v brskalniku odpre brez napak
- ✅ Ključne funkcije delujejo (dodajanje/dokončanje/brisanje opravila)
- ✅ `azd monitor --logs` prikaže prejete zahteve brez nepričakovanih napak

Če katero od preverjanj ne uspe, odprite [7. poglavje: Odpravljanje težav](../chapter-07-troubleshooting/README.md).

## 6. korak: Spremenite in znova uvedite aplikacijo

Spremenimo nekaj in si oglejmo, kako preprosto je posodobiti aplikacijo:

### Spremenite API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Dodajte glavo odgovora po meri:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Uvedite samo spremembe kode
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7. korak: Upravljajte več okolij

Ustvarite pripravljalno okolje za preizkušanje sprememb pred produkcijo:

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

### Primerjava okolij
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8. korak: Počistite vire

Ko končate preizkušanje, počistite vire, da se izognete nadaljnjim stroškom:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klasična aplikacija v primerjavi z aplikacijo z umetno inteligenco: enak potek dela

Pravkar ste uvedli tradicionalno spletno aplikacijo. Kaj pa, če bi namesto nje želeli uvesti aplikacijo z umetno inteligenco – na primer klepetalno aplikacijo, ki uporablja modele Microsoft Foundry?

Dobra novica: **potek dela je enak.**

| Korak | Klasična aplikacija za opravila | Aplikacija za klepet z UI |
|------|-----------------|-------------|
| Inicializacija (prazna mapa) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Preverjanje pristnosti | `azd auth login` | `azd auth login` |
| Uvajanje | `azd up` | `azd up` |
| Spremljanje | `azd monitor` | `azd monitor` |
| Čiščenje | `azd down --force --purge` | `azd down --force --purge` |

Ukazi življenjskega cikla so enaki, vendar se predpogoji razlikujejo. Predloga za UI lahko zahteva dostop do modela, regionalno kvoto, vnos podatkov in dodatno konfiguracijo. Pred uvajanjem preberite njen README; `azd up` ne more zagotoviti manjkajočih dovoljenj ali kvote.

To je osrednje načelo azd: **en potek dela za katero koli vrsto obremenitve.** Veščine, ki ste jih vadili v tem vodiču – inicializacija, uvajanje, spremljanje, ponovno uvajanje in čiščenje – veljajo enako za aplikacije in agente z umetno inteligenco.

---

## Kaj ste se naučili

Čestitamo! Uspešno ste:
- ✅ Inicializirali projekt azd iz predloge
- ✅ Raziščite strukturo projekta in ključne datoteke
- ✅ Uvedli aplikacijo s čelnim in zalednim delom v Azure
- ✅ Spremenili kodo in aplikacijo znova uvedli
- ✅ Upravljali več okolij
- ✅ Počistili vire

## 🎯 Vaje za preverjanje znanja

### Vaja 1: Uvedite drugo predlogo (15 minut)
**Cilj**: Pokažite, da obvladate azd init in potek uvajanja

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

**Merila uspešnosti:**
- [ ] Aplikacija se uvede brez napak
- [ ] Do URL-ja aplikacije lahko dostopate v brskalniku
- [ ] Aplikacija deluje pravilno (dodajanje/odstranjevanje opravil)
- [ ] Vsi viri so bili uspešno počiščeni

### Vaja 2: Prilagodite konfiguracijo (20 minut)
**Cilj**: Vadite shranjevanje vrednosti lokalnega okolja, ne da bi ga zamenjali s konfiguracijo okolja izvajanja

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

**Merila uspešnosti:**
- [ ] Okolje po meri je bilo uspešno ustvarjeno
- [ ] Spremenljivke okolja so nastavljene in jih je mogoče pridobiti
- [ ] `azd env get-value APP_TITLE` izpiše `My Custom Todo App`
- [ ] Znate pojasniti, zakaj te vrednosti ne spremenijo osnovne aplikacije, če jih koda/ali infrastruktura ne uporabljata

### Vaja 3: Potek dela z več okolji (25 minut)
**Cilj**: Obvladajte upravljanje okolij in strategije uvajanja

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

**Merila uspešnosti:**
- [ ] Ustvarjeni sta dve okolji z različnima konfiguracijama
- [ ] Obe okolji sta bili uspešno uvedeni
- [ ] Med okolji lahko preklapljate z uporabo `azd env select`
- [ ] Spremenljivke okolja se med okolji razlikujejo
- [ ] Obe okolji sta bili uspešno počiščeni

## 📊 Vaš napredek

**Porabljeni čas**: ~60–90 minut  
**Pridobljene veščine**:
- ✅ Inicializacija projektov na podlagi predlog
- ✅ Zagotavljanje virov Azure
- ✅ Poteki uvajanja aplikacij
- ✅ Upravljanje okolij
- ✅ Upravljanje konfiguracije
- ✅ Čiščenje virov in upravljanje stroškov

**Naslednja stopnja**: Pripravljeni ste na [Vodič za konfiguracijo](../chapter-03-configuration/configuration.md) za učenje naprednih vzorcev konfiguracije!

## Odpravljanje pogostih težav

### Napake pri preverjanju pristnosti
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Neuspešno uvajanje
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Spori imen virov
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Vrata/Težave z omrežjem
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Naslednji koraki

Zdaj, ko ste zaključili svoj prvi projekt, raziščite te napredne teme:

### 1. Prilagodite infrastrukturo
- [Infrastruktura kot koda](../chapter-04-infrastructure/provisioning.md)
- [Dodajte infrastrukturo zbirke podatkov](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Nastavite CI/CD
- [Vodič za uvajanje](../chapter-04-infrastructure/deployment-guide.md) – popolni poteki CI/CD
- [Dokumentacija Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – konfiguracija cevovoda

### 3. Najboljše prakse za produkcijo
- [Vodič za uvajanje](../chapter-04-infrastructure/deployment-guide.md) – varnost, zmogljivost in spremljanje

### 4. Raziščite več predlog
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

## Dodatni viri

### Gradiva za učenje
- [Dokumentacija Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Center za arhitekturo Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Ogrodje Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Skupnost in podpora
- [Azure Developer CLI na GitHubu](https://github.com/Azure/azure-dev)
- [Skupnost Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Predloge in primeri
- [Uradna galerija predlog](https://azure.github.io/awesome-azd/)
- [Prispevki skupnosti s predlogami](https://github.com/Azure/awesome-azd)
- [Izvorna koda predloge za opravila](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Čestitamo, zaključili ste svoj prvi projekt azd!** Zdaj ste pripravljeni samozavestno graditi in uvajati izjemne aplikacije v Azure.

---

**Krmarjenje po poglavjih:**
- **📚 Domača stran tečaja**: [AZD za začetnike](../../README.md)
- **📖 Trenutno poglavje**: 1. poglavje – osnove in hiter začetek
- **⬅️ Prejšnje**: [Namestitev in nastavitev](installation.md)
- **➡️ Naslednje**: [Uporabite svojo aplikacijo](bring-your-own-app.md)
- **🚀 Naslednje poglavje**: [2. poglavje: Razvoj z umetno inteligenco na prvem mestu](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->