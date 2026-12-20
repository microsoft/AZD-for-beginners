# Ghid de studiu – Obiective de învățare cuprinzătoare

**Navigarea parcursului de învățare**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../README.md)
- **📖 Începeți să învățați**: [Capitolul 1: Fundamente și începere rapidă](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Urmărirea progresului**: [Finalizarea cursului](../README.md#-course-completion--certification)

## Introducere

Acest ghid de studiu cuprinzător oferă obiective de învățare structurate, concepte-cheie, exerciții practice și materiale de evaluare pentru a vă ajuta să stăpâniți Azure Developer CLI (azd). Folosiți acest ghid pentru a vă urmări progresul și pentru a vă asigura că ați parcurs toate subiectele esențiale.

## Obiective de învățare

După parcurgerea acestui ghid de studiu, veți putea:
- Să stăpâniți toate conceptele fundamentale și avansate ale Azure Developer CLI
- Să dobândiți abilități practice de implementare și gestionare a aplicațiilor Azure
- Să căpătați încredere în depanarea și optimizarea implementărilor
- Să înțelegeți practicile de implementare pregătite pentru producție și aspectele de securitate

## Rezultatele învățării

După parcurgerea tuturor secțiunilor acestui ghid de studiu, veți putea:
- Să proiectați, să implementați și să gestionați arhitecturi complete de aplicații folosind azd
- Să implementați strategii cuprinzătoare de monitorizare, securitate și optimizare a costurilor
- Să depanați independent probleme complexe de implementare
- Să creați șabloane personalizate și să contribuiți la comunitatea azd

## Structura de învățare în 8 capitole

Folosiți [înregistrarea de validare cu exemple datate](../examples/VALIDATION.md) împreună cu
acest ghid. Referința de bază din decembrie este **azd 1.40.2**; versiunea minimă a pachetului Foundry,
**1.37.0,** nu reprezintă o afirmație că aceasta este cea mai recentă versiune. Un test rapid este o verificare simplă
a unui serviciu real în execuție, cum ar fi răspunsul acestuia privind starea de sănătate. O compilare reușită
nu demonstrează, de una singură, că serviciul se implementează sau funcționează.

Începeți cu [parcursul de învățare pentru aplicații locale](../examples/README.md#recommended-learning-path).
Folosiți intrări generate și autentificarea cu identitatea Microsoft Entra, nu chei API salvate
sau date reale ale clienților. Scheletul retail și proiectele externe au
limite distincte privind implementarea, rețeaua pachetelor și implementarea propriu-zisă; folosiți dovezile
înregistrate pentru a alege un exercițiu, în loc să presupuneți că fiecare exemplu este
gata de rulat fără modificări.

### Capitolul 1: Fundamente și începere rapidă (Săptămâna 1)
**Durată**: 75–120 de minute, inclusiv prima implementare | **Complexitate**: ⭐

#### Obiective de învățare
- Înțelegeți conceptele și terminologia de bază ale Azure Developer CLI
- Instalați și configurați cu succes AZD pe platforma de dezvoltare
- Implementați prima aplicație folosind un șablon existent
- Navigați eficient prin interfața de linie de comandă AZD

#### Concepte-cheie de stăpânit
- Structura și componentele proiectului AZD (azure.yaml, infra/, src/)
- Fluxuri de lucru de implementare bazate pe șabloane
- Noțiuni de bază despre configurarea mediului
- Gestionarea grupurilor de resurse și a abonamentelor

#### Exerciții practice
1. **Verificarea instalării**: Instalați AZD și verificați instalarea cu `azd version`
2. **Prima implementare**: Implementați [API-ul Flask local](../../../examples/container-app/simple-flask-api) și verificați starea de sănătate și răspunsurile CRUD; nu porniți de la șabloanele arhivate pentru aplicații de tip todo
3. **Configurarea mediului**: Configurați primele variabile de mediu
4. **Explorarea resurselor**: Navigați printre resursele implementate în Azure Portal
5. **Mediul de dezvoltare**: Verificați `azd version` în [containerul de dezvoltare](../docs/chapter-01-foundation/dev-containers.md); deosebiți reușita compilării imaginii de configurarea de după creare și pornirea interactivă
6. **Verificarea curățării**: Examinați `azd down` pentru mediul selectat și confirmați că resursele sale dispar; nu ștergeți automat și nu eliminați definitiv proiectele reutilizate

#### Întrebări de evaluare
- Care sunt componentele de bază ale unui proiect AZD?
- Cum inițializați un proiect nou dintr-un șablon?
- Care este diferența dintre `azd up` și `azd deploy`?
- Cum gestionați mai multe medii cu AZD?

---

### Capitolul 2: Dezvoltare bazată pe inteligență artificială (Săptămâna 2)
**Durată**: 4–5 ore, inclusiv atelierul | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Integrați serviciile Microsoft Foundry în fluxurile de lucru AZD
- Folosiți pachetul GA `microsoft.foundry` cu AZD 1.37.0+ pentru dezvoltarea cu agenți găzduiți
- Implementați și configurați aplicații bazate pe inteligență artificială
- Înțelegeți RAG (generarea augmentată cu recuperare) și modelele sale de implementare
- Gestionați implementările modelelor AI și scalarea acestora

#### Concepte-cheie de stăpânit
- Integrarea serviciului Microsoft Foundry Models și gestionarea API-urilor
- Configurarea AI Search și indexarea vectorială
- Strategii de implementare a modelelor și planificarea capacității
- Monitorizarea aplicațiilor AI și optimizarea performanței
- Local Agent Inspector, spre deosebire de urmele din cloud, implementarea codului sursă și resursele de evaluare din controlul versiunilor

#### Exerciții practice
1. **Chat fără parolă**: Urmați [CLI-ul de chat local](../../../examples/azure-openai-chat) pentru a furniza resursele dedicate și a verifica un răspuns sintetic și istoricul conversației
2. **Proiect RAG opțional**: Examinați [planul de implementare Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) înainte de indexarea documentelor generate; compilarea imaginii backendului nu certifică aplicația completă
3. **Configurarea modelelor**: Configurați mai multe modele AI cu scopuri diferite
4. **Monitorizarea AI**: Implementați Application Insights pentru sarcinile de lucru AI
5. **Agent găzduit GA**: Urmați [ghidul pentru agentul găzduit](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); comparați răspunsurile locale și cele din cloud, examinați un rezultat al evaluării și verificați responsabilitatea pentru curățare

#### Întrebări de evaluare
- Cum configurați serviciile Microsoft Foundry Models într-un șablon AZD?
- Care sunt componentele-cheie ale unei arhitecturi RAG?
- Cum gestionați capacitatea și scalarea modelelor AI?
- Ce valori de monitorizare sunt importante pentru aplicațiile AI?
- Ce extensii sunt incluse în `microsoft.foundry`, și de ce sunt instalate separat evaluările?
- De ce testele locale ale agenților implică în continuare costuri pentru modelele Azure?
- Ce lasă `azd down` în urmă atunci când reutilizați un proiect Foundry existent?
- De ce faptul că un CLI de chat local funcționează nu demonstrează că a fost implementată o aplicație cu agent găzduit sau RAG?

---

### Capitolul 3: Configurare și autentificare (Săptămâna 3)
**Durată**: 90–150 de minute, inclusiv exercițiul de integrare | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Stăpâniți strategiile de configurare și gestionare a mediilor
- Implementați modele sigure de autentificare și identitatea gestionată
- Organizați resursele folosind convenții de denumire adecvate
- Configurați implementări în mai multe medii (dev, staging, prod)

#### Concepte-cheie de stăpânit
- Ierarhia mediilor și precedența configurației
- Identitate gestionată și autentificare cu principal de serviciu
- Integrarea Key Vault pentru gestionarea secretelor
- Gestionarea parametrilor specifici mediului

#### Exerciții practice
1. **Configurarea mai multor medii**: Configurați mediile dev, staging și prod
2. **Configurarea securității**: Implementați autentificarea cu identitate gestionată
3. **Gestionarea secretelor**: Integrați Azure Key Vault pentru date sensibile
4. **Gestionarea parametrilor**: Creați configurații specifice mediului

#### Întrebări de evaluare
- Cum configurați medii diferite cu AZD?
- Care sunt avantajele utilizării identității gestionate în locul principalelor de serviciu?
- Cum gestionați în siguranță secretele aplicației?
- Care este ierarhia de configurare în AZD?

---

### Capitolul 4: Infrastructură ca cod și implementare (Săptămânile 4–5)
**Durată**: 2–3 ore de lectură; alocați timp suplimentar pentru implementare | **Complexitate**: ⭐⭐⭐

#### Obiective de învățare
- Creați și personalizați șabloane de infrastructură Bicep
- Implementați modele și fluxuri de lucru avansate de implementare
- Înțelegeți strategiile de furnizare a resurselor
- Proiectați arhitecturi scalabile cu mai multe servicii

- Implementați aplicații containerizate folosind Azure Container Apps și AZD


#### Concepte-cheie de stăpânit
- Structura șabloanelor Bicep și bune practici
- Dependențele dintre resurse și ordinea implementării
- Fișiere de parametri și modularitatea șabloanelor
- Hook-uri personalizate și automatizarea implementării
- Modele de implementare a aplicațiilor container (pornire rapidă, producție, microservicii)

#### Exerciții practice
1. **Crearea unui șablon personalizat**: Construiți un șablon pentru o aplicație cu mai multe servicii
2. **Stăpânirea Bicep**: Creați componente de infrastructură modulare și reutilizabile
3. **Automatizarea implementării**: Implementați hook-uri/de după implementare
4. **Proiectarea arhitecturii**: Implementați o arhitectură complexă de microservicii
5. **Implementarea aplicațiilor container**: Implementați [API-ul Flask simplu](../../../examples/container-app/simple-flask-api) și exemplele de [Arhitectură de microservicii](../../../examples/container-app/microservices) folosind AZD

#### Întrebări de evaluare
- Cum creați șabloane Bicep personalizate pentru AZD?
- Care sunt cele mai bune practici pentru organizarea codului de infrastructură?
- Cum gestionați dependențele dintre resurse în șabloane?
- Ce modele de implementare permit actualizări fără perioade de nefuncționare?

---

### Capitolul 5: Soluții AI cu mai mulți agenți (Săptămânile 6–7)
**Durată**: 2–3 ore | **Complexitate**: ⭐⭐⭐⭐

#### Obiective de învățare
- Proiectați și implementați arhitecturi AI cu mai mulți agenți
- Orchestrați coordonarea și comunicarea dintre agenți
- Identificați activitățile de implementare și monitorizare necesare înainte de producție
- Înțelegeți specializarea agenților și modelele de flux de lucru
- Integrați microservicii containerizate ca parte a soluțiilor cu mai mulți agenți

#### Concepte-cheie de stăpânit
- Modele de arhitectură multi-agent și principii de proiectare
- Protocoale de comunicare între agenți și fluxul de date
- Echilibrarea încărcării și strategii de scalare pentru agenții AI
- Monitorizarea sistemelor multi-agent în producție
- Comunicarea dintre servicii în medii containerizate

#### Exerciții practice
1. **Examinarea arhitecturii retail**: Analizați schița arhitecturală retail și identificați componentele aplicației care trebuie implementate înainte de implementare
2. **Proiectarea agenților**: Specificați comportamentul agenților Customer și Inventory ca activitate de implementare; containerele retail nu includ cod pentru agenți
3. **Scalarea arhitecturii**: Elaborați teste de echilibrare a încărcării și de comutare la sistemul de rezervă, în loc să presupuneți că sunt furnizate
4. **Monitorizarea în producție**: Definiți cerințele de monitorizare și alertare; furnizarea Application Insights nu instrumentează o aplicație
5. **Integrarea microserviciilor**: Extindeți exemplul de [Arhitectură de microservicii](../../../examples/container-app/microservices) pentru a accepta fluxuri de lucru bazate pe agenți
6. **Test rapid opțional al modelului**: Examinați componenta retail de [verificare a inferenței sintetice](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) după aprobarea separată a furnizării; sunt necesare toate cele patru implementări, iar inferența modelului nu este un test complet al agentului

#### Întrebări de evaluare
- Cum proiectați modele eficiente de comunicare între mai mulți agenți?
- Care sunt aspectele-cheie pentru scalarea sarcinilor de lucru ale agenților AI?
- Cum monitorizați și depanați sistemele AI cu mai mulți agenți?
- Ce modele de producție asigură fiabilitatea agenților AI?

---

### Capitolul 6: Validarea și planificarea înainte de implementare (Săptămâna 8)
**Durată**: 2–4 ore de lectură; alocați timp suplimentar pentru laboratorul adaptat | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Efectuați planificarea cuprinzătoare a capacității și validarea resurselor
- Selectați SKU-uri Azure optime din perspectiva eficienței costurilor
- Implementați verificări automate înainte de lansare și validare
- Planificați implementările folosind strategii de optimizare a costurilor

#### Concepte-cheie de stăpânit
- Cotele resurselor Azure și limitele de capacitate
- Criterii de selectare a SKU-urilor și optimizarea costurilor
- Scripturi automate de validare și testare
- Planificarea implementării și evaluarea riscurilor

#### Exerciții practice
1. **Analiza capacității**: Analizați cerințele de resurse ale aplicațiilor dumneavoastră
2. **Optimizarea SKU-urilor**: Comparați și selectați niveluri de servicii eficiente din punctul de vedere al costurilor
3. **Automatizarea validării**: Implementați scripturi de verificare înainte de implementare
4. **Planificarea costurilor**: Estimați costurile și bugetele de implementare

#### Întrebări de evaluare
- Cum validați capacitatea Azure înainte de implementare?
- Ce factori influențează deciziile de selectare a SKU-urilor?
- Cum automatizați validarea înainte de implementare?
- Ce strategii ajută la optimizarea costurilor de implementare?
- De ce pot trece validarea ARM și verificarea cotei disponibile pentru model, deși un serviciu continuă să respingă furnizarea?
- Ce ar trebui să faceți când Azure raportează o restricție de furnizare la nivelul contului, nu o lipsă de capacitate?

---

### Capitolul 7: Depanare și depanare de erori (Săptămâna 9)
**Durată**: 1–1,5 ore | **Complexitate**: ⭐⭐

#### Obiective de învățare
- Dezvoltați abordări sistematice de depanare pentru implementările AZD
- Rezolvați problemele frecvente de implementare și configurare
- Depanați problemele specifice AI și cele de performanță
- Implementați monitorizarea și alertarea pentru detectarea proactivă a problemelor

#### Concepte-cheie de stăpânit
- Tehnici de diagnosticare și strategii de înregistrare în jurnal
- Modele frecvente de eșec și soluțiile acestora
- Monitorizarea și optimizarea performanței
- Proceduri de răspuns la incidente și de recuperare

#### Exerciții practice
1. **Abilități de diagnosticare**: Exersați cu implementări defecte în mod intenționat
2. **Analiza jurnalelor**: Folosiți eficient Azure Monitor și Application Insights
3. **Reglarea performanței**: Optimizați aplicațiile cu performanță lentă
4. **Proceduri de recuperare**: Implementați copii de rezervă și recuperarea în caz de dezastru
5. **Gestionarea sigură a erorilor**: Eliminați informațiile private din datele de diagnosticare; opriți-vă și contactați asistența Azure pentru o restricție de furnizare la nivel de serviciu, în loc să schimbați identități, regiuni sau API-uri pentru a o ocoli

#### Întrebări de evaluare
- Care sunt cele mai frecvente eșecuri de implementare AZD?
- Cum depanați problemele de autentificare și de permisiuni?
- Ce strategii de monitorizare ajută la prevenirea problemelor în producție?
- Cum optimizați performanța aplicațiilor în Azure?

---

### Capitolul 8: Modele pentru producție și întreprinderi (Săptămânile 10–11)
**Durată**: 2–3 ore | **Complexitate**: ⭐⭐⭐⭐

#### Obiective de învățare
- Implementați strategii de implementare de nivel enterprise
- Proiectați modele de securitate și cadre de conformitate
- Stabiliți monitorizarea, guvernanța și gestionarea costurilor
- Creați fluxuri CI/CD cu integrare AZD
- Aplicați bunele practici pentru implementarea aplicațiilor container în producție (securitate, monitorizare, costuri, CI/CD)

#### Concepte-cheie de stăpânit
- Cerințe de securitate și conformitate pentru întreprinderi
- Cadre de guvernanță și implementarea politicilor
- Monitorizare avansată și gestionarea costurilor
- CI/Integrare CD și fluxuri automate de implementare
- Strategii de implementare blue-green și canary pentru sarcini de lucru containerizate

#### Exerciții practice
1. **Securitate enterprise**: Implementați modele de securitate cuprinzătoare
2. **Cadru de guvernanță**: Configurați Azure Policy și gestionarea resurselor
3. **Monitorizare avansată**: Creați tablouri de bord și alertare automată
4. **CI/Integrare CD**: Construiți fluxuri automate de implementare
5. **Aplicații Container în producție**: Aplică măsuri de securitate, monitorizare și optimizare a costurilor pentru [Arhitectură de microservicii](../../../examples/container-app/microservices) exemplu

#### Întrebări de evaluare
- Cum implementați securitatea la nivel de întreprindere în implementările AZD?
- Ce modele de guvernanță asigură conformitatea și controlul costurilor?
- Cum proiectați o monitorizare scalabilă pentru sistemele de producție?
- Ce modele de CI/CD funcționează cel mai bine cu fluxurile de lucru AZD?

#### Obiective de învățare
- Înțelegeți elementele fundamentale și conceptele de bază ale Azure Developer CLI
- Instalați și configurați cu succes azd în mediul dumneavoastră de dezvoltare
- Finalizați prima implementare folosind un șablon existent
- Navigați prin structura proiectului azd și înțelegeți componentele-cheie

#### Concepte-cheie de aprofundat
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
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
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
3. Cum ajută mediile la gestionarea diferitelor ținte de implementare?
4. Ce metode de autentificare pot fi folosite cu azd?
5. Ce se întâmplă când rulați `azd up` pentru prima dată?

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
1. Cum gestionează azd precedența variabilelor de mediu?
2. Ce sunt cârligele de implementare și când ar trebui să le folosiți?
3. Cum configurați SKU-uri diferite pentru medii diferite?
4. Care sunt implicațiile de securitate ale diferitelor metode de autentificare?
5. Cum gestionați secretele și datele sensibile de configurare?

### Modulul 3: Implementare și provizionare (Săptămâna 4)

#### Obiective de învățare
- Stăpâniți fluxurile de lucru pentru implementare și cele mai bune practici
- Înțelegeți infrastructura ca cod cu șabloane Bicep
- Implementați arhitecturi complexe cu mai multe servicii
- Optimizați performanța și fiabilitatea implementării

#### Concepte-cheie de aprofundat
- Structura și modulele șabloanelor Bicep
- Dependențe și ordonarea resurselor
- Strategii de implementare (blue-green, actualizări progresive)
- Implementări în mai multe regiuni
- Migrări de baze de date și gestionarea datelor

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
2. Cum gestionați migrările bazelor de date în implementările azd?
3. Ce strategii există pentru implementări fără întreruperi?
4. Cum gestionați dependențele dintre servicii?
5. Ce aspecte trebuie luate în considerare pentru implementările în mai multe regiuni?

### Modulul 4: Validare înainte de implementare (Săptămâna 5)

#### Obiective de învățare
- Implementați verificări complete înainte de implementare
- Stăpâniți planificarea capacității și validarea resurselor
- Înțelegeți selectarea SKU-urilor și optimizarea costurilor
- Construiți fluxuri automatizate de validare

#### Concepte-cheie de aprofundat
- Cote și limite pentru resursele Azure
- Criterii de selectare a SKU-urilor și implicații asupra costurilor
- Scripturi și instrumente automatizate de validare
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

**Exercițiul 4.2: Validare prealabilă**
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
3. Care sunt componentele-cheie ale unui sistem de verificare prealabilă?
4. Cum estimați și controlați costurile implementării?
5. Ce monitorizare este esențială pentru planificarea capacității?

### Modulul 5: Depanare și diagnosticare (Săptămâna 6)

#### Obiective de învățare
- Stăpâniți metodologiile sistematice de depanare
- Dezvoltați-vă expertiza în diagnosticarea problemelor complexe de implementare
- Implementați monitorizare și alerte complete
- Construiți proceduri de răspuns la incidente și de recuperare

#### Concepte-cheie de aprofundat
- Tipare frecvente de eșec al implementării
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

**Exercițiul 5.3: Răspuns la incidente**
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
2. Cum corelați jurnalele între mai multe servicii și resurse?
3. Ce valori de monitorizare sunt cele mai importante pentru detectarea timpurie a problemelor?
4. Cum implementați proceduri eficiente de recuperare în caz de dezastru?
5. Care sunt componentele-cheie ale unui plan de răspuns la incidente?

### Modulul 6: Subiecte avansate și cele mai bune practici (Săptămânile 7-8)

#### Obiective de învățare
- Implementați modele de implementare de nivel enterprise
- Stăpâniți integrarea și automatizarea CI/CD
- Dezvoltați șabloane personalizate și contribuiți la comunitate
- Înțelegeți cerințele avansate de securitate și conformitate

#### Concepte-cheie de aprofundat
- CI/Modele de integrare a fluxurilor CI/CD
- Dezvoltarea și distribuirea șabloanelor personalizate
- Guvernanță și conformitate la nivel de întreprindere
- Configurații avansate de rețea și securitate
- Optimizarea performanței și gestionarea costurilor

#### Exerciții practice

**Exercițiul 6.1: Integrare CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Exercițiul 6.2: Dezvoltarea unui șablon personalizat**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Exercițiul 6.3: Implementare la nivel de întreprindere**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Întrebări de autoevaluare
1. Cum integrați azd în fluxurile CI/CD existente?
2. Care sunt aspectele-cheie pentru dezvoltarea șabloanelor personalizate?
3. Cum implementați guvernanța și conformitatea în implementările azd?
4. Care sunt cele mai bune practici pentru implementările la scară enterprise?
5. Cum contribuiți eficient la comunitatea azd?

## Proiecte practice

### Proiectul 1: Site web de portofoliu personal
**Complexitate**: Începător  
**Durată**: 1-2 săptămâni

Construiți și implementați un site web de portofoliu personal folosind:
- Găzduire de site web statică pe Azure Storage
- Configurarea unui domeniu personalizat
- Integrarea unui CDN pentru performanță globală
- Flux automatizat de implementare

**Rezultate livrabile**:
- Site web funcțional implementat pe Azure
- Șablon azd personalizat pentru implementarea portofoliilor
- Documentația procesului de implementare
- Analiza costurilor și recomandări de optimizare

### Proiectul 2: Aplicație de gestionare a sarcinilor
**Complexitate**: Intermediar  
**Durată**: 2-3 săptămâni

Creați o aplicație completă de gestionare a sarcinilor, cu:
- Interfață React implementată în App Service
- Backend API Node.js cu autentificare
- Bază de date PostgreSQL cu migrări
- Monitorizare Application Insights

**Rezultate livrabile**:
- Aplicație completă cu autentificarea utilizatorilor
- Schemă a bazei de date și scripturi de migrare
- Tablouri de bord pentru monitorizare și reguli de alertare
- Configurație de implementare pentru mai multe medii

### Proiectul 3: Platformă de comerț electronic cu microservicii
**Complexitate**: Avansat  
**Durată**: 4-6 săptămâni

Proiectați și implementați o platformă de comerț electronic bazată pe microservicii:
- Mai multe servicii API (catalog, comenzi, plăți, utilizatori)
- Integrarea unei cozi de mesaje cu Service Bus
- Cache Redis pentru optimizarea performanței
- Jurnalizare și monitorizare complete

**Exemplu de referință**: Consultați [Arhitectură de microservicii](../../../examples/container-app/microservices) pentru un exemplu didactic cu două servicii și un ghid de implementare. Cozile, persistența, autentificarea, procesarea plăților și consolidarea pentru producție necesită proiecte separate.

**Rezultate livrabile**:
- Arhitectură completă de microservicii
- Modele de comunicare între servicii
- Testarea și optimizarea performanței
- Implementare de securitate pregătită pentru producție

## Evaluare și certificare

### Verificarea cunoștințelor

Finalizați aceste evaluări după fiecare modul:

**Evaluarea modulului 1**: Concepte de bază și instalare
- Întrebări cu variante multiple despre conceptele de bază
- Sarcini practice de instalare și configurare
- Exercițiu simplu de implementare

**Evaluarea modulului 2**: Configurare și medii
- Scenarii de gestionare a mediilor
- Exerciții de depanare a configurației
- Implementarea configurării securității

**Evaluarea modulului 3**: Implementare și provizionare
- Provocări de proiectare a infrastructurii
- Scenarii de implementare cu mai multe servicii
- Exerciții de optimizare a performanței

**Evaluarea modulului 4**: Validare înainte de implementare
- Studii de caz privind planificarea capacității
- Scenarii de optimizare a costurilor
- Implementarea unui flux de validare

**Evaluarea modulului 5**: Depanare și diagnosticare
- Exerciții de diagnosticare a problemelor
- Sarcini de implementare a monitorizării
- Simulări de răspuns la incidente

**Evaluarea modulului 6**: Subiecte avansate
- CI/Proiectarea fluxurilor CI/CD
- Dezvoltarea șabloanelor personalizate
- Scenarii de arhitectură enterprise

### Proiect final de sinteză

Proiectați și implementați o soluție completă care să demonstreze stăpânirea tuturor conceptelor:

**Cerințe**:
- Arhitectură de aplicație pe mai multe niveluri
- Mai multe medii de implementare
- Monitorizare și alertare complete
- Implementarea securității și conformității
- Optimizarea costurilor și reglarea performanței
- Documentație și proceduri operaționale complete

**Criterii de evaluare**:
- Calitatea implementării tehnice
- Gradul de completare a documentației
- Respectarea securității și a celor mai bune practici
- Optimizarea performanței și a costurilor
- Eficacitatea depanării și a monitorizării

## Resurse de studiu și referințe

### Documentație oficială
- [Documentația Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentația Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centrul de arhitectură Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Resurse ale comunității
- [Galeria de șabloane AZD](https://azure.github.io/awesome-azd/)
- [Organizația Azure-Samples de pe GitHub](https://github.com/Azure-Samples)
- [Depozitul GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)

### Medii de exersare
- [Cont gratuit Azure](https://azure.microsoft.com/free/)
- [Nivel gratuit Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Instrumente suplimentare
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pachetul Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomandări pentru programul de studiu

### Studiu cu normă întreagă (8 săptămâni)
- **Săptămânile 1-2**: Modulele 1-2 (Introducere, configurare)
- **Săptămânile 3-4**: Modulele 3-4 (Implementare, înainte de implementare)
- **Săptămânile 5-6**: Modulele 5-6 (Depanare, subiecte avansate)
- **Săptămânile 7-8**: Proiecte practice și evaluare finală

### Studiu cu normă parțială (16 săptămâni)
- **Săptămânile 1-4**: Modulul 1 (Introducere)
- **Săptămânile 5-7**: Modulul 2 (Configurare și medii)
- **Săptămânile 8-10**: Modulul 3 (Implementare și provizionare)
- **Săptămânile 11-12**: Modulul 4 (Validare înainte de implementare)
- **Săptămânile 13-14**: Modulul 5 (Depanare și diagnosticare)
- **Săptămânile 15-16**: Modulul 6 (Subiecte avansate și evaluare)

---

## Urmărirea progresului și cadrul de evaluare

### Listă de verificare pentru finalizarea capitolelor

Urmăriți-vă progresul în fiecare capitol cu ajutorul acestor rezultate măsurabile:

#### 📚 Capitolul 1: Fundamente și pornire rapidă
- [ ] **Instalare finalizată**: AZD instalat și verificat pe platforma dumneavoastră
- [ ] **Prima implementare**: Șablonul todo-nodejs-mongo implementat cu succes
- [ ] **Configurarea mediului**: Primele variabile de mediu configurate
- [ ] **Navigarea resurselor**: Resursele implementate explorate în Azure Portal
- [ ] **Stăpânirea comenzilor**: Utilizare confortabilă a comenzilor AZD de bază

#### 🤖 Capitolul 2: Dezvoltare orientată spre AI  
- [ ] **Implementarea unui șablon AI**: azure-search-openai-demo implementat cu succes
- [ ] **Implementarea RAG**: Indexarea și regăsirea documentelor configurate
- [ ] **Configurarea modelelor**: Mai multe modele AI configurate pentru scopuri diferite
- [ ] **Monitorizarea AI**: Application Insights implementat pentru sarcini de lucru AI
- [ ] **Optimizarea performanței**: Performanța aplicației AI reglată

#### ⚙️ Capitolul 3: Configurare și autentificare
- [ ] **Configurarea mai multor medii**: Mediile dev, staging și prod configurate
- [ ] **Implementarea securității**: Autentificarea cu identitate gestionată configurată
- [ ] **Gestionarea secretelor**: Azure Key Vault integrat pentru date sensibile
- [ ] **Gestionarea parametrilor**: Configurații specifice fiecărui mediu create
- [ ] **Stăpânirea autentificării**: Modele de acces securizat implementate

#### 🏗️ Capitolul 4: Infrastructură ca cod și implementare
- [ ] **Crearea unui șablon personalizat**: Șablon pentru o aplicație cu mai multe servicii creat
- [ ] **Stăpânirea Bicep**: Componente de infrastructură modulare și reutilizabile create
- [ ] **Automatizarea implementării**: Cârlige înainte de/și după implementare implementate
- [ ] **Proiectarea arhitecturii**: Arhitectură complexă de microservicii implementată
- [ ] **Optimizarea șabloanelor**: Șabloane optimizate pentru performanță și costuri

#### 🎯 Capitolul 5: Soluții AI cu mai mulți agenți
- [ ] **Revizuirea arhitecturii pentru comerțul cu amănuntul**: Componentele lipsă ale aplicației identificate, iar implementarea și validarea lor planificate
- [ ] **Personalizarea agenților**: Comportamentele agenților Customer și Inventory modificate
- [ ] **Scalarea arhitecturii**: Echilibrarea încărcării și scalarea automată implementate
- [ ] **Monitorizarea producției**: Monitorizare și alertare complete configurate
- [ ] **Reglarea performanței**: Performanța sistemului cu mai mulți agenți optimizată

#### 🔍 Capitolul 6: Validare și planificare înainte de implementare
- [ ] **Analiza capacității**: Au fost analizate cerințele de resurse pentru aplicații
- [ ] **Optimizarea SKU-urilor**: Au fost selectate niveluri de servicii rentabile
- [ ] **Automatizarea validării**: Au fost implementate scripturi de verificare înainte de implementare
- [ ] **Planificarea costurilor**: Au fost create estimări ale costurilor și bugete pentru implementare
- [ ] **Evaluarea riscurilor**: Au fost identificate și atenuate riscurile implementării

#### 🚨 Capitolul 7: Depanare și depanare avansată
- [ ] **Abilități de diagnosticare**: Au fost depanate cu succes implementări defecte în mod intenționat
- [ ] **Analiza jurnalelor**: Azure Monitor și Application Insights au fost utilizate eficient
- [ ] **Optimizarea performanței**: Aplicațiile cu performanțe lente au fost optimizate
- [ ] **Proceduri de recuperare**: Au fost implementate proceduri de backup și recuperare în caz de dezastru
- [ ] **Configurarea monitorizării**: Au fost create sisteme proactive de monitorizare și alertare

#### 🏢 Capitolul 8: Modele pentru producție și întreprinderi
- [ ] **Securitate pentru întreprinderi**: Au fost implementate modele de securitate cuprinzătoare
- [ ] **Cadru de guvernanță**: Au fost configurate Azure Policy și gestionarea resurselor
- [ ] **Monitorizare avansată**: Au fost create tablouri de bord și sisteme automate de alertare
- [ ] **CI/Integrarea CD**: Au fost create conducte automate de implementare
- [ ] **Implementarea conformității**: Au fost îndeplinite cerințele de conformitate ale întreprinderii

### Calendarul învățării și etapele de parcurs

#### Săptămânile 1-2: Construirea fundației
- **Etapă de parcurs**: Implementarea primei aplicații AI folosind AZD
- **Validare**: Aplicație funcțională accesibilă printr-un URL public
- **Abilități**: Fluxuri de lucru AZD de bază și integrarea serviciilor AI

#### Săptămânile 3-4: Stăpânirea configurării
- **Etapă de parcurs**: Implementare în mai multe medii cu autentificare securizată
- **Validare**: Aceeași aplicație implementată în mediul de dezvoltare/de preproducție/de producție
- **Abilități**: Gestionarea mediilor și implementarea securității

#### Săptămânile 5-6: Expertiză în infrastructură
- **Etapă de parcurs**: Șablon personalizat pentru o aplicație complexă cu mai multe servicii
- **Validare**: Șablon reutilizabil implementat de un alt membru al echipei
- **Abilități**: Stăpânirea Bicep și automatizarea infrastructurii

#### Săptămânile 7-8: Implementare AI avansată
- **Etapă de parcurs**: Soluție AI cu mai mulți agenți, pregătită pentru producție
- **Validare**: Sistem care gestionează încărcarea din lumea reală și dispune de monitorizare
- **Abilități**: Orchestrarea mai multor agenți și optimizarea performanței

#### Săptămânile 9-10: Pregătirea pentru producție
- **Etapă de parcurs**: Implementare la nivel de întreprindere, cu conformitate deplină
- **Validare**: Trece de evaluarea de securitate și auditul de optimizare a costurilor
- **Abilități**: Guvernanță, monitorizare și CI/Integrarea CD

### Evaluare și certificare

#### Metode de validare a cunoștințelor
1. **Implementări practice**: Aplicații funcționale pentru fiecare capitol
2. **Revizuiri de cod**: Evaluarea calității șabloanelor și configurațiilor
3. **Rezolvarea problemelor**: Scenarii de depanare și soluții
4. **Predare între colegi**: Explicarea conceptelor altor cursanți
5. **Contribuție la comunitate**: Partajarea șabloanelor sau a îmbunătățirilor

#### Rezultate ale dezvoltării profesionale
- **Proiecte de portofoliu**: Implementări de învățare și exerciții de arhitectură; pregătirea pentru producție necesită o implementare și o revizuire separate
- **Competențe tehnice**: Expertiză în implementarea AZD și AI conform standardelor industriei
- **Abilități de rezolvare a problemelor**: Depanare și optimizare independentă
- **Recunoaștere în comunitate**: Participare activă în comunitatea dezvoltatorilor Azure
- **Avansare în carieră**: Competențe direct aplicabile rolurilor din domeniul cloud și AI

#### Indicatori de succes
- **Rata de succes a implementărilor**: >95% dintre implementări reușite
- **Timpul de depanare**: <30 de minute pentru problemele frecvente
- **Optimizarea performanței**: Îmbunătățiri demonstrabile ale costurilor și performanței
- **Revizuirea securității**: Documentați măsurile de control și lacunele rămase în raport cu cerințele organizației dvs.; finalizarea cursului nu certifică conformitatea
- **Transferul de cunoștințe**: Capacitatea de a îndruma alți dezvoltatori

### Învățare continuă și implicare în comunitate

#### Rămâneți la curent
- **Actualizări Azure**: Urmăriți notele de lansare Azure Developer CLI
- **Evenimente comunitare**: Participați la evenimente dedicate dezvoltatorilor Azure și AI
- **Documentație**: Contribuiți la documentația și exemplele comunității
- **Buclă de feedback**: Oferiți feedback despre conținutul cursului și serviciile Azure

#### Dezvoltarea carierei
- **Rețea profesională**: Conectați-vă cu experți Azure și AI
- **Oportunități de a susține prezentări**: Prezentați ceea ce ați învățat la conferințe sau întâlniri ale comunității
- **Contribuții la surse deschise**: Contribuiți la șabloanele și instrumentele AZD
- **Mentorat**: Îndrumați alți dezvoltatori în parcursul lor de învățare a AZD

---

**Navigarea capitolelor:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../README.md)
- **📖 Începeți să învățați**: [Capitolul 1: Fundamente și pornire rapidă](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Urmărirea progresului**: Urmăriți-vă progresul în cadrul sistemului cuprinzător de învățare în 8 capitole
- **🤝 Comunitate**: [Discord Azure](https://discord.gg/microsoft-azure) pentru asistență și discuții

**Urmărirea progresului în studiu**: Folosiți acest ghid structurat pentru a stăpâni Azure Developer CLI printr-un parcurs progresiv și practic, cu rezultate măsurabile și beneficii pentru dezvoltarea profesională.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->