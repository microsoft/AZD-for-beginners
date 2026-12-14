# Guida allo studio - Obiettivi di apprendimento completi

**Navigazione del percorso di apprendimento**
- **📚 Home del corso**: [AZD per principianti](../README.md)
- **📖 Inizia a imparare**: [Capitolo 1: Fondamenti e avvio rapido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Monitoraggio dei progressi**: [Completamento del corso](../README.md#-course-completion--certification)

## Introduzione

Questa guida completa allo studio fornisce obiettivi di apprendimento strutturati, concetti chiave, esercizi pratici e materiali di valutazione per aiutarti a padroneggiare Azure Developer CLI (azd). Usa questa guida per monitorare i tuoi progressi e assicurarti di aver trattato tutti gli argomenti essenziali.

## Obiettivi di apprendimento

Al termine di questa guida allo studio, sarai in grado di:
- Padroneggiare tutti i concetti fondamentali e avanzati di Azure Developer CLI
- Sviluppare competenze pratiche per distribuire e gestire applicazioni Azure
- Acquisire sicurezza nella risoluzione dei problemi e nell'ottimizzazione delle distribuzioni
- Comprendere le pratiche di distribuzione pronte per la produzione e le considerazioni sulla sicurezza

## Risultati di apprendimento

Al termine di tutte le sezioni di questa guida allo studio, sarai in grado di:
- Progettare, distribuire e gestire architetture applicative complete usando azd
- Implementare strategie complete di monitoraggio, sicurezza e ottimizzazione dei costi
- Risolvere autonomamente problemi complessi di distribuzione
- Creare modelli personalizzati e contribuire alla community di azd

## Struttura di apprendimento in 8 capitoli

Usa il [record di convalida campione datato](../examples/VALIDATION.md) insieme a
questa guida. La sua baseline di dicembre è **azd 1.40.2**; il
**minimo 1.37.0 del bundle Foundry** non è un'affermazione sulla versione più recente. Uno smoke test è un piccolo controllo
di un servizio reale in esecuzione, ad esempio la risposta di integrità. Una compilazione riuscita
da sola non dimostra che il servizio venga distribuito o funzioni.

Inizia dal [percorso di apprendimento dell'applicazione locale](../examples/README.md#recommended-learning-path).
Usa input generati e l'autenticazione con identità Microsoft Entra, non chiavi API
salvate né dati reali dei clienti. Lo scaffold retail e i progetti esterni hanno
limiti distinti di implementazione, rete dei pacchetti e distribuzione; usa le
prove registrate per scegliere un esercizio, senza presumere che ogni esempio sia
pronto per essere eseguito senza modifiche.

### Capitolo 1: Fondamenti e avvio rapido (Settimana 1)
**Durata**: 75-120 minuti, inclusa la prima distribuzione | **Complessità**: ⭐

#### Obiettivi di apprendimento
- Comprendere i concetti e la terminologia fondamentali di Azure Developer CLI
- Installare e configurare correttamente AZD sulla propria piattaforma di sviluppo
- Distribuire la prima applicazione usando un modello esistente
- Orientarsi con efficacia nell'interfaccia della riga di comando di AZD

#### Concetti chiave da padroneggiare
- Struttura e componenti di un progetto AZD (azure.yaml, infra/, src/)
- Flussi di lavoro di distribuzione basati su modelli
- Nozioni di base sulla configurazione dell'ambiente
- Gestione del gruppo di risorse e della sottoscrizione

#### Esercizi pratici
1. **Verifica dell'installazione**: Installa AZD e verifica con `azd version`
2. **Prima distribuzione**: Distribuisci l' [API Flask locale](../../../examples/container-app/simple-flask-api) e verifica le risposte di integrità e CRUD; non partire dai modelli todo archiviati
3. **Configurazione dell'ambiente**: Configura le prime variabili di ambiente
4. **Esplorazione delle risorse**: Esplora le risorse distribuite nel portale di Azure
5. **Ambiente di sviluppo**: Controlla `azd version` nel [contenitore di sviluppo](../docs/chapter-01-foundation/dev-containers.md); distingui la compilazione corretta dell'immagine dalla configurazione successiva alla creazione e dall'avvio interattivo
6. **Verifica della pulizia**: Esamina `azd down` per l'ambiente selezionato e conferma che le relative risorse scompaiano; non eseguire automaticamente il purge o l'eliminazione di progetti riutilizzati

#### Domande di valutazione
- Quali sono i componenti fondamentali di un progetto AZD?
- Come si inizializza un nuovo progetto partendo da un modello?
- Qual è la differenza tra `azd up` e `azd deploy`?
- Come si gestiscono più ambienti con AZD?

---

### Capitolo 2: Sviluppo basato sull'IA (Settimana 2)
**Durata**: 4-5 ore, incluso il workshop | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Integrare i servizi Microsoft Foundry nei flussi di lavoro AZD
- Usare il bundle GA `microsoft.foundry` con AZD 1.37.0+ per lo sviluppo di agenti ospitati
- Distribuire e configurare applicazioni basate sull'IA
- Comprendere (la generazione aumentata tramite recupero (RAG)) i modelli di implementazione
- Gestire le distribuzioni e il ridimensionamento dei modelli di IA

#### Concetti chiave da padroneggiare
- Integrazione del servizio Microsoft Foundry Models e gestione delle API
- Configurazione di AI Search e indicizzazione vettoriale
- Strategie di distribuzione dei modelli e pianificazione della capacità
- Monitoraggio delle applicazioni di IA e ottimizzazione delle prestazioni
- Local Agent Inspector rispetto alle tracce cloud, distribuzione del codice sorgente e risorse di valutazione nel controllo delle versioni

#### Esercizi pratici
1. **Chat senza password**: Segui [l'interfaccia CLI della chat locale](../../../examples/azure-openai-chat) per effettuare il provisioning delle risorse dedicate e verificare una risposta sintetica e la cronologia delle conversazioni
2. **Progetto RAG facoltativo**: Esamina il [piano di distribuzione Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) prima di indicizzare documenti generati; la compilazione dell'immagine backend non certifica l'intera applicazione
3. **Configurazione dei modelli**: Configura più modelli di IA con scopi diversi
4. **Monitoraggio dell'IA**: Implementa Application Insights per i carichi di lavoro di IA
5. **Agente ospitato GA**: Segui la [guida dettagliata per l'agente ospitato](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); confronta le risposte locali e cloud, esamina un risultato di valutazione e verifica chi è responsabile della pulizia

#### Domande di valutazione
- Come si configurano i servizi Microsoft Foundry Models in un modello AZD?
- Quali sono i componenti chiave di un'architettura RAG?
- Come si gestiscono capacità e scalabilità dei modelli di IA?
- Quali metriche di monitoraggio sono importanti per le applicazioni di IA?
- Quali estensioni sono incluse in `microsoft.foundry`, e perché le valutazioni vengono installate separatamente?
- Perché i test locali degli agenti comportano comunque costi per i modelli Azure?
- Che cosa `azd down` lascia dopo il riutilizzo di un progetto Foundry esistente?
- Perché una CLI di chat locale funzionante non dimostra che sia stata distribuita un'applicazione di agente ospitato o RAG?

---

### Capitolo 3: Configurazione e autenticazione (Settimana 3)
**Durata**: 90-150 minuti, inclusa la pratica di integrazione | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Padroneggiare le strategie di configurazione e gestione degli ambienti
- Implementare modelli di autenticazione sicuri e identità gestita
- Organizzare le risorse con convenzioni di denominazione appropriate
- Configurare distribuzioni multiambiente (sviluppo, staging, produzione)

#### Concetti chiave da padroneggiare
- Gerarchia degli ambienti e precedenza della configurazione
- Autenticazione con identità gestita e entità servizio
- Integrazione di Key Vault per la gestione dei segreti
- Gestione dei parametri specifici per ambiente

#### Esercizi pratici
1. **Configurazione multiambiente**: Configura gli ambienti di sviluppo, staging e produzione
2. **Configurazione della sicurezza**: Implementa l'autenticazione con identità gestita
3. **Gestione dei segreti**: Integra Azure Key Vault per i dati sensibili
4. **Gestione dei parametri**: Crea configurazioni specifiche per ambiente

#### Domande di valutazione
- Come si configurano ambienti diversi con AZD?
- Quali sono i vantaggi dell'uso dell'identità gestita rispetto alle entità servizio?
- Come si gestiscono in modo sicuro i segreti delle applicazioni?
- Qual è la gerarchia di configurazione in AZD?

---

### Capitolo 4: Infrastruttura come codice e distribuzione (Settimane 4-5)
**Durata**: 2-3 ore di lettura; prevedi tempo aggiuntivo per la distribuzione | **Complessità**: ⭐⭐⭐

#### Obiettivi di apprendimento
- Creare e personalizzare modelli di infrastruttura Bicep
- Implementare modelli e flussi di lavoro di distribuzione avanzati
- Comprendere le strategie di provisioning delle risorse
- Progettare architetture scalabili multi-servizio

- Distribuire applicazioni containerizzate usando Azure Container Apps e AZD


#### Concetti chiave da padroneggiare
- Struttura dei modelli Bicep e procedure consigliate
- Dipendenze tra risorse e ordine di distribuzione
- File di parametri e modularità dei modelli
- Hook personalizzati e automazione della distribuzione
- Modelli di distribuzione di app container (avvio rapido, produzione, microservizi)

#### Esercizi pratici
1. **Creazione di modelli personalizzati**: Crea un modello per un'applicazione multi-servizio
2. **Padronanza di Bicep**: Crea componenti infrastrutturali modulari e riutilizzabili
3. **Automazione della distribuzione**: Implementa hook pre/e post-distribuzione
4. **Progettazione dell'architettura**: Distribuisci un'architettura complessa a microservizi
5. **Distribuzione di app container**: Distribuisci gli esempi [Simple Flask API](../../../examples/container-app/simple-flask-api) e [Microservices Architecture](../../../examples/container-app/microservices) usando AZD

#### Domande di valutazione
- Come si creano modelli Bicep personalizzati per AZD?
- Quali sono le procedure consigliate per organizzare il codice dell'infrastruttura?
- Come si gestiscono le dipendenze tra risorse nei modelli?
- Quali modelli di distribuzione supportano gli aggiornamenti senza tempi di inattività?

---

### Capitolo 5: Soluzioni IA multiagente (Settimane 6-7)
**Durata**: 2-3 ore | **Complessità**: ⭐⭐⭐⭐

#### Obiettivi di apprendimento
- Progettare e implementare architetture IA multiagente
- Orchestrare il coordinamento e la comunicazione tra agenti
- Individuare le attività di implementazione e monitoraggio necessarie prima della produzione
- Comprendere la specializzazione degli agenti e i modelli di flusso di lavoro
- Integrare microservizi containerizzati come parte delle soluzioni multiagente

#### Concetti chiave da padroneggiare
- Modelli di architettura multiagente e principi di progettazione
- Protocolli di comunicazione tra agenti e flusso dei dati
- Strategie di bilanciamento del carico e scalabilità per gli agenti di IA
- Monitoraggio in produzione dei sistemi multiagente
- Comunicazione tra servizi in ambienti containerizzati

#### Esercizi pratici
1. **Revisione dell'architettura retail**: Analizza il blueprint retail e individua quali componenti applicativi devono essere implementati prima della distribuzione
2. **Progettazione degli agenti**: Specifica il comportamento degli agenti Customer e Inventory come attività di implementazione; i container retail non contengono codice agente
3. **Scalabilità dell'architettura**: Definisci test di bilanciamento del carico e failover invece di presumere che siano già forniti
4. **Monitoraggio in produzione**: Definisci i requisiti di monitoraggio e avviso; il provisioning di Application Insights non strumenta un'applicazione
5. **Integrazione dei microservizi**: Estendi l'esempio [Microservices Architecture](../../../examples/container-app/microservices) per supportare flussi di lavoro basati su agenti
6. **Test smoke facoltativo dei modelli**: Esamina il retail [controllo sintetico dell'inferenza](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) dopo aver ottenuto separatamente l'approvazione per il provisioning; sono necessarie tutte e quattro le distribuzioni e l'inferenza del modello non è un test end-to-end di un agente

#### Domande di valutazione
- Come si progettano efficaci modelli di comunicazione multiagente?
- Quali sono le considerazioni principali per scalare i carichi di lavoro degli agenti IA?
- Come si monitorano e si correggono i problemi dei sistemi IA multiagente?
- Quali modelli di produzione garantiscono l'affidabilità degli agenti IA?

---

### Capitolo 6: Convalida e pianificazione pre-distribuzione (Settimana 8)
**Durata**: 2-4 ore di lettura; prevedi tempo aggiuntivo per adattare il laboratorio | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Eseguire una pianificazione completa della capacità e la convalida delle risorse
- Selezionare gli SKU Azure ottimali per contenere i costi
- Implementare controlli preliminari e convalide automatizzati
- Pianificare le distribuzioni con strategie di ottimizzazione dei costi

#### Concetti chiave da padroneggiare
- Quote delle risorse Azure e limiti di capacità
- Criteri di selezione degli SKU e ottimizzazione dei costi
- Script di convalida automatizzati e test
- Pianificazione della distribuzione e valutazione dei rischi

#### Esercizi pratici
1. **Analisi della capacità**: Analizza i requisiti delle risorse per le tue applicazioni
2. **Ottimizzazione degli SKU**: Confronta e seleziona piani di servizio convenienti
3. **Automazione della convalida**: Implementa script di controllo pre-distribuzione
4. **Pianificazione dei costi**: Crea stime dei costi e budget di distribuzione

#### Domande di valutazione
- Come si convalida la capacità di Azure prima della distribuzione?
- Quali fattori influenzano le decisioni di selezione degli SKU?
- Come si automatizza la convalida pre-distribuzione?
- Quali strategie aiutano a ottimizzare i costi di distribuzione?
- Perché la convalida ARM e la quota di modelli disponibile possono risultare positive mentre un servizio continua a rifiutare il provisioning?
- Che cosa si dovrebbe fare quando Azure segnala una restrizione di provisioning a livello di account anziché una carenza di capacità?

---

### Capitolo 7: Risoluzione dei problemi e debug (Settimana 9)
**Durata**: 1-1,5 ore | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Sviluppare approcci sistematici al debug delle distribuzioni AZD
- Risolvere i problemi comuni di distribuzione e configurazione
- Eseguire il debug dei problemi specifici dell'IA e delle prestazioni
- Implementare monitoraggio e avvisi per individuare proattivamente i problemi

#### Concetti chiave da padroneggiare
- Tecniche diagnostiche e strategie di logging
- Modelli di errore comuni e relative soluzioni
- Monitoraggio e ottimizzazione delle prestazioni
- Procedure di risposta agli incidenti e ripristino

#### Esercizi pratici
1. **Competenze diagnostiche**: Esercitati con distribuzioni volutamente danneggiate
2. **Analisi dei log**: Usa Azure Monitor e Application Insights in modo efficace
3. **Ottimizzazione delle prestazioni**: Ottimizza le applicazioni con prestazioni lente
4. **Procedure di ripristino**: Implementa backup e ripristino di emergenza
5. **Gestione sicura degli errori**: Oscura le informazioni diagnostiche private; interrompi le attività e contatta il supporto Azure in caso di restrizione di provisioning lato servizio, anziché modificare identità, aree o API per aggirarla

#### Domande di valutazione
- Quali sono gli errori di distribuzione AZD più comuni?
- Come si esegue il debug dei problemi di autenticazione e autorizzazione?
- Quali strategie di monitoraggio aiutano a prevenire problemi in produzione?
- Come si ottimizzano le prestazioni delle applicazioni in Azure?

---

### Capitolo 8: Modelli per la produzione e le aziende (Settimane 10-11)
**Durata**: 2-3 ore | **Complessità**: ⭐⭐⭐⭐

#### Obiettivi di apprendimento
- Implementare strategie di distribuzione di livello aziendale
- Progettare modelli di sicurezza e framework di conformità
- Definire monitoraggio, governance e gestione dei costi
- Creare pipeline CI/CD con integrazione AZD
- Applicare le procedure consigliate per le distribuzioni di app container in produzione (sicurezza, monitoraggio, costi, CI/CD)

#### Concetti chiave da padroneggiare
- Requisiti di sicurezza e conformità aziendali
- Framework di governance e implementazione dei criteri
- Monitoraggio avanzato e gestione dei costi
- CI/CD e pipeline di distribuzione automatizzate
- Strategie di distribuzione blue-green e canary per carichi di lavoro containerizzati

#### Esercizi pratici
1. **Sicurezza aziendale**: Implementa modelli di sicurezza completi
2. **Framework di governance**: Configura Azure Policy e la gestione delle risorse
3. **Monitoraggio avanzato**: Crea dashboard e avvisi automatizzati
4. **CI/Integrazione CD**: Crea pipeline di distribuzione automatizzate
5. **Container Apps di produzione**: Applica sicurezza, monitoraggio e ottimizzazione dei costi all'esempio di [Architettura a microservizi](../../../examples/container-app/microservices) di

#### Domande di valutazione
- Come si implementa la sicurezza aziendale nelle distribuzioni azd?
- Quali modelli di governance garantiscono la conformità e il controllo dei costi?
- Come si progetta un monitoraggio scalabile per i sistemi di produzione?
- Quali modelli di CI/CD funzionano meglio con i flussi di lavoro azd?

#### Obiettivi di apprendimento
- Comprendere i fondamenti e i concetti chiave di Azure Developer CLI
- Installare e configurare correttamente azd nell'ambiente di sviluppo
- Completare la prima distribuzione utilizzando un modello esistente
- Esplorare la struttura del progetto azd e comprenderne i componenti principali

#### Concetti chiave da padroneggiare
- Modelli, ambienti e servizi
- Struttura di configurazione di azure.yaml
- Comandi azd di base (init, up, down, deploy)
- Principi dell'infrastruttura come codice
- Autenticazione e autorizzazione di Azure

#### Esercitazioni pratiche

**Esercizio 1.1: Installazione e configurazione**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Esercizio 1.2: Prima distribuzione**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Esercizio 1.3: Analisi della struttura del progetto**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Domande di autovalutazione
1. Quali sono i tre concetti fondamentali dell'architettura di azd?
2. A cosa serve il file azure.yaml?
3. In che modo gli ambienti aiutano a gestire diverse destinazioni di distribuzione?
4. Quali metodi di autenticazione si possono utilizzare con azd?
5. Cosa succede quando esegui `azd up` per la prima volta?

---

## Monitoraggio dei progressi e quadro di valutazione
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Esercizio 2.2: Configurazione avanzata**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Esercizio 2.3: Configurazione della sicurezza**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Domande di autovalutazione
1. Come gestisce azd la precedenza delle variabili d'ambiente?
2. Cosa sono gli hook di distribuzione e quando dovresti usarli?
3. Come si configurano SKU diverse per ambienti diversi?
4. Quali sono le implicazioni sulla sicurezza dei diversi metodi di autenticazione?
5. Come si gestiscono i segreti e i dati di configurazione sensibili?

### Modulo 3: Distribuzione e provisioning (Settimana 4)

#### Obiettivi di apprendimento
- Padroneggiare i flussi di lavoro di distribuzione e le procedure consigliate
- Comprendere l'infrastruttura come codice con i modelli Bicep
- Implementare architetture complesse con più servizi
- Ottimizzare le prestazioni e l'affidabilità delle distribuzioni

#### Concetti chiave da padroneggiare
- Struttura e moduli dei modelli Bicep
- Dipendenze e ordine delle risorse
- Strategie di distribuzione (blue-green, aggiornamenti progressivi)
- Distribuzioni multiregione
- Migrazioni di database e gestione dei dati

#### Esercitazioni pratiche

**Esercizio 3.1: Infrastruttura personalizzata**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Esercizio 3.2: Applicazione con più servizi**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Esercizio 3.3: Integrazione del database**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Domande di autovalutazione
1. Quali vantaggi offre Bicep rispetto ai modelli ARM?
2. Come si gestiscono le migrazioni di database nelle distribuzioni azd?
3. Quali strategie consentono distribuzioni senza tempi di inattività?
4. Come si gestiscono le dipendenze tra i servizi?
5. Quali aspetti vanno considerati per le distribuzioni multiregione?

### Modulo 4: Convalida prima della distribuzione (Settimana 5)

#### Obiettivi di apprendimento
- Implementare controlli completi prima della distribuzione
- Padroneggiare la pianificazione della capacità e la convalida delle risorse
- Comprendere la selezione degli SKU e l'ottimizzazione dei costi
- Creare pipeline di convalida automatizzate

#### Concetti chiave da padroneggiare
- Quote e limiti delle risorse di Azure
- Criteri di selezione degli SKU e implicazioni sui costi
- Script e strumenti di convalida automatizzati
- Metodologie di pianificazione della capacità
- Test delle prestazioni e ottimizzazione

#### Esercitazioni pratiche

**Esercizio 4.1: Pianificazione della capacità**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Esercizio 4.2: Convalida preliminare**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Esercizio 4.3: Ottimizzazione degli SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Domande di autovalutazione
1. Quali fattori dovrebbero influenzare la scelta degli SKU?
2. Come si verifica la disponibilità delle risorse di Azure prima della distribuzione?
3. Quali sono i componenti chiave di un sistema di controlli preliminari?
4. Come si stimano e controllano i costi di distribuzione?
5. Quale monitoraggio è essenziale per la pianificazione della capacità?

### Modulo 5: Risoluzione dei problemi e debug (Settimana 6)

#### Obiettivi di apprendimento
- Padroneggiare metodologie sistematiche di risoluzione dei problemi
- Sviluppare competenze nel debug di problemi complessi di distribuzione
- Implementare monitoraggio e avvisi completi
- Creare procedure di risposta agli incidenti e ripristino

#### Concetti chiave da padroneggiare
- Modelli comuni di errore di distribuzione
- Tecniche di analisi e correlazione dei log
- Monitoraggio e ottimizzazione delle prestazioni
- Rilevamento e risposta agli incidenti di sicurezza
- Ripristino di emergenza e continuità aziendale

#### Esercitazioni pratiche

**Esercizio 5.1: Scenari di risoluzione dei problemi**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Esercizio 5.2: Implementazione del monitoraggio**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Esercizio 5.3: Risposta agli incidenti**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Domande di autovalutazione
1. Qual è l'approccio sistematico per risolvere i problemi delle distribuzioni azd?
2. Come si correlano i log tra più servizi e risorse?
3. Quali metriche di monitoraggio sono più importanti per rilevare tempestivamente i problemi?
4. Come si implementano procedure efficaci di ripristino di emergenza?
5. Quali sono i componenti chiave di un piano di risposta agli incidenti?

### Modulo 6: Argomenti avanzati e procedure consigliate (Settimane 7-8)

#### Obiettivi di apprendimento
- Implementare modelli di distribuzione di livello aziendale
- Padroneggiare l'integrazione e l'automazione CI/CD
- Sviluppare modelli personalizzati e contribuire alla community
- Comprendere i requisiti avanzati di sicurezza e conformità

#### Concetti chiave da padroneggiare
- CI/Modelli di integrazione delle pipeline CD
- Sviluppo e distribuzione di modelli personalizzati
- Governance e conformità aziendali
- Configurazioni avanzate di rete e sicurezza
- Ottimizzazione delle prestazioni e gestione dei costi

#### Esercitazioni pratiche

**Esercizio 6.1: Integrazione CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Esercizio 6.2: Sviluppo di modelli personalizzati**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Esercizio 6.3: Implementazione aziendale**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Domande di autovalutazione
1. Come si integra azd nei flussi di lavoro CI/CD esistenti?
2. Quali sono gli aspetti chiave da considerare nello sviluppo di modelli personalizzati?
3. Come si implementano governance e conformità nelle distribuzioni azd?
4. Quali sono le procedure consigliate per le distribuzioni su scala aziendale?
5. Come si può contribuire efficacemente alla community azd?

## Progetti pratici

### Progetto 1: Sito web per portfolio personale
**Complessità**: Principiante  
**Durata**: 1-2 settimane

Crea e distribuisci un sito web per portfolio personale utilizzando:
- Hosting di siti web statici in Azure Storage
- Configurazione di un dominio personalizzato
- Integrazione CDN per prestazioni globali
- Pipeline di distribuzione automatizzata

**Risultati da consegnare**:
- Sito web funzionante distribuito in Azure
- Modello azd personalizzato per la distribuzione di portfolio
- Documentazione del processo di distribuzione
- Analisi dei costi e consigli per l'ottimizzazione

### Progetto 2: Applicazione per la gestione delle attività
**Complessità**: Intermedio  
**Durata**: 2-3 settimane

Crea un'applicazione completa per la gestione delle attività con:
- Frontend React distribuito in App Service
- Backend API Node.js con autenticazione
- Database PostgreSQL con migrazioni
- Monitoraggio con Application Insights

**Risultati da consegnare**:
- Applicazione completa con autenticazione degli utenti
- Schema del database e script di migrazione
- Dashboard di monitoraggio e regole di avviso
- Configurazione di distribuzione mult ambiente

### Progetto 3: Piattaforma e-commerce a microservizi
**Complessità**: Avanzato  
**Durata**: 4-6 settimane

Progetta e implementa una piattaforma e-commerce basata su microservizi:
- Più servizi API (catalogo, ordini, pagamenti, utenti)
- Integrazione di code di messaggi con Service Bus
- Cache Redis per ottimizzare le prestazioni
- Registrazione e monitoraggio completi

**Esempio di riferimento**: Consulta [Architettura a microservizi](../../../examples/container-app/microservices) per un esempio didattico con due servizi e una guida alla distribuzione. Code, persistenza, autenticazione, elaborazione dei pagamenti e rafforzamento per la produzione sono attività di progetto distinte.

**Risultati da consegnare**:
- Architettura completa a microservizi
- Modelli di comunicazione tra servizi
- Test e ottimizzazione delle prestazioni
- Implementazione della sicurezza pronta per la produzione

## Valutazione e certificazione

### Verifiche delle conoscenze

Completa queste verifiche al termine di ciascun modulo:

**Valutazione del modulo 1**: Concetti di base e installazione
- Domande a scelta multipla sui concetti fondamentali
- Attività pratiche di installazione e configurazione
- Semplice esercizio di distribuzione

**Valutazione del modulo 2**: Configurazione e ambienti
- Scenari di gestione degli ambienti
- Esercizi di risoluzione dei problemi di configurazione
- Implementazione della configurazione di sicurezza

**Valutazione del modulo 3**: Distribuzione e provisioning
- Sfide di progettazione dell'infrastruttura
- Scenari di distribuzione con più servizi
- Esercizi di ottimizzazione delle prestazioni

**Valutazione del modulo 4**: Convalida prima della distribuzione
- Casi di studio sulla pianificazione della capacità
- Scenari di ottimizzazione dei costi
- Implementazione di pipeline di convalida

**Valutazione del modulo 5**: Risoluzione dei problemi e debug
- Esercizi di diagnosi dei problemi
- Attività di implementazione del monitoraggio
- Simulazioni di risposta agli incidenti

**Valutazione del modulo 6**: Argomenti avanzati
- CI/Progettazione di pipeline CD
- Sviluppo di modelli personalizzati
- Scenari di architettura aziendale

### Progetto finale

Progetta e implementa una soluzione completa che dimostri la padronanza di tutti i concetti:

**Requisiti**:
- Architettura applicativa a più livelli
- Più ambienti di distribuzione
- Monitoraggio e avvisi completi
- Implementazione di sicurezza e conformità
- Ottimizzazione dei costi e regolazione delle prestazioni
- Documentazione completa e manuali operativi

**Criteri di valutazione**:
- Qualità dell'implementazione tecnica
- Completezza della documentazione
- Conformità alla sicurezza e alle procedure consigliate
- Ottimizzazione delle prestazioni e dei costi
- Efficacia della risoluzione dei problemi e del monitoraggio

## Risorse di studio e riferimenti

### Documentazione ufficiale
- [Documentazione di Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentazione di Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Risorse della community
- [Raccolta di modelli AZD](https://azure.github.io/awesome-azd/)
- [Organizzazione GitHub Azure-Samples](https://github.com/Azure-Samples)
- [Repository GitHub di Azure Developer CLI](https://github.com/Azure/azure-dev)

### Ambienti di esercitazione
- [Account gratuito Azure](https://azure.microsoft.com/free/)
- [Piano gratuito di Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Strumenti aggiuntivi
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pacchetto di estensioni Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Consigli per il programma di studio

### Studio a tempo pieno (8 settimane)
- **Settimane 1-2**: Moduli 1-2 (Introduzione, configurazione)
- **Settimane 3-4**: Moduli 3-4 (Distribuzione, convalida preliminare)
- **Settimane 5-6**: Moduli 5-6 (Risoluzione dei problemi, argomenti avanzati)
- **Settimane 7-8**: Progetti pratici e valutazione finale

### Studio a tempo parziale (16 settimane)
- **Settimane 1-4**: Modulo 1 (Introduzione)
- **Settimane 5-7**: Modulo 2 (Configurazione e ambienti)
- **Settimane 8-10**: Modulo 3 (Distribuzione e provisioning)
- **Settimane 11-12**: Modulo 4 (Convalida prima della distribuzione)
- **Settimane 13-14**: Modulo 5 (Risoluzione dei problemi e debug)
- **Settimane 15-16**: Modulo 6 (Argomenti avanzati e valutazione)

---

## Monitoraggio dei progressi e quadro di valutazione

### Elenco di controllo per il completamento dei capitoli

Monitora i progressi in ciascun capitolo con questi risultati misurabili:

#### 📚 Capitolo 1: Fondamenti e avvio rapido
- [ ] **Installazione completata**: AZD installato e verificato sulla piattaforma
- [ ] **Prima distribuzione**: Modello todo-nodejs-mongo distribuito correttamente
- [ ] **Configurazione dell'ambiente**: Prime variabili d'ambiente configurate
- [ ] **Esplorazione delle risorse**: Risorse distribuite esplorate nel portale di Azure
- [ ] **Padronanza dei comandi**: Uso sicuro dei comandi AZD di base

#### 🤖 Capitolo 2: Sviluppo incentrato sull'IA  
- [ ] **Distribuzione di un modello IA**: azure-search-openai-demo distribuito correttamente
- [ ] **Implementazione RAG**: Indicizzazione e recupero dei documenti configurati
- [ ] **Configurazione dei modelli**: Più modelli IA configurati con finalità diverse
- [ ] **Monitoraggio dell'IA**: Application Insights implementato per i carichi di lavoro IA
- [ ] **Ottimizzazione delle prestazioni**: Prestazioni dell'applicazione IA ottimizzate

#### ⚙️ Capitolo 3: Configurazione e autenticazione
- [ ] **Configurazione di più ambienti**: Ambienti dev, staging e prod configurati
- [ ] **Implementazione della sicurezza**: Autenticazione con identità gestita configurata
- [ ] **Gestione dei segreti**: Azure Key Vault integrato per i dati sensibili
- [ ] **Gestione dei parametri**: Configurazioni specifiche per ambiente create
- [ ] **Padronanza dell'autenticazione**: Modelli di accesso sicuro implementati

#### 🏗️ Capitolo 4: Infrastruttura come codice e distribuzione
- [ ] **Creazione di modelli personalizzati**: Modello di applicazione con più servizi realizzato
- [ ] **Padronanza di Bicep**: Componenti infrastrutturali modulari e riutilizzabili creati
- [ ] **Automazione della distribuzione**: Hook pre/post-distribuzione implementati
- [ ] **Progettazione dell'architettura**: Architettura complessa a microservizi distribuita
- [ ] **Ottimizzazione dei modelli**: Modelli ottimizzati per prestazioni e costi

#### 🎯 Capitolo 5: Soluzioni IA multiagente
- [ ] **Revisione dell'architettura retail**: Componenti applicativi mancanti identificati e relativa implementazione e convalida pianificate
- [ ] **Personalizzazione degli agenti**: Comportamenti degli agenti Customer e Inventory modificati
- [ ] **Scalabilità dell'architettura**: Bilanciamento del carico e scalabilità automatica implementati
- [ ] **Monitoraggio della produzione**: Monitoraggio e avvisi completi configurati
- [ ] **Ottimizzazione delle prestazioni**: Prestazioni del sistema multiagente ottimizzate

#### 🔍 Capitolo 6: Convalida e pianificazione prima della distribuzione
- [ ] **Analisi della capacità**: Analizzati i requisiti di risorse delle applicazioni
- [ ] **Ottimizzazione degli SKU**: Selezionati livelli di servizio convenienti
- [ ] **Automazione della convalida**: Implementati script di verifica pre-distribuzione
- [ ] **Pianificazione dei costi**: Create stime dei costi e budget di distribuzione
- [ ] **Valutazione dei rischi**: Identificati e mitigati i rischi di distribuzione

#### 🚨 Capitolo 7: Risoluzione dei problemi e debug
- [ ] **Competenze diagnostiche**: Eseguito correttamente il debug di distribuzioni intenzionalmente compromesse
- [ ] **Analisi dei log**: Utilizzati efficacemente Azure Monitor e Application Insights
- [ ] **Ottimizzazione delle prestazioni**: Ottimizzate applicazioni con prestazioni lente
- [ ] **Procedure di ripristino**: Implementati backup e ripristino di emergenza
- [ ] **Configurazione del monitoraggio**: Creati monitoraggio proattivo e avvisi

#### 🏢 Capitolo 8: Modelli per la produzione e le aziende
- [ ] **Sicurezza aziendale**: Implementati modelli di sicurezza completi
- [ ] **Framework di governance**: Configurati Azure Policy e la gestione delle risorse
- [ ] **Monitoraggio avanzato**: Creati dashboard e avvisi automatizzati
- [ ] **CI/Integrazione CD**: Create pipeline di distribuzione automatizzate
- [ ] **Implementazione della conformità**: Soddisfatti i requisiti di conformità aziendale

### Percorso di apprendimento e traguardi

#### Settimane 1-2: costruzione delle basi
- **Traguardo**: Distribuire la prima applicazione di IA utilizzando AZD
- **Convalida**: Applicazione funzionante accessibile tramite URL pubblico
- **Competenze**: Flussi di lavoro AZD di base e integrazione dei servizi di IA

#### Settimane 3-4: padronanza della configurazione
- **Traguardo**: Distribuzione in più ambienti con autenticazione sicura
- **Convalida**: La stessa applicazione distribuita in/preproduzione/produzione
- **Competenze**: Gestione degli ambienti e implementazione della sicurezza

#### Settimane 5-6: competenze infrastrutturali
- **Traguardo**: Modello personalizzato per un'applicazione complessa con più servizi
- **Convalida**: Modello riutilizzabile distribuito da un altro membro del team
- **Competenze**: Padronanza di Bicep e automazione dell'infrastruttura

#### Settimane 7-8: implementazione avanzata dell'IA
- **Traguardo**: Soluzione di IA multi-agente pronta per la produzione
- **Convalida**: Sistema in grado di gestire carichi reali con monitoraggio
- **Competenze**: Orchestrazione multi-agente e ottimizzazione delle prestazioni

#### Settimane 9-10: preparazione alla produzione
- **Traguardo**: Distribuzione di livello aziendale con conformità completa
- **Convalida**: Supera la revisione della sicurezza e la verifica dell'ottimizzazione dei costi
- **Competenze**: Governance, monitoraggio e CI/integrazione CD

### Valutazione e certificazione

#### Metodi di convalida delle conoscenze
1. **Distribuzioni pratiche**: Applicazioni funzionanti per ogni capitolo
2. **Revisioni del codice**: Valutazione della qualità di modelli e configurazioni
3. **Risoluzione dei problemi**: Scenari di risoluzione dei problemi e relative soluzioni
4. **Insegnamento tra pari**: Spiegare i concetti ad altri partecipanti
5. **Contributo alla community**: Condividere modelli o miglioramenti

#### Risultati dello sviluppo professionale
- **Progetti per il portfolio**: Distribuzioni didattiche ed esercizi di architettura; la preparazione per la produzione richiede un'implementazione e una revisione separate
- **Competenze tecniche**: Competenze AZD e di distribuzione dell'IA conformi agli standard del settore
- **Capacità di risolvere i problemi**: Risoluzione autonoma dei problemi e ottimizzazione
- **Riconoscimento della community**: Partecipazione attiva alla community di sviluppatori Azure
- **Avanzamento di carriera**: Competenze direttamente applicabili ai ruoli nel cloud e nell'IA

#### Metriche di successo
- **Percentuale di distribuzioni riuscite**: >95% di distribuzioni riuscite
- **Tempo di risoluzione dei problemi**: <30 minuti per i problemi più comuni
- **Ottimizzazione delle prestazioni**: Miglioramenti dimostrabili in termini di costi e prestazioni
- **Revisione della sicurezza**: Documenta i controlli e le lacune ancora presenti rispetto ai requisiti della tua organizzazione; il completamento del corso non certifica la conformità
- **Trasferimento delle conoscenze**: Capacità di fare da mentore ad altri sviluppatori

### Apprendimento continuo e partecipazione alla community

#### Rimani aggiornato
- **Aggiornamenti di Azure**: Segui le note di rilascio di Azure Developer CLI
- **Eventi della community**: Partecipa agli eventi per sviluppatori dedicati ad Azure e all'IA
- **Documentazione**: Contribuisci alla documentazione e agli esempi della community
- **Ciclo di feedback**: Fornisci feedback sui contenuti del corso e sui servizi Azure

#### Sviluppo professionale
- **Rete professionale**: Entra in contatto con esperti di Azure e IA
- **Occasioni per tenere presentazioni**: Presenta ciò che hai imparato a conferenze o incontri
- **Contributi open source**: Contribuisci ai modelli e agli strumenti AZD
- **Mentoring**: Guida altri sviluppatori nel loro percorso di apprendimento di AZD

---

**Navigazione dei capitoli:**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../README.md)
- **📖 Inizia a imparare**: [Capitolo 1: Fondamenti e avvio rapido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Monitoraggio dei progressi**: Monitora i tuoi progressi nel percorso di apprendimento completo, articolato in 8 capitoli
- **🤝 Community**: [Discord di Azure](https://discord.gg/microsoft-azure) per assistenza e discussioni

**Monitoraggio dei progressi nello studio**: Usa questa guida strutturata per acquisire padronanza di Azure Developer CLI attraverso un percorso di apprendimento progressivo e pratico, con risultati misurabili e vantaggi per lo sviluppo professionale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->