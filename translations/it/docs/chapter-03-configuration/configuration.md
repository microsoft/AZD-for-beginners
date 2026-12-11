# Guida alla configurazione

**Navigazione del capitolo:**
- **📚 Pagina iniziale del corso**: [AZD For Beginners](../../README.md)
- **📖 Capitolo corrente**: Capitolo 3 - Configurazione e autenticazione
- **⬅️ Precedente**: [Il tuo primo progetto](../chapter-01-foundation/first-project.md)
- **➡️ Successivo**: [Guida alla distribuzione](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Capitolo successivo**: [Capitolo 4: Infrastruttura come codice](../chapter-04-infrastructure/deployment-guide.md)

## Introduzione

> Verificato rispetto a `azd 1.37.2` (novembre 2026). I comandi Bash presuppongono un progetto azd inizializzato. Se non viene indicato esplicitamente che si tratta di un file completo, gli snippet YAML/e Bicep sono frammenti da integrare nei file di progetto corrispondenti, non progetti autonomi eseguibili.

Questa guida completa tratta tutti gli aspetti della configurazione di Azure Developer CLI per ottimizzare i flussi di lavoro di sviluppo e distribuzione. Imparerai a conoscere la gerarchia di configurazione, la gestione degli ambienti, i metodi di autenticazione e i modelli di configurazione avanzati che consentono distribuzioni Azure efficienti e sicure.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:
- Padroneggiare la gerarchia di configurazione di azd e comprendere la priorità delle impostazioni
- Configurare efficacemente le impostazioni globali e specifiche del progetto
- Gestire più ambienti con configurazioni diverse
- Implementare modelli sicuri di autenticazione e autorizzazione
- Comprendere i modelli di configurazione avanzati per gli scenari complessi

## Risultati di apprendimento

Al termine di questa lezione sarai in grado di:
- Configurare azd per ottimizzare i flussi di lavoro di sviluppo
- Configurare e gestire più ambienti di distribuzione
- Implementare procedure di gestione sicura della configurazione
- Risolvere i problemi relativi alla configurazione
- Personalizzare il comportamento di azd in base ai requisiti specifici dell'organizzazione

Questa guida completa tratta tutti gli aspetti della configurazione di Azure Developer CLI per ottimizzare i flussi di lavoro di sviluppo e distribuzione.

## Comprendere gli agenti IA in un progetto azd

Se non hai familiarità con gli agenti IA, ecco un modo semplice per pensarli nell'ambito di azd.

### Che cos'è un agente?

Un agente è un software in grado di ricevere una richiesta, ragionarci e agire, spesso chiamando un modello di IA, cercando dati o invocando altri servizi. In un progetto azd, un agente è semplicemente un altro **servizio** insieme al frontend web o al backend API.

### Come si inseriscono gli agenti nella struttura di un progetto azd

Un progetto azd è composto da tre livelli: **infrastruttura**, **codice**, e **configurazione**. Gli agenti si integrano in questi livelli come qualsiasi altro servizio:

| Livello | Funzione per un'app tradizionale | Funzione per un agente |
|-------|-------------------------------------|---------------------------|
| **Infrastruttura** (`infra/`) | Effettua il provisioning di un'app Web e di un database | Effettua il provisioning di un endpoint di modello IA, di un indice di ricerca o di un host per agenti |
| **Codice** (`src/`) | Contiene il codice sorgente del frontend e dell'API | Contiene la logica dell'agente e le definizioni dei prompt |
| **Configurazione** (`azure.yaml`) | Elenca i servizi e le rispettive destinazioni di hosting | Elenca l'agente come servizio, indicando il relativo codice e host |

### Il ruolo di `azure.yaml`

Per ora non è necessario memorizzare la sintassi. In linea di principio, `azure.yaml` è il file in cui indichi ad azd: *"Questi sono i servizi che compongono la mia applicazione e qui si trova il loro codice."*

Quando il progetto include un agente IA, `azure.yaml` elenca semplicemente l'agente come uno dei servizi. azd sa quindi di dover effettuare il provisioning dell'infrastruttura appropriata (come un endpoint Microsoft Foundry Models o una Container App per ospitare l'agente) e distribuire il codice dell'agente, proprio come farebbe per un'app Web o un'API.

Questo significa che non c'è nulla di fondamentalmente nuovo da imparare. Se capisci come azd gestisce un servizio Web, hai già capito come gestisce un agente.

## Gerarchia di configurazione

azd dispone di superfici di configurazione distinte, non di un unico livello di sovrapposizione universale:
- **Preferenze utente globali**: `~/.azd/config.json`, gestite da `azd config`.
- **Definizione del progetto**: `azure.yaml` specifica i servizi, l'infrastruttura e gli hook.
- **Selezione dell'ambiente locale**: `.azure/config.json`.
- **Valori specifici per ambiente**: `.azure/<name>/.env`, gestiti da `azd env`; le impostazioni aggiuntive si trovano nell'elemento `config.json`.
- **Flag e variabili di processo**: sovrascrivono solo le impostazioni supportate da uno specifico comando/provider.

Un `azd env set` valore arbitrario non diventa automaticamente un parametro dell'infrastruttura né un'impostazione dell'applicazione distribuita. Fai riferimento esplicito al valore nel file dei parametri, nella configurazione del servizio supportata o in un hook.

## Configurazione globale

### Impostare i valori predefiniti globali
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### Impostazioni globali comuni
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ Configurazione del progetto

### Struttura di azure.yaml
Il file `azure.yaml` è il cuore del tuo progetto azd:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

Questo è un **esempio di definizione del progetto**, non uno starter fornito. Crea le directory sorgente, gli script degli hook e gli script dei pacchetti a cui si fa riferimento, oltre ai corrispondenti `infra/main.bicep`/`main.parameters.json` prima di eseguirlo. I database appartengono all'infrastruttura; `postgres` non è un host di servizi integrato. I parametri dell'infrastruttura vanno nel file dei parametri del provider, non in `infra.parameters`.

### Opzioni di configurazione dei servizi

#### Tipi di host
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### Hook di compilazione specifici per linguaggio

I seguenti frammenti di servizio illustrano gli hook; integrali con il file reale `project` e `host`. `buildCommand` e `startCommand` non sono proprietà generiche dei servizi azd. Configura l'avvio nell'applicazione, nel Dockerfile o nell'infrastruttura dell'host.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 Gestione degli ambienti

### Creazione degli ambienti
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Configurazione degli ambienti
I valori principali dell'ambiente sono archiviati in `.azure/<env-name>/.env`, inclusi `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`e `AZURE_LOCATION`. Usa `azd env config get/set` per le impostazioni JSON aggiuntive dell'ambiente. Il seguente JSON rappresenta uno **stato concettuale dell'applicazione**, non uno schema di configurazione di azd; non copiarlo nei file di azd:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### Variabili d'ambiente

**Solo a scopo dimostrativo, in testo semplice.** I normali valori `azd env set` vengono scritti in `.azure/<name>/.env` e possono essere visualizzati dai comandi di lettura. Non usare la chiave API di esempio come credenziale reale. Per i segreti, usa `azd env set-secret` e un collegamento esplicito in fase di esecuzione.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### Modelli di ambiente
Crea un file **non segreto e gestito manualmente** `.env.example` nella radice del progetto per una configurazione coerente. azd non carica automaticamente un file chiamato `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### Condividere gli ambienti con un team

Quando più persone lavorano a un progetto, occorre concordare **cosa includere nel repository e cosa mantenere in locale**. azd conserva ogni ambiente in una cartella `.azure/` e non tutto il suo contenuto dovrebbe essere sottoposto a commit.

**Contenuto di `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Cosa aggiungere a gitignore.** La configurazione predefinita di `.gitignore` esclude già `.azure/`. Lasciala così: i file `.env` possono contenere segreti e gli ID delle risorse sono specifici di chi ne ha effettuato il provisioning. Ogni membro del team crea il proprio ambiente **personale** in locale:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Passare da un ambiente all'altro.** Uno sviluppatore che gestisce più ambienti seleziona quello attivo prima di eseguire i comandi:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Fornire al team valori predefiniti non segreti.** Esegui il commit di `.env.example` al di fuori della directory `.azure/` ignorata. I nuovi membri del team lo copiano in un file locale ignorato, inseriscono i valori e lo importano esplicitamente con `azd env set --file <local-file>`. Non importare mai segnaposto vuoti sopra un ambiente funzionante.

**Ambienti in CI/CD.** Le pipeline non leggono la cartella `.azure/` locale. Fornisci invece i valori dell'ambiente come variabili della pipeline/e segreti, e azd li legge dall'ambiente del processo:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Regola pratica:** Il codice dell'infrastruttura (`infra/`, `azure.yaml`) è condiviso in Git; lo stato e i segreti dell'ambiente *sono specifici dello sviluppatore* (`.azure/`) e di ogni pipeline. `azd pipeline config` configura automaticamente le variabili della pipeline.

## 🔐 Configurazione dell'autenticazione

### Integrazione con Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Autenticazione tramite entità servizio
Per le pipeline CI/CD:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Identità gestita
Per gli ambienti ospitati in Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Configurazione dell'infrastruttura

### Parametri Bicep
Configura i parametri dell'infrastruttura in `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Configurazione Terraform
Per i progetti Terraform, azd sostituisce i segnaposto in `infra/main.tfvars.json`. Questi nomi devono corrispondere alle variabili di input dichiarate in Terraform:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Configurazione della distribuzione

### Configurazione della compilazione
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Configurazione Docker
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
I percorsi sono relativi al progetto del servizio. Il Dockerfile deve dichiarare tutti i valori `ARG` che utilizza. Per una compilazione in più fasi, posiziona per ultimo lo stage distribuibile oppure usa un flusso di lavoro di creazione dei pacchetti personalizzato; `docker.target` non è una proprietà supportata nello schema esaminato.

## 🔧 Configurazione avanzata

### Assegnazione di nomi personalizzati alle risorse
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Definisci i nomi effettivi delle risorse in Bicep/Terraform e mantieni coerente con questa impostazione la creazione dei gruppi di risorse. Non esistono chiavi di configurazione generiche `naming.storageAccount` o `naming.keyVault` .

### Configurazione di rete
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Integra queste **voci di parametri a scopo illustrativo** in `infra/main.parameters.json` nella sezione `parameters`, quindi dichiara e usa i parametri corrispondenti in Bicep. Da sole non hanno alcun effetto.

### Configurazione del monitoraggio
Effettua il provisioning di Application Insights e Log Analytics in Bicep/Terraform e configura la telemetria dell'applicazione nell'SDK. Non esiste un blocco generico di primo livello `monitoring` in `azure.yaml` che crei queste risorse. Vedi [infrastruttura di monitoraggio](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Configurazioni specifiche per ambiente

### Ambiente di sviluppo
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Ambiente di staging
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Ambiente di produzione
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Convalida della configurazione

### Convalidare la configurazione
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Script di configurazione
Crea gli script di convalida in `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 Procedure consigliate

### 1. Usa le variabili d'ambiente
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Evita di inserire valori sensibili direttamente nel codice (configurazione illustrativa separata, non una seconda chiave `database` nello stesso file):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Organizza i file di configurazione
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. Considerazioni sul controllo della versione
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Documentazione della configurazione
Documenta la configurazione in `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 Esercitazioni pratiche

### Esercizio 1: configurazione di più ambienti (15 minuti)

**Obiettivo**: Crea e configura tre ambienti locali con valori diversi. Inizia da un progetto inizializzato; se questi nomi esistono già, usane di non utilizzati. Questi valori specifici dell'applicazione non modificano le impostazioni di runtime della telemetria/finché il modello non li utilizza.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**Criteri di completamento:**
- [ ] Tre ambienti creati correttamente
- [ ] Ogni ambiente ha una configurazione univoca
- [ ] È possibile passare da un ambiente all'altro senza errori
- [ ] `azd env list` mostra tutti e tre gli ambienti

### Esercizio 2: riferimenti ai segreti di Key Vault (10-20 minuti)

**Obiettivo**: Archivia un riferimento a Key Vault anziché il testo in chiaro. **Punto di partenza:** un ambiente inizializzato, accesso ad Azure e accesso a un Key Vault con le autorizzazioni necessarie per creare/e leggere un segreto fittizio. Le operazioni sul vault possono comportare costi.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**Criteri di completamento:**
- [ ] Il comando interattivo restituisce il vault selezionato e il riferimento al segreto
- [ ] Il file locale `.env` contiene un riferimento anziché il segreto fittizio
- [ ] È possibile spiegare che l'identità di runtime/RBAC e il relativo utilizzo devono comunque essere configurati

**Problemi comuni:** un errore 403 richiede il ruolo corretto per il piano dati del vault e il tempo necessario alla propagazione; `azd env set ... --secret` non è un comando valido. Non si deve presumere che l'output normale `get-values`/`get-value` sia oscurato. Rimuovi il riferimento di esercitazione con `azd env unset TRAINING_API_KEY`; questo non elimina il segreto dal vault, che dovrai eliminare separatamente se lo hai creato.

## Passaggi successivi

- [Il tuo primo progetto](../chapter-01-foundation/first-project.md) - Metti in pratica la configurazione
- [Guida alla distribuzione](../chapter-04-infrastructure/deployment-guide.md) - Usa la configurazione per la distribuzione
- [Provisioning delle risorse](../chapter-04-infrastructure/provisioning.md) - Configurazioni pronte per la produzione

## Riferimenti

- [Riferimento di configurazione di azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Schema di azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Variabili d'ambiente](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Navigazione del capitolo:**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../../README.md)
- **📖 Capitolo corrente**: Capitolo 3 - Configurazione e autenticazione
- **⬅️ Precedente**: [Il tuo primo progetto](../chapter-01-foundation/first-project.md)
- **➡️ Capitolo successivo**: [Capitolo 4: Infrastruttura come codice](../chapter-04-infrastructure/deployment-guide.md)
- **Lezione successiva**: [Autenticazione e sicurezza](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->