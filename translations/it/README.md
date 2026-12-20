# AZD per principianti: un percorso di apprendimento strutturato

![AZD per principianti](../../translated_images/it/azdbeginners.5527441dd9f74068.webp) 

[![Watcher di GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork di GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Stelle di GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord di Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord di Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Traduzioni automatiche (Sempre aggiornato)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabo](../ar/README.md) | [Bengalese](../bn/README.md) | [Bulgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Cinese (Semplificato)](../zh-CN/README.md) | [Cinese (Tradizionale, Hong Kong)](../zh-HK/README.md) | [Cinese (Tradizionale, Macao)](../zh-MO/README.md) | [Cinese (Tradizionale, Taiwan)](../zh-TW/README.md) | [Croato](../hr/README.md) | [Ceco](../cs/README.md) | [Danese](../da/README.md) | [Olandese](../nl/README.md) | [Estone](../et/README.md) | [Finlandese](../fi/README.md) | [Francese](../fr/README.md) | [Tedesco](../de/README.md) | [Greco](../el/README.md) | [Ebraico](../he/README.md) | [Hindi](../hi/README.md) | [Ungherese](../hu/README.md) | [Indonesiano](../id/README.md) | [Italiano](./README.md) | [Giapponese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malese](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalese](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norvegese](../no/README.md) | [Persiano (Farsi)](../fa/README.md) | [Polacco](../pl/README.md) | [Portoghese (Brasile)](../pt-BR/README.md) | [Portoghese (Portogallo)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumeno](../ro/README.md) | [Russo](../ru/README.md) | [Serbo (Cirillico)](../sr/README.md) | [Slovacco](../sk/README.md) | [Sloveno](../sl/README.md) | [Spagnolo](../es/README.md) | [Swahili](../sw/README.md) | [Svedese](../sv/README.md) | [Tagalog (Filippino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turco](../tr/README.md) | [Ucraino](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferisci clonare in locale?**
>
> Questo repository include traduzioni in oltre 50 lingue, che aumentano notevolmente le dimensioni del download. Per clonare senza le traduzioni, usa il checkout sparse:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> In questo modo avrai tutto ciò che serve per completare il corso, con un download molto più rapido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novità di azd oggi

> **Baseline di convalida degli esempi (2026-12-10):** L'ultima versione stabile del core è
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Questa versione modifica la sostituzione delle variabili d'ambiente per preservare virgolette e barre rovesciate,
> e le nuove righe nei parametri Bicep/e Terraform. Le pipeline esistenti dovrebbero essere eseguite di nuovo
> `azd pipeline config` e verificare le modifiche generate. Il nuovo supporto
> `azd infra generate` per i provider di estensioni resta in **anteprima**.
> Consulta il [record di convalida degli esempi](examples/VALIDATION.md) per sapere cosa è stato effettivamente
> verificato; una revisione della versione non dimostra che una distribuzione cloud sia riuscita.

### Cosa significano per il tuo apprendimento le verifiche degli esempi di dicembre

Inizia dai [quattro esempi di applicazioni locali](examples/README.md), che dispongono di
evidenze di verifica datate basate su Azure. Anche l'inventario retail e le chiamate di embedding
hanno superato i controlli, ma la distribuzione retail completa in più aree resta bloccata;
i suoi container sono segnaposto, non un'applicazione multi-agente funzionante.

L'immagine completa di Bookworm [del dev container](docs/chapter-01-foundation/dev-containers.md)
viene compilata. La configurazione predefinita post-creazione ha incontrato errori TLS con PyPI pubblico nella rete di convalida;
un mirror esplicito con certificati verificati ha completato la configurazione. Nei dieci repository
esterni fissati, 11 dei 20 controlli di compilazione dei componenti/sono stati completati e nove
restano bloccati. Questi risultati non certificano le distribuzioni Azure esterne.
Usa la [guida allo studio](resources/study-guide.md) per un percorso di esercitazione e il
[record di convalida](examples/VALIDATION.md) per le evidenze precise e i limiti.

> 📌 **Aggiornamento sulla disponibilità generale di Foundry (2026-11-09):** Il **`microsoft.foundry` bundle 1.0 è disponibile a livello generale**, annunciato il [5 novembre 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Usa **`azd >= 1.37.0`** e installalo con `azd ext install microsoft.foundry`. Segui il [tutorial sugli agenti ospitati](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) per la configurazione, i test locali e la distribuzione. Questo aggiornamento si basa sulle linee guida pubblicate, non su una distribuzione Azure in tempo reale; la disponibilità generale del bundle non rende generalmente disponibili tutte le funzionalità facoltative, le estensioni o gli SDK.

Azure Developer CLI supporta molti tipi di applicazione, tra cui app Web, API e agenti IA, tramite host, modelli ed estensioni supportati.

Ecco cosa significa per te:

- **Un bundle GA per lo sviluppo con Foundry.** `microsoft.foundry` installa sette estensioni principali, tra cui agents, projects e Agent Inspector. Il codice degli agenti e le impostazioni di distribuzione restano insieme in `azure.yaml`.
- **Esegui i test in locale, poi distribuisci il codice.** Usa `azd ai agent init --deploy-mode code`, `azd provision`, e `azd ai agent run` per esaminare le richieste e le risposte locali. Poi usa `azd deploy` per una compilazione remota in Foundry, senza compilare un container localmente.
- **Valuta la qualità separatamente.** Installa **`azure.ai.evaluations`** per `azd ai eval generate`, `init`, e `run start`; non è incluso nel bundle. Conserva i set di dati e le rubriche revisionati insieme al codice. Per i progetti meno recenti, segui la [guida alla migrazione per la valutazione e l'ottimizzazione](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Riutilizza la configurazione in CI/CD.** Dopo un esito positivo di `azd up`, configura una pipeline con `azd pipeline config`. Installa il bundle nel runner e conserva le impostazioni generate per l'autenticazione e l'ambiente.
- **Nozioni di base quotidiane più semplici.** Le versioni recenti hanno reso `azd init` idempotenti (e sicuri da rieseguire), hanno reso `azd auth login` automatico il chiarimento dei token obsoleti e aggiunto una semplice `azd tool` richiesta di configurazione iniziale.
- **Il flusso di lavoro principale non è cambiato.** Che tu stia distribuendo un'app todo, un microservizio o una soluzione IA multi-agente, i comandi sono gli stessi.

> **Nota per gli utenti di Aspire:** Microsoft ora si riferisce al prodotto semplicemente come **Aspire** (in precedenza ".NET Aspire"). Il supporto di Aspire in azd non è cambiato: è stato aggiornato solo il nome.

Se hai già usato azd, il supporto per l'IA è un'estensione naturale, non uno strumento separato né un percorso avanzato. Se inizi da zero, imparerai un flusso di lavoro valido per ogni esigenza.

---

## 🚀 Che cos'è Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** è uno strumento da riga di comando intuitivo per gli sviluppatori, che semplifica la distribuzione di applicazioni in Azure. Invece di creare e collegare manualmente decine di risorse Azure, puoi distribuire intere applicazioni con un solo comando.

### La magia di `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Il modello fornisce l'applicazione e la configurazione dell'infrastruttura. Per una distribuzione riuscita sono comunque necessari servizi supportati,/modelli, quote e autorizzazioni sufficienti, input corretti e la verifica dell'applicazione distribuita. `azd up` non rende automaticamente un modello sicuro, conforme o pronto per la produzione.

---

## ❓ Azure Developer CLI e Azure CLI: qual è la differenza?

È la domanda più frequente tra i principianti. Ecco la risposta semplice:

| Funzionalità | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Scopo** | Gestire singole risorse Azure | Distribuire applicazioni complete |
| **Approccio** | Incentrato sull'infrastruttura | Incentrato sulle applicazioni |
| **Esempio** | `az webapp create --name myapp...` | `azd up` |
| **Curva di apprendimento** | È necessario conoscere i servizi Azure | Basta conoscere la propria app |
| **Ideale per** | DevOps, infrastruttura | Sviluppatori, prototipazione |

### Analogia semplice

- **Azure CLI** è come avere tutti gli attrezzi per costruire una casa: martelli, seghe, chiodi. Puoi costruire qualsiasi cosa, ma devi conoscere l'edilizia.
- **Azure Developer CLI** è come assumere un'impresa edile: descrivi ciò che vuoi e si occupano loro della costruzione.

### Quando usare ciascuno

| Scenario | Usa questo |
|----------|----------|
| "Voglio distribuire rapidamente la mia app Web" | `azd up` |
| "Devo creare solo un account di archiviazione" | `az storage account create` |
| "Sto realizzando un'applicazione IA completa" | `azd init --template azure-search-openai-demo` |
| "Devo eseguire il debug di una risorsa Azure specifica" | `az resource show` |
| "Voglio distribuire nel mio ambiente di produzione configurato" | Esamina la configurazione, l'accesso, i costi e i controlli operativi prima di `azd up --environment production` |

### Funzionano insieme!

AZD e Azure CLI hanno autenticazione e configurazione separate. Usa `azd auth login` per AZD e `az login` quando un hook o un comando diagnostico richiede esplicitamente Azure CLI. Puoi usare entrambi:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Trova modelli in Awesome AZD

Non partire da zero! **Awesome AZD** è la raccolta della community di modelli pronti per la distribuzione:

| Risorsa | Descrizione |
|----------|-------------|
| 🔗 [**Galleria Awesome AZD**](https://azure.github.io/awesome-azd/) | Sfoglia oltre 200 modelli e distribuiscili con un clic |
| 🔗 [**Invia un modello**](https://github.com/Azure/awesome-azd/issues) | Contribuisci con un tuo modello alla community |
| 🔗 [**Repository GitHub**](https://github.com/Azure/awesome-azd) | Aggiungi una stella ed esplora il codice sorgente |

### Modelli IA popolari di Awesome AZD

Scegli un modello e usalo in una directory vuota dedicata; i comandi seguenti sono alternativi. L'elemento finale `.` inizializza quella directory.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Inizia in 3 passaggi

Prima di iniziare, assicurati che il computer sia pronto per il modello che vuoi distribuire:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Se un controllo obbligatorio non viene superato, risolvi il problema prima di continuare con l'avvio rapido.

### Passaggio 1: installa AZD (2 minuti)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Passaggio 2: esegui l'autenticazione per AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Se non sai quale ti serve, segui la procedura completa di configurazione in [Installazione e configurazione](docs/chapter-01-foundation/installation.md#authentication-setup).

### Passaggio 3: distribuisci la tua prima app

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Risultato atteso: HTTP 200 con `"status": "healthy"`. Un messaggio di completamento della distribuzione
da solo non dimostra che l'applicazione funzioni. Il vecchio `todo-nodejs-mongo`
modello è archiviato; per questa guida rapida usa l'esempio locale mantenuto.

### Pulizia (Non dimenticare!)

```bash
# Review the resources before confirming their removal
azd down
```

Esegui la pulizia dalla directory dell'esempio selezionato e controlla l'ambiente esatto
e il gruppo di risorse prima di confermare. Verifica la rimozione in Azure: l'invio di una richiesta
di eliminazione non equivale a un'eliminazione completata. Le risorse Foundry riutilizzate e le distribuzioni ARM per il settore retail
richiedono una propria [verifica della pulizia](examples/README.md#cleanup).
Non includere credenziali, identificatori di account privati/e dump dell'ambiente
nei commit, nelle segnalazioni e nelle pull request.

---

## 📚 Come seguire questo corso

Questo corso è pensato per un **apprendimento progressivo** : inizia dal livello che ti è più congeniale e procedi gradualmente:

| La tua esperienza | Inizia da qui |
|-----------------|------------|
| **Nuovo a Azure** | [Capitolo 1: Fondamenti](#-chapter-1-foundation--quick-start) |
| **Conosci Azure, ma non AZD** | [Capitolo 1: Fondamenti](#-chapter-1-foundation--quick-start) |
| **Vuoi distribuire app di IA** | [Capitolo 2: Sviluppo con priorità all'IA](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Vuoi fare pratica** | [🎓 Workshop interattivo](workshop/README.md) - laboratorio guidato di 3-4 ore |
| **Ti servono modelli per la produzione** | [Capitolo 8: Produzione e aziende](#-chapter-8-production--enterprise-patterns) |

### Configurazione rapida

1. **Crea un fork di questo repository**: [![Fork di GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clonalo**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Chiedi aiuto**: [Community Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Preferisci clonare in locale?**

> Questo repository include oltre 50 traduzioni linguistiche, che aumentano notevolmente le dimensioni del download. Per clonare senza le traduzioni, usa il checkout sparse:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> In questo modo avrai tutto ciò che serve per completare il corso, con un download molto più rapido.


## Panoramica del corso

Padroneggia Azure Developer CLI (azd) attraverso capitoli strutturati per un apprendimento progressivo. **Particolare attenzione alla distribuzione di applicazioni IA con l'integrazione di Microsoft Foundry.**

### Perché questo corso è essenziale per gli sviluppatori moderni

Gli sviluppatori che distribuiscono carichi di lavoro di IA hanno spesso bisogno di indicazioni su:
- Architetture di IA complesse con più servizi
- Procedure consigliate per la distribuzione di IA in produzione  
- Integrazione e configurazione dei servizi di IA di Azure
- Ottimizzazione dei costi per i carichi di lavoro di IA
- Risoluzione dei problemi specifici della distribuzione di IA

### Obiettivi di apprendimento

Completando questo corso strutturato, potrai:
- **Padroneggiare i fondamenti di AZD**: Concetti fondamentali, installazione e configurazione
- **Distribuire applicazioni di IA**: Usare AZD con i servizi Microsoft Foundry
- **Implementare l'infrastruttura come codice**: Gestire le risorse di Azure con modelli Bicep
- **Risolvere i problemi di distribuzione**: Risolvere i problemi comuni ed eseguire il debug
- **Ottimizzare per la produzione**: Sicurezza, scalabilità, monitoraggio e gestione dei costi
- **Creare soluzioni multi-agente**: Distribuire architetture di IA complesse

## Prima di iniziare: account, accesso e presupposti

Prima di iniziare il capitolo 1, assicurati di aver predisposto quanto segue. I passaggi di installazione più avanti in questa guida presuppongono che questi requisiti di base siano già soddisfatti.

- **Una sottoscrizione di Azure**: Puoi usare una sottoscrizione esistente di lavoro o un tuo account, oppure creare una [versione di prova gratuita](https://aka.ms/azurefreetrial) per iniziare.
- **Autorizzazione a creare risorse di Azure**: Per la maggior parte degli esercizi, dovresti avere almeno l'accesso **Collaboratore** alla sottoscrizione o al gruppo di risorse di destinazione. Alcuni capitoli presuppongono inoltre che tu possa creare gruppi di risorse, identità gestite e assegnazioni RBAC.
- [**Un account GitHub**](https://github.com): è utile per creare un fork del repository, tenere traccia delle tue modifiche e usare GitHub Codespaces per il workshop.
- **Prerequisiti per l'ambiente di esecuzione dei modelli**: Alcuni modelli richiedono strumenti locali come Node.js, Python, Java o Docker. Esegui il validatore di configurazione prima di iniziare, così potrai individuare per tempo gli strumenti mancanti.
- **Conoscenze di base del terminale**: Non devi essere un esperto, ma dovresti avere dimestichezza nell'eseguire comandi come `git clone`, `azd auth login`e `azd up`.

> **Uso di una sottoscrizione aziendale?**
> Se l'ambiente Azure è gestito da un amministratore, verifica in anticipo di poter distribuire risorse nella sottoscrizione o nel gruppo di risorse che intendi usare. In caso contrario, chiedi una sottoscrizione sandbox o l'accesso Collaboratore prima di iniziare.

> **Nuovo ad Azure?**
> Inizia con una tua sottoscrizione di prova o con pagamento a consumo di Azure su https://aka.ms/azurefreetrial per completare gli esercizi dall'inizio alla fine senza attendere approvazioni a livello di tenant.

## 🗺️ Mappa del corso: navigazione rapida per capitolo

Ogni capitolo ha un README dedicato con obiettivi di apprendimento, guide rapide ed esercizi:

| Capitolo | Argomento | Lezioni | Durata | Complessità |
|---------|-------|---------|----------|------------|
| **[Cap. 1: Fondamenti](docs/chapter-01-foundation/README.md)** | Introduzione | [Concetti di base di AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Installazione](docs/chapter-01-foundation/installation.md) &#124; [Primo progetto](docs/chapter-01-foundation/first-project.md) | 30-45 min | ⭐ |
| **[Cap. 2: Sviluppo IA](docs/chapter-02-ai-development/README.md)** | App con priorità all'IA | [Integrazione con Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenti IA](docs/chapter-02-ai-development/agents.md) &#124; [Distribuzione di modelli](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 ore | ⭐⭐ |
| **[Cap. 3: Configurazione](docs/chapter-03-configuration/README.md)** | Autenticazione e sicurezza | [Configurazione](docs/chapter-03-configuration/configuration.md) &#124; [Autenticazione e sicurezza](docs/chapter-03-configuration/authsecurity.md) | 45-60 min | ⭐⭐ |
| **[Cap. 4: Infrastruttura](docs/chapter-04-infrastructure/README.md)** | IaC e distribuzione | [Guida alla distribuzione](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Provisioning](docs/chapter-04-infrastructure/provisioning.md) | 1-1,5 ore | ⭐⭐⭐ |
| **[Cap. 5: Multi-agente](docs/chapter-05-multi-agent/README.md)** | Soluzioni con agenti IA | [Scenario retail](examples/retail-scenario.md) &#124; [Modelli di coordinamento](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 ore | ⭐⭐⭐⭐ |
| **[Cap. 6: Pre-distribuzione](docs/chapter-06-pre-deployment/README.md)** | Pianificazione e convalida | [Controlli preliminari](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Pianificazione della capacità](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Selezione SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 ora | ⭐⭐ |
| **[Cap. 7: Risoluzione dei problemi](docs/chapter-07-troubleshooting/README.md)** | Debug e correzione | [Problemi comuni](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Debug](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemi di IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1,5 ore | ⭐⭐ |
| **[Cap. 8: Produzione](docs/chapter-08-production/README.md)** | Modelli aziendali | [Procedure di produzione](docs/chapter-08-production/production-ai-practices.md) | 2-3 ore | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Laboratorio pratico | [Introduzione](workshop/docs/instructions/0-Introduction.md) &#124; [Selezione](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Convalida](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Scomposizione](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configurazione](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Personalizzazione](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Rimozione](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Conclusione](workshop/docs/instructions/7-Wrap-up.md) | 3-4 ore | ⭐⭐ |

**Durata totale del corso:** ~10-14 ore | **Progressione delle competenze:** Principiante → pronto per la produzione

---

## 📚 Capitoli di apprendimento

*Scegli il tuo percorso di apprendimento in base al livello di esperienza e agli obiettivi*

### 🚀 Capitolo 1: Fondamenti e guida rapida
**Prerequisiti**: Sottoscrizione Azure, conoscenze di base della riga di comando  
**Durata**: 30-45 minuti  
**Complessità**: ⭐

#### Cosa imparerai
- Comprendere i fondamenti di Azure Developer CLI
- Installare AZD sulla tua piattaforma
- Completare la tua prima distribuzione

#### Risorse di apprendimento
- **🎯 Inizia da qui**: [Che cos'è Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoria**: [Concetti di base di AZD](docs/chapter-01-foundation/azd-basics.md) - Concetti e terminologia fondamentali
- **⚙️ Configurazione**: [Installazione e configurazione](docs/chapter-01-foundation/installation.md) - Guide specifiche per piattaforma
- **🛠️ Esperienza pratica**: [Il tuo primo progetto](docs/chapter-01-foundation/first-project.md) - Esercitazione dettagliata
- **📋 Riferimento rapido**: [Promemoria dei comandi](resources/cheat-sheet.md)

#### Esercizi pratici
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Risultato del capitolo**: Distribuire correttamente una semplice applicazione web in Azure usando AZD

**✅ Verifica del successo:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tempo richiesto:** 30-45 minuti  
**📈 Livello di competenza al termine:** È in grado di distribuire applicazioni di base in autonomia

---

### 🤖 Capitolo 2: Sviluppo con priorità all'IA (Consigliato agli sviluppatori di IA)
**Prerequisiti**: Capitolo 1 completato  
**Durata**: 1-2 ore  
**Complessità**: ⭐⭐

#### Cosa imparerai
- Integrazione di Microsoft Foundry con AZD
- Distribuzione di applicazioni basate sull'IA
- Comprensione delle configurazioni dei servizi di IA

#### Risorse di apprendimento
- **🎯 Inizia da qui**: [Integrazione di Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenti IA**: [Guida agli agenti IA](docs/chapter-02-ai-development/agents.md) - Distribuire agenti intelligenti con AZD
- **📖 Modelli**: [Distribuzione di modelli di IA](docs/chapter-02-ai-development/ai-model-deployment.md) - Distribuire e gestire modelli di IA
- **🛠️ Workshop**: [Laboratorio workshop sull'IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Preparare le tue soluzioni di IA per AZD
- **🎥 Guida interattiva**: [Materiali del workshop](workshop/README.md) - Apprendimento nel browser con MkDocs * Ambiente DevContainer
- **📋 Modelli**: [Modelli Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Esempi**: [Esempi di distribuzione AZD](examples/README.md)

#### Esercizi pratici
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Risultato del capitolo**: Distribuire e configurare un'applicazione di chat basata sull'IA con funzionalità RAG

**✅ Verifica del successo:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Tempo richiesto:** 1-2 ore  
**📈 Livello di competenza al termine:** È in grado di distribuire applicazioni di IA per l'apprendimento e individuare ulteriori requisiti di preparazione alla produzione
**💰 Consapevolezza dei costi:** Comprendere i costi di sviluppo per $80-150/mesi, i costi di produzione per $300-3500/mesi

#### 💰 Considerazioni sui costi per le distribuzioni di IA

**Ambiente di sviluppo (Stima $80-150/al mese):**
- Modelli Microsoft Foundry (Pagamento a consumo): $0-50/al mese (in base all'utilizzo dei token)
- Ricerca IA (Livello Basic): $75/al mese
- Container Apps (A consumo): $0-20/al mese
- Archiviazione (Standard): $1-5/al mese

**Ambiente di produzione (Stima $300-3,500+/al mese):**
- Modelli Microsoft Foundry (PTU per prestazioni costanti): $3,000+/al mese OPPURE pagamento a consumo con volumi elevati
- Ricerca IA (Livello Standard): $250/al mese
- Container Apps (Dedicato): $50-100/al mese
- Application Insights: $5-50/al mese
- Archiviazione (Premium): $10-50/al mese

**💡 Suggerimenti per ottimizzare i costi:**
- Controlla i prezzi dell'inferenza dei modelli e i crediti specifici del tuo account; Azure OpenAI non include un'indennità gratuita universale di 50.000 token al mese
- Esegui `azd down` per eliminare le risorse quando non servono più, dopo aver verificato l'ambiente selezionato
- Inizia con la fatturazione a consumo e passa a PTU solo per la produzione
- Usa `azd provision --preview` per esaminare l'infrastruttura pianificata, quindi calcola il prezzo delle risorse risultanti con il Calcolatore prezzi di Azure
- Abilita la scalabilità automatica: paghi solo l'utilizzo effettivo

**Monitoraggio dei costi:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Capitolo 3: Configurazione e autenticazione
**Prerequisiti**: Capitolo 1 completato  
**Durata**: 45-60 minuti  
**Complessità**: ⭐⭐

#### Cosa imparerai
- Configurazione e gestione dell'ambiente
- Best practice per autenticazione e sicurezza
- Denominazione e organizzazione delle risorse

#### Risorse di apprendimento
- **📖 Configurazione**: [Guida alla configurazione](docs/chapter-03-configuration/configuration.md) - Configurazione dell'ambiente
- **🔐 Sicurezza**: [Modelli di autenticazione e identità gestita](docs/chapter-03-configuration/authsecurity.md) - Modelli di autenticazione
- **📝 Esempi**: [Esempio di app database](examples/database-app/README.md) - Esempi di database AZD

#### Esercizi pratici
- Configurare più ambienti (sviluppo, staging, produzione)
- Configurare l'autenticazione con identità gestita
- Implementare configurazioni specifiche per ambiente

**💡 Risultato del capitolo**: Gestire più ambienti con autenticazione e sicurezza adeguate

---

### 🏗️ Capitolo 4: Infrastruttura come codice e distribuzione
**Prerequisiti**: Capitoli 1-3 completati  
**Durata**: 1-1,5 ore  
**Complessità**: ⭐⭐⭐

#### Cosa imparerai
- Modelli di distribuzione avanzati
- Infrastruttura come codice con Bicep
- Strategie di provisioning delle risorse

#### Risorse di apprendimento
- **📖 Distribuzione**: [Guida alla distribuzione](docs/chapter-04-infrastructure/deployment-guide.md) - Flussi di lavoro completi
- **🏗️ Provisioning**: [Provisioning delle risorse](docs/chapter-04-infrastructure/provisioning.md) - Gestione delle risorse di Azure
- **📝 Esempi**: [Esempio di app Container](../../examples/container-app) - Distribuzioni containerizzate

#### Esercizi pratici
- Creare modelli Bicep personalizzati
- Distribuire applicazioni con più servizi
- Implementare strategie di distribuzione blue-green

**💡 Risultato del capitolo**: Distribuire applicazioni complesse con più servizi usando modelli di infrastruttura personalizzati

---

### 🎯 Capitolo 5: Soluzioni IA multi-agente (Avanzato)
**Prerequisiti**: Capitoli 1-2 completati  
**Durata**: 2-3 ore  
**Complessità**: ⭐⭐⭐⭐

#### Cosa imparerai
- Modelli di architettura multi-agente
- Orchestrazione e coordinamento degli agenti
- Distribuzioni IA pronte per la produzione

#### Risorse di apprendimento
- **🤖 Progetto in evidenza**: [Soluzione retail multi-agente](examples/retail-scenario.md) - Schema architetturale, non un'applicazione completa
- **🛠️ Modelli ARM**: [Pacchetto di modelli ARM](../../examples/retail-multiagent-arm-template) - Struttura di base dell'infrastruttura; esamina i prerequisiti e i componenti applicativi mancanti
- **📖 Architettura**: [Modelli di coordinamento multi-agente](docs/chapter-06-pre-deployment/coordination-patterns.md) - Modelli

#### Esercizi pratici
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Risultato del capitolo**: Comprendere la progettazione multi-agente e individuare le attività di implementazione, convalida e gestione necessarie oltre alla struttura di base dell'infrastruttura

---

### 🔍 Capitolo 6: Convalida e pianificazione pre-distribuzione
**Prerequisiti**: Capitolo 4 completato  
**Durata**: 1 ora  
**Complessità**: ⭐⭐

#### Cosa imparerai
- Pianificazione della capacità e convalida delle risorse
- Strategie di selezione degli SKU
- Controlli preliminari e automazione

#### Risorse di apprendimento
- **📊 Pianificazione**: [Pianificazione della capacità](docs/chapter-06-pre-deployment/capacity-planning.md) - Convalida delle risorse
- **💰 Selezione**: [Selezione degli SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Scelte convenienti
- **✅ Convalida**: [Controlli preliminari](docs/chapter-06-pre-deployment/preflight-checks.md) - Script automatizzati

#### Esercizi pratici
- Eseguire script di convalida della capacità
- Ottimizzare la selezione degli SKU per contenere i costi
- Implementare controlli pre-distribuzione automatizzati

**💡 Risultato del capitolo**: Convalidare e ottimizzare le distribuzioni prima dell'esecuzione

---

### 🚨 Capitolo 7: Risoluzione dei problemi e debug
**Prerequisiti**: Completato un capitolo sulla distribuzione  
**Durata**: 1-1,5 ore  
**Complessità**: ⭐⭐

#### Cosa imparerai
- Approcci sistematici al debug
- Problemi comuni e soluzioni
- Risoluzione dei problemi specifici dell'IA

#### Risorse di apprendimento
- **🔧 Problemi comuni**: [Problemi comuni](docs/chapter-07-troubleshooting/common-issues.md) - Domande frequenti e soluzioni
- **🕵️ Debug**: [Guida al debug](docs/chapter-07-troubleshooting/debugging.md) - Strategie passo passo
- **🤖 Problemi di IA**: [Risoluzione dei problemi specifici dell'IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemi dei servizi IA

#### Esercizi pratici
- Diagnosticare gli errori di distribuzione
- Risolvere i problemi di autenticazione
- Eseguire il debug della connettività dei servizi IA

**💡 Risultato del capitolo**: Diagnosticare e risolvere autonomamente i problemi di distribuzione più comuni

---

### 🏢 Capitolo 8: Modelli per produzione ed Enterprise
**Prerequisiti**: Capitoli 1-4 completati  
**Durata**: 2-3 ore  
**Complessità**: ⭐⭐⭐⭐

#### Cosa imparerai
- Strategie di distribuzione in produzione
- Modelli di sicurezza Enterprise
- Monitoraggio e ottimizzazione dei costi

#### Risorse di apprendimento
- **🏭 Produzione**: [Best practice per l'IA in produzione](docs/chapter-08-production/production-ai-practices.md) - Modelli Enterprise
- **📝 Esempi**: [Esempio di microservizi](../../examples/microservices) - Architetture complesse
- **📊 Monitoraggio**: [Integrazione con Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitoraggio

#### Esercizi pratici
- Implementare modelli di sicurezza Enterprise
- Configurare un monitoraggio completo
- Distribuire in produzione con una governance adeguata

**💡 Risultato del capitolo**: Distribuire applicazioni pronte per l'uso Enterprise con funzionalità complete per la produzione

---

## 🎓 Panoramica del workshop: esperienza pratica di apprendimento

> **⚠️ STATO DEL WORKSHOP: sviluppo in corso**  
> I materiali del workshop sono attualmente in fase di sviluppo e perfezionamento. I moduli principali sono funzionanti, ma alcune sezioni avanzate sono incomplete. Stiamo lavorando attivamente per completare tutti i contenuti. [Segui l'avanzamento →](workshop/README.md)

### Materiali interattivi del workshop
**Apprendimento pratico completo con strumenti basati su browser ed esercizi guidati**

I materiali del nostro workshop offrono un'esperienza di apprendimento strutturata e interattiva, complementare al programma didattico basato sui capitoli qui sopra. Il workshop è progettato sia per l'apprendimento autonomo sia per le sessioni guidate da un istruttore.

#### 🛠️ Funzionalità del workshop
- **Interfaccia basata su browser**: Workshop completo basato su MkDocs con ricerca, copia e temi
- **Integrazione con GitHub Codespaces**: Configurazione dell'ambiente di sviluppo con un solo clic
- **Percorso di apprendimento strutturato**: Esercizi guidati in 8 moduli (3-4 ore in totale)
- **Metodologia progressiva**: Introduzione → Selezione → Convalida → Analisi della struttura → Configurazione → Personalizzazione → Rimozione → Riepilogo
- **Ambiente DevContainer interattivo**: Strumenti e dipendenze preconfigurati

#### 📚 Struttura dei moduli del workshop
Il workshop segue una **metodologia progressiva in 8 moduli** che ti guida dalla scoperta alla padronanza della distribuzione:

| Modulo | Argomento | Attività | Durata |
|--------|-------|----------------|----------|
| **0. Introduzione** | Panoramica del workshop | Comprendere gli obiettivi di apprendimento, i prerequisiti e la struttura del workshop | 15 min |
| **1. Selezione** | Individuazione dei modelli | Esplorare i modelli AZD e scegliere il modello IA più adatto al proprio scenario | 20 min |
| **2. Convalida** | Distribuzione e verifica | Distribuire il modello con `azd up` e verificare il corretto funzionamento dell'infrastruttura | 30 min |
| **3. Analisi della struttura** | Comprendere la struttura | Usare GitHub Copilot per esplorare l'architettura del modello, i file Bicep e l'organizzazione del codice | 30 min |
| **4. Configurazione** | Approfondimento su azure.yaml | Padroneggiare la `azure.yaml` configurazione, gli hook del ciclo di vita e le variabili d'ambiente | 30 min |
| **5. Personalizzazione** | Personalizzalo | Abilitare AI Search, il tracing e la valutazione e personalizzare lo scenario | 45 min |
| **6. Rimozione** | Pulizia | Eseguire in sicurezza il deprovisioning delle risorse con `azd down --purge` | 15 min |
| **7. Riepilogo** | Passaggi successivi | Rivedere i risultati raggiunti e i concetti chiave, quindi proseguire il percorso di apprendimento | 15 min |

**Flusso del workshop:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Inizia a usare il workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Risultati di apprendimento del workshop
Al termine del workshop, i partecipanti saranno in grado di:
- **Distribuire applicazioni IA in produzione**: Usare AZD con i servizi Microsoft Foundry
- **Padroneggiare le architetture multi-agente**: Implementare soluzioni con agenti IA coordinati
- **Applicare le best practice di sicurezza**: Configurare l'autenticazione e il controllo degli accessi
- **Ottimizzare per la scalabilità**: Progettare distribuzioni convenienti e performanti
- **Risolvere i problemi delle distribuzioni**: Risolvere autonomamente i problemi più comuni

#### 📖 Risorse del workshop
- **🎥 Guida interattiva**: [Materiali del workshop](workshop/README.md) - Ambiente di apprendimento basato su browser
- **📋 Istruzioni modulo per modulo**:
  - [0. Introduzione](workshop/docs/instructions/0-Introduction.md) - Panoramica e obiettivi del workshop
  - [1. Selezione](workshop/docs/instructions/1-Select-AI-Template.md) - Trovare e selezionare modelli IA
  - [2. Convalida](workshop/docs/instructions/2-Validate-AI-Template.md) - Distribuire e verificare i modelli
  - [3. Analisi della struttura](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Esplorare l'architettura dei modelli
  - [4. Configurazione](workshop/docs/instructions/4-Configure-AI-Template.md) - Padroneggiare azure.yaml
  - [5. Personalizzazione](workshop/docs/instructions/5-Customize-AI-Template.md) - Personalizzare in base al proprio scenario
  - [6. Rimozione](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Rimuovere le risorse
  - [7. Riepilogo](workshop/docs/instructions/7-Wrap-up.md) - Riepilogo e passaggi successivi
- **🛠️ Laboratorio del workshop IA**: [Laboratorio del workshop IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Esercizi incentrati sull'IA
- **💡 Avvio rapido**: [Guida alla configurazione del workshop](workshop/README.md#browser-based-guide) - Configurazione dell'ambiente

**Ideale per**: Formazione aziendale, corsi universitari, apprendimento autonomo e bootcamp per sviluppatori.

---

## 📖 Approfondimento: funzionalità di AZD

Oltre alle funzionalità di base, AZD offre potenti funzionalità per le distribuzioni in produzione:

- **Distribuzioni basate su modelli** - Usa modelli predefiniti per i modelli applicativi più comuni
- **Infrastruttura come codice** - Gestisci le risorse di Azure con Bicep o Terraform  
- **Flussi di lavoro integrati** - Esegui senza interruzioni il provisioning, la distribuzione e il monitoraggio delle applicazioni
- **Pensato per gli sviluppatori** - Ottimizzato per la produttività e l'esperienza degli sviluppatori

### **AZD + Microsoft Foundry: la soluzione ideale per le distribuzioni IA**

**Perché scegliere AZD per le soluzioni IA?** AZD affronta le principali sfide che gli sviluppatori IA devono affrontare:

- **Modelli pronti per l'IA** - Modelli preconfigurati per Microsoft Foundry Models, Azure AI Services e carichi di lavoro di ML
- **Distribuzioni IA sicure** - Modelli di sicurezza integrati per i servizi IA, le chiavi API e gli endpoint dei modelli  
- **Modelli IA per la produzione** - Best practice per distribuzioni di applicazioni IA scalabili e convenienti
- **Flussi di lavoro IA end-to-end** - Dallo sviluppo dei modelli alla distribuzione in produzione con un monitoraggio adeguato
- **Ottimizzazione dei costi** - Strategie intelligenti di allocazione delle risorse e scalabilità per i carichi di lavoro IA
- **Integrazione con Microsoft Foundry** - Connessione semplice al catalogo dei modelli e agli endpoint di Microsoft Foundry

---

## 🎯 Raccolta di modelli ed esempi

### In evidenza: modelli Microsoft Foundry
**Inizia da qui se stai distribuendo applicazioni IA!**

> **Nota:** Questi modelli illustrano diversi scenari di IA. Alcuni provengono da Azure Samples esterni, altri sono implementazioni locali.

| Modello | Capitolo | Complessità | Servizi | Tipo |
|----------|---------|------------|----------|------|
| [**Inizia a usare la chat IA**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Capitolo 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Esterno |
| [**Inizia a usare gli agenti IA**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capitolo 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Esterno |
| [**Demo di Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capitolo 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (predefinito) + Storage | Esterno |
| [**Guida introduttiva all'app di chat OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capitolo 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Esterno |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capitolo 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Esterno |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Capitolo 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Esterno |
| [**Soluzione retail multi-agente**](examples/retail-scenario.md) | Capitolo 5 | ⭐⭐⭐⭐ | Architettura proposta e struttura di base dell'infrastruttura; è necessaria l'implementazione dell'applicazione | **Schema architetturale locale** |

### In evidenza: scenari di apprendimento completi
**Modelli didattici associati ai capitoli; verifica lo stato di ciascun progetto upstream**

I `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, e `contoso-chat` repository sono stati **archiviati**
al momento della verifica, il 10 dicembre 2026. I collegamenti riportati di seguito sono riferimenti storici,
non consigli per distribuzioni supportate. Usa le
[applicazioni locali](examples/README.md) oppure un modello attivo di cui
hai verificato i prerequisiti. Qui nessun modello esterno è certificato come pronto per la produzione.

| Modello | Capitolo di apprendimento | Complessità | Apprendimento chiave |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capitolo 2 | ⭐ | Modelli di base per la distribuzione dell'IA |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capitolo 2 | ⭐⭐ | Implementazione RAG con Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capitolo 2 | ⭐⭐ | Chat basata su agenti e test di valutazione specifici dell'esempio |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capitolo 5 | ⭐⭐⭐ | Framework per agenti e chiamate di funzione |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Capitolo 8 | ⭐⭐⭐ | Orchestrazione dell'IA aziendale |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Capitolo 5 | ⭐⭐⭐⭐ | Architettura multi-agente con agenti Customer e Inventory |

### Tipo di esempi per apprendimento

> **📌 Esempi locali ed esterni:**  
> **Esempi locali** (in questo repository) = Consulta il README dell'esempio per verificare lo stato dell'implementazione e i prerequisiti
> **Esempi esterni** (Azure Samples) = Clona dai repository collegati

#### Esempi locali (Pronto all'uso)
- [**Soluzione multi-agente per il commercio al dettaglio**](examples/retail-scenario.md) - Progetto di architettura con struttura di base dell'infrastruttura ARM
  - Ruoli proposti per gli agenti Customer e Inventory
  - Il monitoraggio, la valutazione e il codice dell'applicazione devono essere implementati e verificati
  - Il solo provisioning delle risorse non crea un'applicazione retail funzionante

#### Esempi locali - Applicazioni container (Capitoli 2-5)
**Esempi completi di distribuzione di container in questo repository:**
- [**Esempi di Container App**](examples/container-app/README.md) - Guida completa alle distribuzioni containerizzate
  - [API Flask semplice](../../examples/container-app/simple-flask-api) - API REST di base con riduzione a zero delle istanze
  - [Architettura a microservizi](../../examples/container-app/microservices) - Esempio didattico con due servizi; per la produzione sono necessari ulteriori interventi di rafforzamento
  - Modelli di distribuzione rapida, per la produzione e avanzata
  - Indicazioni su monitoraggio, sicurezza e ottimizzazione dei costi

#### Esempi esterni - Applicazioni semplici (Capitoli 1-2)
**Riferimenti storici ed esempio attivo di container (verifica lo stato prima dell'uso):**
- [Applicazione Web semplice - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Modelli di distribuzione di base
- [Sito Web statico - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Distribuzione di contenuti statici
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Distribuzione di API REST

#### Esempi esterni - Integrazione di database (Capitoli 3-4)  
- [Applicazione database - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Modelli di connettività al database
- [Funzioni + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Flusso di lavoro serverless per i dati

#### Esempi esterni - Modelli avanzati (Capitoli 4-8)
- [Microservizi Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architetture con più servizi
- [Processi Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Elaborazione in background  
- [Pipeline ML aziendale](https://github.com/Azure/mlops-v2) - Modelli di riferimento MLOps; non è un modello AZD pronto all'uso

### Raccolte di modelli esterni
- [**Raccolta ufficiale di modelli AZD**](https://azure.github.io/awesome-azd/) - Raccolta selezionata di modelli ufficiali e della community
- [**Modelli Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Documentazione dei modelli Microsoft Learn
- [**Directory degli esempi**](examples/README.md) - Esempi didattici locali con spiegazioni dettagliate

---

## 📚 Risorse di apprendimento e riferimenti

### Riferimenti rapidi
- [**Promemoria dei comandi**](resources/cheat-sheet.md) - Comandi azd essenziali organizzati per capitolo
- [**Glossario**](resources/glossary.md) - Terminologia di Azure e azd  
- [**Domande frequenti**](resources/faq.md) - Domande comuni organizzate per capitolo del corso
- [**Guida allo studio**](resources/study-guide.md) - Esercizi pratici completi

### Laboratori pratici
- [**Laboratorio pratico sull'IA**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Rendi le tue soluzioni di IA distribuibili con AZD (2-3 ore)
- [**Laboratorio interattivo**](workshop/README.md) - Esercizi guidati in 8 moduli con MkDocs e GitHub Codespaces
  - Segue: Introduzione → Selezione → Convalida → Decostruzione → Configurazione → Personalizzazione → Rimozione → Conclusione

### Risorse di apprendimento esterne
- [Documentazione di Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centro di architettura di Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Calcolatore dei prezzi di Azure](https://azure.microsoft.com/pricing/calculator/)
- [Stato di Azure](https://status.azure.com/)

### Competenze per agenti IA per il tuo editor
- [**Competenze Microsoft Azure su skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 competenze aperte per agenti relative ad Azure AI, Foundry, distribuzione, diagnostica, ottimizzazione dei costi e altro. Installale in GitHub Copilot, Cursor, Claude Code o qualsiasi agente supportato:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Guida rapida alla risoluzione dei problemi

**Problemi comuni per i principianti e soluzioni immediate:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" o "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" o "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" non riesce a completare l'operazione</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" o "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" o conflitti di denominazione</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ La distribuzione del modello richiede troppo tempo</strong></summary>

**Tempi di attesa normali:**
- Applicazione Web semplice: 5-10 minuti
- App con database: 10-15 minuti
- Applicazioni IA: 15-25 minuti (Il provisioning di OpenAI è lento)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" o "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Impossibile trovare l'URL dell'applicazione distribuita</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Risorse complete per la risoluzione dei problemi

- **Guida ai problemi comuni:** [Soluzioni dettagliate](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemi specifici dell'IA:** [Risoluzione dei problemi relativi all'IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Guida al debug:** [Debug dettagliato passo dopo passo](docs/chapter-07-troubleshooting/debugging.md)
- **Chiedi aiuto:** [Discord di Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Completamento del corso e certificazione

### Monitoraggio dei progressi
Tieni traccia dei progressi di apprendimento per ciascun capitolo:

- [ ] **Capitolo 1**: Fondamenti e avvio rapido ✅
- [ ] **Capitolo 2**: Sviluppo incentrato sull'IA ✅  
- [ ] **Capitolo 3**: Configurazione e autenticazione ✅
- [ ] **Capitolo 4**: Infrastruttura come codice e distribuzione ✅
- [ ] **Capitolo 5**: Soluzioni IA multi-agente ✅
- [ ] **Capitolo 6**: Convalida e pianificazione prima della distribuzione ✅
- [ ] **Capitolo 7**: Risoluzione dei problemi e debug ✅
- [ ] **Capitolo 8**: Modelli per la produzione e le aziende ✅

### Verifica dell'apprendimento
Dopo aver completato ogni capitolo, verifica le tue conoscenze:
1. **Esercizio pratico**: Completa la distribuzione pratica del capitolo
2. **Verifica delle conoscenze**: Consulta la sezione delle domande frequenti del capitolo
3. **Discussione con la community**: Condividi la tua esperienza su Azure Discord
4. **Capitolo successivo**: Passa al livello di complessità successivo

### Vantaggi del completamento del corso
Completando tutti i capitoli, avrai:
- **Esperienza di produzione**: Distribuito applicazioni IA reali in Azure
- **Competenze professionali**: Capacità di distribuzione pronte per le aziende  
- **Riconoscimento della community**: Membro attivo della community di sviluppatori Azure
- **Avanzamento di carriera**: Competenze AZD e di distribuzione dell'IA molto richieste

---

## 🤝 Community e supporto

### Richiedi aiuto e supporto
- **Problemi tecnici**: [Segnala bug e richiedi funzionalità](https://github.com/microsoft/azd-for-beginners/issues)
- **Domande sull'apprendimento**: [Community Microsoft Azure Discord](https://discord.gg/microsoft-azure) e [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Assistenza specifica sull'IA**: Unisciti a [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentazione**: [Documentazione ufficiale di Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Approfondimenti della community di Microsoft Foundry Discord

**Argomenti discussi dalla community:**
- Distribuzioni multi-servizio, gestione delle credenziali e preparazione alla produzione
- Modelli specifici per l'IA, guide alla risoluzione dei problemi e procedure consigliate

**Unisciti alla community per:**
- Condividere le tue esperienze con AZD + IA e ricevere aiuto
- Accedere alle anteprime delle nuove funzionalità dei modelli IA
- Contribuire alle procedure consigliate per la distribuzione dell'IA
- Influenzare lo sviluppo delle future funzionalità IA + AZD

### Contribuire al corso
I contributi sono benvenuti! Leggi la nostra [Guida ai contributi](CONTRIBUTING.md) per maggiori dettagli su:
- **Miglioramenti dei contenuti**: Migliora i capitoli e gli esempi esistenti
- **Nuovi esempi**: Aggiungi scenari e modelli del mondo reale  
- **Traduzione**: Aiuta a mantenere il supporto multilingue
- **Segnalazioni di bug**: Migliora l'accuratezza e la chiarezza
- **Standard della community**: Rispetta le nostre linee guida inclusive per la community

---

## 📄 Informazioni sul corso

### Licenza
Questo progetto è distribuito con licenza MIT: consulta il file [LICENSE](../../LICENSE) per i dettagli.

### Risorse di apprendimento Microsoft correlate

Il nostro team realizza altri corsi di apprendimento completi:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j per principianti](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js per principianti](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain per principianti](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD per principianti](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI per principianti](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP per principianti](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti IA per principianti](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie sull'IA generativa
[![IA generativa per principianti](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Apprendimento di base
[![ML per principianti](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science per principianti](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA per principianti](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersecurity per principianti](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Sviluppo Web per principianti](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT per principianti](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Sviluppo XR per principianti](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie Copilot
[![Programmazione in coppia con Copilot per l'IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot per C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Avventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigazione del corso

**🚀 Pronto a iniziare a imparare?**

**Principianti**: Inizia da [Capitolo 1: Fondamenti e avvio rapido](#-chapter-1-foundation--quick-start)  
**Sviluppatori di IA**: Vai a [Sviluppo basato sull'IA](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Sviluppatori esperti**: Inizia da [Capitolo 3: Configurazione e autenticazione](#️-chapter-3-configuration--authentication)

**Prossimi passi**: [Inizia il Capitolo 1 - Nozioni di base su AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->