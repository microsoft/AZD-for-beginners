# Primul tău proiect - tutorial practic

**Navigarea capitolelor:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../../README.md)
- **📖 Capitolul curent**: Capitolul 1 - Fundamente și pornire rapidă
- **⬅️ Anterior**: [Instalare și configurare](installation.md)
- **➡️ Următorul**: [Adu-ți propria aplicație](bring-your-own-app.md)
- **🚀 Capitolul următor**: [Capitolul 2: Dezvoltare bazată pe AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introducere

Bun venit la primul tău proiect Azure Developer CLI! Vei implementa o aplicație pentru gestionarea sarcinilor, cu un frontend React, un API Node.js și Azure Cosmos DB. Șablonul păstrează numele istoric `todo-nodejs-mongo`; infrastructura sa actuală folosește Cosmos DB for NoSQL, așadar consultă README-ul descărcat și `infra/` în loc să deduci API-ul bazei de date din nume.

> Revizuit în raport cu `azd 1.37.2` și șablonul public în noiembrie 2026. Exemplele de mai jos folosesc Bash; extragerea JSON necesită și `jq`. Implementările Azure generează costuri și nu au fost executate în timpul acestei revizuiri.

> **Notificare privind șablonul arhivat (2026-12-10):** Depozitele externe `todo-*` utilizate în această prezentare istorică sunt acum arhivate. Compatibilitatea dependențelor și a
> mediului de/execuție
> nu este verificată de testele pentru exemplele actuale ale acestui curs. Pentru o
> primă implementare întreținută, urmează prezentarea
> [API-ului Flask local](../../examples/container-app/simple-flask-api/README.md).
> Nu considera comenzile vechi ale șablonului de mai jos drept calea recomandată în prezent.

## Obiective de învățare

După parcurgerea acestui tutorial, vei putea:
- Stăpâni fluxul de inițializare a proiectelor azd folosind șabloane
- Înțelege structura proiectelor Azure Developer CLI și fișierele de configurare
- Executa implementarea completă a aplicației în Azure, cu furnizarea infrastructurii
- Implementa actualizări ale aplicației și strategii de redeploy
- Gestiona mai multe medii pentru dezvoltare și testare preliminară
- Aplica practici de curățare a resurselor și de gestionare a costurilor

## Rezultatele învățării

La final, vei putea:
- Inițializa și configura independent proiecte azd din șabloane
- Naviga și modifica eficient structurile proiectelor azd
- Implementa aplicații full-stack în Azure folosind comenzi unice
- Depana problemele frecvente de implementare și autentificare
- Gestiona mai multe medii Azure pentru diferite etape de implementare
- Implementa fluxuri de implementare continuă pentru actualizările aplicației

## Noțiuni introductive

### Listă de verificare a cerințelor preliminare
- ✅ Azure Developer CLI instalat ([Ghid de instalare](installation.md))
- ✅ Autentificarea AZD finalizată cu `azd auth login`
- ✅ Git instalat pe sistemul tău
- ✅ Node.js 22 LTS (sau o versiune acceptată, impusă de șablonul descărcat)
- ✅ Visual Studio Code (recomandat)

Înainte de a continua, rulează validatorul de configurare din rădăcina depozitului:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Verifică-ți configurarea
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Verifică autentificarea opțională Azure CLI

```bash
az account show
```

### Verifică versiunea Node.js
```bash
node --version
```

## Pasul 1: Alege și inițializează un șablon

Să începem cu un șablon popular pentru gestionarea sarcinilor, care include un frontend React și un backend API Node.js.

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

### Ce tocmai s-a întâmplat?
- Codul șablonului a fost descărcat în directorul tău local
- A fost creat un fișier `azure.yaml` cu definiții ale serviciilor
- A fost configurat codul infrastructurii în directorul `infra/` directory
- A fost creată o configurație de mediu

## Pasul 2: Explorează structura proiectului

Să examinăm ce a creat azd pentru noi:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Ar trebui să vezi:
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

### Fișiere importante de înțeles

**azure.yaml** - Inima proiectului tău azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Definiția infrastructurii:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Pasul 3: Personalizează-ți proiectul (Opțional)

Înainte de implementare, poți personaliza aplicația:

### Modifică frontendul
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Fă o modificare simplă:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Configurează variabilele de mediu
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Aceste două valori personalizate demonstrează doar stocarea locală. Șablonul standard nu le utilizează `WEBSITE_TITLE` și nici `API_VERSION`, așadar nu modifică aplicația. Modificarea explicită a codului de mai sus schimbă titlul afișat.

## Pasul 4: Implementează în Azure

Acum urmează partea interesantă: implementează totul în Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Ce se întâmplă în timpul implementării?

Fluxul de lucru furnizează infrastructura și împachetează/codul pentru implementare. Ordinea exactă poate fi personalizată prin `workflows.up` în `azure.yaml`; acest șablon specifică mai întâi furnizarea, apoi implementarea. Nu presupune că toate șabloanele urmează aceeași ordine a etapelor.

### Rezultatul așteptat
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Pasul 5: Testează-ți aplicația

### Accesează-ți aplicația
Fă clic pe URL-ul afișat în rezultatul implementării sau obține-l oricând:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testează aplicația Todo
1. **Adaugă un element în lista de sarcini** - Fă clic pe „Add Todo” și introdu o sarcină
2. **Marchează ca finalizat** - Bifează elementele finalizate
3. **Șterge elemente** - Elimină sarcinile de care nu mai ai nevoie

### Monitorizează-ți aplicația
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Verifică implementarea

Înainte de a continua, parcurge această listă scurtă pentru a confirma că totul funcționează cu adevărat — nu presupune că „implementarea a reușit” înseamnă „aplicația funcționează”:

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

**Implementarea este verificată când:**
- ✅ `azd show` afișează un URL accesibil al punctului final
- ✅ URL-ul se deschide în browser fără erori
- ✅ Funcțiile de bază funcționează (adaugă/finalizează/șterge o sarcină)
- ✅ `azd monitor --logs` arată că au sosit solicitările, fără erori neașteptate

Dacă o verificare eșuează, mergi la [Capitolul 7: Depanare](../chapter-07-troubleshooting/README.md).

## Pasul 6: Fă modificări și implementează din nou

Să facem o modificare și să vedem cât de ușor este să actualizăm:

### Modifică API-ul
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Adaugă un antet de răspuns personalizat:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Implementează doar modificările de cod
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Pasul 7: Gestionează mai multe medii

Creează un mediu de testare preliminară pentru a testa modificările înainte de producție:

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

### Compararea mediilor
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Pasul 8: Curăță resursele

După ce ai terminat experimentele, curăță resursele pentru a evita costurile continue:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Aplicație clasică versus aplicație cu AI: același flux de lucru

Tocmai ai implementat o aplicație web tradițională. Dar dacă ai vrea să implementezi în schimb o aplicație bazată pe AI — de exemplu, o aplicație de chat susținută de Microsoft Foundry Models?

Vestea bună: **fluxul de lucru este identic.**

| Pas | Aplicație Todo clasică | Aplicație de chat cu AI |
|------|-----------------|-------------|
| Inițializare (director gol) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentificare | `azd auth login` | `azd auth login` |
| Implementare | `azd up` | `azd up` |
| Monitorizare | `azd monitor` | `azd monitor` |
| Curățare | `azd down --force --purge` | `azd down --force --purge` |

Comenzile ciclului de viață sunt aceleași, dar cerințele preliminare diferă. Un șablon AI poate necesita acces la modele, cotă regională, ingerarea datelor și configurare suplimentară. Citește README-ul înainte de implementare; `azd up` nu poate furniza permisiunile sau cota care lipsesc.

Acesta este principiul fundamental al azd: **un singur flux de lucru, orice tip de sarcină.** Competențele exersate în acest tutorial — inițializare, implementare, monitorizare, redeploy și curățare — se aplică în egală măsură aplicațiilor și agenților AI.

---

## Ce ai învățat

Felicitări! Ai reușit să:
- ✅ Inițializezi un proiect azd dintr-un șablon
- ✅ Explorezi structura proiectului și fișierele importante
- ✅ Implementezi o aplicație full-stack în Azure
- ✅ Modifici codul și implementezi din nou
- ✅ Gestionezi mai multe medii
- ✅ Cureți resursele

## 🎯 Exerciții de validare a competențelor

### Exercițiul 1: Implementează un alt șablon (15 minute)
**Obiectiv**: Demonstrează stăpânirea fluxului de inițializare azd și de implementare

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

**Criterii de succes:**
- [ ] Aplicația se implementează fără erori
- [ ] Poți accesa URL-ul aplicației în browser
- [ ] Aplicația funcționează corect (adaugă/elimină sarcini)
- [ ] Toate resursele au fost curățate cu succes

### Exercițiul 2: Personalizează configurația (20 de minute)
**Obiectiv**: Exersează stocarea locală a valorilor de mediu fără a le confunda cu configurația de execuție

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

**Criterii de succes:**
- [ ] Mediul personalizat a fost creat cu succes
- [ ] Variabilele de mediu sunt configurate și pot fi recuperate
- [ ] `azd env get-value APP_TITLE` afișează `My Custom Todo App`
- [ ] Poți explica de ce aceste valori nu modifică aplicația standard decât dacă codul/sau infrastructura le utilizează

### Exercițiul 3: Flux de lucru cu mai multe medii (25 de minute)
**Obiectiv**: Stăpânește gestionarea mediilor și strategiile de implementare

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

**Criterii de succes:**
- [ ] Au fost create două medii cu configurații diferite
- [ ] Ambele medii au fost implementate cu succes
- [ ] Poți comuta între medii folosind `azd env select`
- [ ] Variabilele de mediu diferă între medii
- [ ] Ambele medii au fost curățate cu succes

## 📊 Progresul tău

**Timp investit**: ~60-90 de minute  
**Competențe dobândite**:
- ✅ Inițializarea proiectelor pe bază de șabloane
- ✅ Furnizarea resurselor Azure
- ✅ Fluxuri de lucru pentru implementarea aplicațiilor
- ✅ Gestionarea mediilor
- ✅ Gestionarea configurației
- ✅ Curățarea resurselor și gestionarea costurilor

**Următorul nivel**: Ești pregătit pentru [Ghidul de configurare](../chapter-03-configuration/configuration.md) pentru a învăța modele avansate de configurare!

## Depanarea problemelor frecvente

### Erori de autentificare
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Eșecuri de implementare
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Conflicte între numele resurselor
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Porturi și/probleme de rețea
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Pașii următori

Acum că ai finalizat primul proiect, explorează aceste subiecte avansate:

### 1. Personalizează infrastructura
- [Infrastructură ca cod](../chapter-04-infrastructure/provisioning.md)
- [Adaugă infrastructura bazei de date](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Configurează CI/CD
- [Ghid de implementare](../chapter-04-infrastructure/deployment-guide.md) - Fluxuri de lucru CI/CD complete
- [Documentația Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Configurarea pipeline-ului

### 3. Cele mai bune practici pentru producție
- [Ghid de implementare](../chapter-04-infrastructure/deployment-guide.md) - Securitate, performanță și monitorizare

### 4. Explorează mai multe șabloane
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

## Resurse suplimentare

### Materiale de învățare
- [Documentația Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrul de arhitectură Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Cadrul Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Comunitate și asistență
- [Azure Developer CLI pe GitHub](https://github.com/Azure/azure-dev)
- [Comunitatea Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Șabloane și exemple
- [Galeria oficială de șabloane](https://azure.github.io/awesome-azd/)
- [Contribuții ale comunității la șabloane](https://github.com/Azure/awesome-azd)
- [Sursa șablonului Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Felicitări pentru finalizarea primului tău proiect azd!** Acum ești pregătit să creezi și să implementezi cu încredere aplicații uimitoare în Azure.

---

**Navigarea capitolelor:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../../README.md)
- **📖 Capitolul curent**: Capitolul 1 - Fundamente și pornire rapidă
- **⬅️ Anterior**: [Instalare și configurare](installation.md)
- **➡️ Următorul**: [Adu-ți propria aplicație](bring-your-own-app.md)
- **🚀 Capitolul următor**: [Capitolul 2: Dezvoltare bazată pe AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->