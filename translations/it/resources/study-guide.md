# Guida allo studio - Obiettivi di apprendimento completi

**Navigazione del percorso di apprendimento**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../README.md)
- **📖 Inizia a imparare**: [Capitolo 1: Fondamenti e avvio rapido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Monitoraggio dei progressi**: [Completamento del corso](../README.md#-course-completion--certification)

## Introduzione

Questa guida completa allo studio presenta obiettivi di apprendimento strutturati, concetti chiave, esercizi pratici e materiali di valutazione per aiutarti a padroneggiare Azure Developer CLI (azd). Usa questa guida per monitorare i tuoi progressi e assicurarti di aver trattato tutti gli argomenti essenziali.

## Obiettivi di apprendimento

Al termine di questa guida allo studio, sarai in grado di:
- Padroneggiare tutti i concetti fondamentali e avanzati di Azure Developer CLI
- Sviluppare competenze pratiche nella distribuzione e nella gestione di applicazioni Azure
- Acquisire sicurezza nella risoluzione dei problemi e nell'ottimizzazione delle distribuzioni
- Comprendere le procedure di distribuzione pronte per la produzione e le considerazioni sulla sicurezza

## Risultati dell'apprendimento

Dopo aver completato tutte le sezioni di questa guida allo studio, sarai in grado di:
- Progettare, distribuire e gestire architetture applicative complete usando azd
- Implementare strategie complete di monitoraggio, sicurezza e ottimizzazione dei costi
- Risolvere autonomamente problemi complessi di distribuzione
- Creare modelli personalizzati e contribuire alla community di azd

## Percorso di apprendimento in 8 capitoli

### Capitolo 1: Fondamenti e avvio rapido (Settimana 1)
**Durata**: 30-45 minuti | **Complessità**: ⭐

#### Obiettivi di apprendimento
- Comprendere i concetti fondamentali e la terminologia di Azure Developer CLI
- Installare e configurare correttamente AZD sulla propria piattaforma di sviluppo
- Distribuire la prima applicazione usando un modello esistente
- Usare con efficacia l'interfaccia della riga di comando di AZD

#### Concetti chiave da padroneggiare
- Struttura e componenti di un progetto AZD (azure.yaml, infra/, src/)
- Flussi di lavoro di distribuzione basati su modelli
- Nozioni di base sulla configurazione degli ambienti
- Gestione dei gruppi di risorse e delle sottoscrizioni

#### Esercizi pratici
1. **Verifica dell'installazione**: Installa AZD e verifica con `azd version`
2. **Prima distribuzione**: Distribuisci correttamente il modello todo-nodejs-mongo
3. **Configurazione dell'ambiente**: Configura le prime variabili di ambiente
4. **Esplorazione delle risorse**: Esplora le risorse distribuite nel portale di Azure

#### Domande di valutazione
- Quali sono i componenti fondamentali di un progetto AZD?
- Come si inizializza un nuovo progetto da un modello?
- Qual è la differenza tra `azd up` e `azd deploy`?
- Come si gestiscono più ambienti con AZD?

---

### Capitolo 2: Sviluppo orientato all'IA (Settimana 2)
**Durata**: 4-5 ore, workshop incluso | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Integrare i servizi Microsoft Foundry nei flussi di lavoro di AZD
- Usare il bundle GA `microsoft.foundry` con AZD 1.37.0+ per lo sviluppo di agenti ospitati
- Distribuire e configurare applicazioni basate sull'IA
- Comprendere RAG (Generazione aumentata dal recupero) modelli di implementazione
- Gestire le distribuzioni e la scalabilità dei modelli di IA

#### Concetti chiave da padroneggiare
- Integrazione del servizio Microsoft Foundry Models e gestione delle API
- Configurazione di AI Search e indicizzazione vettoriale
- Strategie di distribuzione dei modelli e pianificazione della capacità
- Monitoraggio delle applicazioni di IA e ottimizzazione delle prestazioni
- Agent Inspector locale a confronto con le tracce cloud, distribuzione del codice sorgente e risorse di valutazione nel controllo della versione

#### Esercizi pratici
1. **Distribuzione di un'applicazione di chat con IA**: Distribuisci il modello azure-search-openai-demo
2. **Implementazione di RAG**: Configura l'indicizzazione e il recupero dei documenti
3. **Configurazione dei modelli**: Configura più modelli di IA con finalità diverse
4. **Monitoraggio dell'IA**: Implementa Application Insights per i carichi di lavoro di IA
5. **Agente ospitato GA**: Segui la [guida dettagliata agli agenti ospitati](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); confronta le risposte locali e cloud, esamina un risultato di valutazione e verifica chi è responsabile della pulizia

#### Domande di valutazione
- Come si configurano i servizi Microsoft Foundry Models in un modello AZD?
- Quali sono i componenti chiave di un'architettura RAG?
- Come si gestiscono la capacità e la scalabilità dei modelli di IA?
- Quali metriche di monitoraggio sono importanti per le applicazioni di IA?
- Quali estensioni sono incluse in `microsoft.foundry`, e perché le valutazioni vengono installate separatamente?
- Perché i test degli agenti locali comportano comunque costi per i modelli Azure?
- Che cosa `azd down` lascia quando si riutilizza un progetto Foundry esistente?

---

### Capitolo 3: Configurazione e autenticazione (Settimana 3)
**Durata**: 45-60 minuti | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Padroneggiare le strategie di configurazione e gestione degli ambienti
- Implementare modelli di autenticazione sicuri e identità gestite
- Organizzare le risorse usando convenzioni di denominazione appropriate
- Configurare distribuzioni in più ambienti (sviluppo, staging, produzione)

#### Concetti chiave da padroneggiare
- Gerarchia degli ambienti e precedenza della configurazione
- Autenticazione tramite identità gestita e entità servizio
- Integrazione con Key Vault per la gestione dei segreti
- Gestione dei parametri specifici per ambiente

#### Esercizi pratici
1. **Configurazione di più ambienti**: Configura gli ambienti di sviluppo, staging e produzione
2. **Configurazione della sicurezza**: Implementa l'autenticazione tramite identità gestita
3. **Gestione dei segreti**: Integra Azure Key Vault per i dati sensibili
4. **Gestione dei parametri**: Crea configurazioni specifiche per ambiente

#### Domande di valutazione
- Come si configurano ambienti diversi con AZD?
- Quali sono i vantaggi dell'uso delle identità gestite rispetto alle entità servizio?
- Come si gestiscono in modo sicuro i segreti delle applicazioni?
- Qual è la gerarchia di configurazione in AZD?

---

### Capitolo 4: Infrastruttura come codice e distribuzione (Settimane 4-5)
**Durata**: 1-1,5 ore | **Complessità**: ⭐⭐⭐

#### Obiettivi di apprendimento
- Creare e personalizzare modelli di infrastruttura Bicep
- Implementare modelli e flussi di lavoro di distribuzione avanzati
- Comprendere le strategie di provisioning delle risorse
- Progettare architetture scalabili con più servizi

- Distribuire applicazioni containerizzate con Azure Container Apps e AZD


#### Concetti chiave da padroneggiare
- Struttura dei modelli Bicep e procedure consigliate
- Dipendenze delle risorse e ordine di distribuzione
- File di parametri e modularità dei modelli
- Hook personalizzati e automazione della distribuzione
- Modelli di distribuzione di app container (avvio rapido, produzione, microservizi)

#### Esercizi pratici
1. **Creazione di un modello personalizzato**: Crea un modello per un'applicazione con più servizi
2. **Padronanza di Bicep**: Crea componenti di infrastruttura modulari e riutilizzabili
3. **Automazione della distribuzione**: Implementa hook pre/e post-distribuzione
4. **Progettazione dell'architettura**: Distribuisci un'architettura complessa a microservizi
5. **Distribuzione di app container**: Distribuisci gli esempi [Simple Flask API](../../../examples/container-app/simple-flask-api) e [Microservices Architecture](../../../examples/container-app/microservices) usando AZD

#### Domande di valutazione
- Come si creano modelli Bicep personalizzati per AZD?
- Quali sono le procedure consigliate per organizzare il codice dell'infrastruttura?
- Come si gestiscono le dipendenze delle risorse nei modelli?
- Quali modelli di distribuzione supportano gli aggiornamenti senza tempi di inattività?

---

### Capitolo 5: Soluzioni di IA multiagente (Settimane 6-7)
**Durata**: 2-3 ore | **Complessità**: ⭐⭐⭐⭐

#### Obiettivi di apprendimento
- Progettare e implementare architetture di IA multiagente
- Orchestrare il coordinamento e la comunicazione tra agenti
- Distribuire soluzioni di IA pronte per la produzione con monitoraggio
- Comprendere la specializzazione degli agenti e i modelli di flusso di lavoro
- Integrare microservizi containerizzati nelle soluzioni multiagente

#### Concetti chiave da padroneggiare
- Modelli architetturali multiagente e principi di progettazione
- Protocolli di comunicazione tra agenti e flusso dei dati
- Bilanciamento del carico e strategie di scalabilità per gli agenti di IA
- Monitoraggio in produzione dei sistemi multiagente
- Comunicazione tra servizi in ambienti containerizzati

#### Esercizi pratici
1. **Revisione dell'architettura retail**: Analizza il blueprint retail e individua i componenti applicativi da implementare prima della distribuzione
2. **Personalizzazione degli agenti**: Modifica il comportamento degli agenti Customer e Inventory
3. **Scalabilità dell'architettura**: Implementa il bilanciamento del carico e la scalabilità automatica
4. **Monitoraggio in produzione**: Configura un sistema completo di monitoraggio e avvisi
5. **Integrazione dei microservizi**: Estendi l'esempio [Microservices Architecture](../../../examples/container-app/microservices) per supportare flussi di lavoro basati su agenti

#### Domande di valutazione
- Come si progettano modelli efficaci di comunicazione tra agenti?
- Quali sono le considerazioni chiave per scalare i carichi di lavoro degli agenti di IA?
- Come si monitorano e si sottopongono a debug i sistemi di IA multiagente?
- Quali modelli di produzione garantiscono l'affidabilità degli agenti di IA?

---

### Capitolo 6: Pianificazione e convalida prima della distribuzione (Settimana 8)
**Durata**: 1 ora | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Eseguire una pianificazione completa della capacità e convalidare le risorse
- Selezionare gli SKU di Azure ottimali per contenere i costi
- Implementare controlli preliminari e convalide automatizzati
- Pianificare le distribuzioni con strategie di ottimizzazione dei costi

#### Concetti chiave da padroneggiare
- Quote delle risorse Azure e limiti di capacità
- Criteri di selezione degli SKU e ottimizzazione dei costi
- Script di convalida e test automatizzati
- Pianificazione della distribuzione e valutazione dei rischi

#### Esercizi pratici
1. **Analisi della capacità**: Analizza i requisiti di risorse delle tue applicazioni
2. **Ottimizzazione degli SKU**: Confronta e seleziona livelli di servizio convenienti
3. **Automazione della convalida**: Implementa script di controllo pre-distribuzione
4. **Pianificazione dei costi**: Crea stime dei costi e budget per la distribuzione

#### Domande di valutazione
- Come si convalida la capacità di Azure prima della distribuzione?
- Quali fattori influenzano la scelta degli SKU?
- Come si automatizza la convalida prima della distribuzione?
- Quali strategie aiutano a ottimizzare i costi di distribuzione?

---

### Capitolo 7: Risoluzione dei problemi e debug (Settimana 9)
**Durata**: 1-1,5 ore | **Complessità**: ⭐⭐

#### Obiettivi di apprendimento
- Sviluppare approcci sistematici al debug delle distribuzioni AZD
- Risolvere i problemi comuni di distribuzione e configurazione
- Eseguire il debug di problemi specifici dell'IA e di prestazioni
- Implementare monitoraggio e avvisi per rilevare proattivamente i problemi

#### Concetti chiave da padroneggiare
- Tecniche diagnostiche e strategie di registrazione
- Modelli di errore comuni e relative soluzioni
- Monitoraggio e ottimizzazione delle prestazioni
- Procedure di risposta agli incidenti e ripristino

#### Esercizi pratici
1. **Competenze diagnostiche**: Fai pratica con distribuzioni intenzionalmente malfunzionanti
2. **Analisi dei log**: Usa Azure Monitor e Application Insights con efficacia
3. **Ottimizzazione delle prestazioni**: Ottimizza le applicazioni lente
4. **Procedure di ripristino**: Implementa backup e ripristino di emergenza

#### Domande di valutazione
- Quali sono gli errori di distribuzione AZD più comuni?
- Come si esegue il debug dei problemi di autenticazione e autorizzazioni?
- Quali strategie di monitoraggio aiutano a prevenire i problemi in produzione?
- Come si ottimizzano le prestazioni delle applicazioni in Azure?

---

### Capitolo 8: Modelli per la produzione e le aziende (Settimane 10-11)
**Durata**: 2-3 ore | **Complessità**: ⭐⭐⭐⭐

#### Obiettivi di apprendimento
- Implementare strategie di distribuzione di livello aziendale
- Progettare modelli di sicurezza e framework di conformità
- Definire monitoraggio, governance e gestione dei costi
- Creare pipeline CI/CD scalabili con integrazione AZD
- Applicare le procedure consigliate per la distribuzione di app container in produzione (sicurezza, monitoraggio, costi, CI/CD)

#### Concetti chiave da padroneggiare
- Requisiti aziendali di sicurezza e conformità
- Framework di governance e implementazione delle policy
- Monitoraggio avanzato e gestione dei costi
- CI/CD: integrazione e pipeline di distribuzione automatizzate
- Strategie di distribuzione blue-green e canary per carichi di lavoro containerizzati

#### Esercizi pratici
1. **Sicurezza aziendale**: Implementa modelli di sicurezza completi
2. **Framework di governance**: Configura Azure Policy e la gestione delle risorse
3. **Monitoraggio avanzato**: Crea dashboard e avvisi automatizzati
4. **CI/Integrazione CD**: Crea pipeline di distribuzione automatizzate
5. **App container in produzione**: Applica sicurezza, monitoraggio e ottimizzazione dei costi all'esempio [Microservices Architecture](../../../examples/container-app/microservices) di

#### Domande di valutazione
- Come si implementa la sicurezza aziendale nelle distribuzioni AZD?
- Quali modelli di governance garantiscono conformità e controllo dei costi?
- Come si progetta un monitoraggio scalabile per i sistemi di produzione?
- Quali modelli CI/CD funzionano meglio con i flussi di lavoro AZD?

#### Obiettivi di apprendimento
- Comprendere i fondamenti e i concetti chiave di Azure Developer CLI
- Installare e configurare correttamente azd nel proprio ambiente di sviluppo
- Completare la prima distribuzione usando un modello esistente
- Esplorare la struttura del progetto azd e comprenderne i componenti chiave

#### Concetti chiave da padroneggiare
- Modelli, ambienti e servizi
- Struttura di configurazione di azure.yaml
- Comandi azd di base (init, up, down, deploy)
- Principi dell'infrastruttura come codice
- Autenticazione e autorizzazione Azure

#### Esercizi pratici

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
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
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
2. Qual è lo scopo del file azure.yaml?
3. In che modo gli ambienti aiutano a gestire diverse destinazioni di distribuzione?
4. Quali metodi di autenticazione si possono usare con azd?
5. Che cosa succede quando si esegue `azd up` per la prima volta?

---

## Monitoraggio dei progressi e framework di valutazione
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
1. In che modo azd gestisce la precedenza delle variabili di ambiente?
2. Che cosa sono gli hook di distribuzione e quando è opportuno usarli?
3. Come si configurano SKU diversi per ambienti diversi?
4. Quali sono le implicazioni sulla sicurezza dei diversi metodi di autenticazione?
5. Come si gestiscono i segreti e i dati di configurazione sensibili?

### Modulo 3: Distribuzione e provisioning (Settimana 4)

#### Obiettivi di apprendimento
- Padroneggiare i flussi di lavoro di distribuzione e le procedure consigliate
- Comprendere l'infrastruttura come codice con i modelli Bicep
- Implementare architetture complesse con più servizi
- Ottimizzare le prestazioni e l'affidabilità della distribuzione

#### Concetti chiave da padroneggiare
- Struttura e moduli dei modelli Bicep
- Dipendenze e ordine delle risorse
- Strategie di distribuzione (blue-green, aggiornamenti progressivi)
- Distribuzioni in più aree geografiche
- Migrazioni di database e gestione dei dati

#### Esercizi pratici

**Esercizio 3.1: Infrastruttura personalizzata**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Esercizio 3.2: Applicazione multi-servizio**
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
1. Quali sono i vantaggi dell'utilizzo di Bicep rispetto ai modelli ARM?
2. Come si gestiscono le migrazioni del database nelle distribuzioni azd?
3. Quali strategie esistono per le distribuzioni senza tempi di inattività?
4. Come si gestiscono le dipendenze tra i servizi?
5. Quali aspetti occorre considerare per le distribuzioni in più aree geografiche?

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

#### Esercizi pratici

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
1. Quali fattori dovrebbero influenzare le decisioni di selezione degli SKU?
2. Come si verifica la disponibilità delle risorse di Azure prima della distribuzione?
3. Quali sono i componenti chiave di un sistema di controlli preliminari?
4. Come si stimano e controllano i costi di distribuzione?
5. Quali attività di monitoraggio sono essenziali per la pianificazione della capacità?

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
- Ripristino di emergenza e continuità operativa

#### Esercizi pratici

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
3. Quali metriche di monitoraggio sono fondamentali per individuare tempestivamente i problemi?
4. Come si implementano procedure efficaci di ripristino di emergenza?
5. Quali sono i componenti chiave di un piano di risposta agli incidenti?

### Modulo 6: Argomenti avanzati e procedure consigliate (Settimane 7-8)

#### Obiettivi di apprendimento
- Implementare modelli di distribuzione di livello aziendale
- Padroneggiare l'integrazione CI/CD e l'automazione
- Sviluppare modelli personalizzati e contribuire alla community
- Comprendere i requisiti avanzati di sicurezza e conformità

#### Concetti chiave da padroneggiare
- CI/Modelli di integrazione delle pipeline CD
- Sviluppo e distribuzione di modelli personalizzati
- Governance e conformità aziendali
- Configurazioni avanzate di rete e sicurezza
- Ottimizzazione delle prestazioni e gestione dei costi

#### Esercizi pratici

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
2. Quali sono le considerazioni chiave per lo sviluppo di modelli personalizzati?
3. Come si implementano governance e conformità nelle distribuzioni azd?
4. Quali sono le procedure consigliate per le distribuzioni su scala aziendale?
5. Come si contribuisce efficacemente alla community di azd?

## Progetti pratici

### Progetto 1: Sito web portfolio personale
**Complessità**: Principiante  
**Durata**: 1-2 settimane

Creare e distribuire un sito web portfolio personale utilizzando:
- Hosting di siti web statici in Azure Storage
- Configurazione di un dominio personalizzato
- Integrazione CDN per prestazioni globali
- Pipeline di distribuzione automatizzata

**Risultati finali**:
- Sito web funzionante distribuito in Azure
- Modello azd personalizzato per la distribuzione di portfolio
- Documentazione del processo di distribuzione
- Analisi dei costi e raccomandazioni per l'ottimizzazione

### Progetto 2: Applicazione per la gestione delle attività
**Complessità**: Intermedio  
**Durata**: 2-3 settimane

Creare un'applicazione completa per la gestione delle attività con:
- Frontend React distribuito in App Service
- Backend API Node.js con autenticazione
- Database PostgreSQL con migrazioni
- Monitoraggio con Application Insights

**Risultati finali**:
- Applicazione completa con autenticazione utente
- Schema del database e script di migrazione
- Dashboard di monitoraggio e regole di avviso
- Configurazione di distribuzione multi-ambiente

### Progetto 3: Piattaforma e-commerce basata su microservizi
**Complessità**: Avanzato  
**Durata**: 4-6 settimane

Progettare e implementare una piattaforma e-commerce basata su microservizi:
- Più servizi API (catalogo, ordini, pagamenti, utenti)
- Integrazione di code di messaggi con Service Bus
- Cache Redis per l'ottimizzazione delle prestazioni
- Registrazione e monitoraggio completi

**Esempio di riferimento**: Vedere [Architettura a microservizi](../../../examples/container-app/microservices) per un esempio didattico con due servizi e una guida alla distribuzione. Code, persistenza, autenticazione, elaborazione dei pagamenti e rafforzamento per la produzione sono attività progettuali separate.

**Risultati finali**:
- Architettura completa a microservizi
- Modelli di comunicazione tra servizi
- Test e ottimizzazione delle prestazioni
- Implementazione della sicurezza pronta per la produzione

## Valutazione e certificazione

### Verifiche delle conoscenze

Completare queste valutazioni dopo ogni modulo:

**Valutazione del modulo 1**: Concetti fondamentali e installazione
- Domande a scelta multipla sui concetti fondamentali
- Attività pratiche di installazione e configurazione
- Semplice esercizio di distribuzione

**Valutazione del modulo 2**: Configurazione e ambienti
- Scenari di gestione degli ambienti
- Esercizi di risoluzione dei problemi di configurazione
- Implementazione della configurazione di sicurezza

**Valutazione del modulo 3**: Distribuzione e provisioning
- Sfide di progettazione dell'infrastruttura
- Scenari di distribuzione multi-servizio
- Esercizi di ottimizzazione delle prestazioni

**Valutazione del modulo 4**: Convalida prima della distribuzione
- Casi di studio sulla pianificazione della capacità
- Scenari di ottimizzazione dei costi
- Implementazione della pipeline di convalida

**Valutazione del modulo 5**: Risoluzione dei problemi e debug
- Esercizi di diagnosi dei problemi
- Attività di implementazione del monitoraggio
- Simulazioni di risposta agli incidenti

**Valutazione del modulo 6**: Argomenti avanzati
- CI/Progettazione di pipeline CD
- Sviluppo di modelli personalizzati
- Scenari di architettura aziendale

### Progetto finale di sintesi

Progettare e implementare una soluzione completa che dimostri la padronanza di tutti i concetti:

**Requisiti**:
- Architettura applicativa multi-livello
- Più ambienti di distribuzione
- Monitoraggio e avvisi completi
- Implementazione della sicurezza e della conformità
- Ottimizzazione dei costi e delle prestazioni
- Documentazione e procedure operative complete

**Criteri di valutazione**:
- Qualità dell'implementazione tecnica
- Completezza della documentazione
- Rispetto della sicurezza e delle procedure consigliate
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
- [Account gratuito di Azure](https://azure.microsoft.com/free/)
- [Piano gratuito di Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Strumenti aggiuntivi
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pacchetto di estensioni Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Consigli sul programma di studio

### Studio a tempo pieno (8 settimane)
- **Settimane 1-2**: Moduli 1-2 (Introduzione, configurazione)
- **Settimane 3-4**: Moduli 3-4 (Distribuzione, preparazione alla distribuzione)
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

### Checklist di completamento dei capitoli

Monitora i progressi in ogni capitolo con questi risultati misurabili:

#### 📚 Capitolo 1: Fondamenti e avvio rapido
- [ ] **Installazione completata**: AZD installato e verificato sulla piattaforma
- [ ] **Prima distribuzione**: Modello todo-nodejs-mongo distribuito correttamente
- [ ] **Configurazione dell'ambiente**: Prime variabili di ambiente configurate
- [ ] **Esplorazione delle risorse**: Risorse distribuite esplorate nel portale di Azure
- [ ] **Padronanza dei comandi**: Uso sicuro dei comandi AZD di base

#### 🤖 Capitolo 2: Sviluppo incentrato sull'IA  
- [ ] **Distribuzione di modelli IA**: azure-search-openai-demo distribuito correttamente
- [ ] **Implementazione RAG**: Indicizzazione e recupero dei documenti configurati
- [ ] **Configurazione dei modelli**: Più modelli IA configurati per finalità diverse
- [ ] **Monitoraggio IA**: Application Insights implementato per i carichi di lavoro IA
- [ ] **Ottimizzazione delle prestazioni**: Prestazioni dell'applicazione IA ottimizzate

#### ⚙️ Capitolo 3: Configurazione e autenticazione
- [ ] **Configurazione multi-ambiente**: Ambienti dev, staging e prod configurati
- [ ] **Implementazione della sicurezza**: Autenticazione con identità gestita configurata
- [ ] **Gestione dei segreti**: Azure Key Vault integrato per i dati sensibili
- [ ] **Gestione dei parametri**: Configurazioni specifiche per ambiente create
- [ ] **Padronanza dell'autenticazione**: Modelli di accesso sicuro implementati

#### 🏗️ Capitolo 4: Infrastruttura come codice e distribuzione
- [ ] **Creazione di modelli personalizzati**: Modello di applicazione multi-servizio realizzato
- [ ] **Padronanza di Bicep**: Componenti infrastrutturali modulari e riutilizzabili creati
- [ ] **Automazione della distribuzione**: Hook pre-/e post-distribuzione implementati
- [ ] **Progettazione dell'architettura**: Architettura complessa a microservizi distribuita
- [ ] **Ottimizzazione dei modelli**: Modelli ottimizzati per prestazioni e costi

#### 🎯 Capitolo 5: Soluzioni IA multi-agente
- [ ] **Revisione dell'architettura retail**: Componenti applicativi mancanti individuati e relativa implementazione e convalida pianificate
- [ ] **Personalizzazione degli agenti**: Comportamenti degli agenti Customer e Inventory modificati
- [ ] **Scalabilità dell'architettura**: Bilanciamento del carico e scalabilità automatica implementati
- [ ] **Monitoraggio della produzione**: Monitoraggio e avvisi completi configurati
- [ ] **Ottimizzazione delle prestazioni**: Prestazioni del sistema multi-agente ottimizzate

#### 🔍 Capitolo 6: Convalida e pianificazione prima della distribuzione
- [ ] **Analisi della capacità**: Requisiti delle risorse delle applicazioni analizzati
- [ ] **Ottimizzazione degli SKU**: Piani di servizio convenienti selezionati
- [ ] **Automazione della convalida**: Script di controllo prima della distribuzione implementati
- [ ] **Pianificazione dei costi**: Stime dei costi di distribuzione e budget creati
- [ ] **Valutazione dei rischi**: Rischi di distribuzione individuati e mitigati

#### 🚨 Capitolo 7: Risoluzione dei problemi e debug
- [ ] **Competenze diagnostiche**: Distribuzioni intenzionalmente non funzionanti sottoposte a debug con successo
- [ ] **Analisi dei log**: Azure Monitor e Application Insights utilizzati efficacemente
- [ ] **Ottimizzazione delle prestazioni**: Applicazioni lente ottimizzate
- [ ] **Procedure di ripristino**: Backup e ripristino di emergenza implementati
- [ ] **Configurazione del monitoraggio**: Monitoraggio proattivo e avvisi creati

#### 🏢 Capitolo 8: Modelli per la produzione e le aziende
- [ ] **Sicurezza aziendale**: Modelli di sicurezza completi implementati
- [ ] **Struttura di governance**: Azure Policy e gestione delle risorse configurate
- [ ] **Monitoraggio avanzato**: Dashboard e avvisi automatizzati creati
- [ ] **CI/Integrazione CD**: Pipeline di distribuzione automatizzate realizzate
- [ ] **Implementazione della conformità**: Requisiti di conformità aziendale soddisfatti

### Calendario di apprendimento e tappe fondamentali

#### Settimane 1-2: costruire le basi
- **Tappa fondamentale**: Prima applicazione IA distribuita con AZD
- **Convalida**: Applicazione funzionante accessibile tramite URL pubblico
- **Competenze**: Flussi di lavoro AZD di base e integrazione dei servizi IA

#### Settimane 3-4: padronanza della configurazione
- **Tappa fondamentale**: Distribuzione multi-ambiente con autenticazione sicura
- **Convalida**: Stessa applicazione distribuita in dev/staging/prod
- **Competenze**: Gestione degli ambienti e implementazione della sicurezza

#### Settimane 5-6: competenze infrastrutturali
- **Tappa fondamentale**: Modello personalizzato per un'applicazione complessa multi-servizio
- **Convalida**: Modello riutilizzabile distribuito da un altro membro del team
- **Competenze**: Padronanza di Bicep e automazione dell'infrastruttura

#### Settimane 7-8: implementazione IA avanzata
- **Tappa fondamentale**: Soluzione IA multi-agente pronta per la produzione
- **Convalida**: Sistema in grado di gestire carichi reali con monitoraggio
- **Competenze**: Orchestrazione multi-agente e ottimizzazione delle prestazioni

#### Settimane 9-10: preparazione alla produzione
- **Tappa fondamentale**: Distribuzione di livello aziendale con conformità completa
- **Convalida**: Revisione della sicurezza e audit di ottimizzazione dei costi superati
- **Competenze**: Governance, monitoraggio e CI/Integrazione CD

### Valutazione e certificazione

#### Metodi di verifica delle conoscenze
1. **Distribuzioni pratiche**: Applicazioni funzionanti per ogni capitolo
2. **Revisioni del codice**: Valutazione della qualità di modelli e configurazioni
3. **Risoluzione dei problemi**: Scenari e soluzioni per la risoluzione dei problemi
4. **Insegnamento tra pari**: Spiega i concetti ad altri studenti
5. **Contributo alla community**: Condividi modelli o miglioramenti

#### Risultati dello sviluppo professionale
- **Progetti per il portfolio**: Distribuzioni di apprendimento ed esercizi di architettura; la prontezza per la produzione richiede un'implementazione e una revisione separate
- **Competenze tecniche**: Competenza in AZD e nelle distribuzioni di IA secondo gli standard di settore
- **Capacità di risolvere i problemi**: Risoluzione dei problemi e ottimizzazione in autonomia
- **Riconoscimento nella community**: Partecipazione attiva alla community degli sviluppatori Azure
- **Avanzamento professionale**: Competenze direttamente applicabili ai ruoli nel cloud e nell'IA

#### Metriche di successo
- **Percentuale di successo delle distribuzioni**: >95% di distribuzioni riuscite
- **Tempo di risoluzione dei problemi**: <30 minuti per i problemi più comuni
- **Ottimizzazione delle prestazioni**: Miglioramenti dimostrabili in termini di costi e prestazioni
- **Revisione della sicurezza**: Documenta i controlli e le lacune rimanenti rispetto ai requisiti della tua organizzazione; il completamento del corso non certifica la conformità
- **Trasferimento delle conoscenze**: Capacità di fare da mentore ad altri sviluppatori

### Apprendimento continuo e partecipazione alla community

#### Rimani aggiornato
- **Aggiornamenti di Azure**: Segui le note di rilascio di Azure Developer CLI
- **Eventi della community**: Partecipa agli eventi per sviluppatori Azure e IA
- **Documentazione**: Contribuisci alla documentazione e agli esempi della community
- **Ciclo di feedback**: Fornisci feedback sui contenuti del corso e sui servizi Azure

#### Sviluppo professionale
- **Rete professionale**: Entra in contatto con esperti di Azure e IA
- **Opportunità di intervento**: Presenta ciò che hai imparato a conferenze o incontri
- **Contributi open source**: Contribuisci ai modelli e agli strumenti AZD
- **Mentoring**: Guida altri sviluppatori nel loro percorso di apprendimento di AZD

---

**Navigazione dei capitoli:**
- **📚 Pagina iniziale del corso**: [AZD For Beginners](../README.md)
- **📖 Inizia a imparare**: [Capitolo 1: Fondamenti e avvio rapido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Monitoraggio dei progressi**: Monitora i tuoi progressi nel percorso formativo completo di 8 capitoli
- **🤝 Community**: [Azure Discord](https://discord.gg/microsoft-azure) per ricevere supporto e partecipare alle discussioni

**Monitoraggio dei progressi di studio**: Usa questa guida strutturata per padroneggiare Azure Developer CLI attraverso un apprendimento progressivo e pratico, con risultati misurabili e vantaggi per lo sviluppo professionale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->