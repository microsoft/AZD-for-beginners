# Il tuo primo progetto - tutorial pratico

**Navigazione del capitolo:**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../../README.md)
- **📖 Capitolo corrente**: Capitolo 1 - Fondamenti e avvio rapido
- **⬅️ Precedente**: [Installazione e configurazione](installation.md)
- **➡️ Successivo**: [Usa la tua app](bring-your-own-app.md)
- **🚀 Capitolo successivo**: [Capitolo 2: sviluppo basato sull'IA](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introduzione

Benvenuto nel tuo primo progetto Azure Developer CLI! Distribuirai un'applicazione per la gestione delle attività con un frontend React, un'API Node.js e Azure Cosmos DB. Il modello conserva il nome storico `todo-nodejs-mongo`; l'infrastruttura attuale usa Cosmos DB for NoSQL, quindi consulta il README scaricato e `infra/` anziché dedurre l'API del database dal nome.

> Verificato rispetto a `azd 1.37.2` e al modello pubblico nel novembre 2026. Gli esempi seguenti usano Bash; per estrarre i dati JSON è necessario anche `jq`. Le distribuzioni Azure comportano costi e non sono state eseguite durante questa revisione.

> **Avviso sul modello archiviato (2026-12-10):** I repository esterni `todo-*` utilizzati in questa guida storica sono ora archiviati. La compatibilità delle dipendenze
> e del/runtime
> non è verificata dai test di esempio attuali del corso. Per una prima distribuzione
> supportata, segui la
> [guida all'API Flask locale](../../examples/container-app/simple-flask-api/README.md).
> Non considerare i comandi del modello precedente riportati qui sotto come il percorso attualmente consigliato.

## Obiettivi di apprendimento

Al termine di questo tutorial, saprai:
- Padroneggiare il flusso di inizializzazione di un progetto azd usando i modelli
- Comprendere la struttura dei progetti Azure Developer CLI e i file di configurazione
- Eseguire la distribuzione completa di un'applicazione in Azure, con provisioning dell'infrastruttura
- Implementare strategie di aggiornamento e ridistribuzione delle applicazioni
- Gestire più ambienti per sviluppo e staging
- Applicare pratiche di pulizia delle risorse e gestione dei costi

## Risultati di apprendimento

Al termine, sarai in grado di:
- Inizializzare e configurare autonomamente progetti azd a partire dai modelli
- Esplorare e modificare efficacemente le strutture dei progetti azd
- Distribuire applicazioni full-stack in Azure con un singolo comando
- Risolvere i problemi di distribuzione più comuni e le difficoltà di autenticazione
- Gestire più ambienti Azure per le diverse fasi di distribuzione
- Implementare flussi di distribuzione continua per aggiornare le applicazioni

## Per iniziare

### Lista di controllo dei prerequisiti
- ✅ Azure Developer CLI installato ([Guida all'installazione](installation.md))
- ✅ Autenticazione AZD completata con `azd auth login`
- ✅ Git installato nel sistema
- ✅ Node.js 22 LTS (oppure una versione supportata richiesta dal modello scaricato)
- ✅ Visual Studio Code (consigliato)

Prima di continuare, esegui il verificatore di configurazione dalla directory principale del repository:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Verifica la configurazione
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Verifica l'autenticazione facoltativa di Azure CLI

```bash
az account show
```

### Controlla la versione di Node.js
```bash
node --version
```

## Passaggio 1: scegli e inizializza un modello

Iniziamo con un popolare modello di applicazione per la gestione delle attività, che include un frontend React e un backend API Node.js.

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

### Cos'è appena successo?
- Il codice del modello è stato scaricato nella directory locale
- È stato creato un file `azure.yaml` con le definizioni dei servizi
- È stato configurato il codice dell'infrastruttura nella directory `infra/` È stata creata una configurazione dell'ambiente
- È stata creata una configurazione dell'ambiente

## Passaggio 2: esplora la struttura del progetto

Esaminiamo ciò che azd ha creato:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Dovresti vedere:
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

### File chiave da conoscere

**azure.yaml** - Il cuore del tuo progetto azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Definizione dell'infrastruttura:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Passaggio 3: personalizza il progetto (Facoltativo)

Prima della distribuzione, puoi personalizzare l'applicazione:

### Modifica il frontend
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Apporta una semplice modifica:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Configura le variabili d'ambiente
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Questi due valori personalizzati dimostrano solo l'archiviazione locale. Il modello standard non utilizza `WEBSITE_TITLE` né `API_VERSION`, quindi non modificano l'app. La modifica esplicita del codice sorgente qui sopra cambia il titolo visualizzato.

## Passaggio 4: distribuisci in Azure

Ed ecco la parte entusiasmante: distribuisci tutto in Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Cosa succede durante la distribuzione?

Il flusso di lavoro effettua il provisioning dell'infrastruttura e prepara i pacchetti/e distribuisce il codice. L'ordine esatto può essere personalizzato tramite `workflows.up` in `azure.yaml`; questo modello specifica prima il provisioning e poi la distribuzione. Non dare per scontato che tutti i modelli seguano lo stesso ordine di fasi.

### Risultato previsto
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Passaggio 5: testa l'applicazione

### Accedi all'applicazione
Fai clic sull'URL fornito nell'output della distribuzione oppure recuperalo in qualsiasi momento:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Prova l'app Todo
1. **Aggiungi un'attività** - Fai clic su "Add Todo" e inserisci un'attività
2. **Segna come completata** - Spunta le attività completate
3. **Elimina le attività** - Rimuovi le attività che non ti servono più

### Monitora l'applicazione
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Verifica la distribuzione

Prima di proseguire, esegui questa breve lista di controllo per verificare che funzioni davvero: non dare per scontato che "distribuzione riuscita" significhi "app funzionante":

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

**La distribuzione è verificata quando:**
- ✅ `azd show` mostra un URL dell'endpoint raggiungibile
- ✅ L'URL si apre nel browser senza errori
- ✅ Le funzionalità principali funzionano (aggiungere/completare/eliminare un'attività)
- ✅ `azd monitor --logs` mostra le richieste in arrivo senza errori imprevisti

Se un controllo non riesce, passa a [Capitolo 7: risoluzione dei problemi](../chapter-07-troubleshooting/README.md).

## Passaggio 6: apporta modifiche e ridistribuisci

Apportiamo una modifica e vediamo quanto è facile aggiornare l'app:

### Modifica l'API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Aggiungi un'intestazione di risposta personalizzata:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Distribuisci solo le modifiche al codice
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Passaggio 7: gestisci più ambienti

Crea un ambiente di staging per testare le modifiche prima della produzione:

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

### Confronto tra ambienti
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Passaggio 8: pulisci le risorse

Al termine della sperimentazione, esegui la pulizia per evitare costi ricorrenti:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## App classica e app basata sull'IA: stesso flusso di lavoro

Hai appena distribuito un'applicazione web tradizionale. E se invece volessi distribuire un'app basata sull'IA, ad esempio un'app di chat basata sui modelli Microsoft Foundry?

La buona notizia è che **il flusso di lavoro è identico.**

| Passaggio | App Todo classica | App di chat basata sull'IA |
|------|-----------------|-------------|
| Inizializzazione (directory vuota) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autenticazione | `azd auth login` | `azd auth login` |
| Distribuzione | `azd up` | `azd up` |
| Monitoraggio | `azd monitor` | `azd monitor` |
| Pulizia | `azd down --force --purge` | `azd down --force --purge` |

I comandi del ciclo di vita sono gli stessi, ma i prerequisiti variano. Un modello IA può richiedere l'accesso ai modelli, una quota regionale, l'inserimento dei dati e configurazioni aggiuntive. Leggi il relativo README prima della distribuzione: `azd up` non può fornire autorizzazioni o quote mancanti.

Questo è il principio fondamentale di azd: **un solo flusso di lavoro, qualsiasi carico di lavoro.** Le competenze esercitate in questo tutorial — inizializzazione, distribuzione, monitoraggio, ridistribuzione e pulizia — si applicano allo stesso modo alle applicazioni e agli agenti di IA.

---

## Cosa hai imparato

Congratulazioni! Hai completato con successo queste attività:
- ✅ Inizializzato un progetto azd a partire da un modello
- ✅ Esplorato la struttura del progetto e i file chiave
- ✅ Distribuito un'applicazione full-stack in Azure
- ✅ Apportato modifiche al codice e ridistribuito
- ✅ Gestito più ambienti
- ✅ Pulito le risorse

## 🎯 Esercizi di verifica delle competenze

### Esercizio 1: distribuisci un modello diverso (15 minuti)
**Obiettivo**: Dimostrare la padronanza del flusso di lavoro di inizializzazione e distribuzione con azd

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

**Criteri di successo:**
- [ ] L'applicazione viene distribuita senza errori
- [ ] È possibile accedere all'URL dell'applicazione nel browser
- [ ] L'applicazione funziona correttamente (aggiungere/rimuovere attività)
- [ ] Tutte le risorse sono state pulite correttamente

### Esercizio 2: personalizza la configurazione (20 minuti)
**Obiettivo**: Esercitarsi nell'archiviazione locale dei valori dell'ambiente senza confonderla con la configurazione di runtime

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

**Criteri di successo:**
- [ ] L'ambiente personalizzato è stato creato correttamente
- [ ] Le variabili d'ambiente sono impostate e recuperabili
- [ ] `azd env get-value APP_TITLE` stampa `My Custom Todo App`
- [ ] È possibile spiegare perché questi valori non modificano l'app standard, a meno che il codice o/l'infrastruttura non li utilizzino

### Esercizio 3: flusso di lavoro multi-ambiente (25 minuti)
**Obiettivo**: Padroneggiare la gestione degli ambienti e le strategie di distribuzione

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

**Criteri di successo:**
- [ ] Sono stati creati due ambienti con configurazioni diverse
- [ ] Entrambi gli ambienti sono stati distribuiti correttamente
- [ ] È possibile passare da un ambiente all'altro usando `azd env select`
- [ ] Le variabili d'ambiente differiscono tra gli ambienti
- [ ] Entrambi gli ambienti sono stati puliti correttamente

## 📊 I tuoi progressi

**Tempo impiegato**: ~60-90 minuti  
**Competenze acquisite**:
- ✅ Inizializzazione di progetti basata su modelli
- ✅ Provisioning delle risorse Azure
- ✅ Flussi di lavoro di distribuzione delle applicazioni
- ✅ Gestione degli ambienti
- ✅ Gestione della configurazione
- ✅ Pulizia delle risorse e gestione dei costi

**Prossimo livello**: Sei pronto per la [Guida alla configurazione](../chapter-03-configuration/configuration.md) per imparare modelli di configurazione avanzati!

## Risoluzione dei problemi comuni

### Errori di autenticazione
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Errori di distribuzione
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Conflitti nei nomi delle risorse
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Porta/Problemi di rete
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Passaggi successivi

Ora che hai completato il tuo primo progetto, esplora questi argomenti avanzati:

### 1. Personalizza l'infrastruttura
- [Infrastruttura come codice](../chapter-04-infrastructure/provisioning.md)
- [Aggiungi l'infrastruttura del database](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Configura CI/CD
- [Guida alla distribuzione](../chapter-04-infrastructure/deployment-guide.md) - Flussi di lavoro CI/CD completi
- [Documentazione di Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Configurazione delle pipeline

### 3. Procedure consigliate per la produzione
- [Guida alla distribuzione](../chapter-04-infrastructure/deployment-guide.md) - Sicurezza, prestazioni e monitoraggio

### 4. Esplora altri modelli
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

## Risorse aggiuntive

### Materiali di apprendimento
- [Documentazione di Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centro architetture Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Framework Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Community e supporto
- [Azure Developer CLI su GitHub](https://github.com/Azure/azure-dev)
- [Community degli sviluppatori Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Modelli ed esempi
- [Galleria ufficiale dei modelli](https://azure.github.io/awesome-azd/)
- [Contributi della community ai modelli](https://github.com/Azure/awesome-azd)
- [Codice sorgente del modello Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Congratulazioni per aver completato il tuo primo progetto azd!** Ora sei pronto a creare e distribuire con sicurezza applicazioni straordinarie in Azure.

---

**Navigazione del capitolo:**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../../README.md)
- **📖 Capitolo corrente**: Capitolo 1 - Fondamenti e avvio rapido
- **⬅️ Precedente**: [Installazione e configurazione](installation.md)
- **➡️ Successivo**: [Usa la tua app](bring-your-own-app.md)
- **🚀 Capitolo successivo**: [Capitolo 2: sviluppo basato sull'IA](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->