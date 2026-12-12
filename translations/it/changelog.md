# Registro delle modifiche - AZD For Beginners

## Introduzione

Questo registro documenta tutte le modifiche, gli aggiornamenti e i miglioramenti più importanti al repository AZD For Beginners. Seguiamo i principi del versionamento semantico e manteniamo questo registro per aiutare gli utenti a comprendere le differenze tra le varie versioni.

## Obiettivi di apprendimento

Consultando questo registro delle modifiche potrai:
- Restare aggiornato sulle nuove funzionalità e sui contenuti aggiunti
- Comprendere i miglioramenti apportati alla documentazione esistente
- Seguire le correzioni di bug e le revisioni per garantirne l'accuratezza
- Seguire nel tempo l'evoluzione dei materiali didattici

## Risultati dell'apprendimento

Dopo aver consultato le voci del registro delle modifiche, sarai in grado di:
- Individuare i nuovi contenuti e le risorse disponibili per l'apprendimento
- Comprendere quali sezioni sono state aggiornate o migliorate
- Pianificare il tuo percorso di apprendimento in base ai materiali più aggiornati
- Fornire commenti e suggerimenti per miglioramenti futuri

## Cronologia delle versioni

### [Unreleased] - 2026-12-10

#### Modernizzazione e verifica di esempio
- Registrati azd **1.40.2**, le dipendenze correnti delle applicazioni locali e la differenza tra la versione core corrente e la versione minima del bundle Foundry.
- Modernizzate le quattro applicazioni locali e verificato il comportamento documentato supportato da Azure: CRUD con Flask, richieste di prodotto del gateway/e telemetria correlata, persistenza SQL con l'identità gestita corretta e chat senza password con cronologia delle conversazioni.
- Corretti i valori predefiniti del modello retail/di versione/e SKU e aggiunto un verificatore sintetico dell'inferenza basato su Entra, con salvaguardie per risposte completate, risposte esatte, forma degli embedding, reindirizzamenti ed errori privati. Undici regressioni retail vengono eseguite senza credenziali Azure nella CI della documentazione.
- Creata l'immagine completa delle funzionalità del dev container Bookworm e corretti i problemi relativi alle funzionalità Docker, all'installazione opzionale dei pacchetti Node e alla creazione del pacchetto Azure CLI.
- Bloccate le versioni di dieci repository esterni e documentati tutti i risultati dei 20 componenti: quattro immagini, due compilazioni di# API e cinque verifiche di compilazione dei moduli Java/completate; nove unità restano bloccate.

#### Documentazione e percorso di apprendimento
- Collegata la [registrazione di convalida di esempio](examples/VALIDATION.md) dai punti di accesso del corso e dei capitoli, mantenendo separate le revisioni storiche dei capitoli dalle verifiche dei campioni eseguite di recente.
- Aggiornati la [guida allo studio](resources/study-guide.md) e i percorsi rapidi per principianti, che ora usano l'esempio Flask mantenuto invece dei modelli todo archiviati.
- Distinte le applicazioni locali eseguibili, i segnaposto retail, le compilazioni di sorgenti esterne, l'inferenza dei modelli e le attività di preparazione alla produzione.
- Documentati cinque piani di distribuzione esterni distinti, input esclusivamente sintetici, autenticazione senza password e responsabilità esplicita della pulizia.

#### Limiti e privacy
- Il provisioning retail completo in più aree resta bloccato dalla capacità del servizio e da una restrizione di provisioning lato servizio. L'inferenza riuscita degli embedding di inventario/non certifica l'intera applicazione retail.
- La creazione predefinita del dev container ha riscontrato errori TLS del PyPI pubblico; il percorso esplicito tramite mirror con certificato verificato ha avuto esito positivo. Non sono stati testati il runtime privilegiato Docker-in-Docker né l'avvio interattivo di Codespaces.
- Le verifiche delle compilazioni esterne hanno usato sorgenti pubbliche pulite, indicando esplicitamente i trasporti alternativi dei pacchetti; non sono state usate distribuzioni cloud esterne, dati privati, chiavi API memorizzate né password.
- I record pubblici omettono gli identificatori privati di account/e risorse, i valori degli endpoint, i dump dell'ambiente, i token, gli output dei modelli e i vettori. I riferimenti archiviati e le voci più datate del registro restano documentazione storica, non raccomandazioni di distribuzione attuali.
- La pulizia retail approvata separatamente è stata completata e l'assenza del gruppo di risorse è stata verificata esplicitamente. Il gruppo Foundry dedicato alla chat è ancora presente e mantenuto; i gruppi temporanei originali e il gruppo di fallback inutilizzato non sono presenti. Non sono state inviate nuovamente richieste di eliminazione e non sono state eseguite eliminazioni di risorse non correlate né operazioni di eliminazione definitiva di elementi eliminati temporaneamente.

### [v3.25.0] - 2026-11-09

#### L'estensione Microsoft Foundry 1.0 è ora disponibile a livello generale

Il bundle `microsoft.foundry` 1.0 è **disponibile a livello generale**, come annunciato il [5 novembre 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Il corso ora insegna il flusso di lavoro GA rilasciato, non una versione futura. Inizia con AZD **1.37.0 o versioni successive** e `azd ext install microsoft.foundry`.

#### Disponibile con questo aggiornamento del corso
- Le indicazioni in inglese usano il bundle GA come percorso di installazione predefinito e illustrano le sue sette estensioni core con versionamento indipendente.
- Una [procedura guidata per gli agenti ospitati](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) illustra l'esempio upstream dell'API Responses di Python Agent Framework, uv aggiornato, Python 3.13 o versioni successive, la selezione di un progetto nuovo o esistente/il riutilizzo dei modelli e la loro revisione `azure.yaml`.
- Il flusso di lavoro dal locale al cloud include test con Agent Inspector, costi delle chiamate ai modelli supportati da Azure, compilazioni di codice remote, invocazioni distribuite, tracciamento nel cloud, anteprima della distribuzione, log e diagnostica.
- Indicazioni separate sulla valutazione spiegano come generare e rivedere set di dati/rubriche, configurare una valutazione con nome, registrare risorse ed esaminare i risultati. Le istruzioni precedenti sull'ottimizzazione della valutazione/restano documentazione storica della migrazione, non la base di riferimento della versione attuale.
- Indicazioni su CI/CD di Foundry includono l'installazione dell'estensione nel runner, la distribuzione autenticata, l'accesso alle risorse di valutazione/e un gate di qualità esplicito.
- Le indicazioni sulla pulizia distinguono i progetti Foundry creati da zero da quelli riutilizzati. Il workshop rimanda all'esercitazione GA separata senza sostituirne i test specifici per l'esempio.
- La navigazione del corso, gli obiettivi di apprendimento, i prerequisiti di configurazione, il promemoria, le FAQ e la guida allo studio riflettono il flusso di lavoro GA. Le traduzioni generate non vengono modificate manualmente.

#### Ambito della revisione
- Basato sull'annuncio GA, sulle indicazioni di Microsoft Learn collegate e sulla configurazione dell'esempio upstream. Non sono stati effettuati provisioning, distribuzioni, invocazioni di modelli o valutazioni Azure in tempo reale.
- La disponibilità GA del bundle non implica la disponibilità GA di ogni funzionalità opzionale, estensione indipendente o SDK, né certifica che gli esempi siano pronti per la produzione.

### [v3.24.0]- 2026-11-04

#### Correzioni
- Corretti la navigazione del corso in inglese, i percorsi delle pagine spostate, gli ancoraggi mancanti e i riferimenti esterni obsoleti, incluso il collegamento del capitolo 2 alla guida sull'IA per la produzione.
- Verificate le indicazioni aggiornate rispetto alle versioni pubblicate AZD 1.37.2, agents 1.0.0-beta.23 ed evaluations 1.0.0-beta.2. Documentata la procedura separata `azd ai eval` di migrazione del flusso di lavoro e della configurazione di ottimizzazione.
- Corretti i flag CLI non supportati, i confini dell'autenticazione, le indicazioni sui segreti in testo normale nelle variabili d'ambiente/gli aggiornamenti dell'infrastruttura, la configurazione dei modelli e gli esempi di ripristino distruttivo.
- Aggiornato il workshop in base all'esempio AI Agents corrente, includendo hook effettivi, input di configurazione, test di valutazione, punti di accesso per il red teaming e osservabilità.
- Corrette le affermazioni sull'implementazione degli esempi e risolti i problemi associati dell'applicazione/e della configurazione/dell'infrastruttura. Il materiale sull'architettura retail è esplicitamente distinto da un'applicazione completa e funzionante.
- Ripristinata la matrice dei linguaggi di CodeQL, selezionato Node.js 24 supportato per il dev container e modificati i validatori di configurazione affinché segnalino i comandi di versione non riusciti.

#### Aggiunti
- un verificatore offline dei collegamenti, limitato all'inglese,/test di regressione e un flusso di lavoro della documentazione che compila anche il workshop in modalità strict. Le traduzioni generate e le immagini tradotte sono escluse.

#### Ambito della convalida
- I controlli delle sorgenti, della sintassi, della configurazione, del comportamento locale e dei collegamenti di rete non dimostrano la distribuibilità su Azure in tempo reale, la disponibilità di quote, RBAC, la disponibilità regionale dei modelli, la fatturazione, la conformità alla sicurezza o la preparazione alla produzione.
- Le voci precedenti riportate di seguito sono documentazione storica, non istruzioni attuali per i comandi o le versioni.

### [v3.23.0] - 2026-07-13

#### Aggiornamento AZD 1.27.1: aggiornamento delle versioni di riferimento
**Questa versione riconvalida il corso rispetto alla `azd` `1.27.1` (versione stabile più recente di luglio 2026) e all'estensione AI agent in anteprima attuale `azure.ai.agents` `1.0.0-beta.5`, aggiornando tutti i banner «convalidato rispetto a» dopo i rilasci 1.26.0, 1.27.0 e 1.27.1.**

#### Modifiche
- **✅ Aggiornata la base di riferimento della convalida** da `azd 1.25.6` (giugno 2026) a `azd 1.27.1` (luglio 2026) nel README principale, in tutti i README dei capitoli, nella lezione sul dev container del capitolo 1 (inclusi gli esempi con versioni bloccate), nella lezione sui modelli personalizzati del capitolo 4, nella lezione sugli agenti multipli del capitolo 5 e nella documentazione del workshop
- **🤖 Aggiornata la base di riferimento del capitolo 2** da `azd 1.23.12` (marzo 2026) a `azd 1.27.1` in `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`e `microsoft-foundry-integration.md`; date delle note di convalida aggiornate al 2026-07-13
- **🧩 Aggiornata l'estensione AI agent** da `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` alla versione attuale `1.0.0-beta.5` nel README del capitolo 2 e nell'esempio di convalida del workshop `agents.md`
- **🧪 Esempio di convalida del workshop** (`azd version` output) aggiornato a `1.27.1`

#### Note sulle versioni azd pertinenti (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Supporto Go per Azure Functions con Flex Consumption, `azd config sub-filter` filtri di sottoscrizione per tenant e bundle di estensioni autonomi (`azd x pack --bundle`)e `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modellazione di progetti Azure AI Foundry/e agenti direttamente in `azure.yaml` (inizializzazione senza Bicep/senza Terraform), supporto alla distribuzione di container per App Service (`host: appservice` + `language: docker`), `-s/--source` direttamente per `azd extension` i comandi e `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag per `azd extension install`, modelli deprecati esclusi dal catalogo/richieste di quote per impostazione predefinita e diverse correzioni di bug

#### File aggiornati
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Colmare le lacune per principianti #2: creazione di modelli, dev container, Pulumi, Azure DevOps, entità servizio e altro
**Questa versione colma le lacune intermedie rimanenti evidenziate dall'analisi azd-coverage: come creare e pubblicare un modello personalizzato, ambienti dev container riproducibili e/Codespaces, il provider di infrastruttura Pulumi, una procedura dettagliata per CI/CD con Azure DevOps, autenticazione con entità servizio e indicazioni sulla selezione dell'host (AKS/Spring Apps), `azd restore`/`azd package` spiegazioni, gestione degli errori degli hook e pratiche per ambienti condivisi/in team.**

#### Aggiunte
- **🧱 Nuova lezione del capitolo 4** `docs/chapter-04-infrastructure/custom-templates.md` — creazione di un modello azd personalizzato: struttura richiesta (`azure.yaml`, `infra/`, `src/`), il `metadata.template` campo, parametrizzazione dell'infrastruttura con il token `uniqueString()` della risorsa e il tag `azd-env-name` , test in locale con `azd init --template <local-path>`, pubblicazione su GitHub e invio alla raccolta Awesome AZD
- **📦 Nuova lezione del capitolo 1** `docs/chapter-01-foundation/dev-containers.md` — ambienti azd riproducibili con Dev Containers e GitHub Codespaces: un `.devcontainer/devcontainer.json` minimale usando la funzionalità ufficiale `ghcr.io/azure/azure-dev/azd` , funzionalità specifiche per linguaggio, `docker-in-docker` per gli host container e `azd auth login --use-device-code` per l'accesso remoto
- **🧩 Pulumi con azd** sezione in `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, struttura delle cartelle Pulumi, stack associati agli ambienti azd, output obbligatori/tagging e flusso di lavoro `azd up` / `azd down` identico
- **🎯 Indicazioni sulla selezione dell'host** in `docs/chapter-04-infrastructure/provisioning.md` — un confronto adatto ai principianti tra `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`e `springapp`, con indicazioni su quando scegliere AKS o Azure Spring Apps
- **🛠Procedura dettagliata per CI/CD con Azure DevOps** in `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, connessione al servizio con federazione delle identità del workload (OIDC), l'elemento `azure-dev.yml`generato e la configurazione dei gruppi di variabili
- **🔑 Entità servizio (Modello 4)** aggiunto a `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, autenticazione `azd auth login` non interattiva con segreto client o credenziali federate/OIDC, quando usarle e come archiviare le credenziali in modo sicuro
- **🪝 Gestione degli errori degli hook** sottosezione in `docs/chapter-04-infrastructure/deployment-guide.md` — codici di uscita e `set -e`, `continueOnError`, test isolato degli hook con `azd hooks run`, shell specifiche per sistema operativo e `--debug`
- **👥 Team / ambienti condivisi** sezione in `docs/chapter-03-configuration/configuration.md` — cosa risiede in `.azure/`, cosa aggiungere a gitignore, ambienti per sviluppatore e `azd env list`/`select`e fornitura dei valori dell'ambiente nella CI/CD
- **🧰 `azd restore` e ampliato `azd package`** spiegazioni in `resources/cheat-sheet.md` — ripristinando le dipendenze e compilando un artefatto distribuibile senza eseguirne la distribuzione

#### Modificato
- **🧭 la tabella delle lezioni del Capitolo 4** aggiornata per includere la nuova lezione «Creare un modello personalizzato» (Lezione 3)
- **🧭 la tabella delle lezioni del Capitolo 1** aggiornata per includere la nuova lezione «Dev Containers e Codespaces» (Lezione 5); i piè di pagina di navigazione ora collegano `bring-your-own-app.md` e `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Completamento delle lacune per principianti: lezione pratica multi-agente, «Usa la tua app», Terraform e procedura guidata CI/CD
**Questa versione colma le lacune principali per una guida completa per principianti, aggiungendo due nuove lezioni pratiche (una procedura guidata distribuibile multi-agente e l'aggiunta di azd a un'app esistente), un'introduzione agli hook pensata per principianti, una sezione su Terraform con azd, una procedura guidata passo passo per una pipeline GitHub Actions, una spiegazione delle nuove estensioni di anteprima e una lista di controllo esplicita per verificare la distribuzione.**

#### Aggiunto
- **🤝 Nuova lezione del Capitolo 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — una procedura guidata completamente pratica e distribuibile con due agenti (orchestratore + specialisti) utilizzando un modello reale (`contoso-creative-writer`), illustrando quando usare più agenti, il `azd up` flusso di lavoro, la comprensione delle risorse distribuite, il tracciamento tra agenti, la personalizzazione e la pulizia
- **📦 Nuova lezione del Capitolo 1** `docs/chapter-01-foundation/bring-your-own-app.md` — come aggiungere azd a un progetto esistente con `azd init` («usa il codice nella directory corrente»), la comprensione di `azure.yaml` e `infra/`, `azd infra generate`, il rilevamento dell'host e la distribuzione con `azd up`
- **🌐 Terraform con azd** sezione aggiunta a `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configurazione, `.tf` struttura delle cartelle, `AZURE_*` output obbligatori e `azd-env-name` assegnazione di tag, oltre allo stesso `azd up` / `azd down` flusso di lavoro (colma la lacuna in cui veniva dichiarato il supporto a Terraform ma veniva mostrato solo Bicep)
- **⚙️ Procedura guidata passo passo per GitHub Actions** in `docs/chapter-08-production/production-ai-practices.md` — dal repository GitHub alle distribuzioni automatizzate: `azd pipeline config`, credenziali federate OIDC (nessun segreto archiviato), il file generato `azure-dev.yml`, indicazioni su segreti e variabili
- **🪝 Introduzione per principianti «Non hai mai usato gli hook?»** in `docs/chapter-04-infrastructure/deployment-guide.md` — cos'è un hook, una tabella delle fasi degli hook, un primo hook minimale e come eseguire manualmente gli hook con `azd hooks run`
- **✅ "Lista di controllo «Verifica la distribuzione»** aggiunta al passaggio 5 di `docs/chapter-01-foundation/first-project.md` — test di base, verifica dell'endpoint di integrità e criteri di successo espliciti
- **🧩 Spiegazione delle nuove estensioni di anteprima** `azure.ai.skills` e `azure.ai.connections` (cosa sono e quando usarle) in `docs/chapter-08-production/production-ai-practices.md`

#### Modificato
- **🧭 la tabella delle lezioni del Capitolo 5** corretta: `multi-agent-basics.md` ora è la Lezione 1 (l'unica lezione interamente pratica), con indicazioni chiare: la Lezione 2 si trova nel Capitolo 6 e lo scenario Retail è un progetto architetturale, non un modello eseguibile con un solo comando
- **🧭 la tabella delle lezioni del Capitolo 1** ora include la nuova lezione «Usa la tua app» (Lezione 4)
- **🔗 Piè di pagina di navigazione** aggiornati: `first-project.md` ora rimandano a `bring-your-own-app.md`

#### Corretto
- **🧱 colmata la lacuna di Terraform, dichiarato ma non presente** — il corso faceva riferimento al supporto a Terraform senza mostrarlo
- **🔀 corretti i collegamenti fuorvianti tra le sezioni del Capitolo 5** che lasciavano intendere l'esistenza di un'implementazione multi-agente completa, mentre era disponibile solo un progetto architetturale

#### File aggiornati
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nuovo)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nuovo)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Aggiornamento AZD 1.25.6, comandi per l'intero ciclo di vita degli agenti e rebranding di Aspire
**Questa versione convalida nuovamente il corso rispetto a `azd` `1.25.6` (giugno 2026) e all'estensione `azure.ai.agents` `0.1.40-preview` , amplia le indicazioni sull'IA da «creare un agente tramite scaffolding» all'intero ciclo di vita degli agenti (test → valutazione → ottimizzazione → ispezione → eliminazione), presenta le nuove estensioni di anteprima `azure.ai.skills` e `azure.ai.connections` e segnala il rebranding del prodotto da «.NET Aspire» ad «Aspire».**

#### Aggiunto
- **🔁 Copertura dell'intero ciclo di vita degli agenti** per principianti e ingegneri IA in tutta la documentazione:
  - `docs/chapter-01-foundation/azd-basics.md` — tabella del ciclo di vita (creare tramite scaffolding → testare → misurare → migliorare → ispezionare → pulire) aggiunta alla sezione Estensioni e comandi IA
  - `docs/chapter-08-production/production-ai-practices.md` — nuova sezione «Gestione del ciclo di vita degli agenti» che copre `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, e `delete --force`
  - `resources/cheat-sheet.md` — Comandi per agenti IA ampliati con `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, e `delete --force`
- **🧩 Nuove estensioni di anteprima** documentate: `azure.ai.skills` (competenze riutilizzabili per gli agenti) e `azure.ai.connections` (connessioni a Foundry) aggiunte alla tabella delle estensioni e al promemoria
- **⏱️ Indicazioni sui tempi di risposta** — `azd ai agent invoke` gli esempi ora specificano che viene stampata la latenza totale e il tempo al primo byte
- **📌 Banner della versione** nel README principale, che indirizza gli studenti a `azd version` e `azd upgrade`

#### Modificato
- **✅ La base di convalida è stata aggiornata** da `azd 1.23.12` (marzo 2026) a `azd 1.25.6` (giugno 2026) in tutti i README dei capitoli e nella documentazione del workshop
- **🤖 Nota sulle estensioni del Capitolo 2** aggiornata da `azure.ai.agents` `0.1.18-preview` a `0.1.40-preview`
- **🧪 Esempio di convalida del workshop** (`azd version` output) aggiornato per `1.25.6`
- **🧭 README «Novità di azd oggi»"** aggiornato per evidenziare il ciclo di vita completo degli agenti, le nuove estensioni IA e le recenti correzioni per migliorare l'usabilità (`azd init` idempotenza, `azd auth login` cancellazione dei token obsoleti, `azd tool` richiesta al primo avvio)
- **📖 agents.md del Capitolo 2 (Opzione 4)** ora indirizza gli studenti ai comandi del ciclo di vita successivi alla distribuzione, anziché fermarsi a `azd up`

#### Corretto
- **🏷️ Denominazione del prodotto** — aggiunta una nota sul rebranding di Aspire («.NET Aspire» ora si chiama semplicemente «Aspire»); il supporto di azd per Aspire non è cambiato
- **🔎 Convalida delle versioni disponibili** confermata tramite il feed delle versioni di Azure Developer CLI: CLI stabile `1.25.6` (2026-06-12) e `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### File aggiornati
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Chiarimenti per l'introduzione dei principianti, convalida della configurazione e pulizia finale dei comandi AZD
**Questa versione segue la verifica di convalida di AZD 1.23 con una revisione della documentazione rivolta ai principianti: chiarisce le indicazioni sull'autenticazione, dando priorità ad AZD, aggiunge script per convalidare la configurazione locale, verifica i comandi principali rispetto alla CLI AZD disponibile e rimuove gli ultimi riferimenti a comandi obsoleti nella fonte inglese al di fuori del changelog.**

#### Aggiunto
- **🧪 Script per la convalida della configurazione dei principianti** con `validate-setup.ps1` e `validate-setup.sh` per consentire agli studenti di verificare gli strumenti necessari prima di iniziare il Capitolo 1
- **✅ Passaggi iniziali per la convalida della configurazione** nel README principale e nel README del Capitolo 1, così da rilevare le dipendenze mancanti prima di `azd up`

#### Modificato
- **🔐 Indicazioni sull'autenticazione per principianti** ora considera in modo coerente `azd auth login` il percorso principale per i flussi di lavoro AZD, con `az login` indicato come facoltativo, a meno che non vengano usati direttamente comandi Azure CLI
- **📚 Percorso introduttivo del Capitolo 1** ora invita gli studenti a convalidare la configurazione locale prima di procedere con l'installazione, l'autenticazione e i primi passaggi di distribuzione
- **🛠️ Messaggi del validatore** ora distinguono chiaramente i requisiti obbligatori dagli avvisi facoltativi di Azure CLI per il percorso per principianti che usa solo AZD
- **📖 Documentazione di configurazione, risoluzione dei problemi ed esempi** ora distingue tra l'autenticazione AZD obbligatoria e l'accesso facoltativo ad Azure CLI, laddove in precedenza entrambi erano presentati senza contesto

#### Corretto
- **📋 I riferimenti ai comandi nella fonte inglese ancora presenti** aggiornati alle forme AZD attuali, inclusi `azd config show` nel promemoria e `azd monitor --overview` dove erano previste indicazioni panoramiche del portale di Azure
- **🧭 Le affermazioni per principianti nel Capitolo 1** ridimensionate per evitare di promettere eccessivamente un comportamento senza errori o di rollback garantito per tutti i modelli e le risorse di Azure
- **🔎 Convalida della CLI in tempo reale** ha confermato il supporto attuale per `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, e `azd down --force --purge`

#### File aggiornati
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Convalida AZD 1.23.12, ampliamento dell'ambiente del workshop e aggiornamento dei modelli IA
**Questa versione esegue una verifica di convalida della documentazione rispetto a `azd` `1.23.12`, aggiorna gli esempi obsoleti dei comandi AZD, aggiorna le indicazioni sui modelli IA per riflettere le impostazioni predefinite attuali e amplia le istruzioni del workshop oltre GitHub Codespaces, includendo il supporto per dev container e cloni locali.**

#### Aggiunto
- **✅ Note di convalida nei capitoli principali e nella documentazione del workshop** per esplicitare agli studenti la base AZD sottoposta a test quando usano versioni della CLI più recenti o meno recenti
- **⏱️ Indicazioni sui timeout di distribuzione** per le distribuzioni di app IA di lunga durata che usano `azd deploy --timeout 1800`
- **🔎 Passaggi per l'ispezione delle estensioni** con `azd extension show azure.ai.agents` nella documentazione dei flussi di lavoro IA
- **🌐 Indicazioni più ampie sugli ambienti del workshop** che coprono GitHub Codespaces, dev container e cloni locali con MkDocs

#### Modificato
- **📚 I README introduttivi dei capitoli** ora indicano in modo coerente la convalida rispetto a `azd 1.23.12` nelle sezioni fondamentali, di configurazione, infrastruttura, multi-agente, pre-distribuzione, risoluzione dei problemi e produzione
- **🛠️ Riferimenti ai comandi AZD** aggiornati alle forme attuali in tutta la documentazione:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` oppure `azd env get-value(s)` a seconda del contesto
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` dove è prevista una panoramica di Application Insights
- **🧪 Esempi di provisioning delle anteprime** semplificati per usare forme attualmente supportate come `azd provision --preview` e `azd provision --preview -e production`
- **🧭 Flusso del workshop** aggiornato per consentire agli studenti di completare i laboratori in Codespaces, in un dev container o in un clone locale, senza presupporre che si usi solo Codespaces
- **🔐 Indicazioni sull'autenticazione** ora preferiscono `azd auth login` per i flussi di lavoro AZD, mentre `az login` è indicato come facoltativo quando si usano direttamente comandi Azure CLI

#### Corretto
- **🪟 Comandi di installazione per Windows** uniformati alla capitalizzazione attuale dei pacchetti `winget` nella guida all'installazione
- **🐧 Indicazioni per l'installazione su Linux** corrette per evitare istruzioni non supportate relative a gestori di pacchetti specifici delle distribuzioni e rimandare invece, ove opportuno, agli asset delle versioni `azd` dei pacchetti appropriati
- **📦 Esempi di modelli AI** aggiornati rispetto alle impostazioni predefinite precedenti, come `gpt-35-turbo` e `text-embedding-ada-002` agli esempi attuali, come `gpt-4.1-mini`, `gpt-4.1`, e `text-embedding-3-large`
- **📋 Frammenti di deployment e diagnostica** corretti per usare i comandi attuali di ambiente e stato nei log, negli script e nelle procedure di risoluzione dei problemi
- **⚙️ Indicazioni per GitHub Actions** aggiornate da `Azure/setup-azd@v1.0.0` a `Azure/setup-azd@v2`
- **🤖 Consenso per/Copilot** aggiornato da `azd mcp consent` a `azd copilot consent list`

#### Migliorati
- **🧠 Indicazioni del capitolo AI** ora spiegano meglio il comportamento `azd ai` sensibile alle anteprime, l'accesso specifico per tenant, l'uso attuale delle estensioni e i consigli aggiornati per il deployment dei modelli
- **🧪 Istruzioni del workshop** ora usano esempi di versioni più realistici e indicazioni più chiare sulla configurazione dell'ambiente per i laboratori pratici
- **📈 Documentazione per produzione e risoluzione dei problemi** ora è più coerente con gli esempi attuali di monitoraggio, modelli di fallback e livelli di costo

#### File aggiornati
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Comandi AZD AI CLI, convalida dei contenuti ed espansione dei template
**Questa versione aggiunge `azd ai`, `azd extension`, e `azd mcp` la copertura dei comandi in tutti i capitoli relativi all'AI, corregge i collegamenti interrotti e il codice deprecato in agents.md, aggiorna il promemoria e rivede a fondo la sezione Example Templates con descrizioni convalidate e nuovi template Azure AI AZD.**

#### Aggiunta
- **🤖 la copertura di AZD AI CLI** in 7 file (in precedenza presente solo nel Capitolo 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nuova sezione "Extensions and AI Commands" che introduce `azd extension`, `azd ai agent init`, e `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opzione 4: `azd ai agent init` con tabella di confronto (tra l'approccio basato su template e quello basato su manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Sottosezioni "AZD Extensions for Foundry" e "Agent-First Deployment"
  - `docs/chapter-05-multi-agent/README.md` — Quick Start mostra ora entrambi i percorsi di deployment, basati su template e su manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — La sezione Deploy ora include l'opzione `azd ai agent init` —
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` Sottosezione "AZD AI Extension Commands for Diagnostics"
  - `resources/cheat-sheet.md` — Nuova sezione "AI & Extensions Commands" con `azd extension`, `azd ai agent init`, `azd mcp`, e `azd infra generate`
- **📦 Nuovi template di esempio AZD AI** in `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG .NET con Blazor WebAssembly, Semantic Kernel e supporto per chat vocale
  - **azure-search-openai-demo-java** — Chat RAG Java con Langchain4J e ACA/opzioni di deployment AKS
  - **contoso-creative-writer** — App di scrittura creativa multi-agente con Azure AI Agent Service, Bing Grounding e Prompty
  - **serverless-chat-langchainjs** — RAG serverless con Azure Functions + LangChain.js + Cosmos DB e supporto per lo sviluppo locale con Ollama
  - **chat-with-your-data-solution-accelerator** — Acceleratore RAG aziendale con portale di amministrazione, integrazione Teams e PostgreSQL/opzioni Cosmos DB
  - **azure-ai-travel-agents** — App di riferimento per l'orchestrazione MCP multi-agente con server in .NET, Python, Java e TypeScript
  - **azd-ai-starter** — Template iniziale Bicep minimale per l'infrastruttura Azure AI
  - **🔗 Collegamento alla raccolta AZD AI Awesome** — Riferimento alla raccolta [awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (oltre 80 template)

#### Corretto
- **🔗 la navigazione di agents.md**: I collegamenti Precedente/e Successivo ora corrispondono all'ordine delle lezioni del README del Capitolo 2 (Integrazione Microsoft Foundry → Agents → AI Model Deployment)
- **🔗 i collegamenti interrotti in agents.md**: `production-ai-practices.md` corretti in `../chapter-08-production/production-ai-practices.md` (3 punti)
- **📦 il codice deprecato in agents.md**: Sostituito `opencensus` con `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 l'API non valida in agents.md**: Spostato `max_tokens` da `create_agent()` a `create_run()` come `max_completion_tokens`
- **🔢 il conteggio dei token in agents.md**: Sostituita la stima approssimativa `len//4` con `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Corretti i servizi da "Cognitive Search + App Service" a "Azure AI Search + Azure Container Apps" (l'host predefinito è cambiato a ottobre 2024)
- **contoso-chat**: Descrizione aggiornata per citare Azure AI Foundry + Prompty, in linea con il titolo effettivo e lo stack tecnologico del repository

#### Rimosso
- **ai-document-processing**: Rimosso il riferimento a un template non funzionante (il repository non è accessibile pubblicamente come template AZD)

#### Migliorati
- **📝 gli esercizi di agents.md**: L'esercizio 1 ora mostra l'output previsto e il `azd monitor` passaggio; l'esercizio 2 include il codice completo di `FunctionTool` registrazione; l'esercizio 3 sostituisce le indicazioni vaghe con comandi `prepdocs.py` concreti
- **📚 le risorse di agents.md**: Collegamenti alla documentazione aggiornati alla documentazione attuale di Azure AI Agent Service e alla guida introduttiva
- **📋 la tabella Next Steps di agents.md**: Aggiunto il collegamento a AI Workshop Lab per coprire l'intero capitolo

#### File aggiornati
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Miglioramento della navigazione del corso
**Questa versione migliora la navigazione dei capitoli in README.md con una tabella rinnovata.**

#### Modificati
- **Tabella Course Map**: Arricchita con collegamenti diretti alle lezioni, stime della durata e valutazioni della complessità
- **Pulizia delle cartelle**: Rimosse le vecchie cartelle ridondanti (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **Convalida dei collegamenti**: Verificati tutti i più di 21 collegamenti interni nella tabella Course Map

### [v3.16.0] - 2026-02-05

#### Aggiornamenti dei nomi dei prodotti
**Questa versione aggiorna i riferimenti ai prodotti in base al branding attuale di Microsoft.**

#### Modificati
- **Microsoft Foundry → Microsoft Foundry**: Tutti i riferimenti aggiornati nei file non di traduzione
- **Azure AI Agent Service → Foundry Agents**: Nome del servizio aggiornato in base al branding attuale

#### File aggiornati
- `README.md` - Pagina principale del corso
- `changelog.md` - Cronologia delle versioni
- `course-outline.md` - Struttura del corso
- `docs/chapter-02-ai-development/agents.md` - Guida agli agenti AI
- `examples/README.md` - Documentazione degli esempi
- `workshop/README.md` - Pagina principale del workshop
- `workshop/docs/index.md` - Indice del workshop
- `workshop/docs/instructions/*.md` - Tutti i file di istruzioni del workshop

---

### [v3.15.0] - 2026-02-05

#### Riorganizzazione principale del repository: nomi delle cartelle basati sui capitoli
**Questa versione riorganizza la documentazione in cartelle dedicate ai capitoli per rendere più chiara la navigazione.**

#### Rinomina delle cartelle
Le vecchie cartelle sono state sostituite con cartelle numerate per capitolo:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Aggiunto: `docs/chapter-05-multi-agent/`

#### Spostamento dei file
| File | Da | A |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Tutti i file di pre-deployment | pre-deployment/ | chapter-06-pre-deployment/ |
| Tutti i file di risoluzione dei problemi | troubleshooting/ | chapter-07-troubleshooting/ |

#### Aggiunti
- **📚 File README dei capitoli**: Creato un README.md in ogni cartella dei capitoli con:
  - Obiettivi di apprendimento e durata
  - Tabella delle lezioni con descrizioni
  - Comandi di avvio rapido
  - Collegamenti agli altri capitoli

#### Modificati
- **🔗 Aggiornati tutti i collegamenti interni**: Aggiornati oltre 78 percorsi in tutti i file di documentazione
- **🗺️ README.md principale**: Course Map aggiornato con la nuova struttura dei capitoli
- **📝 examples/README.md**: Riferimenti incrociati aggiornati alle cartelle dei capitoli

#### Rimossa
- La vecchia struttura delle cartelle (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Riorganizzazione del repository: navigazione per capitoli
**Questa versione ha aggiunto i file README per la navigazione dei capitoli (sostituita dalla v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Nuova guida agli agenti AI
**Questa versione aggiunge una guida completa al deployment di agenti AI con Azure Developer CLI.**

#### Aggiunta
- **🤖 docs/microsoft-foundry/agents.md**: Guida completa che tratta:
  - Cosa sono gli agenti AI e in che modo differiscono dai chatbot
  - Tre template di agenti per iniziare rapidamente (Foundry Agents, Prompty, RAG)
  - Modelli di architettura degli agenti (agente singolo, RAG, multi-agente)
  - Configurazione e personalizzazione degli strumenti
  - Monitoraggio e tracciamento delle metriche
  - Considerazioni sui costi e ottimizzazione
  - Scenari comuni di risoluzione dei problemi
  - Tre esercizi pratici con criteri di successo

#### Struttura dei contenuti
- **Introduzione**: Concetti sugli agenti per principianti
- **Avvio rapido**: Distribuire agenti con `azd init --template get-started-with-ai-agents`
- **Modelli architetturali**: Diagrammi visivi dei modelli degli agenti
- **Configurazione**: Configurazione degli strumenti e variabili di ambiente
- **Monitoraggio**: Integrazione con Application Insights
- **Esercizi**: Apprendimento pratico progressivo (20-45 minuti ciascuno)

---

### [v3.12.0] - 2026-02-05

#### Aggiornamento dell'ambiente DevContainer
**Questa versione aggiorna la configurazione del contenitore di sviluppo con strumenti moderni e impostazioni predefinite migliori per l'esperienza di apprendimento AZD.**

#### Modificati
- **🐳 Immagine di base**: Aggiornata da `python:3.12-bullseye` a `python:3.12-bookworm` (ultima versione stabile di Debian)
- **📛 Nome del contenitore**: Rinominato da "Python 3" a "AZD for Beginners" per maggiore chiarezza

#### Aggiunte
- **🔧 Nuove funzionalità Dev Container**:
  - `azure-cli` con supporto Bicep abilitato
  - `node:20` (versione LTS per i template AZD)
  - `github-cli` per la gestione dei template
  - `docker-in-docker` per i deployment di app container

- **🔌 Inoltro delle porte**: Porte preconfigurate per gli scenari di sviluppo più comuni:
  - 8000 (Anteprima MkDocs)
  - 3000 (App Web)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 Nuove estensioni di VS Code**:
  - `ms-python.vscode-pylance` - IntelliSense Python potenziato
  - `ms-azuretools.vscode-azurefunctions` - Supporto per Azure Functions
  - `ms-azuretools.vscode-docker` - Supporto Docker
  - `ms-azuretools.vscode-bicep` - Supporto per il linguaggio Bicep
  - `ms-azure-devtools.azure-resource-groups` - Gestione delle risorse di Azure
  - `yzhang.markdown-all-in-one` - Modifica Markdown
  - `DavidAnson.vscode-markdownlint` - Linting Markdown
  - `bierner.markdown-mermaid` - Supporto per i diagrammi Mermaid
  - `redhat.vscode-yaml` - Supporto YAML (per azure.yaml)
  - `eamodio.gitlens` - Visualizzazione Git
  - `mhutchie.git-graph` - Cronologia Git

- **⚙️ Impostazioni di VS Code**: Aggiunte impostazioni predefinite per l'interprete Python, la formattazione al salvataggio e la rimozione degli spazi vuoti

- **📦 Aggiornato requirements-dev.txt**:
  - Aggiunto il plug-in di minificazione MkDocs
  - Aggiunto pre-commit per la qualità del codice
  - Aggiunti i pacchetti Azure SDK (azure-identity, azure-mgmt-resource)

#### Correzioni
- **Comando post-creazione**: Ora verifica l'installazione di AZD e Azure CLI all'avvio del container

---

### [v3.11.0] - 2026-02-05

#### Revisione del README per renderlo più accessibile ai principianti
**Questa versione migliora notevolmente README.md per renderlo più accessibile ai principianti e aggiunge risorse essenziali per gli sviluppatori di IA.**

#### Aggiunto
- **🆚 Confronto tra Azure CLI e AZD**: Spiegazione chiara di quando usare ciascuno strumento, con esempi pratici
- **🌟 Link utili ad AZD**: Link diretti alla raccolta di modelli della community e alle risorse per contribuire:
  - [Raccolta Awesome AZD](https://azure.github.io/awesome-azd/) - Oltre 200 modelli pronti per la distribuzione
  - [Invia un modello](https://github.com/Azure/awesome-azd/issues) - Contributi della community
- **🎯 Guida rapida**: Sezione introduttiva semplificata in 3 passaggi (Installazione → Accesso → Distribuzione)
- **📊 Tabella di navigazione basata sull'esperienza**: Indicazioni chiare su dove iniziare in base all'esperienza dello sviluppatore

#### Modificato
- **Struttura del README**: Riorganizzato per presentare progressivamente le informazioni: prima quelle principali
- **Sezione introduttiva**: Riscritta per spiegare «La magia di `azd up`» a chi è alle prime armi
- **Rimosso contenuto duplicato**: Eliminata la sezione duplicata sulla risoluzione dei problemi
- **Comandi per la risoluzione dei problemi**: Corretto `azd logs` riferimento, sostituendolo con uno valido `azd monitor --logs`

#### Corretto
- **🔐 Comandi di autenticazione**: Aggiunti `azd auth login` e `azd auth logout` a cheat-sheet.md
- **Riferimenti a comandi non validi**: Rimossi i rimanenti riferimenti a `azd logs` dalla sezione sulla risoluzione dei problemi del README

#### Note
- **Ambito**: Modifiche applicate al README.md principale e a/cheat-sheet.md
- **Destinatari**: Miglioramenti rivolti in particolare agli sviluppatori che si avvicinano per la prima volta ad AZD

---

### [v3.10.0] - 2026-02-05

#### Aggiornamento sulla correttezza dei comandi di Azure Developer CLI
**Questa versione corregge i comandi AZD inesistenti in tutta la documentazione, assicurando che tutti gli esempi di codice utilizzino la sintassi valida di Azure Developer CLI.**

#### Corretto
- **🔧 Rimossi i comandi AZD inesistenti**: Verifica e correzione complete dei comandi non validi:
  - `azd logs` (non esiste) → sostituito con `azd monitor --logs` o alternative di Azure CLI
  - `azd service` sottocomandi (non esistono) → sostituiti con `azd show` e Azure CLI
  - `azd infra import/export/validate` (non esistono) → rimossi o sostituiti con alternative valide
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flag (non esistono) → rimossi
  - `azd provision --what-if/--rollback` flag (non esistono) → aggiornati per utilizzare `--preview`
  - `azd config validate` (non esiste) → sostituito con `azd config list`
  - `azd info`, `azd history`, `azd metrics` (non esistono) → rimossi

- **📚 File aggiornati con le correzioni dei comandi**:
  - `resources/cheat-sheet.md`: Revisione approfondita dei riferimenti ai comandi
  - `docs/deployment/deployment-guide.md`: Corrette le strategie di rollback e distribuzione
  - `docs/troubleshooting/debugging.md`: Corrette le sezioni di analisi dei log
  - `docs/troubleshooting/common-issues.md`: Aggiornati i comandi per la risoluzione dei problemi
  - `docs/troubleshooting/ai-troubleshooting.md`: Corretta la sezione di debug di AZD
  - `docs/getting-started/azd-basics.md`: Corretti i comandi di monitoraggio
  - `docs/getting-started/first-project.md`: Aggiornati gli esempi di monitoraggio e debug
  - `docs/getting-started/installation.md`: Corretti gli esempi di aiuto e versione
  - `docs/pre-deployment/application-insights.md`: Corretti i comandi per visualizzare i log
  - `docs/pre-deployment/coordination-patterns.md`: Corretti i comandi di debug dell'agente

- **📝 Aggiornato il riferimento alla versione**: 
  - `docs/getting-started/installation.md`: Modificata la versione hardcoded `1.5.0` in una versione generica `1.x.x` con un link alle release

#### Modificato
- **Strategie di rollback**: Aggiornata la documentazione per utilizzare il rollback basato su Git (AZD non dispone di una funzionalità di rollback nativa)
- **Visualizzazione dei log**: Sostituiti i riferimenti a `azd logs` con `azd monitor --logs`, `azd monitor --live`, oltre ai comandi di Azure CLI
- **Sezione sulle prestazioni**: Rimossi i flag paralleli inesistenti/per le distribuzioni incrementali e fornite alternative valide

#### Dettagli tecnici
- **Comandi AZD validi**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Flag validi di azd monitor**: `--live`, `--logs`, `--overview`
- **Funzionalità rimosse**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Note
- **Verifica**: Comandi convalidati rispetto ad Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Completamento del workshop e aggiornamento della qualità della documentazione
**Questa versione completa i moduli interattivi del workshop, corregge tutti i link non funzionanti nella documentazione e migliora la qualità generale dei contenuti per gli sviluppatori di IA che utilizzano Microsoft AZD.**

#### Aggiunto
- **📝 CONTRIBUTING.md**: Nuovo documento con le linee guida per contribuire, contenente:
  - Istruzioni chiare per segnalare problemi e proporre modifiche
  - Standard di documentazione per i nuovi contenuti
  - Linee guida per gli esempi di codice e convenzioni per i messaggi di commit
  - Informazioni sul coinvolgimento della community

#### Completato
- **🎯 Modulo 7 del workshop (Conclusione)**: Modulo conclusivo completato con:
  - Riepilogo completo dei risultati del workshop
  - Sezione sui concetti chiave acquisiti, relativi ad AZD, ai modelli e a Microsoft Foundry
  - Consigli per proseguire il percorso di apprendimento
  - Esercizi di sfida del workshop con livelli di difficoltà
  - Link per il feedback della community e il supporto

- **📚 Modulo 3 del workshop (Analisi approfondita)**: Obiettivi di apprendimento aggiornati con:
  - Indicazioni per attivare GitHub Copilot con i server MCP
  - Comprensione della struttura delle cartelle dei modelli AZD
  - Infrastruttura come codice (Bicep) modelli organizzativi
  - Istruzioni per le esercitazioni pratiche

- **🔧 Modulo 6 del workshop (Rimozione delle risorse)**: Completato con:
  - Obiettivi relativi alla pulizia delle risorse e alla gestione dei costi
  - `azd down` utilizzo per il deprovisioning sicuro dell'infrastruttura
  - Indicazioni per il ripristino dei servizi cognitivi eliminati temporaneamente
  - Spunti di approfondimento facoltativi su GitHub Copilot e Azure Portal

#### Corretto
- **🔗 Correzioni dei link non funzionanti**: Risolti oltre 15 link interni non funzionanti nella documentazione:
  - `docs/ai-foundry/ai-model-deployment.md`: Corretti i percorsi a microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Corretti i percorsi di ai-model-deployment.md e production-ai-practices.md
  - `docs/getting-started/first-project.md`: Sostituito cicd-integration.md, inesistente, con deployment-guide.md
  - `examples/retail-scenario.md`: Corretti i percorsi alle guide FAQ e alla risoluzione dei problemi
  - `examples/container-app/microservices/README.md`: Corretti i percorsi alla home page del corso e alla guida alla distribuzione
  - `resources/faq.md` e `resources/glossary.md`: Aggiornati i riferimenti ai capitoli sull'IA
  - `course-outline.md`: Corretti i riferimenti alla guida per gli istruttori e al laboratorio del workshop sull'IA

- **📅 Banner sullo stato del workshop**: Aggiornato da «In costruzione» allo stato di workshop attivo, con data di febbraio 2026

- **🔗 Navigazione del workshop**: Corretti i link di navigazione non funzionanti in README.md del workshop, che puntavano alla cartella lab-1-azd-basics inesistente

#### Modificato
- **Presentazione del workshop**: Rimosso l'avviso «in costruzione»: il workshop è ora completo e pronto all'uso
- **Coerenza della navigazione**: Assicurata una corretta navigazione tra tutti i moduli del workshop
- **Riferimenti al percorso di apprendimento**: Aggiornati i riferimenti incrociati tra capitoli per utilizzare i percorsi microsoft-foundry corretti

#### Convalidato
- ✅ Tutti i file Markdown in inglese contengono link interni validi
- ✅ I moduli del workshop da 0 a 7 sono completi e includono gli obiettivi di apprendimento
- ✅ La navigazione tra capitoli e moduli funziona correttamente
- ✅ I contenuti sono adatti agli sviluppatori di IA che utilizzano Microsoft AZD
- ✅ In tutto il materiale sono state mantenute una struttura e un linguaggio accessibili ai principianti
- ✅ CONTRIBUTING.md fornisce indicazioni chiare a chi contribuisce alla community

#### Implementazione tecnica
- **Convalida dei link**: Uno script PowerShell automatizzato ha verificato tutti i link interni ai file .md
- **Verifica dei contenuti**: Revisione manuale della completezza del workshop e dell'adeguatezza per i principianti
- **Sistema di navigazione**: Applicati schemi di navigazione coerenti tra capitoli e moduli

#### Note
- **Ambito**: Modifiche applicate solo alla documentazione in inglese
- **Traduzioni**: Le cartelle delle traduzioni non sono state aggiornate in questa versione (la sincronizzazione automatica delle traduzioni avverrà in seguito)
- **Durata del workshop**: Il workshop completo offre ora 3-4 ore di apprendimento pratico

---

### [v3.8.0] - 2025-11-19

#### Documentazione avanzata: monitoraggio, sicurezza e schemi multi-agente
**Questa versione aggiunge lezioni complete di livello A sull'integrazione di Application Insights, gli schemi di autenticazione e il coordinamento multi-agente per le distribuzioni in produzione.**

#### Aggiunto
- **📊 Lezione sull'integrazione di Application Insights**: in `docs/pre-deployment/application-insights.md`:
  - Distribuzione incentrata su AZD con provisioning automatico
  - Modelli Bicep completi per Application Insights e Log Analytics
  - Applicazioni Python funzionanti con telemetria personalizzata (Oltre 1.200 righe)
  - IA/schemi di monitoraggio LLM (Monitoraggio dei token di Microsoft Foundry Models/tracciamento dei costi)
  - 6 diagrammi Mermaid (architettura, traccia distribuita, flusso di telemetria)
  - 3 esercitazioni pratiche (avvisi, dashboard, monitoraggio dell'IA)
  - Esempi di query Kusto e strategie di ottimizzazione dei costi
  - Flusso di metriche in tempo reale e debug in tempo reale
  - 40-50 minuti di apprendimento con schemi pronti per la produzione

- **🔐 Lezione sugli schemi di autenticazione e sicurezza**: in `docs/getting-started/authsecurity.md`:
  - 3 schemi di autenticazione (stringhe di connessione, Key Vault, identità gestita)
  - Modelli completi di infrastruttura Bicep per distribuzioni sicure
  - Codice dell'applicazione Node.js con integrazione di Azure SDK
  - 3 esercitazioni complete (abilitazione dell'identità gestita, identità assegnata dall'utente, rotazione di Key Vault)
  - Procedure consigliate per la sicurezza e configurazioni RBAC
  - Guida alla risoluzione dei problemi e analisi dei costi
  - Schemi di autenticazione senza password pronti per la produzione

- **🤖 Lezione sugli schemi di coordinamento multi-agente**: in `docs/pre-deployment/coordination-patterns.md`:
  - 5 schemi di coordinamento (sequenziale, parallelo, gerarchico, basato su eventi, consenso)
  - Implementazione completa del servizio orchestratore (Python/Flask, oltre 1.500 righe)
  - 3 implementazioni di agenti specializzati (Ricercatore, Redattore, Revisore)
  - Integrazione con Service Bus per l'accodamento dei messaggi
  - Gestione dello stato con Cosmos DB per sistemi distribuiti
  - 6 diagrammi Mermaid che mostrano le interazioni tra gli agenti
  - 3 esercitazioni avanzate (gestione dei timeout, logica di ripetizione, interruttore automatico)
  - Ripartizione dei costi ($240-565/mese) con strategie di ottimizzazione
  - Integrazione di Application Insights per il monitoraggio

#### Migliorato
- **Capitolo sulla pre-distribuzione**: Ora include schemi completi di monitoraggio e coordinamento
- **Capitolo introduttivo**: Arricchito con schemi di autenticazione professionali
- **Preparazione per la produzione**: Copertura completa, dalla sicurezza all'osservabilità
- **Programma del corso**: Aggiornato per fare riferimento alle nuove lezioni dei capitoli 3 e 6

#### Modificato
- **Progressione dell'apprendimento**: Migliore integrazione della sicurezza e del monitoraggio lungo tutto il corso
- **Qualità della documentazione**: Standard di livello A coerenti (95-97%) nelle nuove lezioni
- **Schemi per la produzione**: Copertura completa dall'inizio alla fine per le distribuzioni aziendali

#### Migliorato
- **Esperienza degli sviluppatori**: Percorso chiaro dallo sviluppo al monitoraggio in produzione
- **Standard di sicurezza**: Schemi professionali per la gestione dell'autenticazione e dei segreti
- **Osservabilità**: Integrazione completa di Application Insights con AZD
- **Carichi di lavoro IA**: Monitoraggio specializzato per Microsoft Foundry Models e i sistemi multi-agente

#### Convalidato
- ✅ Tutte le lezioni includono codice completo e funzionante (non semplici frammenti)
- ✅ Diagrammi Mermaid per l'apprendimento visivo (19 in totale nelle 3 lezioni)
- ✅ Esercitazioni pratiche con passaggi di verifica (9 in totale)
- ✅ Modelli Bicep pronti per la produzione, distribuibili tramite `azd up`
- ✅ Analisi dei costi e strategie di ottimizzazione
- ✅ Guide alla risoluzione dei problemi e procedure consigliate
- ✅ Verifiche delle conoscenze con comandi di convalida

#### Risultati della valutazione della documentazione
- **docs/pre-deployment/application-insights.md**: - Guida completa al monitoraggio
- **docs/getting-started/authsecurity.md**: - Schemi di sicurezza professionali
- **docs/pre-deployment/coordination-patterns.md**: - Architetture multi-agente avanzate
- **Nuovi contenuti complessivi**: - Standard di alta qualità costanti

#### Implementazione tecnica
- **Application Insights**: Log Analytics + telemetria personalizzata + traccia distribuita
- **Autenticazione**: Identità gestita + Key Vault + modelli RBAC
- **Multi-agente**: Service Bus + Cosmos DB + Container Apps + orchestrazione
- **Monitoraggio**: Metriche in tempo reale + query Kusto + avvisi + dashboard
- **Gestione dei costi**: Strategie di campionamento, criteri di conservazione, controlli del budget

### [v3.7.0] - 2025-11-19

#### Miglioramenti della qualità della documentazione e nuovo esempio con i modelli Microsoft Foundry
**Questa versione migliora la qualità della documentazione in tutto il repository e aggiunge un esempio completo di distribuzione dei modelli Microsoft Foundry con interfaccia di chat gpt-4.1.**

#### Aggiunto
- **🤖 Esempio di chat con i modelli Microsoft Foundry**: Distribuzione completa di gpt-4.1 con implementazione funzionante in `examples/azure-openai-chat/`:
  - Infrastruttura completa dei modelli Microsoft Foundry (Distribuzione del modello gpt-4.1)
  - Interfaccia di chat a riga di comando in Python con cronologia delle conversazioni
  - Integrazione con Key Vault per l'archiviazione sicura delle chiavi API
  - Monitoraggio dell'utilizzo dei token e stima dei costi
  - Limitazione della frequenza e gestione degli errori
  - README completo con guida alla distribuzione da 35-45 minuti
  - 11 file pronti per la produzione (Modelli Bicep, app Python, configurazione)
- **📚 Esercizi di documentazione**: Aggiunti esercizi pratici alla guida di configurazione:
  - Esercizio 1: configurazione multi-ambiente (15 minuti)
  - Esercizio 2: esercitazione sulla gestione dei segreti (10 minuti)
  - Criteri di successo chiari e passaggi di verifica
- **✅ Verifica della distribuzione**: Aggiunta una sezione di verifica alla guida alla distribuzione:
  - Procedure di controllo dello stato
  - Elenco di controllo dei criteri di successo
  - Risultati previsti per tutti i comandi di distribuzione
  - Riferimento rapido per la risoluzione dei problemi

#### Migliorato
- **esempi/README.md**: Aggiornato per raggiungere la qualità di livello A (93%):
  - Aggiunto azure-openai-chat a tutte le sezioni pertinenti
  - Aggiornato il numero degli esempi locali da 3 a 4
  - Aggiunto alla tabella degli esempi di applicazioni IA
  - Integrato nella guida rapida per utenti di livello intermedio
  - Aggiunto alla sezione Modelli Microsoft Foundry
  - Aggiornate la matrice di confronto e le sezioni di individuazione delle tecnologie
- **Qualità della documentazione**: Migliorata da B+ (87%) → A- (92%) nella cartella docs:
  - Aggiunti i risultati previsti agli esempi dei comandi essenziali
  - Inclusi passaggi di verifica per le modifiche alla configurazione
  - Migliorato l'apprendimento pratico con esercizi concreti

#### Modificato
- **Percorso di apprendimento**: Migliore integrazione degli esempi di IA per chi apprende a livello intermedio
- **Struttura della documentazione**: Esercizi più pratici con risultati chiari
- **Processo di verifica**: Aggiunti criteri di successo espliciti ai flussi di lavoro chiave

#### Migliorata
- **Esperienza degli sviluppatori**: La distribuzione dei modelli Microsoft Foundry ora richiede 35-45 minuti (rispetto ai 60-90 minuti delle alternative complesse)
- **Trasparenza dei costi**: Stime chiare dei costi ($50-200/mese) per l'esempio dei modelli Microsoft Foundry
- **Percorso di apprendimento**: Gli sviluppatori IA hanno un punto di partenza chiaro con azure-openai-chat
- **Standard della documentazione**: Risultati previsti e passaggi di verifica coerenti

#### Convalidato
- ✅ Esempio dei modelli Microsoft Foundry completamente funzionante con `azd up`
- ✅ Tutti gli 11 file di implementazione sono sintatticamente corretti
- ✅ Le istruzioni del README corrispondono all'esperienza di distribuzione effettiva
- ✅ I collegamenti della documentazione sono stati aggiornati in oltre 8 punti
- ✅ L'indice degli esempi riporta correttamente 4 esempi locali
- ✅ Nessun collegamento esterno duplicato nelle tabelle
- ✅ Tutti i riferimenti di navigazione sono corretti

#### Implementazione tecnica
- **Architettura dei modelli Microsoft Foundry**: Modello gpt-4.1 + Key Vault + Container Apps
- **Sicurezza**: Pronto per l'uso con Identità gestita, segreti in Key Vault
- **Monitoraggio**: Integrazione con Application Insights
- **Gestione dei costi**: Monitoraggio dei token e ottimizzazione dell'utilizzo
- **Distribuzione**: Un singolo `azd up` comando per la configurazione completa

### [v3.6.0] - 2025-11-19

#### Aggiornamento principale: esempi di distribuzione di Container App
**Questa versione introduce esempi completi e pronti per la produzione di distribuzione di applicazioni containerizzate mediante Azure Developer CLI (AZD), con documentazione completa e integrazione nel percorso di apprendimento.**

#### Aggiunto
- **🚀 Esempi di Container App**: Nuovi esempi locali in `examples/container-app/`:
  - [Guida completa](examples/container-app/README.md): panoramica completa delle distribuzioni containerizzate, avvio rapido, modelli di produzione e avanzati
  - [API Flask semplice](../../examples/container-app/simple-flask-api): API REST adatta ai principianti con scalabilità fino a zero, probe di integrità, monitoraggio e risoluzione dei problemi
  - [Architettura a microservizi](../../examples/container-app/microservices): distribuzione multi-servizio pronta per la produzione (API Gateway, Product, Order, User, Notification), messaggistica asincrona, Service Bus, Cosmos DB, Azure SQL, traccia distribuita, distribuzione blue-green/canary
- **Procedure consigliate**: Sicurezza, monitoraggio, ottimizzazione dei costi e CI/Guida CD per carichi di lavoro containerizzati
- **Esempi di codice**: Completi `azure.yaml`, modelli Bicep e implementazioni di servizi in più linguaggi (Python, Node.js, C#, Go)
- **Test e risoluzione dei problemi**: Scenari di test end-to-end, comandi di monitoraggio, indicazioni per la risoluzione dei problemi

#### Modificato
- **README.md**: Aggiornato per presentare e collegare i nuovi esempi di Container App in "Esempi locali - Applicazioni container"
- **esempi/README.md**: Aggiornato per mettere in evidenza gli esempi di Container App, aggiungere voci alla matrice di confronto e aggiornare i riferimenti tecnologici/riferimenti all'architettura
- **Programma del corso e guida allo studio**: Aggiornati i riferimenti ai nuovi esempi di Container App e ai modelli di distribuzione nei capitoli pertinenti

#### Convalidato
- ✅ Tutti i nuovi esempi sono distribuibili con `azd up` e seguono le procedure consigliate
- ✅ Aggiornati i collegamenti incrociati e la navigazione della documentazione
- ✅ Gli esempi coprono scenari dal livello principiante a quello avanzato, inclusi microservizi di produzione

#### Note
- **Ambito**: Solo documentazione ed esempi in inglese
- **Prossimi passaggi**: Ampliare con ulteriori modelli avanzati di container e automazione CI/CD nelle versioni future

### [v3.5.0] - 2025-11-19

#### Ridenominazione del prodotto: Microsoft Foundry
**Questa versione applica una modifica completa del nome del prodotto da "Microsoft Foundry" a "Microsoft Foundry" in tutta la documentazione in inglese, in linea con la ridenominazione ufficiale di Microsoft.**

#### Modificato
- **🔄 Aggiornamento del nome del prodotto**: Ridenominazione completa da "Microsoft Foundry" a "Microsoft Foundry"
  - Aggiornati tutti i riferimenti nella documentazione in inglese nella `docs/` cartella
  - Rinominata la cartella: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Rinominato il file: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Aggiornati in totale 23 riferimenti nei contenuti di 7 file di documentazione

- **📁 Modifiche alla struttura delle cartelle**:
  - `docs/ai-foundry/` rinominata in `docs/microsoft-foundry/`
  - Aggiornati tutti i riferimenti incrociati per riflettere la nuova struttura delle cartelle
  - Convalidati i collegamenti di navigazione in tutta la documentazione

- **📄 Ridenominazione dei file**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Aggiornati tutti i collegamenti interni per fare riferimento al nuovo nome del file

#### File aggiornati
- **Documentazione dei capitoli** (7 file):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Aggiornati 3 collegamenti di navigazione
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Aggiornati 4 riferimenti al nome del prodotto
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Già utilizzava Microsoft Foundry (dai precedenti aggiornamenti)
  - `docs/microsoft-foundry/production-ai-practices.md` - Aggiornati 3 riferimenti (panoramica, feedback della community, documentazione)
  - `docs/getting-started/azd-basics.md` - Aggiornati 4 collegamenti incrociati
  - `docs/getting-started/first-project.md` - Aggiornati 2 collegamenti di navigazione dei capitoli
  - `docs/getting-started/installation.md` - Aggiornati 2 collegamenti al capitolo successivo
  - `docs/troubleshooting/ai-troubleshooting.md` - Aggiornati 3 riferimenti (navigazione, community Discord)
  - `docs/troubleshooting/common-issues.md` - Aggiornato 1 collegamento di navigazione
  - `docs/troubleshooting/debugging.md` - Aggiornato 1 collegamento di navigazione

- **File della struttura del corso** (2 file):
  - `README.md` - Aggiornati 17 riferimenti (panoramica del corso, titoli dei capitoli, sezione dei modelli, approfondimenti della community)
  - `course-outline.md` - Aggiornati 14 riferimenti (panoramica, obiettivi di apprendimento, risorse dei capitoli)

#### Convalidato
- ✅ Nessun riferimento residuo ai percorsi della cartella "ai-foundry" nei documenti in inglese
- ✅ Nessun riferimento residuo al nome del prodotto "Microsoft Foundry" nei documenti in inglese
- ✅ Tutti i collegamenti di navigazione funzionano con la nuova struttura delle cartelle
- ✅ Ridenominazione di file e cartelle completata correttamente
- ✅ Convalidati i riferimenti incrociati tra i capitoli

#### Note
- **Ambito**: Modifiche applicate solo alla documentazione in inglese nella `docs/` cartella
- **Traduzioni**: Le cartelle delle traduzioni (`translations/`) non sono state aggiornate in questa versione
- **Workshop**: I materiali del workshop (`workshop/`) non sono stati aggiornati in questa versione
- **Esempi**: I file di esempio potrebbero ancora contenere riferimenti alla denominazione precedente (da aggiornare in una versione futura)
- **Collegamenti esterni**: Gli URL esterni e i riferimenti al repository GitHub restano invariati

#### Guida alla migrazione per i collaboratori
Se hai rami locali o documentazione che fanno riferimento alla vecchia struttura:
1. Aggiorna i riferimenti alle cartelle: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Aggiorna i riferimenti ai file: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Sostituisci il nome del prodotto: "Microsoft Foundry" → "Microsoft Foundry"
4. Verifica che tutti i collegamenti interni della documentazione funzionino ancora

---

### [v3.4.0] - 2025-10-24

#### Miglioramenti alla convalida e all'anteprima dell'infrastruttura
**Questa versione introduce un supporto completo per la nuova funzionalità di anteprima di Azure Developer CLI e migliora l'esperienza degli utenti del workshop.**

#### Aggiunto
- **🧪 Documentazione della funzionalità azd provision --preview**: Copertura completa della nuova funzionalità di anteprima dell'infrastruttura
  - Riferimento ai comandi ed esempi d'uso nel promemoria
  - Integrazione dettagliata nella guida al provisioning con casi d'uso e vantaggi
  - Integrazione dei controlli preliminari per una convalida più sicura della distribuzione
  - Aggiornamenti alla guida introduttiva con pratiche di distribuzione che mettono la sicurezza al primo posto
- **🚧 Banner sullo stato del workshop**: Banner HTML professionale che indica lo stato di sviluppo del workshop
  - Design sfumato con indicatori di costruzione per comunicare chiaramente con gli utenti
  - Indicazione dell'ora dell'ultimo aggiornamento per garantire trasparenza
  - Design adattabile ai dispositivi mobili per tutti i tipi di dispositivo

#### Migliorato
- **Sicurezza dell'infrastruttura**: Funzionalità di anteprima integrata in tutta la documentazione di distribuzione
- **Convalida prima della distribuzione**: Gli script automatizzati ora includono test di anteprima dell'infrastruttura
- **Flusso di lavoro degli sviluppatori**: Sequenze di comandi aggiornate per includere l'anteprima come procedura consigliata
- **Esperienza del workshop**: Chiarite le aspettative degli utenti sullo stato di sviluppo dei contenuti

#### Modificato
- **Procedure consigliate per la distribuzione**: Il flusso di lavoro che prevede prima l'anteprima è ora quello consigliato
- **Flusso della documentazione**: La convalida dell'infrastruttura è stata anticipata nel percorso di apprendimento
- **Presentazione del workshop**: Comunicazione professionale dello stato con una tempistica di sviluppo chiara

#### Migliorato
- **Approccio che mette la sicurezza al primo posto**: Ora è possibile convalidare le modifiche all'infrastruttura prima della distribuzione
- **Collaborazione del team**: I risultati dell'anteprima possono essere condivisi per revisione e approvazione
- **Consapevolezza dei costi**: Migliore comprensione dei costi delle risorse prima del provisioning
- **Riduzione dei rischi**: Riduzione degli errori di distribuzione grazie alla convalida anticipata

#### Implementazione tecnica
- **Integrazione in più documenti**: Funzionalità di anteprima documentata in 4 file chiave
- **Modelli di comando**: Sintassi ed esempi coerenti in tutta la documentazione
- **Integrazione delle procedure consigliate**: Anteprima inclusa nei flussi di lavoro e negli script di convalida
- **Indicatori visivi**: Chiara indicazione della nuova funzionalità per facilitarne l'individuazione

#### Infrastruttura del workshop
- **Comunicazione dello stato**: Banner HTML professionale con stile sfumato
- **Esperienza utente**: La chiarezza sullo stato dello sviluppo evita confusione
- **Presentazione professionale**: Mantiene la credibilità del repository definendo aspettative chiare
- **Trasparenza sulle tempistiche**: Indicazione dell'ultimo aggiornamento: ottobre 2025, per garantire la responsabilità

### [v3.3.0] - 2025-09-24

#### Materiali del workshop migliorati ed esperienza di apprendimento interattiva
**Questa versione introduce materiali completi per il workshop, con guide interattive basate su browser e percorsi di apprendimento strutturati.**

#### Aggiunto
- **🎥 Guida interattiva del workshop**: Esperienza del workshop basata su browser con possibilità di anteprima MkDocs
- **📝 Istruzioni strutturate per il workshop**: Percorso di apprendimento guidato in 7 passaggi, dalla scoperta alla personalizzazione
  - 0-Introduzione: panoramica e configurazione del workshop
  - 1-Selezione-del-modello-IA: individuazione e selezione del modello
  - 2-Convalida-del-modello-IA: procedure di distribuzione e convalida
  - 3-Analisi-del-modello-IA: comprensione dell'architettura del modello
  - 4-Configurazione-del-modello-IA: configurazione e personalizzazione
  - 5-Personalizzazione-del-modello-IA: modifiche e iterazioni avanzate
  - 6-Eliminazione-dell'infrastruttura: pulizia e gestione delle risorse
  - 7-Conclusione: riepilogo e passaggi successivi
- **🛠️ Strumenti del workshop**: Configurazione MkDocs con tema Material per un'esperienza di apprendimento migliorata
- **🎯 Percorso di apprendimento pratico**: Metodologia in 3 passaggi (Scoperta → Distribuzione → Personalizzazione)
- **📱 Integrazione con GitHub Codespaces**: Configurazione semplice dell'ambiente di sviluppo

#### Migliorato
- **Laboratorio del workshop sull'IA**: Ampliato con un'esperienza di apprendimento strutturata e completa di 2-3 ore
- **Documentazione del workshop**: Presentazione professionale con navigazione e supporti visivi
- **Progressione dell'apprendimento**: Guida chiara passo passo, dalla selezione del modello alla distribuzione in produzione
- **Esperienza degli sviluppatori**: Strumenti integrati per flussi di lavoro di sviluppo semplificati

#### Migliorato
- **Accessibilità**: Interfaccia basata su browser con ricerca, funzione di copia e cambio del tema
- **Apprendimento autonomo**: Struttura flessibile del workshop, adatta a diverse velocità di apprendimento
- **Applicazione pratica**: Scenari reali di distribuzione di modelli IA
- **Integrazione con la community**: Integrazione con Discord per il supporto e la collaborazione durante il workshop

#### Funzionalità del workshop
- **Ricerca integrata**: Ricerca rapida di parole chiave e lezioni
- **Copia dei blocchi di codice**: Funzionalità di copia al passaggio del mouse per tutti gli esempi di codice
- **Attivazione/disattivazione del tema**: scuro/supporto della modalità chiara per preferenze diverse
- **Risorse visive**: Screenshot e diagrammi per una comprensione più approfondita
- **Integrazione dell'assistenza**: Accesso diretto a Discord per il supporto della community

### [v3.2.0] - 2025-09-17

#### Ristrutturazione principale della navigazione e sistema di apprendimento basato su capitoli
**Questa versione introduce una struttura di apprendimento completa basata su capitoli e una navigazione migliorata in tutto il repository.**

#### Aggiunto
- **📚 Sistema di apprendimento basato su capitoli**: Ristrutturato l'intero corso in 8 capitoli progressivi
  - Capitolo 1: Fondamenti e avvio rapido (⭐ - 30-45 min)
  - Capitolo 2: Sviluppo basato sull'IA (⭐⭐ - 1-2 ore)
  - Capitolo 3: Configurazione e autenticazione (⭐⭐ - 45-60 min)
  - Capitolo 4: Infrastructure as Code e distribuzione (⭐⭐⭐ - 1-1,5 ore)
  - Capitolo 5: Soluzioni IA multi-agente (⭐⭐⭐⭐ - 2-3 ore)
  - Capitolo 6: Convalida e pianificazione pre-distribuzione (⭐⭐ - 1 ora)
  - Capitolo 7: Risoluzione dei problemi e debug (⭐⭐ - 1-1,5 ore)
  - Capitolo 8: Modelli per produzione e aziende (⭐⭐⭐⭐ - 2-3 ore)
- **📚 Sistema di navigazione completo**: Intestazioni e piè di pagina di navigazione coerenti in tutta la documentazione
- **🎯 Monitoraggio dei progressi**: Lista di controllo per il completamento del corso e sistema di verifica dell'apprendimento
- **🗺️ Guida al percorso di apprendimento**: Punti di partenza chiari per diversi livelli di esperienza e obiettivi
- **🔗 Navigazione con riferimenti incrociati**: Capitoli correlati e prerequisiti collegati chiaramente

#### Migliorato
- **Struttura del README**: Trasformato in una piattaforma di apprendimento strutturata e organizzata per capitoli
- **Navigazione della documentazione**: Ogni pagina ora include il contesto del capitolo e indicazioni sul percorso di apprendimento
- **Organizzazione dei modelli**: Esempi e modelli associati ai capitoli di apprendimento appropriati
- **Integrazione delle risorse**: Schede di consultazione, FAQ e guide allo studio collegate ai capitoli pertinenti
- **Integrazione dei workshop**: Laboratori pratici associati agli obiettivi di apprendimento di più capitoli

#### Modificato
- **Progressione dell'apprendimento**: Passaggio dalla documentazione lineare a un apprendimento flessibile basato su capitoli
- **Posizionamento della configurazione**: Guida alla configurazione riposizionata come Capitolo 3 per migliorare il flusso di apprendimento
- **Integrazione dei contenuti IA**: Migliore integrazione dei contenuti specifici sull'IA nel percorso di apprendimento
- **Contenuti sulla produzione**: Modelli avanzati riuniti nel Capitolo 8 per chi apprende in ambito aziendale

#### Migliorato
- **Esperienza utente**: Percorsi di navigazione chiari e indicatori di avanzamento dei capitoli
- **Accessibilità**: Modelli di navigazione coerenti per facilitare la fruizione del corso
- **Presentazione professionale**: Struttura del corso in stile universitario, adatta alla formazione accademica e aziendale
- **Efficienza dell'apprendimento**: Riduzione del tempo necessario per trovare i contenuti pertinenti grazie a un'organizzazione migliorata

#### Implementazione tecnica
- **Intestazioni di navigazione**: Navigazione standardizzata dei capitoli in oltre 40 file di documentazione
- **Navigazione a piè di pagina**: Indicazioni coerenti sulla progressione e indicatori di completamento dei capitoli
- **Collegamenti incrociati**: Sistema completo di collegamenti interni che mette in relazione i concetti correlati
- **Mappatura dei capitoli**: Modelli ed esempi chiaramente associati agli obiettivi di apprendimento

#### Miglioramento della guida allo studio
- **📚 Obiettivi di apprendimento completi**: Guida allo studio ristrutturata per allinearla al sistema articolato in 8 capitoli
- **🎯 Valutazione basata sui capitoli**: Ogni capitolo include obiettivi di apprendimento specifici ed esercizi pratici
- **📋 Monitoraggio dei progressi**: Programma di apprendimento settimanale con risultati misurabili e liste di controllo per il completamento
- **❓ Domande di valutazione**: Domande di verifica delle conoscenze per ogni capitolo, con risultati professionali
- **🛠️ Esercizi pratici**: Attività pratiche con scenari reali di distribuzione e risoluzione dei problemi
- **📊 Progressione delle competenze**: Passaggio chiaro dai concetti di base ai modelli aziendali, con attenzione allo sviluppo professionale
- **🎓 Percorso di certificazione**: Risultati di sviluppo professionale e sistema di riconoscimento della community
- **⏱️ Gestione delle tempistiche**: Piano di apprendimento strutturato di 10 settimane con verifica delle tappe fondamentali

### [v3.1.0] - 2025-09-17

#### Miglioramento delle soluzioni IA multi-agente
**Questa versione migliora la soluzione retail multi-agente con una denominazione più chiara degli agenti e una documentazione potenziata.**

#### Modificato
- **Terminologia multi-agente**: Sostituito "agente Cora" con "agente Customer" in tutta la soluzione retail multi-agente, per una comprensione più chiara
- **Architettura degli agenti**: Aggiornati tutta la documentazione, i modelli ARM e gli esempi di codice per utilizzare la denominazione coerente "agente Customer"
- **Esempi di configurazione**: Modernizzati i modelli di configurazione degli agenti con convenzioni di denominazione aggiornate
- **Coerenza della documentazione**: Verificato che tutti i riferimenti utilizzino nomi di agenti professionali e descrittivi

#### Migliorato
- **Pacchetto di modelli ARM**: Aggiornato retail-multiagent-arm-template con riferimenti all'agente Customer
- **Diagrammi dell'architettura**: Aggiornati i diagrammi Mermaid con la nuova denominazione degli agenti
- **Esempi di codice**: Le classi Python e gli esempi di implementazione ora utilizzano la denominazione CustomerAgent
- **Variabili d'ambiente**: Aggiornati tutti gli script di distribuzione per utilizzare le CUSTOMER_AGENT_NAME convenzioni

#### Migliorato
- **Esperienza degli sviluppatori**: Ruoli e responsabilità degli agenti più chiari nella documentazione
- **Prontezza per la produzione**: Maggiore allineamento alle convenzioni di denominazione aziendali
- **Materiali didattici**: Denominazione degli agenti più intuitiva per scopi didattici
- **Usabilità dei modelli**: Comprensione semplificata delle funzioni degli agenti e dei modelli di distribuzione

#### Dettagli tecnici
- Aggiornati i diagrammi dell'architettura Mermaid con riferimenti a CustomerAgent
- Sostituiti i nomi delle classi CoraAgent con CustomerAgent negli esempi Python
- Modificate le configurazioni JSON dei modelli ARM per utilizzare il tipo di agente "customer"
- Aggiornate le variabili d'ambiente da CORA_AGENT_* a CUSTOMER_AGENT_* pattern
- Aggiornati tutti i comandi di distribuzione e le configurazioni dei container

### [v3.0.0] - 2025-09-12

#### Modifiche principali - Focus sugli sviluppatori IA e integrazione di Microsoft Foundry
**Questa versione trasforma il repository in una risorsa completa di apprendimento incentrata sull'IA, con integrazione di Microsoft Foundry.**

#### Aggiunto
- **🤖 Percorso di apprendimento basato sull'IA**: Ristrutturazione completa con priorità per gli sviluppatori e gli ingegneri IA
- **Guida all'integrazione di Microsoft Foundry**: Documentazione completa per connettere AZD ai servizi Microsoft Foundry
- **Modelli di distribuzione dei modelli IA**: Guida dettagliata alla selezione e configurazione dei modelli e alle strategie di distribuzione in produzione
- **Laboratorio del workshop IA**: Workshop pratico di 2-3 ore per convertire applicazioni IA in soluzioni distribuibili con AZD
- **Procedure consigliate per l'IA in produzione**: Modelli pronti per l'uso aziendale per scalare, monitorare e proteggere i carichi di lavoro IA
- **Guida alla risoluzione dei problemi specifici dell'IA**: Guida completa alla risoluzione dei problemi relativi ai modelli Microsoft Foundry, ai servizi cognitivi e alla distribuzione dell'IA
- **Raccolta di modelli IA**: Raccolta in evidenza di modelli Microsoft Foundry con valutazioni della complessità
- **Materiali del workshop**: Struttura completa del workshop con laboratori pratici e materiali di riferimento

#### Migliorato
- **Struttura del README**: Incentrata sugli sviluppatori IA, con dati sull'interesse della community pari al 45% provenienti da Microsoft Foundry Discord
- **Percorsi di apprendimento**: Percorso dedicato agli sviluppatori IA, accanto ai percorsi tradizionali per studenti e ingegneri DevOps
- **Consigli sui modelli**: Modelli IA in evidenza, tra cui azure-search-openai-demo, contoso-chat e openai-chat-app-quickstart
- **Integrazione della community**: Supporto migliorato della community Discord, con canali e discussioni dedicati all'IA

#### Focus su sicurezza e produzione
- **Modelli di identità gestita**: Configurazioni di autenticazione e sicurezza specifiche per l'IA
- **Ottimizzazione dei costi**: Monitoraggio dell'utilizzo dei token e controlli del budget per i carichi di lavoro IA
- **Distribuzione multiregione**: Strategie per la distribuzione globale di applicazioni IA
- **Monitoraggio delle prestazioni**: Metriche specifiche per l'IA e integrazione di Application Insights

#### Qualità della documentazione
- **Struttura lineare del corso**: Progressione logica dai modelli per principianti a quelli avanzati di distribuzione dell'IA
- **URL convalidati**: Tutti i collegamenti esterni ai repository sono stati verificati e sono accessibili
- **Riferimenti completi**: Tutti i collegamenti interni alla documentazione sono stati convalidati e funzionano
- **Pronto per la produzione**: Modelli di distribuzione aziendale con esempi reali

### [v2.0.0] - 2025-09-09

#### Modifiche principali - Ristrutturazione del repository e miglioramento professionale
**Questa versione rappresenta una revisione significativa della struttura del repository e della presentazione dei contenuti.**

#### Aggiunto
- **Struttura di apprendimento organizzata**: Tutte le pagine della documentazione ora includono le sezioni Introduzione, Obiettivi di apprendimento e Risultati di apprendimento
- **Sistema di navigazione**: Aggiunti i collegamenti alla lezione/precedente/seguente in tutta la documentazione per guidare la progressione dell'apprendimento
- **Guida allo studio**: study-guide.md completo con obiettivi di apprendimento, esercizi pratici e materiali di valutazione
- **Presentazione professionale**: Rimossi tutti i simboli emoji per migliorare l'accessibilità e l'aspetto professionale
- **Struttura dei contenuti migliorata**: Organizzazione e flusso dei materiali didattici migliorati

#### Modificato
- **Formato della documentazione**: Standardizzata tutta la documentazione con una struttura coerente e incentrata sull'apprendimento
- **Flusso di navigazione**: Implementata una progressione logica attraverso tutti i materiali didattici
- **Presentazione dei contenuti**: Rimossi gli elementi decorativi a favore di una formattazione chiara e professionale
- **Struttura dei collegamenti**: Aggiornati tutti i collegamenti interni per supportare il nuovo sistema di navigazione

#### Migliorato
- **Accessibilità**: Rimosse le dipendenze dalle emoji per una migliore compatibilità con i lettori di schermo
- **Aspetto professionale**: Presentazione pulita, in stile accademico, adatta alla formazione aziendale
- **Esperienza di apprendimento**: Approccio strutturato con obiettivi e risultati chiari per ogni lezione
- **Organizzazione dei contenuti**: Flusso logico migliore e collegamenti più chiari tra argomenti correlati

### [v1.0.0] - 2025-09-09

#### Rilascio iniziale - Repository completo per l'apprendimento di AZD

#### Aggiunto
- **Struttura della documentazione principale**
  - Serie completa di guide introduttive
  - Documentazione completa sulla distribuzione e il provisioning
  - Risorse dettagliate per la risoluzione dei problemi e guide al debug
  - Strumenti e procedure di convalida pre-distribuzione

- **Modulo introduttivo**
  - Nozioni di base su AZD: concetti e terminologia fondamentali
  - Guida all'installazione: istruzioni di configurazione specifiche per piattaforma
  - Guida alla configurazione: configurazione dell'ambiente e autenticazione
  - Esercitazione sul primo progetto: apprendimento pratico passo dopo passo

- **Modulo di distribuzione e provisioning**
  - Guida alla distribuzione: documentazione completa del flusso di lavoro
  - Guida al provisioning: Infrastructure as Code con Bicep
  - Procedure consigliate per le distribuzioni in produzione
  - Modelli di architettura multi-servizio

- **Modulo di convalida pre-distribuzione**
  - Pianificazione della capacità: convalida della disponibilità delle risorse Azure
  - Selezione degli SKU: guida completa ai livelli dei servizi
  - Controlli preliminari: script di convalida automatizzati (PowerShell e Bash)
  - Strumenti per la stima dei costi e la pianificazione del budget

- **Modulo di risoluzione dei problemi**
  - Problemi comuni: problemi frequenti e relative soluzioni
  - Guida al debug: metodologie sistematiche per la risoluzione dei problemi
  - Tecniche e strumenti diagnostici avanzati
  - Monitoraggio e ottimizzazione delle prestazioni

- **Risorse e riferimenti**
  - Scheda di consultazione dei comandi: riferimento rapido ai comandi essenziali
  - Glossario: definizioni complete di terminologia e acronimi
  - FAQ: risposte dettagliate alle domande frequenti
  - Collegamenti a risorse esterne e contatti della community

- **Esempi e modelli**
  - Esempio di applicazione web semplice
  - Modello di distribuzione di un sito web statico
  - Configurazione di un'applicazione containerizzata
  - Modelli di integrazione dei database
  - Esempi di architetture a microservizi
  - Implementazioni di funzioni serverless

#### Funzionalità
- **Supporto multipiattaforma**: Guide all'installazione e alla configurazione per Windows, macOS e Linux
- **Diversi livelli di competenza**: Contenuti progettati per tutti, dagli studenti agli sviluppatori professionisti
- **Approccio pratico**: Esempi pratici e scenari reali
- **Copertura completa**: Dai concetti di base ai modelli aziendali avanzati
- **Approccio orientato alla sicurezza**: Procedure consigliate di sicurezza integrate in tutto il materiale
- **Ottimizzazione dei costi**: Indicazioni per distribuzioni efficienti in termini di costi e gestione delle risorse

#### Qualità della documentazione
- **Esempi di codice dettagliati**: Esempi di codice pratici e testati
- **Istruzioni dettagliate**: Indicazioni chiare e attuabili
- **Gestione completa degli errori**: Risoluzione dei problemi più comuni
- **Integrazione delle procedure consigliate**: Standard e raccomandazioni del settore
- **Compatibilità delle versioni**: Aggiornato ai più recenti servizi Azure e alle funzionalità di azd

## Miglioramenti futuri pianificati

### Versione 3.1.0 (Pianificato)
#### Espansione della piattaforma IA
- **Supporto per più modelli**: Modelli di integrazione per Hugging Face, Azure Machine Learning e modelli personalizzati
- **Framework per agenti IA**: Modelli per distribuzioni di LangChain, Semantic Kernel e AutoGen
- **Modelli RAG avanzati**: Opzioni di database vettoriali oltre Azure AI Search (Pinecone, Weaviate, ecc.)
- **Osservabilità dell'IA**: Monitoraggio avanzato delle prestazioni dei modelli, dell'utilizzo dei token e della qualità delle risposte

#### Esperienza degli sviluppatori
- **Estensione per VS Code**: Esperienza di sviluppo integrata con AZD e Microsoft Foundry
- **Integrazione di GitHub Copilot**: Generazione di modelli AZD assistita dall'IA
- **Esercitazioni interattive**: Esercizi pratici di programmazione con convalida automatizzata per scenari IA
- **Contenuti video**: Video tutorial supplementari per chi apprende visivamente, incentrati sulle distribuzioni IA

### Versione 4.0.0 (Pianificato)
#### Modelli IA aziendali
- **Framework di governance**: Governance dei modelli IA, conformità e tracciabilità degli audit
- **IA multi-tenant**: Modelli per fornire servizi a più clienti con servizi IA isolati
- **Distribuzione di IA edge**: Integrazione con Azure IoT Edge e le istanze di container
- **IA in cloud ibrido**: Modelli di distribuzione multicloud e ibrida per carichi di lavoro IA

#### Funzionalità avanzate
- **Automazione delle pipeline IA**: Integrazione di MLOps con le pipeline di Azure Machine Learning
- **Sicurezza avanzata**: Modelli zero trust, endpoint privati e protezione avanzata dalle minacce
- **Ottimizzazione delle prestazioni**: Strategie avanzate di ottimizzazione e scalabilità per applicazioni IA ad alto throughput
- **Distribuzione globale**: Modelli di distribuzione dei contenuti e caching edge per applicazioni IA

### Versione 3.0.0 (Pianificato) - Sostituito dalla versione attuale
#### Aggiunte proposte - Ora implementate in v3.0.0
- ✅ **Contenuti incentrati sull'IA**: Integrazione completa di Microsoft Foundry (Completato)
- ✅ **Esercitazioni interattive**: Laboratorio pratico del workshop IA (Completato)
- ✅ **Modulo di sicurezza avanzata**: Modelli di sicurezza specifici per l'IA (Completato)
- ✅ **Ottimizzazione delle prestazioni**: Strategie di ottimizzazione dei carichi di lavoro AI (Completato)

### Versione 2.1.0 (Pianificato) - Parzialmente implementato nella v3.0.0
#### Miglioramenti minori - alcuni completati nella versione corrente
- ✅ **Esempi aggiuntivi**: Scenari di distribuzione incentrati sull'AI (Completato)
- ✅ **FAQ estesa**: Domande specifiche sull'AI e risoluzione dei problemi (Completato)
- **Integrazione degli strumenti**: Guide avanzate all'integrazione con IDE ed editor
- ✅ **Espansione del monitoraggio**: Modelli di monitoraggio e avvisi specifici per l'AI (Completato)

#### Ancora pianificato per una versione futura
- **Documentazione ottimizzata per dispositivi mobili**: Design adattivo per l'apprendimento da dispositivi mobili
- **Accesso offline**: Pacchetti di documentazione scaricabili
- **Integrazione avanzata con IDE**: Estensione di VS Code per flussi di lavoro AZD + AI
- **Dashboard della community**: Metriche della community e monitoraggio dei contributi in tempo reale

## Contribuire al changelog

### Segnalazione delle modifiche
Quando contribuisci a questo repository, assicurati che le voci del changelog includano:

1. **Numero di versione**: Secondo il versionamento semantico (major.minor.patch)
2. **Data**: Data di rilascio o aggiornamento nel formato YYYY-MM-DD
3. **Categoria**: Aggiunto, Modificato, Deprecato, Rimosso, Corretto, Sicurezza
4. **Descrizione chiara**: Descrizione concisa delle modifiche apportate
5. **Valutazione dell'impatto**: In che modo le modifiche influiscono sugli utenti esistenti

### Categorie di modifiche

#### Aggiunto
- Nuove funzionalità, sezioni della documentazione o capacità
- Nuovi esempi, modelli o risorse didattiche
- Strumenti, script o utilità aggiuntivi

#### Modificato
- Modifiche alle funzionalità o alla documentazione esistenti
- Aggiornamenti per migliorare chiarezza o accuratezza
- Riorganizzazione dei contenuti o della struttura

#### Deprecato
- Funzionalità o approcci in via di dismissione
- Sezioni della documentazione la cui rimozione è pianificata
- Metodi per cui esistono alternative migliori

#### Rimosso
- Funzionalità, documentazione o esempi non più pertinenti
- Informazioni obsolete o approcci deprecati
- Contenuti ridondanti o accorpati

#### Corretto
- Correzioni di errori nella documentazione o nel codice
- Risoluzione di problemi o malfunzionamenti segnalati
- Miglioramenti dell'accuratezza o delle funzionalità

#### Sicurezza
- Miglioramenti o correzioni relativi alla sicurezza
- Aggiornamenti delle migliori pratiche di sicurezza
- Risoluzione di vulnerabilità di sicurezza

### Linee guida per il versionamento semantico

#### Versione principale (X.0.0)
- Modifiche incompatibili che richiedono un intervento dell'utente
- Riorganizzazione significativa dei contenuti o della struttura
- Modifiche che alterano l'approccio o la metodologia fondamentali

#### Versione secondaria (X.Y.0)
- Nuove funzionalità o aggiunte di contenuti
- Miglioramenti compatibili con le versioni precedenti
- Esempi, strumenti o risorse aggiuntivi

#### Versione patch (X.Y.Z)
- Correzioni di bug ed errori
- Miglioramenti minori ai contenuti esistenti
- Chiarimenti e piccoli miglioramenti

## Feedback e suggerimenti della community

Incoraggiamo attivamente il feedback della community per migliorare questa risorsa didattica:

### Come inviare feedback
- **Issue di GitHub**: Segnala problemi o suggerisci miglioramenti (Sono benvenute le segnalazioni specifiche sull'AI)
- **Discussioni su Discord**: Condividi idee e interagisci con la community Microsoft Foundry
- **Pull request**: Contribuisci direttamente ai miglioramenti dei contenuti, in particolare ai modelli e alle guide sull'AI
- **Discord di Microsoft Foundry**: Partecipa al #canale Azure per le discussioni su AZD + AI
- **Forum della community**: Partecipa alle discussioni più ampie per gli sviluppatori Azure

### Categorie di feedback
- **Accuratezza dei contenuti sull'AI**: Correzioni alle informazioni sull'integrazione e la distribuzione dei servizi AI
- **Esperienza di apprendimento**: Suggerimenti per migliorare il percorso formativo degli sviluppatori AI
- **Contenuti AI mancanti**: Richieste di modelli, schemi o esempi aggiuntivi sull'AI
- **Accessibilità**: Miglioramenti per esigenze di apprendimento diverse
- **Integrazione degli strumenti AI**: Suggerimenti per una migliore integrazione nei flussi di lavoro di sviluppo AI
- **Modelli AI per la produzione**: Richieste di modelli per la distribuzione di soluzioni AI aziendali

### Impegno nella risposta
- **Risposta alle issue**: Entro 48 ore per i problemi segnalati
- **Richieste di funzionalità**: Valutazione entro una settimana
- **Contributi della community**: Revisione entro una settimana
- **Problemi di sicurezza**: Priorità immediata con risposta accelerata

## Programma di manutenzione

### Aggiornamenti regolari
- **Revisioni mensili**: Accuratezza dei contenuti e convalida dei collegamenti
- **Aggiornamenti trimestrali**: Aggiunte e miglioramenti importanti ai contenuti
- **Revisioni semestrali**: Riorganizzazione e miglioramento completi
- **Rilasci annuali**: Aggiornamenti della versione principale con miglioramenti significativi

### Monitoraggio e garanzia della qualità
- **Test automatizzati**: Convalida regolare degli esempi di codice e dei collegamenti
- **Integrazione del feedback della community**: Integrazione regolare dei suggerimenti degli utenti
- **Aggiornamenti tecnologici**: Allineamento con i servizi Azure più recenti e i rilasci di azd
- **Verifiche di accessibilità**: Revisione regolare dei principi di progettazione inclusiva

## Politica di supporto delle versioni

### Supporto della versione corrente
- **Ultima versione principale**: Supporto completo con aggiornamenti regolari
- **Versione principale precedente**: Aggiornamenti di sicurezza e correzioni critiche per 12 mesi
- **Versioni precedenti**: Solo supporto della community, nessun aggiornamento ufficiale

### Guida alla migrazione
Al rilascio delle versioni principali, forniamo:
- **Guide alla migrazione**: Istruzioni dettagliate per la transizione
- **Note sulla compatibilità**: Dettagli sulle modifiche incompatibili
- **Supporto degli strumenti**: Script o utilità per agevolare la migrazione
- **Supporto della community**: Forum dedicati alle domande sulla migrazione

---

**Navigazione**
- **Lezione precedente**: [Guida allo studio](resources/study-guide.md)
- **Lezione successiva**: Torna a [README principale](README.md)

**Rimani aggiornato**: Segui questo repository per ricevere notifiche sui nuovi rilasci e sugli aggiornamenti importanti dei materiali didattici.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->