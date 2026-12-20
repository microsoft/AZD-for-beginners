# Studievejledning – omfattende læringsmål

**Navigation i læringsforløbet**
- **📚 Kursusforside**: [AZD for begyndere](../README.md)
- **📖 Begynd at lære**: [Kapitel 1: Grundlag og hurtig start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Fremgangssporing**: [Kursusafslutning](../README.md#-course-completion--certification)

## Introduktion

Denne omfattende studievejledning indeholder strukturerede læringsmål, nøglebegreber, øvelser og evalueringsmateriale, som kan hjælpe dig med at mestre Azure Developer CLI (azd). Brug vejledningen til at følge dine fremskridt og sikre, at du har gennemgået alle de væsentlige emner.

## Læringsmål

Når du har gennemført denne studievejledning, vil du kunne:
- Mestre alle grundlæggende og avancerede begreber i Azure Developer CLI
- Udvikle praktiske færdigheder i implementering og administration af Azure-programmer
- Opbygge sikkerhed i fejlfinding og optimering af implementeringer
- Forstå produktionsklare implementeringsmetoder og sikkerhedshensyn

## Læringsresultater

Når du har gennemført alle afsnit i denne studievejledning, vil du kunne:
- Designe, implementere og administrere komplette programarkitekturer ved hjælp af azd
- Implementere omfattende strategier for overvågning, sikkerhed og omkostningsoptimering
- Fejlfinde komplekse implementeringsproblemer på egen hånd
- Oprette brugerdefinerede skabeloner og bidrage til azd-fællesskabet

## Læringsstruktur med 8 kapitler

Brug den [daterede eksempelpåvisning](../examples/VALIDATION.md) sammen med
denne vejledning. December-baselineversionen er **azd 1.40.2**; Foundry-pakkens
**minimumsversion på 1.37.0** er ikke en påstand om den nyeste version. En smoke-test er en lille kontrol
af en reel, kørende tjeneste, f.eks. dens sundhedssvar. En vellykket build
beviser ikke i sig selv, at tjenesten implementeres eller fungerer.

Begynd med [læringsforløbet for den lokale applikation](../examples/README.md#recommended-learning-path).
Brug genererede input og Microsoft Entra-identitetsgodkendelse, ikke gemte API
nøgler eller reelle kundedata. Retail-skeletprojektet og de eksterne projekter har
separate begrænsninger for implementering, pakkenetværk og udrulning; brug deres
registrerede dokumentation til at vælge en øvelse i stedet for at antage, at alle eksempler er
klar til at køre uændret.

### Kapitel 1: Grundlag og hurtig start (Uge 1)
**Varighed**: 75-120 minutter, inklusive den første implementering | **Kompleksitet**: ⭐

#### Læringsmål
- Forstå de grundlæggende begreber og den centrale terminologi i Azure Developer CLI
- Installer og konfigurer AZD på din udviklingsplatform
- Implementer din første applikation ved hjælp af en eksisterende skabelon
- Brug AZD-kommandolinjegrænsefladen effektivt

#### Vigtige begreber at mestre
- AZD-projektets struktur og komponenter (azure.yaml, infra/, src/)
- Skabelonbaserede implementeringsarbejdsgange
- Grundlæggende miljøkonfiguration
- Administration af ressourcegrupper og abonnementer

#### Praktiske øvelser
1. **Kontrol af installation**: Installer AZD, og bekræft installationen med `azd version`
2. **Første implementering**: Implementer [den lokale Flask-API](../../../examples/container-app/simple-flask-api) og bekræft dens sundheds- og CRUD-svar; start ikke med de arkiverede todo-skabeloner
3. **Miljøopsætning**: Konfigurer dine første miljøvariabler
4. **Udforskning af ressourcer**: Gå til de implementerede ressourcer i Azure Portal
5. **Udviklingsmiljø**: Kontrollér `azd version` i [dev-containeren](../docs/chapter-01-foundation/dev-containers.md); skeln mellem succesfuld image-build og opsætning efter oprettelse samt interaktiv opstart
6. **Kontrol af oprydning**: Gennemgå `azd down` for det valgte miljø, og bekræft, at dets ressourcer forsvinder; slet eller ryd ikke automatisk op i genbrugte projekter

#### Evalueringsspørgsmål
- Hvilke komponenter indgår grundlæggende i et AZD-projekt?
- Hvordan initialiserer du et nyt projekt fra en skabelon?
- Hvad er forskellen mellem `azd up` og `azd deploy`?
- Hvordan administrerer du flere miljøer med AZD?

---

### Kapitel 2: AI-først-udvikling (Uge 2)
**Varighed**: 4-5 timer, inklusive workshoppen | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Integrer Microsoft Foundry-tjenester i AZD-arbejdsgange
- Brug GA `microsoft.foundry` pakken med AZD 1.37.0+ til udvikling af hostede agenter
- Implementer og konfigurer AI-drevne applikationer
- Forstå RAG (Retrieval-Augmented Generation) implementeringsmønstre
- Administrer AI-modelimplementeringer og skalering

#### Vigtige begreber at mestre
- Integration af Microsoft Foundry Models-tjenesten og API-administration
- Konfiguration af AI Search og vektorindeksering
- Strategier for modelimplementering og kapacitetsplanlægning
- Overvågning af AI-applikationer og optimering af ydeevne
- Lokal Agent Inspector sammenlignet med cloud-spor, implementering af kildekode og evalueringsaktiver i versionsstyring

#### Praktiske øvelser
1. **Adgangskodefri chat**: Følg [den lokale chat-CLI](../../../examples/azure-openai-chat) for at klargøre dens dedikerede ressourcer og bekræfte et syntetisk svar og samtalehistorik
2. **Valgfrit RAG-projekt**: Gennemgå [implementeringsplanen for Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) før du indekserer genererede dokumenter; build af backend-imaget bekræfter ikke, at hele applikationen fungerer
3. **Modelkonfiguration**: Konfigurer flere AI-modeller til forskellige formål
4. **AI-overvågning**: Implementer Application Insights til AI-arbejdsbelastninger
5. **GA-hostet agent**: Følg [gennemgangen af den hostede agent](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); sammenlign lokale og cloud-svar, gennemgå et evalueringsresultat, og kontrollér, hvem der har ansvaret for oprydning

#### Evalueringsspørgsmål
- Hvordan konfigurerer du Microsoft Foundry Models-tjenester i en AZD-skabelon?
- Hvad er de vigtigste komponenter i en RAG-arkitektur?
- Hvordan administrerer du kapacitet og skalering for AI-modeller?
- Hvilke overvågningsmålinger er vigtige for AI-applikationer?
- Hvilke udvidelser er inkluderet i `microsoft.foundry`, og hvorfor installeres evalueringer separat?
- Hvorfor medfører lokale agenttests stadig Azure-modelomkostninger?
- Hvad efterlader `azd down` når du genbruger et eksisterende Foundry-projekt?
- Hvorfor beviser en fungerende lokal chat-CLI ikke, at en hostet agent eller RAG-applikation er blevet implementeret?

---

### Kapitel 3: Konfiguration og godkendelse (Uge 3)
**Varighed**: 90-150 minutter, inklusive integrationsøvelser | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Mestre strategier for miljøkonfiguration og -administration
- Implementere sikre godkendelsesmønstre og administreret identitet
- Organisere ressourcer med passende navngivningskonventioner
- Konfigurere implementeringer på tværs af flere miljøer (dev, staging, prod)

#### Vigtige begreber at mestre
- Miljøhierarki og konfigurationsprioritet
- Administreret identitet og godkendelse med tjenesteprincipal
- Key Vault-integration til administration af hemmeligheder
- Administration af miljøspecifikke parametre

#### Praktiske øvelser
1. **Opsætning af flere miljøer**: Konfigurer dev-, staging- og prod-miljøer
2. **Sikkerhedskonfiguration**: Implementer godkendelse med administreret identitet
3. **Administration af hemmeligheder**: Integrer Azure Key Vault til følsomme data
4. **Parameteradministration**: Opret miljøspecifikke konfigurationer

#### Evalueringsspørgsmål
- Hvordan konfigurerer du forskellige miljøer med AZD?
- Hvad er fordelene ved at bruge administreret identitet frem for tjenesteprincipaler?
- Hvordan administrerer du applikationshemmeligheder sikkert?
- Hvad er konfigurationshierarkiet i AZD?

---

### Kapitel 4: Infrastruktur som kode og implementering (Uge 4-5)
**Varighed**: 2-3 timers læsning; afsæt ekstra tid til implementering | **Kompleksitet**: ⭐⭐⭐

#### Læringsmål
- Oprette og tilpasse Bicep-infrastrukturskabeloner
- Implementere avancerede implementeringsmønstre og -arbejdsgange
- Forstå strategier for klargøring af ressourcer
- Designe skalerbare arkitekturer med flere tjenester

- Implementere containeriserede applikationer med Azure Container Apps og AZD


#### Vigtige begreber at mestre
- Bicep-skabelonens struktur og bedste praksis
- Ressourceafhængigheder og rækkefølge for implementering
- Parameterfiler og skabelonmodularitet
- Brugerdefinerede hooks og automatisering af implementering
- Mønstre for implementering af containerapps (hurtig start, produktion, mikrotjenester)

#### Praktiske øvelser
1. **Oprettelse af brugerdefinerede skabeloner**: Byg en skabelon til en applikation med flere tjenester
2. **Avanceret Bicep**: Opret modulære, genanvendelige infrastrukturkomponenter
3. **Automatisering af implementering**: Implementer hooks før/og efter implementering
4. **Arkitekturdesign**: Implementer en kompleks mikrotjenestearkitektur
5. **Implementering af containerapp**: Implementer [Simple Flask API](../../../examples/container-app/simple-flask-api) og [Microservices Architecture](../../../examples/container-app/microservices) eksemplerne med AZD

#### Evalueringsspørgsmål
- Hvordan opretter du brugerdefinerede Bicep-skabeloner til AZD?
- Hvad er den bedste praksis for organisering af infrastrukturkode?
- Hvordan håndterer du ressourceafhængigheder i skabeloner?
- Hvilke implementeringsmønstre understøtter opdateringer uden nedetid?

---

### Kapitel 5: AI-løsninger med flere agenter (Uge 6-7)
**Varighed**: 2-3 timer | **Kompleksitet**: ⭐⭐⭐⭐

#### Læringsmål
- Designe og implementere AI-arkitekturer med flere agenter
- Orkestrere agenternes koordinering og kommunikation
- Identificere det implementerings- og overvågningsarbejde, der kræves før produktion
- Forstå agentspecialisering og arbejdsgangsmønstre
- Integrere containeriserede mikrotjenester som en del af løsninger med flere agenter

#### Vigtige begreber at mestre
- Arkitekturmønstre for flere agenter og designprincipper
- Agentkommunikationsprotokoller og dataflow
- Strategier for belastningsfordeling og skalering af AI-agenter
- Produktionsovervågning af systemer med flere agenter
- Kommunikation mellem tjenester i containeriserede miljøer

#### Praktiske øvelser
1. **Gennemgang af retail-arkitektur**: Analyser retail-blueprintet, og identificer, hvilke applikationskomponenter der skal implementeres før udrulning
2. **Agentdesign**: Beskriv Customer- og Inventory-agenternes adfærd som implementeringsarbejde; retail-containerne indeholder ingen agentkode
3. **Skalering af arkitektur**: Udarbejd tests af belastningsfordeling og failover i stedet for at antage, at de følger med
4. **Produktionsovervågning**: Definer krav til overvågning og alarmering; klargøring af Application Insights instrumenterer ikke en applikation
5. **Integration af mikrotjenester**: Udvid [Microservices Architecture](../../../examples/container-app/microservices) eksemplet, så det understøtter agentbaserede arbejdsgange
6. **Valgfri modeltest**: Gennemgå retail-projektets [syntetiske inferenskontrol](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) efter særskilt godkendt klargøring; alle fire implementeringer er påkrævet, og modelinferens er ikke en ende-til-ende-test af en agent

#### Evalueringsspørgsmål
- Hvordan designer du effektive kommunikationsmønstre for flere agenter?
- Hvad er de vigtigste overvejelser ved skalering af AI-agenters arbejdsbelastninger?
- Hvordan overvåger og fejlsøger du AI-systemer med flere agenter?
- Hvilke produktionsmønstre sikrer pålidelighed for AI-agenter?

---

### Kapitel 6: Validering og planlægning før implementering (Uge 8)
**Varighed**: 2-4 timers læsning; afsæt ekstra tid til tilpassede laboratorieøvelser | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Udføre omfattende kapacitetsplanlægning og ressourcevalidering
- Vælge optimale Azure-SKU'er med fokus på omkostningseffektivitet
- Implementere automatiserede kontroller og validering før flyvning
- Planlægge implementeringer med strategier for omkostningsoptimering

#### Vigtige begreber at mestre
- Azure-ressourcekvoter og kapacitetsbegrænsninger
- Kriterier for valg af SKU og omkostningsoptimering
- Automatiserede valideringsscripts og test
- Planlægning af implementering og risikovurdering

#### Praktiske øvelser
1. **Kapacitetsanalyse**: Analyser ressourcekravene til dine applikationer
2. **SKU-optimering**: Sammenlign og vælg omkostningseffektive tjenesteniveauer
3. **Automatisering af validering**: Implementer kontrolscripts før implementering
4. **Omkostningsplanlægning**: Udarbejd estimater og budgetter for implementeringsomkostninger

#### Evalueringsspørgsmål
- Hvordan validerer du Azure-kapacitet før implementering?
- Hvilke faktorer påvirker valget af SKU?
- Hvordan automatiserer du validering før implementering?
- Hvilke strategier hjælper med at optimere implementeringsomkostninger?
- Hvorfor kan ARM-validering og tilgængelig modelkvote bestå, selvom en tjeneste stadig afviser klargøringen?
- Hvad skal du gøre, når Azure rapporterer en begrænsning på kontoniveau for klargøring i stedet for kapacitetsmangel?

---

### Kapitel 7: Fejlfinding og fejlretning (Uge 9)
**Varighed**: 1-1,5 timer | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Udvikle systematiske fejlfindingsmetoder for AZD-implementeringer
- Løse almindelige problemer med implementering og konfiguration
- Fejlfinde AI-specifikke problemer og problemer med ydeevnen
- Implementere overvågning og alarmering til proaktiv registrering af problemer

#### Vigtige begreber at mestre
- Diagnosticeringsteknikker og logningsstrategier
- Almindelige fejlmønstre og deres løsninger
- Overvågning og optimering af ydeevne
- Procedurer for hændelseshåndtering og gendannelse

#### Praktiske øvelser
1. **Diagnostiske færdigheder**: Øv dig med implementeringer, der bevidst er ødelagt
2. **Loganalyse**: Brug Azure Monitor og Application Insights effektivt
3. **Justering af ydeevne**: Optimer applikationer med langsom ydeevne
4. **Gendannelsesprocedurer**: Implementer sikkerhedskopiering og nødberedskab
5. **Sikker håndtering af fejl**: Fjern private oplysninger fra diagnostikdata; stop, og kontakt Azure-support ved en tjenestesidebegrænsning for klargøring i stedet for at ændre identiteter, områder eller API'er for at omgå den

#### Evalueringsspørgsmål
- Hvad er de mest almindelige fejl ved AZD-implementering?
- Hvordan fejlsøger du problemer med godkendelse og tilladelser?
- Hvilke overvågningsstrategier hjælper med at forebygge produktionsproblemer?
- Hvordan optimerer du applikationers ydeevne i Azure?

---

### Kapitel 8: Produktions- og virksomhedsmønstre (Uge 10-11)
**Varighed**: 2-3 timer | **Kompleksitet**: ⭐⭐⭐⭐

#### Læringsmål
- Implementere implementeringsstrategier i virksomhedsklasse
- Designe sikkerhedsmønstre og rammer for overholdelse af regler
- Etablere overvågning, styring og omkostningsadministration
- Oprette skalerbare CI/CD-pipelines med AZD-integration
- Anvende bedste praksis for implementering af containerapps i produktion (sikkerhed, overvågning, omkostninger, CI/CD)

#### Vigtige begreber at mestre
- Krav til virksomhedssikkerhed og overholdelse af regler
- Styringsrammer og implementering af politikker
- Avanceret overvågning og omkostningsadministration
- CI/CD-integration og automatiserede implementeringspipelines
- Blue-green- og canary-implementeringsstrategier for containeriserede arbejdsbelastninger

#### Praktiske øvelser
1. **Virksomhedssikkerhed**: Implementer omfattende sikkerhedsmønstre
2. **Styringsramme**: Konfigurer Azure Policy og ressourceadministration
3. **Avanceret overvågning**: Opret dashboards og automatiseret alarmering
4. **CI/CD-integration**: Byg automatiserede implementeringspipelines
5. **Container Apps til produktion**: Anvend sikkerhed, overvågning og omkostningsoptimering på [Mikroservicearkitektur](../../../examples/container-app/microservices) eksempel

#### Evalueringsspørgsmål
- Hvordan implementerer du virksomhedssikkerhed i AZD-udrulninger?
- Hvilke styringsmønstre sikrer overholdelse af regler og omkostningskontrol?
- Hvordan designer du skalerbar overvågning af produktionssystemer?
- Hvilke CI/CD-mønstre fungerer bedst med AZD-arbejdsgange?

#### Læringsmål
- Forstå grundprincipperne og kernebegreberne i Azure Developer CLI
- Installer og konfigurer azd korrekt i dit udviklingsmiljø
- Gennemfør din første udrulning ved hjælp af en eksisterende skabelon
- Naviger i azd-projektstrukturen, og forstå de vigtigste komponenter

#### Vigtige begreber, du skal beherske
- Skabeloner, miljøer og tjenester
- Strukturen i konfigurationen af azure.yaml
- Grundlæggende azd-kommandoer (init, up, down, deploy)
- Principper for Infrastructure as Code
- Godkendelse og autorisation i Azure

#### Praktiske øvelser

**Øvelse 1.1: Installation og opsætning**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Øvelse 1.2: Første udrulning**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Øvelse 1.3: Analyse af projektstrukturen**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Spørgsmål til selvevaluering
1. Hvad er de tre centrale begreber i azd-arkitekturen?
2. Hvad er formålet med filen azure.yaml?
3. Hvordan hjælper miljøer med at administrere forskellige udrulningsmål?
4. Hvilke godkendelsesmetoder kan bruges med azd?
5. Hvad sker der, når du kører `azd up` for første gang?

---

## Ramme for fremdriftssporing og evaluering
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Øvelse 2.2: Avanceret konfiguration**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Øvelse 2.3: Sikkerhedskonfiguration**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Spørgsmål til selvevaluering
1. Hvordan håndterer azd prioritetsrækkefølgen for miljøvariabler?
2. Hvad er udrulningshooks, og hvornår bør du bruge dem?
3. Hvordan konfigurerer du forskellige SKU'er til forskellige miljøer?
4. Hvilke sikkerhedsmæssige konsekvenser har de forskellige godkendelsesmetoder?
5. Hvordan administrerer du hemmeligheder og følsomme konfigurationsdata?

### Modul 3: Udrulning og klargøring (Uge 4)

#### Læringsmål
- Behersk udrulningsarbejdsgange og bedste praksis
- Forstå Infrastructure as Code med Bicep-skabeloner
- Implementer komplekse arkitekturer med flere tjenester
- Optimer udrulningens ydeevne og pålidelighed

#### Vigtige begreber, du skal beherske
- Struktur og moduler i Bicep-skabeloner
- Ressourceafhængigheder og rækkefølge
- Udrulningsstrategier (blue-green, løbende opdateringer)
- Udrulninger i flere regioner
- Databasemigreringer og dataadministration

#### Praktiske øvelser

**Øvelse 3.1: Tilpasset infrastruktur**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Øvelse 3.2: Applikation med flere tjenester**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Øvelse 3.3: Databasintegration**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Spørgsmål til selvevaluering
1. Hvilke fordele har Bicep frem for ARM-skabeloner?
2. Hvordan håndterer du databasemigreringer i azd-udrulninger?
3. Hvilke strategier findes der for udrulninger uden nedetid?
4. Hvordan administrerer du afhængigheder mellem tjenester?
5. Hvilke overvejelser er vigtige ved udrulninger i flere regioner?

### Modul 4: Validering før udrulning (Uge 5)

#### Læringsmål
- Implementer omfattende kontroller før udrulning
- Behersk kapacitetsplanlægning og ressourc validering
- Forstå valg af SKU og omkostningsoptimering
- Byg automatiserede valideringspipelines

#### Vigtige begreber, du skal beherske
- Azure-ressourcekvoter og -begrænsninger
- Kriterier for valg af SKU og omkostningsmæssige konsekvenser
- Automatiserede valideringsscripts og -værktøjer
- Metoder til kapacitetsplanlægning
- Ydeevnetest og optimering

#### Praktiske øvelser

**Øvelse 4.1: Kapacitetsplanlægning**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Øvelse 4.2: Validering før start**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Øvelse 4.3: Optimering af SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Spørgsmål til selvevaluering
1. Hvilke faktorer bør påvirke valget af SKU?
2. Hvordan validerer du tilgængeligheden af Azure-ressourcer før udrulning?
3. Hvilke nøglekomponenter indgår i et system til kontrol før start?
4. Hvordan estimerer og styrer du udrulningsomkostninger?
5. Hvilken overvågning er afgørende for kapacitetsplanlægning?

### Modul 5: Fejlfinding og debugging (Uge 6)

#### Læringsmål
- Behersk systematiske fejlfindingsmetoder
- Opbyg ekspertise i debugging af komplekse udrulningsproblemer
- Implementer omfattende overvågning og alarmering
- Udarbejd procedurer for hændelsesberedskab og gendannelse

#### Vigtige begreber, du skal beherske
- Almindelige mønstre for udrulningsfejl
- Teknikker til loganalyse og korrelation
- Ydeevneovervågning og optimering
- Registrering af sikkerhedshændelser og reaktion på dem
- Katastrofeberedskab og forretningskontinuitet

#### Praktiske øvelser

**Øvelse 5.1: Fejlfindingsscenarier**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Øvelse 5.2: Implementering af overvågning**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Øvelse 5.3: Hændelsesberedskab**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Spørgsmål til selvevaluering
1. Hvad er den systematiske tilgang til fejlfinding af azd-udrulninger?
2. Hvordan korrelerer du logfiler på tværs af flere tjenester og ressourcer?
3. Hvilke overvågningsmålinger er vigtigst for tidlig problemregistrering?
4. Hvordan implementerer du effektive procedurer for katastrofeberedskab?
5. Hvilke nøglekomponenter indgår i en plan for hændelsesberedskab?

### Modul 6: Avancerede emner og bedste praksis (Uge 7-8)

#### Læringsmål
- Implementer udrulningsmønstre i virksomhedsklassen
- Behersk CI/CD-integration og automatisering
- Udvikl tilpassede skabeloner, og bidrag til fællesskabet
- Forstå avancerede krav til sikkerhed og overholdelse af regler

#### Vigtige begreber, du skal beherske
- CI/Mønstre for integration af CD-pipelines
- Udvikling og distribution af tilpassede skabeloner
- Virksomhedsstyring og overholdelse af regler
- Avancerede netværks- og sikkerhedskonfigurationer
- Ydeevneoptimering og omkostningsstyring

#### Praktiske øvelser

**Øvelse 6.1: CI/CD-integration**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Øvelse 6.2: Udvikling af tilpassede skabeloner**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Øvelse 6.3: Implementering i en virksomhed**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Spørgsmål til selvevaluering
1. Hvordan integrerer du azd i eksisterende CI/CD-arbejdsgange?
2. Hvilke vigtige overvejelser gælder for udvikling af tilpassede skabeloner?
3. Hvordan implementerer du styring og overholdelse af regler i azd-udrulninger?
4. Hvad er bedste praksis for udrulninger i virksomhedsskala?
5. Hvordan bidrager du effektivt til azd-fællesskabet?

## Praktiske projekter

### Projekt 1: Personlig porteføljehjemmeside
**Kompleksitet**: Begynder  
**Varighed**: 1-2 uger

Byg og udrul en personlig porteføljehjemmeside ved hjælp af:
- Statisk webstedshosting på Azure Storage
- Konfiguration af brugerdefineret domæne
- CDN-integration for global ydeevne
- Automatiseret udrulningspipeline

**Leverancer**:
- Fungerende websted udrullet på Azure
- Tilpasset azd-skabelon til udrulning af porteføljewebsteder
- Dokumentation af udrulningsprocessen
- Omkostningsanalyse og anbefalinger til optimering

### Projekt 2: Opgavestyringsapplikation
**Kompleksitet**: Mellemniveau  
**Varighed**: 2-3 uger

Opret en opgavestyringsapplikation med fuld stak, der indeholder:
- React-frontend udrullet til App Service
- Node.js-API-backend med godkendelse
- PostgreSQL-database med migreringer
- Application Insights-overvågning

**Leverancer**:
- Komplet applikation med brugergodkendelse
- Databaseskema og migreringsscripts
- Overvågningsdashboards og alarmeringsregler
- Konfiguration til udrulning i flere miljøer

### Projekt 3: E-handelsplatform med mikroservices
**Kompleksitet**: Avanceret  
**Varighed**: 4-6 uger

Design og implementer en e-handelsplatform baseret på mikroservices:
- Flere API-tjenester (katalog, ordrer, betalinger, brugere)
- Integration af meddelelseskø med Service Bus
- Redis-cache til optimering af ydeevne
- Omfattende logning og overvågning

**Referenceeksempel**: Se [Mikroservicearkitektur](../../../examples/container-app/microservices) for et læringseksempel med to tjenester og en udrulningsvejledning. Køer, persistens, godkendelse, betalingsbehandling og produktionsklargøring er separate projektopgaver.

**Leverancer**:
- Komplet mikroservicearkitektur
- Mønstre for kommunikation mellem tjenester
- Ydeevnetest og optimering
- Sikkerhedsimplementering klar til produktion

## Evaluering og certificering

### Vidensprøver

Gennemfør disse evalueringer efter hvert modul:

**Evaluering af modul 1**: Grundlæggende begreber og installation
- Flervalgsspørgsmål om kernebegreber
- Praktiske opgaver i installation og konfiguration
- Enkel udrulningsøvelse

**Evaluering af modul 2**: Konfiguration og miljøer
- Scenarier for miljøadministration
- Øvelser i fejlfinding af konfiguration
- Implementering af sikkerhedskonfiguration

**Evaluering af modul 3**: Udrulning og klargøring
- Udfordringer inden for infrastrukturdesign
- Scenarier for udrulning af flere tjenester
- Øvelser i ydeevneoptimering

**Evaluering af modul 4**: Validering før udrulning
- Casestudier i kapacitetsplanlægning
- Scenarier for omkostningsoptimering
- Implementering af valideringspipeline

**Evaluering af modul 5**: Fejlfinding og debugging
- Øvelser i problemdiagnosticering
- Opgaver i implementering af overvågning
- Simuleringer af hændelsesberedskab

**Evaluering af modul 6**: Avancerede emner
- CI/Design af CD-pipeline
- Udvikling af tilpassede skabeloner
- Scenarier for virksomhedsarkitektur

### Afsluttende hovedprojekt

Design og implementer en komplet løsning, der demonstrerer beherskelse af alle begreber:

**Krav**:
- Applikationsarkitektur med flere lag
- Flere udrulningsmiljøer
- Omfattende overvågning og alarmering
- Implementering af sikkerhed og overholdelse af regler
- Omkostningsoptimering og justering af ydeevne
- Komplet dokumentation og driftsvejledninger

**Evalueringskriterier**:
- Kvaliteten af den tekniske implementering
- Dokumentationens fuldstændighed
- Overholdelse af sikkerhed og bedste praksis
- Optimering af ydeevne og omkostninger
- Effektivitet af fejlfinding og overvågning

## Læringsressourcer og referencer

### Officiel dokumentation
- [Dokumentation til Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-dokumentation](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Fællesskabsressourcer
- [AZD-skabelongalleri](https://azure.github.io/awesome-azd/)
- [GitHub-organisationen Azure-Samples](https://github.com/Azure-Samples)
- [GitHub-arkivet for Azure Developer CLI](https://github.com/Azure/azure-dev)

### Øvelsesmiljøer
- [Gratis Azure-konto](https://azure.microsoft.com/free/)
- [Gratis niveau i Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Yderligere værktøjer
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools-udvidelsespakke](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Anbefalinger til studieplan

### Fuldtidsstudie (8 uger)
- **Uge 1-2**: Modul 1-2 (Kom godt i gang, konfiguration)
- **Uge 3-4**: Modul 3-4 (Udrulning, validering før udrulning)
- **Uge 5-6**: Modul 5-6 (Fejlfinding, avancerede emner)
- **Uge 7-8**: Praktiske projekter og afsluttende evaluering

### Deltidsstudie (16 uger)
- **Uge 1-4**: Modul 1 (Kom godt i gang)
- **Uge 5-7**: Modul 2 (Konfiguration og miljøer)
- **Uge 8-10**: Modul 3 (Udrulning og klargøring)
- **Uge 11-12**: Modul 4 (Validering før udrulning)
- **Uge 13-14**: Modul 5 (Fejlfinding og debugging)
- **Uge 15-16**: Modul 6 (Avancerede emner og evaluering)

---

## Ramme for fremdriftssporing og evaluering

### Tjekliste til gennemførelse af kapitler

Følg din fremdrift gennem hvert kapitel ved hjælp af disse målbare resultater:

#### 📚 Kapitel 1: Grundlag og hurtig start
- [ ] **Installation gennemført**: AZD installeret og verificeret på din platform
- [ ] **Første udrulning**: Skabelonen todo-nodejs-mongo blev udrullet
- [ ] **Miljøopsætning**: De første miljøvariabler blev konfigureret
- [ ] **Navigation blandt ressourcer**: Udrullede ressourcer blev undersøgt i Azure Portal
- [ ] **Beherskelse af kommandoer**: Fortrolig med grundlæggende AZD-kommandoer

#### 🤖 Kapitel 2: AI-først-udvikling  
- [ ] **Udrulning af AI-skabelon**: azure-search-openai-demo blev udrullet
- [ ] **RAG-implementering**: Dokumentindeksering og hentning blev konfigureret
- [ ] **Modelkonfiguration**: Flere AI-modeller med forskellige formål blev konfigureret
- [ ] **AI-overvågning**: Application Insights blev implementeret til AI-arbejdsbelastninger
- [ ] **Ydeevneoptimering**: AI-applikationens ydeevne blev finjusteret

#### ⚙️ Kapitel 3: Konfiguration og godkendelse
- [ ] **Opsætning af flere miljøer**: Miljøerne dev, staging og prod blev konfigureret
- [ ] **Implementering af sikkerhed**: Godkendelse med administreret identitet blev konfigureret
- [ ] **Håndtering af hemmeligheder**: Azure Key Vault blev integreret til følsomme data
- [ ] **Parameteradministration**: Miljøspecifikke konfigurationer blev oprettet
- [ ] **Beherskelse af godkendelse**: Sikre adgangsmønstre blev implementeret

#### 🏗️ Kapitel 4: Infrastructure as Code og udrulning
- [ ] **Oprettelse af tilpasset skabelon**: En applikationsskabelon med flere tjenester blev opbygget
- [ ] **Beherskelse af Bicep**: Modulære, genanvendelige infrastrukturkomponenter blev oprettet
- [ ] **Automatisering af udrulning**: Hooks før/og efter udrulning blev implementeret
- [ ] **Arkitekturdesign**: En kompleks mikroservicearkitektur blev udrullet
- [ ] **Optimering af skabeloner**: Skabeloner blev optimeret med hensyn til ydeevne og omkostninger

#### 🎯 Kapitel 5: AI-løsninger med flere agenter
- [ ] **Gennemgang af detailhandelsarkitektur**: Manglende applikationskomponenter blev identificeret, og deres implementering og validering blev planlagt
- [ ] **Tilpasning af agenter**: Adfærden for Customer- og Inventory-agenterne blev ændret
- [ ] **Skalering af arkitektur**: Belastningsfordeling og automatisk skalering blev implementeret
- [ ] **Produktionsovervågning**: Omfattende overvågning og alarmering blev konfigureret
- [ ] **Ydeevnejustering**: Ydeevnen for systemet med flere agenter blev optimeret

#### 🔍 Kapitel 6: Validering og planlægning før udrulning
- [ ] **Kapacitetsanalyse**: Analyserede ressourcekrav for applikationer
- [ ] **SKU-optimering**: Valgte omkostningseffektive serviceniveauer
- [ ] **Valideringsautomatisering**: Implementerede kontrolscripts før udrulning
- [ ] **Omkostningsplanlægning**: Udarbejdede estimater over udrulningsomkostninger og budgetter
- [ ] **Risikovurdering**: Identificerede og afbødede udrulningsrisici

#### 🚨 Kapitel 7: Fejlfinding og debugging
- [ ] **Diagnostiske færdigheder**: Fejlfindede med succes bevidst fejlbehæftede udrulninger
- [ ] **Loganalyse**: Brugte Azure Monitor og Application Insights effektivt
- [ ] **Ydelsesjustering**: Optimerede applikationer med langsom ydeevne
- [ ] **Gendannelsesprocedurer**: Implementerede sikkerhedskopiering og katastrofeberedskab
- [ ] **Opsætning af overvågning**: Oprettede proaktiv overvågning og alarmering

#### 🏢 Kapitel 8: Produktions- og virksomhedsmønstre
- [ ] **Virksomhedssikkerhed**: Implementerede omfattende sikkerhedsmønstre
- [ ] **Governance-rammeværk**: Konfigurerede Azure Policy og ressourcestyring
- [ ] **Avanceret overvågning**: Oprettede dashboards og automatiseret alarmering
- [ ] **CI/CD-integration**: Opbyggede automatiserede udrulningspipelines
- [ ] **Implementering af compliance**: Opfyldte krav til virksomhedens compliance

### Læringsplan og milepæle

#### Uge 1-2: Opbygning af grundlag
- **Milepæl**: Udrul den første AI-applikation med AZD
- **Validering**: Fungerende applikation tilgængelig via en offentlig URL
- **Færdigheder**: Grundlæggende AZD-arbejdsgange og integration af AI-tjenester

#### Uge 3-4: Suveræn konfiguration
- **Milepæl**: Udrulning i flere miljøer med sikker autentificering
- **Validering**: Samme applikation udrullet til dev/staging/prod
- **Færdigheder**: Miljøstyring og implementering af sikkerhed

#### Uge 5-6: Ekspertise i infrastruktur
- **Milepæl**: Tilpasset skabelon til en kompleks applikation med flere tjenester
- **Validering**: Genanvendelig skabelon udrullet af et andet teammedlem
- **Færdigheder**: Bicep-mestring og infrastrukturautomatisering

#### Uge 7-8: Avanceret AI-implementering
- **Milepæl**: Produktionsklar AI-løsning med flere agenter
- **Validering**: System, der håndterer belastning fra den virkelige verden med overvågning
- **Færdigheder**: Orkestrering af flere agenter og ydeevneoptimering

#### Uge 9-10: Produktionsparathed
- **Milepæl**: Udrulning i virksomhedsklasse med fuld compliance
- **Validering**: Består sikkerhedsgennemgang og revision af omkostningsoptimering
- **Færdigheder**: Governance, overvågning og CI/CD-integration

### Vurdering og certificering

#### Metoder til validering af viden
1. **Praktiske udrulninger**: Fungerende applikationer for hvert kapitel
2. **Kodegennemgange**: Vurdering af skabelon- og konfigurationskvalitet
3. **Problemløsning**: Fejlfindingsscenarier og løsninger
4. **Undervisning af ligestillede**: Forklar begreber for andre deltagere
5. **Bidrag til fællesskabet**: Del skabeloner eller forbedringer

#### Resultater af faglig udvikling
- **Portfolio-projekter**: Læringsudrulninger og arkitekturøvelser; produktionsparathed kræver separat implementering og gennemgang
- **Tekniske færdigheder**: Ekspertise i AZD og AI-udrulning efter branchestandard
- **Problemløsningsevner**: Selvstændig fejlfinding og optimering
- **Anerkendelse i fællesskabet**: Aktiv deltagelse i Azure-udviklerfællesskabet
- **Karriereudvikling**: Færdigheder, der kan anvendes direkte i cloud- og AI-roller

#### Succesmålinger
- **Udrulningssuccesrate**: >95 % vellykkede udrulninger
- **Fejlfindingstid**: <30 minutter for almindelige problemer
- **Ydeevneoptimering**: Målbare forbedringer af omkostninger og ydeevne
- **Sikkerhedsgennemgang**: Dokumentér kontroller og resterende mangler i forhold til din organisations krav; gennemførelse af kurset certificerer ikke compliance
- **Videnoverførsel**: Evne til at vejlede andre udviklere

### Kontinuerlig læring og engagement i fællesskabet

#### Hold dig opdateret
- **Azure-opdateringer**: Følg versionsbemærkningerne til Azure Developer CLI
- **Arrangementer i fællesskabet**: Deltag i arrangementer for Azure- og AI-udviklere
- **Dokumentation**: Bidrag til dokumentation og eksempler i fællesskabet
- **Feedbacksløjfe**: Giv feedback på kursusindhold og Azure-tjenester

#### Karriereudvikling
- **Professionelt netværk**: Få kontakt til Azure- og AI-eksperter
- **Muligheder for at holde oplæg**: Præsenter din læring på konferencer eller meetups
- **Bidrag til open source**: Bidrag til AZD-skabeloner og -værktøjer
- **Mentorordning**: Vejled andre udviklere på deres AZD-læringsrejse

---

**Kapitelnavigation:**
- **📚 Kursusforside**: [AZD for begyndere](../README.md)
- **📖 Begynd at lære**: [Kapitel 1: Grundlag og hurtig start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Fremskridtssporing**: Følg dine fremskridt gennem det omfattende læringsforløb med 8 kapitler
- **🤝 Fællesskab**: [Azure Discord](https://discord.gg/microsoft-azure) for support og diskussion

**Sporing af studieforløb**: Brug denne strukturerede vejledning til at mestre Azure Developer CLI gennem gradvis, praktisk læring med målbare resultater og fordele for din faglige udvikling.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->