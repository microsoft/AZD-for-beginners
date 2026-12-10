# Ghid de studiu - Obiective de învățare cuprinzătoare

**Navigarea traseului de învățare**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../README.md)
- **📖 Începe să înveți**: [Capitolul 1: Fundamente și pornire rapidă](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Urmărirea progresului**: [Finalizarea cursului](../README.md#-course-completion--certification)

## Introducere

Acest ghid de studiu cuprinzător oferă obiective de învățare structurate, concepte-cheie, exerciții practice și materiale de evaluare pentru a te ajuta să stăpânești Azure Developer CLI (azd). Folosește acest ghid pentru a-ți urmări progresul și a te asigura că ai parcurs toate subiectele esențiale.

## Obiective de învățare

După parcurgerea acestui ghid de studiu, vei putea:
- Să stăpânești toate conceptele fundamentale și avansate din Azure Developer CLI
- Să dezvolți abilități practice pentru implementarea și gestionarea aplicațiilor Azure
- Să capeți încredere în depanarea și optimizarea implementărilor
- Să înțelegi practicile de implementare pregătite pentru producție și aspectele de securitate

## Rezultate ale învățării

După parcurgerea tuturor secțiunilor acestui ghid de studiu, vei putea:
- Să proiectezi, să implementezi și să gestionezi arhitecturi complete de aplicații folosind azd
- Să implementezi strategii cuprinzătoare de monitorizare, securitate și optimizare a costurilor
- Să depanezi independent probleme complexe de implementare
- Să creezi șabloane personalizate și să contribui la comunitatea azd

## Structura de învățare în 8 capitole

### Capitolul 1: Fundamente și pornire rapidă (Săptămâna 1)
**Durată**: 30-45 de minute | **Complexitate**: ⭐

#### Obiective de învățare
- Să înțelegi conceptele de bază și terminologia Azure Developer CLI
- Să instalezi și să configurezi cu succes AZD pe platforma ta de dezvoltare
- Să implementezi prima aplicație folosind un șablon existent
- Să navighezi eficient în interfața de linie de comandă AZD

#### Concepte-cheie de stăpânit
- Structura și componentele proiectului AZD (azure.yaml, infra/, src/)
- Fluxuri de lucru pentru implementare bazate pe șabloane
- Noțiuni de bază despre configurarea mediului
- Gestionarea grupurilor de resurse și a abonamentelor

#### Exerciții practice
1. **Verificarea instalării**: Instalează AZD și verifică folosind `azd version`
2. **Prima implementare**: Implementează cu succes șablonul todo-nodejs-mongo
3. **Configurarea mediului**: Configurează primele variabile de mediu
4. **Explorarea resurselor**: Navighează prin resursele implementate în Azure Portal

#### Întrebări de evaluare
- Care sunt componentele de bază ale unui proiect AZD?
- Cum inițializezi un proiect nou pornind de la un șablon?
- Care este diferența dintre `azd up` și `azd deploy`?
- Cum gestionezi mai multe medii cu AZD?

---

### Capitolul 2: Dezvoltare orientată pe AI (Săptămâna 2)
**Durată**: 4-5 ore, inclusiv atelierul | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Să integrezi serviciile Microsoft Foundry în fluxurile de lucru AZD
- Să folosești pachetul GA `microsoft.foundry` cu AZD 1.37.0+ pentru dezvoltarea cu agenți găzduiți
- Să implementezi și să configurezi aplicații bazate pe AI
- Să înțelegi tiparele de implementare RAG (generare augmentată prin recuperare)
- Să gestionezi implementările și scalarea modelelor AI

#### Concepte-cheie de stăpânit
- Integrarea serviciului Microsoft Foundry Models și gestionarea API-urilor
- Configurarea AI Search și indexarea vectorială
- Strategii de implementare a modelelor și planificarea capacității
- Monitorizarea aplicațiilor AI și optimizarea performanței
- Local Agent Inspector comparativ cu trasările din cloud, implementarea codului sursă și gestionarea activelor de evaluare în controlul versiunilor

#### Exerciții practice
1. **Implementarea unui chat AI**: Implementează șablonul azure-search-openai-demo
2. **Implementarea RAG**: Configurează indexarea și recuperarea documentelor
3. **Configurarea modelelor**: Configurează mai multe modele AI cu scopuri diferite
4. **Monitorizarea AI**: Implementează Application Insights pentru sarcinile de lucru AI
5. **Agent găzduit GA**: Urmează [ghidul practic pentru agenți găzduiți](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compară răspunsurile locale și cele din cloud, examinează un rezultat de evaluare și verifică cine este responsabil de curățare

#### Întrebări de evaluare
- Cum configurezi serviciile Microsoft Foundry Models într-un șablon AZD?
- Care sunt componentele-cheie ale unei arhitecturi RAG?
- Cum gestionezi capacitatea și scalarea modelelor AI?
- Ce valori de monitorizare sunt importante pentru aplicațiile AI?
- Ce extensii sunt incluse în `microsoft.foundry` și de ce se instalează separat evaluările?
- De ce testele locale ale agenților generează în continuare costuri pentru modelele Azure?
- Ce lasă în urmă `azd down` atunci când reutilizezi un proiect Foundry existent?

---

### Capitolul 3: Configurare și autentificare (Săptămâna 3)
**Durată**: 45-60 de minute | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Să stăpânești strategiile de configurare și gestionare a mediilor
- Să implementezi modele de autentificare securizată și identitate gestionată
- Să organizezi resursele folosind convenții de denumire adecvate
- Să configurezi implementări pentru mai multe medii (dev, staging, prod)

#### Concepte-cheie de stăpânit
- Ierarhia mediilor și prioritatea configurațiilor
- Identitatea gestionată și autentificarea cu principal de serviciu
- Integrarea Key Vault pentru gestionarea secretelor
- Gestionarea parametrilor specifici mediului

#### Exerciții practice
1. **Configurarea mai multor medii**: Configurează mediile dev, staging și prod
2. **Configurarea securității**: Implementează autentificarea cu identitate gestionată
3. **Gestionarea secretelor**: Integrează Azure Key Vault pentru date sensibile
4. **Gestionarea parametrilor**: Creează configurații specifice mediului

#### Întrebări de evaluare
- Cum configurezi medii diferite cu AZD?
- Care sunt avantajele folosirii identității gestionate în locul principalilor de serviciu?
- Cum gestionezi în siguranță secretele aplicației?
- Care este ierarhia configurațiilor în AZD?

---

### Capitolul 4: Infrastructură ca cod și implementare (Săptămânile 4-5)
**Durată**: 1-1.5 ore | **Complexitate**: ⭐⭐⭐

#### Obiective de învățare
- Să creezi și să personalizezi șabloane de infrastructură Bicep
- Să implementezi tipare și fluxuri de lucru avansate de implementare
- Să înțelegi strategiile de furnizare a resurselor
- Să proiectezi arhitecturi scalabile cu mai multe servicii

- Să implementezi aplicații containerizate folosind Azure Container Apps și AZD


#### Concepte-cheie de stăpânit
- Structura șabloanelor Bicep și bunele practici
- Dependențele dintre resurse și ordinea implementării
- Fișiere de parametri și modularitatea șabloanelor
- Cârlige personalizate și automatizarea implementării
- Tipare de implementare a aplicațiilor containerizate (pornire rapidă, producție, microservicii)

#### Exerciții practice
1. **Crearea unui șablon personalizat**: Construiește un șablon pentru o aplicație cu mai multe servicii
2. **Stăpânirea Bicep**: Creează componente de infrastructură modulare și reutilizabile
3. **Automatizarea implementării**: Implementează cârlige înainte și după implementare
4. **Proiectarea arhitecturii**: Implementează o arhitectură complexă de microservicii
5. **Implementarea aplicațiilor containerizate**: Implementează exemplele [Simple Flask API](../../../examples/container-app/simple-flask-api) și [Microservices Architecture](../../../examples/container-app/microservices) folosind AZD

#### Întrebări de evaluare
- Cum creezi șabloane Bicep personalizate pentru AZD?
- Care sunt bunele practici pentru organizarea codului de infrastructură?
- Cum gestionezi dependențele dintre resurse în șabloane?
- Ce tipare de implementare permit actualizări fără timp de nefuncționare?

---

### Capitolul 5: Soluții AI cu mai mulți agenți (Săptămânile 6-7)
**Durată**: 2-3 ore | **Complexitate**: ⭐⭐⭐⭐

#### Obiective de învățare
- Să proiectezi și să implementezi arhitecturi AI cu mai mulți agenți
- Să orchestrezi coordonarea și comunicarea dintre agenți
- Să implementezi soluții AI pregătite pentru producție, cu monitorizare
- Să înțelegi specializarea agenților și tiparele fluxurilor de lucru
- Să integrezi microservicii containerizate ca parte a soluțiilor cu mai mulți agenți

#### Concepte-cheie de stăpânit
- Tipare de arhitectură cu mai mulți agenți și principii de proiectare
- Protocoale de comunicare între agenți și fluxul de date
- Strategii de echilibrare a încărcării și scalare pentru agenții AI
- Monitorizarea în producție a sistemelor cu mai mulți agenți
- Comunicarea între servicii în medii containerizate

#### Exerciții practice
1. **Analiza arhitecturii de retail**: Analizează proiectul de referință pentru retail și identifică ce componente ale aplicației trebuie implementate înainte de implementare
2. **Personalizarea agenților**: Modifică comportamentul agenților Customer și Inventory
3. **Scalarea arhitecturii**: Implementează echilibrarea încărcării și scalarea automată
4. **Monitorizarea în producție**: Configurează monitorizarea și alertarea cuprinzătoare
5. **Integrarea microserviciilor**: Extinde exemplul [Microservices Architecture](../../../examples/container-app/microservices) pentru a susține fluxuri de lucru bazate pe agenți

#### Întrebări de evaluare
- Cum proiectezi tipare eficiente de comunicare între mai mulți agenți?
- Care sunt aspectele-cheie pentru scalarea sarcinilor de lucru ale agenților AI?
- Cum monitorizezi și depanezi sistemele AI cu mai mulți agenți?
- Ce tipare de producție asigură fiabilitatea agenților AI?

---

### Capitolul 6: Validare și planificare înainte de implementare (Săptămâna 8)
**Durată**: 1 oră | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Să efectuezi planificarea cuprinzătoare a capacității și validarea resurselor
- Să selectezi SKU-uri Azure optime din perspectiva eficienței costurilor
- Să implementezi verificări preliminare și validări automate
- Să planifici implementările folosind strategii de optimizare a costurilor

#### Concepte-cheie de stăpânit
- Cotele resurselor Azure și limitele de capacitate
- Criterii de selectare a SKU-urilor și optimizarea costurilor
- Scripturi automate de validare și testare
- Planificarea implementării și evaluarea riscurilor

#### Exerciții practice
1. **Analiza capacității**: Analizează cerințele de resurse ale aplicațiilor tale
2. **Optimizarea SKU-urilor**: Compară și selectează niveluri de servicii eficiente din punctul de vedere al costurilor
3. **Automatizarea validării**: Implementează scripturi de verificare înainte de implementare
4. **Planificarea costurilor**: Creează estimări ale costurilor și bugete pentru implementare

#### Întrebări de evaluare
- Cum validezi capacitatea Azure înainte de implementare?
- Ce factori influențează deciziile de selectare a SKU-urilor?
- Cum automatizezi validarea înainte de implementare?
- Ce strategii ajută la optimizarea costurilor de implementare?

---

### Capitolul 7: Depanare și depanare interactivă (Săptămâna 9)
**Durată**: 1-1.5 ore | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Să dezvolți abordări sistematice de depanare pentru implementările AZD
- Să rezolvi problemele obișnuite de implementare și configurare
- Să depanezi problemele specifice AI și problemele de performanță
- Să implementezi monitorizare și alertare pentru detectarea proactivă a problemelor

#### Concepte-cheie de stăpânit
- Tehnici de diagnosticare și strategii de jurnalizare
- Tipare obișnuite de eșec și soluțiile acestora
- Monitorizarea și optimizarea performanței
- Proceduri de răspuns la incidente și de recuperare

#### Exerciții practice
1. **Abilități de diagnosticare**: Exersează cu implementări defecte în mod intenționat
2. **Analiza jurnalelor**: Folosește eficient Azure Monitor și Application Insights
3. **Reglarea performanței**: Optimizează aplicațiile cu performanță lentă
4. **Proceduri de recuperare**: Implementează proceduri de backup și recuperare în caz de dezastru

#### Întrebări de evaluare
- Care sunt cele mai frecvente eșecuri ale implementărilor AZD?
- Cum depanezi problemele de autentificare și permisiuni?
- Ce strategii de monitorizare ajută la prevenirea problemelor în producție?
- Cum optimizezi performanța aplicațiilor în Azure?

---

### Capitolul 8: Tipare pentru producție și întreprinderi (Săptămânile 10-11)
**Durată**: 2-3 ore | **Complexitate**: ⭐⭐⭐⭐

#### Obiective de învățare
- Să implementezi strategii de implementare de nivel enterprise
- Să proiectezi tipare de securitate și cadre de conformitate
- Să stabilești monitorizarea, guvernanța și gestionarea costurilor
- Să creezi fluxuri CI/CD scalabile cu integrare AZD
- Să aplici bune practici pentru implementarea în producție a aplicațiilor containerizate (securitate, monitorizare, costuri, CI/CD)

#### Concepte-cheie de stăpânit
- Cerințe de securitate și conformitate pentru întreprinderi
- Cadre de guvernanță și implementarea politicilor
- Monitorizare avansată și gestionarea costurilor
- Integrarea CI/CD și fluxuri de implementare automatizate
- Strategii de implementare blue-green și canary pentru sarcini de lucru containerizate

#### Exerciții practice
1. **Securitate enterprise**: Implementează tipare de securitate cuprinzătoare
2. **Cadru de guvernanță**: Configurează Azure Policy și gestionarea resurselor
3. **Monitorizare avansată**: Creează tablouri de bord și alertare automată
4. **Integrare CI/CD**: Creează fluxuri de implementare automatizate
5. **Container Apps pentru producție**: Aplică măsuri de securitate, monitorizare și optimizare a costurilor exemplului [Microservices Architecture](../../../examples/container-app/microservices)

#### Întrebări de evaluare
- Cum implementezi securitatea enterprise în implementările AZD?
- Ce tipare de guvernanță asigură conformitatea și controlul costurilor?
- Cum proiectezi monitorizarea scalabilă pentru sistemele de producție?
- Ce tipare CI/CD funcționează cel mai bine cu fluxurile de lucru AZD?

#### Obiective de învățare
- Să înțelegi elementele fundamentale și conceptele de bază ale Azure Developer CLI
- Să instalezi și să configurezi cu succes azd în mediul tău de dezvoltare
- Să finalizezi prima implementare folosind un șablon existent
- Să navighezi prin structura proiectului azd și să înțelegi componentele-cheie

#### Concepte-cheie de stăpânit
- Șabloane, medii și servicii
- Structura configurației azure.yaml
- Comenzi azd de bază (init, up, down, deploy)
- Principiile infrastructurii ca cod
- Autentificarea și autorizarea Azure

#### Exerciții practice

**Exercițiul 1.1: Instalare și configurare**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Exercițiul 1.2: Prima implementare**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**Exercițiul 1.3: Analiza structurii proiectului**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Întrebări de autoevaluare
1. Care sunt cele trei concepte de bază ale arhitecturii azd?
2. Care este scopul fișierului azure.yaml?
3. Cum ajută mediile la gestionarea diferitelor destinații de implementare?
4. Ce metode de autentificare pot fi folosite cu azd?
5. Ce se întâmplă când rulezi `azd up` pentru prima dată?

---

## Urmărirea progresului și cadrul de evaluare
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Exercițiul 2.2: Configurare avansată**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Exercițiul 2.3: Configurarea securității**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Întrebări de autoevaluare
1. Cum gestionează azd prioritatea variabilelor de mediu?
2. Ce sunt cârligele de implementare și când ar trebui să le folosești?
3. Cum configurezi SKU-uri diferite pentru medii diferite?
4. Care sunt implicațiile asupra securității ale diferitelor metode de autentificare?
5. Cum gestionezi secretele și datele sensibile de configurare?

### Modulul 3: Implementare și furnizare (Săptămâna 4)

#### Obiective de învățare
- Să stăpânești fluxurile de implementare și bunele practici
- Să înțelegi infrastructura ca cod folosind șabloane Bicep
- Să implementezi arhitecturi complexe cu mai multe servicii
- Să optimizezi performanța și fiabilitatea implementării

#### Concepte-cheie de stăpânit
- Structura șabloanelor Bicep și modulele
- Dependențele dintre resurse și ordonarea acestora
- Strategii de implementare (blue-green, actualizări progresive)
- Implementări în mai multe regiuni
- Migrarea bazelor de date și gestionarea datelor

#### Exerciții practice

**Exercițiul 3.1: Infrastructură personalizată**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Exercițiul 3.2: Aplicație cu mai multe servicii**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercițiul 3.3: Integrarea bazei de date**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Întrebări de autoevaluare
1. Care sunt avantajele utilizării Bicep în locul șabloanelor ARM?
2. Cum gestionați migrările bazei de date în implementările azd?
3. Ce strategii există pentru implementări fără întreruperea serviciului?
4. Cum gestionați dependențele dintre servicii?
5. Ce aspecte trebuie luate în considerare pentru implementările în mai multe regiuni?

### Modulul 4: Validarea înainte de implementare (săptămâna 5)

#### Obiective de învățare
- Implementarea unor verificări complete înainte de implementare
- Stăpânirea planificării capacității și a validării resurselor
- Înțelegerea selectării SKU-urilor și a optimizării costurilor
- Crearea unor pipeline-uri de validare automatizate

#### Concepte-cheie de stăpânit
- Cotele și limitele resurselor Azure
- Criteriile de selectare a SKU-urilor și implicațiile asupra costurilor
- Scripturi și instrumente de validare automatizată
- Metodologii de planificare a capacității
- Testarea și optimizarea performanței

#### Exerciții practice

**Exercițiul 4.1: Planificarea capacității**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Exercițiul 4.2: Validare înainte de lansare**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Exercițiul 4.3: Optimizarea SKU-urilor**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Întrebări de autoevaluare
1. Ce factori ar trebui să influențeze deciziile de selectare a SKU-urilor?
2. Cum validați disponibilitatea resurselor Azure înainte de implementare?
3. Care sunt componentele-cheie ale unui sistem de verificare înainte de lansare?
4. Cum estimați și controlați costurile de implementare?
5. Ce monitorizare este esențială pentru planificarea capacității?

### Modulul 5: Depanare și depanare (săptămâna 6)

#### Obiective de învățare
- Stăpânirea metodologiilor sistematice de depanare
- Dezvoltarea expertizei în depanarea problemelor complexe de implementare
- Implementarea monitorizării și alertării complete
- Crearea procedurilor de răspuns la incidente și de recuperare

#### Concepte-cheie de stăpânit
- Tipare comune de eșec al implementării
- Tehnici de analiză și corelare a jurnalelor
- Monitorizarea și optimizarea performanței
- Detectarea și gestionarea incidentelor de securitate
- Recuperarea în caz de dezastru și continuitatea activității

#### Exerciții practice

**Exercițiul 5.1: Scenarii de depanare**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercițiul 5.2: Implementarea monitorizării**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Exercițiul 5.3: Răspunsul la incidente**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Întrebări de autoevaluare
1. Care este abordarea sistematică pentru depanarea implementărilor azd?
2. Cum corelați jurnalele din mai multe servicii și resurse?
3. Ce valori de monitorizare sunt cele mai importante pentru detectarea timpurie a problemelor?
4. Cum implementați proceduri eficiente de recuperare în caz de dezastru?
5. Care sunt componentele-cheie ale unui plan de răspuns la incidente?

### Modulul 6: Subiecte avansate și bune practici (săptămânile 7-8)

#### Obiective de învățare
- Implementarea tiparelor de implementare de nivel enterprise
- Stăpânirea integrării și automatizării CI/CD
- Dezvoltarea de șabloane personalizate și contribuția la comunitate
- Înțelegerea cerințelor avansate de securitate și conformitate

#### Concepte-cheie de stăpânit
- Tipare de integrare a pipeline-urilor CI/CD
- Dezvoltarea și distribuirea șabloanelor personalizate
- Guvernanță și conformitate la nivel enterprise
- Configurații avansate de rețea și securitate
- Optimizarea performanței și gestionarea costurilor

#### Exerciții practice

**Exercițiul 6.1: Integrarea CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Exercițiul 6.2: Dezvoltarea de șabloane personalizate**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Exercițiul 6.3: Implementarea la nivel enterprise**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Întrebări de autoevaluare
1. Cum integrați azd în fluxurile de lucru CI/CD existente?
2. Care sunt aspectele-cheie de luat în considerare la dezvoltarea șabloanelor personalizate?
3. Cum implementați guvernanța și conformitatea în implementările azd?
4. Care sunt cele mai bune practici pentru implementările la scară enterprise?
5. Cum contribuiți eficient la comunitatea azd?

## Proiecte practice

### Proiectul 1: Site web de portofoliu personal
**Complexitate**: Începător  
**Durată**: 1-2 săptămâni

Construiți și implementați un site web de portofoliu personal folosind:
- Găzduire de site-uri web statice în Azure Storage
- Configurarea unui domeniu personalizat
- Integrarea CDN pentru performanță globală
- Pipeline de implementare automatizat

**Rezultate**:
- Site web funcțional implementat în Azure
- Șablon azd personalizat pentru implementarea portofoliilor
- Documentația procesului de implementare
- Analiza costurilor și recomandări de optimizare

### Proiectul 2: Aplicație de gestionare a sarcinilor
**Complexitate**: Intermediar  
**Durată**: 2-3 săptămâni

Creați o aplicație completă de gestionare a sarcinilor, cu:
- Frontend React implementat în App Service
- Backend API Node.js cu autentificare
- Bază de date PostgreSQL cu migrări
- Monitorizare Application Insights

**Rezultate**:
- Aplicație completă cu autentificarea utilizatorilor
- Schemă de bază de date și scripturi de migrare
- Tablouri de bord pentru monitorizare și reguli de alertare
- Configurație de implementare pentru mai multe medii

### Proiectul 3: Platformă de comerț electronic bazată pe microservicii
**Complexitate**: Avansat  
**Durată**: 4-6 săptămâni

Proiectați și implementați o platformă de comerț electronic bazată pe microservicii:
- Mai multe servicii API (catalog, comenzi, plăți, utilizatori)
- Integrarea cozii de mesaje cu Service Bus
- Cache Redis pentru optimizarea performanței
- Înregistrare în jurnal și monitorizare complete

**Exemplu de referință**: Consultați [Arhitectura microserviciilor](../../../examples/container-app/microservices) pentru un exemplu didactic cu două servicii și un ghid de implementare. Cozile, persistența, autentificarea, procesarea plăților și consolidarea pentru producție sunt activități separate ale proiectului.

**Rezultate**:
- Arhitectură completă de microservicii
- Tipare de comunicare între servicii
- Testarea și optimizarea performanței
- Implementare de securitate pregătită pentru producție

## Evaluare și certificare

### Verificări ale cunoștințelor

Completați aceste evaluări după fiecare modul:

**Evaluarea modulului 1**: Concepte de bază și instalare
- Întrebări cu variante multiple despre conceptele de bază
- Sarcini practice de instalare și configurare
- Exercițiu simplu de implementare

**Evaluarea modulului 2**: Configurare și medii
- Scenarii de gestionare a mediilor
- Exerciții de depanare a configurării
- Implementarea configurării de securitate

**Evaluarea modulului 3**: Implementare și asigurarea resurselor
- Provocări de proiectare a infrastructurii
- Scenarii de implementare cu mai multe servicii
- Exerciții de optimizare a performanței

**Evaluarea modulului 4**: Validarea înainte de implementare
- Studii de caz privind planificarea capacității
- Scenarii de optimizare a costurilor
- Implementarea unui pipeline de validare

**Evaluarea modulului 5**: Depanare și depanare
- Exerciții de diagnosticare a problemelor
- Sarcini de implementare a monitorizării
- Simulări de răspuns la incidente

**Evaluarea modulului 6**: Subiecte avansate
- Proiectarea pipeline-urilor CI/CD
- Dezvoltarea de șabloane personalizate
- Scenarii de arhitectură enterprise

### Proiect final de sinteză

Proiectați și implementați o soluție completă care demonstrează stăpânirea tuturor conceptelor:

**Cerințe**:
- Arhitectură de aplicație pe mai multe niveluri
- Mai multe medii de implementare
- Monitorizare și alertare complete
- Implementarea securității și conformității
- Optimizarea costurilor și ajustarea performanței
- Documentație și ghiduri operaționale complete

**Criterii de evaluare**:
- Calitatea implementării tehnice
- Exhaustivitatea documentației
- Respectarea securității și a celor mai bune practici
- Optimizarea performanței și a costurilor
- Eficacitatea depanării și a monitorizării

## Resurse de studiu și referințe

### Documentație oficială
- [Documentația Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentația Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centrul de arhitectură Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Resurse comunitare
- [Galeria de șabloane AZD](https://azure.github.io/awesome-azd/)
- [Organizația Azure-Samples de pe GitHub](https://github.com/Azure-Samples)
- [Depozitul GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)

### Medii de exersare
- [Cont Azure gratuit](https://azure.microsoft.com/free/)
- [Nivel gratuit Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Instrumente suplimentare
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pachetul de extensii Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomandări privind programul de studiu

### Studiu cu normă întreagă (8 săptămâni)
- **Săptămânile 1-2**: Modulele 1-2 (Primii pași, Configurare)
- **Săptămânile 3-4**: Modulele 3-4 (Implementare, Pregătirea implementării)
- **Săptămânile 5-6**: Modulele 5-6 (Depanare, Subiecte avansate)
- **Săptămânile 7-8**: Proiecte practice și evaluarea finală

### Studiu cu jumătate de normă (16 săptămâni)
- **Săptămânile 1-4**: Modulul 1 (Primii pași)
- **Săptămânile 5-7**: Modulul 2 (Configurare și medii)
- **Săptămânile 8-10**: Modulul 3 (Implementare și asigurarea resurselor)
- **Săptămânile 11-12**: Modulul 4 (Validarea înainte de implementare)
- **Săptămânile 13-14**: Modulul 5 (Depanare și depanare)
- **Săptămânile 15-16**: Modulul 6 (Subiecte avansate și evaluare)

---

## Urmărirea progresului și cadrul de evaluare

### Listă de verificare pentru finalizarea capitolelor

Urmăriți-vă progresul pentru fiecare capitol folosind aceste rezultate măsurabile:

#### 📚 Capitolul 1: Fundamente și pornire rapidă
- [ ] **Instalare finalizată**: AZD instalat și verificat pe platforma dvs.
- [ ] **Prima implementare**: Șablonul todo-nodejs-mongo implementat cu succes
- [ ] **Configurarea mediului**: Primele variabile de mediu configurate
- [ ] **Explorarea resurselor**: Resursele implementate explorate în Azure Portal
- [ ] **Stăpânirea comenzilor**: Utilizarea comenzilor AZD de bază este familiară

#### 🤖 Capitolul 2: Dezvoltare bazată pe AI  
- [ ] **Implementarea șablonului AI**: azure-search-openai-demo implementat cu succes
- [ ] **Implementarea RAG**: Indexarea și recuperarea documentelor configurate
- [ ] **Configurarea modelelor**: Mai multe modele AI configurate pentru scopuri diferite
- [ ] **Monitorizarea AI**: Application Insights implementat pentru sarcinile de lucru AI
- [ ] **Optimizarea performanței**: Performanța aplicației AI ajustată

#### ⚙️ Capitolul 3: Configurare și autentificare
- [ ] **Configurarea mai multor medii**: Mediile dev, staging și prod configurate
- [ ] **Implementarea securității**: Autentificarea cu identitate gestionată configurată
- [ ] **Gestionarea secretelor**: Azure Key Vault integrat pentru datele sensibile
- [ ] **Gestionarea parametrilor**: Configurații specifice mediilor create
- [ ] **Stăpânirea autentificării**: Tipare de acces securizat implementate

#### 🏗️ Capitolul 4: Infrastructură ca cod și implementare
- [ ] **Crearea unui șablon personalizat**: Șablon de aplicație cu mai multe servicii creat
- [ ] **Stăpânirea Bicep**: Componente de infrastructură modulare și reutilizabile create
- [ ] **Automatizarea implementării**: Hook-uri înainte și după implementare configurate
- [ ] **Proiectarea arhitecturii**: Arhitectură complexă de microservicii implementată
- [ ] **Optimizarea șabloanelor**: Șabloane optimizate pentru performanță și costuri

#### 🎯 Capitolul 5: Soluții AI cu mai mulți agenți
- [ ] **Revizuirea arhitecturii retailului**: Componentele lipsă ale aplicației identificate, iar implementarea și validarea acestora planificate
- [ ] **Personalizarea agenților**: Comportamentele agenților Customer și Inventory modificate
- [ ] **Scalarea arhitecturii**: Echilibrarea încărcării și scalarea automată implementate
- [ ] **Monitorizarea producției**: Monitorizarea și alertarea complete configurate
- [ ] **Ajustarea performanței**: Performanța sistemului cu mai mulți agenți optimizată

#### 🔍 Capitolul 6: Validare și planificare înainte de implementare
- [ ] **Analiza capacității**: Cerințele de resurse ale aplicațiilor analizate
- [ ] **Optimizarea SKU-urilor**: Niveluri de servicii rentabile selectate
- [ ] **Automatizarea validării**: Scripturi de verificare înainte de implementare create
- [ ] **Planificarea costurilor**: Estimări ale costurilor de implementare și bugete create
- [ ] **Evaluarea riscurilor**: Riscurile de implementare identificate și atenuate

#### 🚨 Capitolul 7: Depanare și depanare
- [ ] **Competențe de diagnosticare**: Implementări defecte intenționat depanate cu succes
- [ ] **Analiza jurnalelor**: Azure Monitor și Application Insights utilizate eficient
- [ ] **Ajustarea performanței**: Aplicații cu performanță lentă optimizate
- [ ] **Proceduri de recuperare**: Copierea de rezervă și recuperarea în caz de dezastru implementate
- [ ] **Configurarea monitorizării**: Monitorizare proactivă și alertare create

#### 🏢 Capitolul 8: Tipare pentru producție și mediul enterprise
- [ ] **Securitate enterprise**: Tipare complete de securitate implementate
- [ ] **Cadru de guvernanță**: Azure Policy și gestionarea resurselor configurate
- [ ] **Monitorizare avansată**: Tablouri de bord și alertare automatizată create
- [ ] **Integrarea CI/CD**: Pipeline-uri de implementare automatizate create
- [ ] **Implementarea conformității**: Cerințele de conformitate enterprise îndeplinite

### Calendarul învățării și etapele importante

#### Săptămânile 1-2: Construirea fundamentelor
- **Etapă importantă**: Prima aplicație AI implementată folosind AZD
- **Validare**: Aplicație funcțională accesibilă prin URL public
- **Competențe**: Fluxuri de lucru AZD de bază și integrarea serviciilor AI

#### Săptămânile 3-4: Stăpânirea configurării
- **Etapă importantă**: Implementare în mai multe medii cu autentificare securizată
- **Validare**: Aceeași aplicație implementată în dev/staging/prod
- **Competențe**: Gestionarea mediilor și implementarea securității

#### Săptămânile 5-6: Expertiză în infrastructură
- **Etapă importantă**: Șablon personalizat pentru o aplicație complexă cu mai multe servicii
- **Validare**: Șablon reutilizabil implementat de un alt membru al echipei
- **Competențe**: Stăpânirea Bicep și automatizarea infrastructurii

#### Săptămânile 7-8: Implementare AI avansată
- **Etapă importantă**: Soluție AI cu mai mulți agenți, pregătită pentru producție
- **Validare**: Sistemul gestionează încărcări din lumea reală și dispune de monitorizare
- **Competențe**: Orchestrarea mai multor agenți și optimizarea performanței

#### Săptămânile 9-10: Pregătirea pentru producție
- **Etapă importantă**: Implementare de nivel enterprise, cu conformitate completă
- **Validare**: Trece evaluarea de securitate și auditul de optimizare a costurilor
- **Competențe**: Guvernanță, monitorizare și integrare CI/CD

### Evaluare și certificare

#### Metode de validare a cunoștințelor
1. **Implementări practice**: Aplicații funcționale pentru fiecare capitol
2. **Evaluări de cod**: Evaluarea calității șabloanelor și configurațiilor
3. **Rezolvarea problemelor**: Scenarii de depanare și soluții
4. **Predare între colegi**: Explicați conceptele altor cursanți
5. **Contribuții la comunitate**: Distribuiți șabloane sau îmbunătățiri

#### Rezultate ale dezvoltării profesionale
- **Proiecte pentru portofoliu**: Implementări de învățare și exerciții de arhitectură; pregătirea pentru producție necesită implementare și evaluare separate
- **Competențe tehnice**: Expertiză în AZD și implementarea AI la standarde industriale
- **Abilități de rezolvare a problemelor**: Depanare și optimizare independente
- **Recunoaștere în comunitate**: Participare activă în comunitatea dezvoltatorilor Azure
- **Avansare în carieră**: Competențe aplicabile direct rolurilor din domeniul cloud și AI

#### Indicatori de succes
- **Rata de succes a implementărilor**: >95% implementări reușite
- **Timp de depanare**: <30 de minute pentru problemele frecvente
- **Optimizarea performanței**: Îmbunătățiri demonstrabile ale costurilor și performanței
- **Evaluarea securității**: Documentați controalele și lacunele rămase în raport cu cerințele organizației dvs.; finalizarea cursului nu certifică conformitatea
- **Transferul de cunoștințe**: Capacitatea de a îndruma alți dezvoltatori

### Învățare continuă și implicare în comunitate

#### Fiți la curent
- **Actualizări Azure**: Urmăriți notele de lansare ale Azure Developer CLI
- **Evenimente comunitare**: Participați la evenimente pentru dezvoltatorii Azure și AI
- **Documentație**: Contribuiți la documentația și exemplele comunității
- **Buclă de feedback**: Oferiți feedback despre conținutul cursului și serviciile Azure

#### Dezvoltarea carierei
- **Rețea profesională**: Luați legătura cu experți Azure și AI
- **Oportunități de prezentare**: Prezentați ce ați învățat la conferințe sau întâlniri
- **Contribuții open source**: Contribuiți la șabloanele și instrumentele AZD
- **Mentorat**: Îndrumați alți dezvoltatori în parcursul lor de învățare AZD

---

**Navigarea capitolelor:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../README.md)
- **📖 Începeți să învățați**: [Capitolul 1: Fundamente și pornire rapidă](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Urmărirea progresului**: Urmăriți-vă progresul în cadrul sistemului cuprinzător de învățare în 8 capitole
- **🤝 Comunitate**: [Discord Azure](https://discord.gg/microsoft-azure) pentru asistență și discuții

**Urmărirea progresului în studiu**: Folosiți acest ghid structurat pentru a stăpâni Azure Developer CLI printr-un parcurs de învățare progresiv și practic, cu rezultate măsurabile și beneficii pentru dezvoltarea profesională.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->