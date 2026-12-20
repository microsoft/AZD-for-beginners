# Vaš prvi projekt – praktični vodič

**Navigacija poglavljem:**
- **📚 Početna stranica tečaja**: [AZD za početnike](../../README.md)
- **📖 Trenutačno poglavlje**: Poglavlje 1 – Osnove i brzi početak
- **⬅️ Prethodno**: [Instalacija i postavljanje](installation.md)
- **➡️ Sljedeće**: [Upotrijebite vlastitu aplikaciju](bring-your-own-app.md)
- **🚀 Sljedeće poglavlje**: [Poglavlje 2: Razvoj uz AI na prvom mjestu](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Uvod

Dobro došli u svoj prvi projekt Azure Developer CLI-ja! Implementirat ćete aplikaciju za popis zadataka s React sučeljem, Node.js API-jem i Azure Cosmos DB-om. Predložak zadržava povijesni naziv `todo-nodejs-mongo`; njegova trenutačna infrastruktura koristi Cosmos DB za NoSQL, stoga pregledajte preuzetu datoteku README i `infra/` umjesto da na temelju naziva zaključujete koji se API baze podataka koristi.

> Pregledano u odnosu na `azd 1.37.2` i javni predložak u studenome 2026. Primjeri u nastavku koriste Bash; izdvajanje JSON-a također zahtijeva `jq`. Implementacija na Azureu naplaćuje se, a tijekom ovog pregleda nije izvršena.

> **Obavijest o arhiviranom predlošku (2026-12-10):** Vanjski `todo-*` repozitoriji
> koji se koriste u ovom povijesnom vodiču sada su arhivirani. Njihova kompatibilnost s/okruženjima
> nije provjerena trenutačnim oglednim testovima ovog tečaja. Za
> održavanu prvu implementaciju slijedite
> [vodič za lokalni Flask API](../../examples/container-app/simple-flask-api/README.md).
> Nemojte smatrati naredbe za stariji predložak u nastavku trenutačno preporučenim postupkom.

## Ciljevi učenja

Po završetku ovog vodiča moći ćete:
- Usvojiti tijek rada za inicijalizaciju projekta azd pomoću predložaka
- Razumjeti strukturu projekta Azure Developer CLI-ja i konfiguracijske datoteke
- Izvršiti potpunu implementaciju aplikacije na Azure uz dodjelu infrastrukture
- Primijeniti strategije ažuriranja i ponovne implementacije aplikacije
- Upravljati višestrukim okruženjima za razvoj i testiranje
- Primjenjivati postupke čišćenja resursa i upravljanja troškovima

## Ishodi učenja

Po završetku moći ćete:
- Samostalno inicijalizirati i konfigurirati projekte azd iz predložaka
- Učinkovito pregledavati i mijenjati strukture projekata azd
- Implementirati aplikacije s punim stogom na Azureu pomoću jedne naredbe
- Otklanjati uobičajene probleme s implementacijom i provjerom autentičnosti
- Upravljati višestrukim okruženjima Azurea za različite faze implementacije
- Primijeniti tijekove rada za kontinuiranu implementaciju ažuriranja aplikacija

## Početak rada

### Popis preduvjeta
- ✅ Instaliran Azure Developer CLI ([Vodič za instalaciju](installation.md))
- ✅ Dovršena provjera autentičnosti za AZD pomoću `azd auth login`
- ✅ Git je instaliran na vašem sustavu
- ✅ Node.js 22 LTS (ili podržana verzija koju zahtijeva preuzeti predložak)
- ✅ Visual Studio Code (preporučeno)

Prije nastavka pokrenite alat za provjeru postavki iz korijena repozitorija:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Provjera postavki
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Provjerite neobaveznu provjeru autentičnosti Azure CLI-ja

```bash
az account show
```

### Provjerite verziju Node.js-a
```bash
node --version
```

## 1. korak: odaberite predložak i inicijalizirajte ga

Započnimo s popularnim predloškom aplikacije za popis zadataka koji uključuje React sučelje i pozadinski API Node.js.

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

### Što se upravo dogodilo?
- Preuzeli ste kod predloška u lokalni direktorij
- Izradili ste datoteku `azure.yaml` s definicijama servisa
- Postavili ste infrastrukturni kod u direktorij `infra/` direktoriju
- Izradili ste konfiguraciju okruženja

## 2. korak: istražite strukturu projekta

Pogledajmo što je azd izradio za nas:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Trebali biste vidjeti:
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

### Važne datoteke koje treba razumjeti

**azure.yaml** – srž vašeg projekta azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – definicija infrastrukture:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3. korak: prilagodite projekt (Neobavezno)

Prije implementacije možete prilagoditi aplikaciju:

### Izmijenite sučelje
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Jednostavno ga promijenite:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurirajte varijable okruženja
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Ove dvije prilagođene vrijednosti služe samo za pohranu u lokalnom okruženju. Standardni predložak ih ne koristi `WEBSITE_TITLE` niti `API_VERSION`, pa ne utječu na aplikaciju. Izričita izmjena izvornog koda iznad mijenja prikazani naslov.

## 4. korak: implementirajte na Azure

A sada uzbudljivi dio – implementacija svega na Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Što se događa tijekom implementacije?

Tijek rada dodjeljuje infrastrukturu i pakira/implementira kod. Točan redoslijed može se prilagoditi putem `workflows.up` u `azure.yaml`; ovaj predložak navodi dodjelu resursa, a zatim implementaciju. Nemojte pretpostavljati da je redoslijed faza jednak za sve predloške.

### Očekivani izlaz
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5. korak: testirajte aplikaciju

### Pristupite aplikaciji
Kliknite URL naveden u izlazu implementacije ili ga u bilo kojem trenutku dohvatite:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testirajte aplikaciju za popis zadataka
1. **Dodajte zadatak** – kliknite „Add Todo” i unesite zadatak
2. **Označite kao dovršeno** – označite dovršene zadatke
3. **Izbrišite zadatke** – uklonite zadatke koji vam više nisu potrebni

### Nadzirite aplikaciju
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Provjerite implementaciju

Prije nastavka prođite ovaj kratki kontrolni popis kako biste potvrdili da sve doista funkcionira — nemojte pretpostaviti da „uspješna implementacija” znači i „aplikacija radi”:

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

**Implementacija je provjerena kada:**
- ✅ `azd show` prikazuje URL dostupne krajnje točke
- ✅ URL se otvara u pregledniku bez pogrešaka
- ✅ Osnovne značajke rade (dodavanje/dovršavanje/brisanje zadatka)
- ✅ `azd monitor --logs` prikazuje pristigle zahtjeve bez neočekivanih pogrešaka

Ako neka provjera ne uspije, prijeđite na [Poglavlje 7: Otklanjanje poteškoća](../chapter-07-troubleshooting/README.md).

## 6. korak: unesite promjene i ponovno implementirajte

Unesimo promjenu i pogledajmo koliko ju je jednostavno ažurirati:

### Izmijenite API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Dodajte prilagođeno zaglavlje odgovora:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Implementirajte samo promjene koda
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7. korak: upravljajte višestrukim okruženjima

Izradite okruženje za testiranje promjena prije produkcije:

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

### Usporedba okruženja
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8. korak: očistite resurse

Kada završite s eksperimentiranjem, očistite resurse kako biste izbjegli daljnje troškove:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klasična aplikacija i aplikacija s AI-jem: isti tijek rada

Upravo ste implementirali tradicionalnu web-aplikaciju. No što ako biste umjesto nje željeli implementirati aplikaciju s AI-jem — primjerice aplikaciju za čavrljanje koju pokreću modeli Microsoft Foundry?

Dobra je vijest: **tijek rada je jednak.**

| Korak | Klasična aplikacija za popis zadataka | Aplikacija za čavrljanje s AI-jem |
|------|-----------------|-------------|
| Inicijalizacija (prazan direktorij) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Provjera autentičnosti | `azd auth login` | `azd auth login` |
| Implementacija | `azd up` | `azd up` |
| Nadzor | `azd monitor` | `azd monitor` |
| Čišćenje | `azd down --force --purge` | `azd down --force --purge` |

Naredbe životnog ciklusa jednake su, ali preduvjeti se razlikuju. Predložak za AI može zahtijevati pristup modelu, kvotu za regiju, unos podataka i dodatnu konfiguraciju. Prije implementacije pročitajte njegov README; `azd up` ne može osigurati nedostajuće dozvole ni kvotu.

To je ključno načelo alata azd: **jedan tijek rada, bilo koje opterećenje.** Vještine koje ste uvježbali u ovom vodiču — inicijalizacija, implementacija, nadzor, ponovna implementacija i čišćenje — jednako se primjenjuju na aplikacije i agente s AI-jem.

---

## Što ste naučili

Čestitamo! Uspješno ste:
- ✅ Inicijalizirali projekt azd iz predloška
- ✅ Istražili strukturu projekta i važne datoteke
- ✅ Implementirali aplikaciju s punim stogom na Azure
- ✅ Promijenili kod i ponovno ga implementirali
- ✅ Upravljali višestrukim okruženjima
- ✅ Očistili resurse

## 🎯 Vježbe za provjeru vještina

### Vježba 1: implementirajte drugi predložak (15 minuta)
**Cilj**: Pokazati da vladate naredbom azd init i tijekom implementacije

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

**Kriteriji uspjeha:**
- [ ] Aplikacija se implementira bez pogrešaka
- [ ] Možete pristupiti URL-u aplikacije u pregledniku
- [ ] Aplikacija ispravno funkcionira (dodavanje/uklanjanje zadataka)
- [ ] Uspješno ste očistili sve resurse

### Vježba 2: prilagodite konfiguraciju (20 minuta)
**Cilj**: Uvježbati pohranu vrijednosti u lokalnom okruženju bez zamjene s konfiguracijom za vrijeme izvođenja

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

**Kriteriji uspjeha:**
- [ ] Prilagođeno okruženje uspješno je izrađeno
- [ ] Varijable okruženja postavljene su i mogu se dohvatiti
- [ ] `azd env get-value APP_TITLE` ispisuje `My Custom Todo App`
- [ ] Možete objasniti zašto te vrijednosti ne mijenjaju standardnu aplikaciju ako ih kod/ili infrastruktura ne koristi

### Vježba 3: tijek rada s više okruženja (25 minuta)
**Cilj**: Ovladati upravljanjem okruženjima i strategijama implementacije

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

**Kriteriji uspjeha:**
- [ ] Izrađena su dva okruženja s različitim konfiguracijama
- [ ] Oba su okruženja uspješno implementirana
- [ ] Možete se prebacivati između okruženja pomoću `azd env select`
- [ ] Varijable okruženja razlikuju se među okruženjima
- [ ] Uspješno ste očistili oba okruženja

## 📊 Vaš napredak

**Uloženo vrijeme**: ~60–90 minuta  
**Usvojene vještine**:
- ✅ Inicijalizacija projekta na temelju predloška
- ✅ Dodjela resursa Azurea
- ✅ Tijekovi rada za implementaciju aplikacija
- ✅ Upravljanje okruženjima
- ✅ Upravljanje konfiguracijom
- ✅ Čišćenje resursa i upravljanje troškovima

**Sljedeća razina**: Spremni ste za [Vodič za konfiguraciju](../chapter-03-configuration/configuration.md) kako biste naučili napredne obrasce konfiguracije!

## Otklanjanje uobičajenih poteškoća

### Pogreške pri provjeri autentičnosti
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Neuspjele implementacije
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Sukobi naziva resursa
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Priključak/Problemi s mrežom
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Sljedeći koraci

Sad kad ste dovršili svoj prvi projekt, istražite ove napredne teme:

### 1. Prilagodite infrastrukturu
- [Infrastruktura kao kod](../chapter-04-infrastructure/provisioning.md)
- [Dodajte infrastrukturu baze podataka](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Postavite CI/CD
- [Vodič za implementaciju](../chapter-04-infrastructure/deployment-guide.md) – potpuni tijekovi rada za CI/CD
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – konfiguracija cjevovoda

### 3. Najbolji postupci za produkciju
- [Vodič za implementaciju](../chapter-04-infrastructure/deployment-guide.md) – sigurnost, performanse i nadzor

### 4. Istražite još predložaka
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

## Dodatni resursi

### Materijali za učenje
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centar za arhitekturu Azurea](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Zajednica i podrška
- [Azure Developer CLI na GitHubu](https://github.com/Azure/azure-dev)
- [Zajednica Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Predlošci i primjeri
- [Službena galerija predložaka](https://azure.github.io/awesome-azd/)
- [Doprinosi zajednice predlošcima](https://github.com/Azure/awesome-azd)
- [Izvorni kod predloška za popis zadataka](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Čestitamo na dovršetku prvog projekta azd!** Sada ste spremni s pouzdanjem izrađivati i implementirati izvrsne aplikacije na Azureu.

---

**Navigacija poglavljem:**
- **📚 Početna stranica tečaja**: [AZD za početnike](../../README.md)
- **📖 Trenutačno poglavlje**: Poglavlje 1 – Osnove i brzi početak
- **⬅️ Prethodno**: [Instalacija i postavljanje](installation.md)
- **➡️ Sljedeće**: [Upotrijebite vlastitu aplikaciju](bring-your-own-app.md)
- **🚀 Sljedeće poglavlje**: [Poglavlje 2: Razvoj uz AI na prvom mjestu](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->