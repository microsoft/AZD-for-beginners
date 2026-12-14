# Studieveiledning – omfattende læringsmål

**Navigasjon i læringsløpet**
- **📚 Kursforside**: [AZD for nybegynnere](../README.md)
- **📖 Begynn å lære**: [Kapittel 1: Grunnlag og rask start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Fremdriftssporing**: [Fullføring av kurset](../README.md#-course-completion--certification)

## Introduksjon

Denne omfattende studieveiledningen inneholder strukturerte læringsmål, nøkkelbegreper, praktiske øvelser og vurderingsmateriell som hjelper deg med å mestre Azure Developer CLI (azd). Bruk veiledningen til å følge med på fremdriften og sikre at du har gått gjennom alle de viktige emnene.

## Læringsmål

Når du har fullført denne studieveiledningen, vil du kunne:
- Mestre alle grunnleggende og avanserte konsepter i Azure Developer CLI
- Utvikle praktiske ferdigheter i utrulling og administrasjon av Azure-applikasjoner
- Bli trygg på feilsøking og optimalisering av utrullinger
- Forstå produksjonsklare utrullingsmetoder og sikkerhetshensyn

## Læringsutbytte

Når du har fullført alle delene av denne studieveiledningen, vil du kunne:
- Designe, rulle ut og administrere komplette applikasjonsarkitekturer med azd
- Implementere omfattende strategier for overvåking, sikkerhet og kostnadsoptimalisering
- Feilsøke komplekse utrullingsproblemer på egen hånd
- Opprette egendefinerte maler og bidra til azd-fellesskapet

## Læringsstruktur med 8 kapitler

Bruk [datert eksempel på valideringspost](../examples/VALIDATION.md) sammen med
denne veiledningen. Desembergrunnlaget er **azd 1.40.2**; Foundry-pakkens
**minimumsversjon 1.37.0** er ikke en påstand om den nyeste versjonen. En røyketest er en enkel kontroll
av en faktisk kjørende tjeneste, for eksempel helsesvaret. Et vellykket bygg
alene beviser ikke at tjenesten rulles ut eller fungerer.

Begynn med [læringsløpet for lokale applikasjoner](../examples/README.md#recommended-learning-path).
Bruk genererte inndata og Microsoft Entra-identitetsautentisering, ikke lagrede API
nøkler eller ekte kundedata. Retail-stillaset og eksterne prosjekter har
separate begrensninger for implementering, pakkenettverk og utrulling. Bruk
dokumenterte bevis til å velge en øvelse, i stedet for å anta at alle eksempler
er klare til å kjøres uendret.

### Kapittel 1: Grunnlag og rask start (Uke 1)
**Varighet**: 75–120 minutter, inkludert den første utrullingen | **Kompleksitet**: ⭐

#### Læringsmål
- Forstå kjernebegrepene og terminologien i Azure Developer CLI
- Installer og konfigurer AZD på utviklingsplattformen din
- Rull ut den første applikasjonen din med en eksisterende mal
- Naviger effektivt i AZD-kommandolinjegrensesnittet

#### Viktige begreper å mestre
- AZD-prosjektstruktur og komponenter (azure.yaml, infra/, src/)
- Malbaserte utrullingsarbeidsflyter
- Grunnleggende miljøkonfigurasjon
- Administrasjon av ressursgrupper og abonnementer

#### Praktiske øvelser
1. **Bekreft installasjonen**: Installer AZD og bekreft med `azd version`
2. **Første utrulling**: Rull ut [lokalt Flask-API](../../../examples/container-app/simple-flask-api) og bekreft helsetilstanden og CRUD-svarene. Ikke start med de arkiverte todo-malene
3. **Miljøoppsett**: Konfigurer de første miljøvariablene
4. **Utforsk ressurser**: Finn de utrullede ressursene i Azure Portal
5. **Utviklingsmiljø**: Kontroller `azd version` i [dev-containeren](../docs/chapter-01-foundation/dev-containers.md); skill mellom vellykket bygging av bildet og oppsett etter oppretting samt interaktiv oppstart
6. **Bekreft opprydding**: Se gjennom `azd down` for det valgte miljøet, og bekreft at ressursene forsvinner. Ikke utfør automatisk sletting eller rensing av gjenbrukte prosjekter

#### Vurderingsspørsmål
- Hva er kjernekomponentene i et AZD-prosjekt?
- Hvordan initialiserer du et nytt prosjekt fra en mal?
- Hva er forskjellen mellom `azd up` og `azd deploy`?
- Hvordan administrerer du flere miljøer med AZD?

---

### Kapittel 2: AI-først-utvikling (Uke 2)
**Varighet**: 4–5 timer, inkludert verkstedet | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Integrer Microsoft Foundry-tjenester i AZD-arbeidsflyter
- Bruk GA `microsoft.foundry` pakken med AZD 1.37.0+ for utvikling av vertsbaserte agenter
- Rull ut og konfigurer AI-drevne applikasjoner
- Forstå RAG (generering med utvidet gjenfinning) implementeringsmønstre
- Administrer utrulling og skalering av AI-modeller

#### Viktige begreper å mestre
- Integrering av Microsoft Foundry Models-tjenesten og API-administrasjon
- Konfigurasjon av AI Search og vektorindeksering
- Strategier for modellutrulling og kapasitetsplanlegging
- Overvåking av AI-applikasjoner og ytelsesoptimalisering
- Local Agent Inspector kontra skysporing, distribusjon av kildekode og evalueringsressurser i versjonskontroll

#### Praktiske øvelser
1. **Passordløs chat**: Følg [lokal chat-CLI](../../../examples/azure-openai-chat) for å klargjøre dedikerte ressurser og bekrefte et syntetisk svar og samtalehistorikken
2. **Valgfritt RAG-prosjekt**: Se gjennom [utrullingsplanen for Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) før du indekserer genererte dokumenter. Bygging av backend-bildet bekrefter ikke at hele applikasjonen fungerer
3. **Modellkonfigurasjon**: Konfigurer flere AI-modeller for ulike formål
4. **AI-overvåking**: Implementer Application Insights for AI-arbeidsbelastninger
5. **Vertsbasert agent med GA**: Følg [veiledningen for vertsbaserte agenter](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); sammenlign lokale svar med skysvar, se gjennom et evalueringsresultat og bekreft hvem som har ansvaret for opprydding

#### Vurderingsspørsmål
- Hvordan konfigurerer du Microsoft Foundry Models-tjenester i en AZD-mal?
- Hva er de viktigste komponentene i en RAG-arkitektur?
- Hvordan administrerer du kapasiteten og skaleringen til AI-modeller?
- Hvilke overvåkingsmålinger er viktige for AI-applikasjoner?
- Hvilke utvidelser er inkludert i `microsoft.foundry`, og hvorfor installeres evalueringer separat?
- Hvorfor medfører lokale agenttester fortsatt kostnader for Azure-modeller?
- Hva blir `azd down` liggende igjen når du gjenbruker et eksisterende Foundry-prosjekt?
- Hvorfor er ikke en fungerende lokal chat-CLI bevis på at en vertsbasert agent eller RAG-applikasjon er utrullet?

---

### Kapittel 3: Konfigurasjon og autentisering (Uke 3)
**Varighet**: 90–150 minutter, inkludert integreringsøvelsen | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Mestre strategier for miljøkonfigurasjon og -administrasjon
- Implementere sikre autentiseringsmønstre og administrert identitet
- Organisere ressurser med gode navnekonvensjoner
- Konfigurere utrullinger med flere miljøer (dev, staging, prod)

#### Viktige begreper å mestre
- Miljøhierarki og konfigurasjonsprioritet
- Autentisering med administrert identitet og tjenesteprinsipal
- Integrering av Key Vault for håndtering av hemmeligheter
- Administrasjon av miljøspesifikke parametere

#### Praktiske øvelser
1. **Oppsett av flere miljøer**: Konfigurer dev-, staging- og prod-miljøer
2. **Sikkerhetskonfigurasjon**: Implementer autentisering med administrert identitet
3. **Håndtering av hemmeligheter**: Integrer Azure Key Vault for sensitive data
4. **Parameteradministrasjon**: Opprett miljøspesifikke konfigurasjoner

#### Vurderingsspørsmål
- Hvordan konfigurerer du ulike miljøer med AZD?
- Hva er fordelene ved å bruke administrert identitet i stedet for tjenesteprinsipaler?
- Hvordan håndterer du programhemmeligheter på en sikker måte?
- Hva er konfigurasjonshierarkiet i AZD?

---

### Kapittel 4: Infrastruktur som kode og utrulling (Uke 4–5)
**Varighet**: 2–3 timer lesing; beregn ekstra tid til utrulling | **Kompleksitet**: ⭐⭐⭐

#### Læringsmål
- Opprette og tilpasse Bicep-infrastrukturmaler
- Implementere avanserte utrullingsmønstre og arbeidsflyter
- Forstå strategier for klargjøring av ressurser
- Designe skalerbare arkitekturer med flere tjenester

- Rulle ut containeriserte applikasjoner med Azure Container Apps og AZD


#### Viktige begreper å mestre
- Struktur og anbefalte fremgangsmåter for Bicep-maler
- Ressursavhengigheter og rekkefølge for utrulling
- Parameterfiler og modularitet i maler
- Egendefinerte kroker og automatisering av utrulling
- Mønstre for utrulling av containerapper (rask start, produksjon, mikrotjenester)

#### Praktiske øvelser
1. **Oppretting av egendefinert mal**: Bygg en applikasjonsmal med flere tjenester
2. **Bicep-mestring**: Opprett modulære, gjenbrukbare infrastrukturkomponenter
3. **Automatisering av utrulling**: førutrullingskroker/etterutrullingskroker
4. **Arkitekturdesign**: Rull ut en kompleks mikrotjenestearkitektur
5. **Utrulling av containerapper**: Rull ut [enkelt Flask-API](../../../examples/container-app/simple-flask-api) og [eksemplene på mikrotjenestearkitektur](../../../examples/container-app/microservices) med AZD

#### Vurderingsspørsmål
- Hvordan oppretter du egendefinerte Bicep-maler for AZD?
- Hva er anbefalte fremgangsmåter for organisering av infrastrukturkode?
- Hvordan håndterer du ressursavhengigheter i maler?
- Hvilke utrullingsmønstre støtter oppdateringer uten nedetid?

---

### Kapittel 5: AI-løsninger med flere agenter (Uke 6–7)
**Varighet**: 2–3 timer | **Kompleksitet**: ⭐⭐⭐⭐

#### Læringsmål
- Designe og implementere AI-arkitekturer med flere agenter
- Orkestrere koordinering og kommunikasjon mellom agenter
- Identifisere implementerings- og overvåkingsarbeidet som kreves før produksjonssetting
- Forstå spesialisering av agenter og arbeidsflytmønstre
- Integrere containeriserte mikrotjenester som del av løsninger med flere agenter

#### Viktige begreper å mestre
- Arkitekturmønstre og designprinsipper for flere agenter
- Kommunikasjonsprotokoller og dataflyt for agenter
- Strategier for lastbalansering og skalering av AI-agenter
- Produksjonsovervåking av systemer med flere agenter
- Tjeneste-til-tjeneste-kommunikasjon i containeriserte miljøer

#### Praktiske øvelser
1. **Gjennomgang av retail-arkitekturen**: Analyser retail-arkitekturskissen, og identifiser hvilke applikasjonskomponenter som må implementeres før utrulling
2. **Agentdesign**: Beskriv atferden til Customer- og Inventory-agentene som implementeringsarbeid; retail-containerne inneholder ingen agentkode
3. **Skalering av arkitektur**: Utarbeid tester for lastbalansering og failover i stedet for å anta at de følger med
4. **Produksjonsovervåking**: Definer krav til overvåking og varsling; klargjøring av Application Insights instrumenterer ikke en applikasjon
5. **Integrering av mikrotjenester**: Utvid [eksemplet på mikrotjenestearkitektur](../../../examples/container-app/microservices) for å støtte agentbaserte arbeidsflyter
6. **Valgfri modellrøyktest**: Se gjennom retail-prosjektets [syntetiske inferenskontroll](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) etter separat godkjent klargjøring. Alle fire utrullingene er nødvendige, og modellinferens er ikke en ende-til-ende-test av en agent

#### Vurderingsspørsmål
- Hvordan designer du effektive kommunikasjonsmønstre for flere agenter?
- Hva er de viktigste hensynene ved skalering av AI-agentarbeidsbelastninger?
- Hvordan overvåker og feilsøker du AI-systemer med flere agenter?
- Hvilke produksjonsmønstre sikrer pålitelighet for AI-agenter?

---

### Kapittel 6: Validering og planlegging før utrulling (Uke 8)
**Varighet**: 2–4 timer lesing; beregn ekstra tid til tilpassede laboratorieøvelser | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Utføre omfattende kapasitetsplanlegging og ressursvalidering
- Velge optimale Azure-SKU-er for kostnadseffektivitet
- Implementere automatiserte kontroller og validering før utrulling
- Planlegge utrullinger med strategier for kostnadsoptimalisering

#### Viktige begreper å mestre
- Azure-ressurskvoter og kapasitetsbegrensninger
- Kriterier for SKU-valg og kostnadsoptimalisering
- Automatiserte valideringsskript og testing
- Utrullingsplanlegging og risikovurdering

#### Praktiske øvelser
1. **Kapasitetsanalyse**: Analyser ressursbehovene til applikasjonene dine
2. **SKU-optimalisering**: Sammenlign og velg kostnadseffektive tjenestenivåer
3. **Automatisering av validering**: Implementer skript for kontroller før utrulling
4. **Kostnadsplanlegging**: Utarbeid kostnadsoverslag og budsjetter for utrulling

#### Vurderingsspørsmål
- Hvordan validerer du Azure-kapasitet før utrulling?
- Hvilke faktorer påvirker valg av SKU?
- Hvordan automatiserer du validering før utrulling?
- Hvilke strategier bidrar til å optimalisere utrullingskostnader?
- Hvorfor kan ARM-validering og tilgjengelig modellkvote være godkjent selv om en tjeneste likevel avviser klargjøringen?
- Hva bør du gjøre når Azure rapporterer en begrensning på kontonivå for klargjøring, i stedet for kapasitetsmangel?

---

### Kapittel 7: Feilsøking og avlusing (Uke 9)
**Varighet**: 1–1,5 timer | **Kompleksitet**: ⭐⭐

#### Læringsmål
- Utvikle systematiske metoder for feilsøking av AZD-utrullinger
- Løse vanlige problemer med utrulling og konfigurasjon
- Feilsøke AI-spesifikke problemer og ytelsesproblemer
- Implementere overvåking og varsling for proaktiv problemdeteksjon

#### Viktige begreper å mestre
- Diagnoseteknikker og strategier for logging
- Vanlige feil- og feilmønstre, og hvordan de løses
- Ytelsesovervåking og optimalisering
- Håndtering av hendelser og gjenopprettingsprosedyrer

#### Praktiske øvelser
1. **Diagnoseferdigheter**: Øv med utrullinger som med vilje er ødelagt
2. **Logganalyse**: Bruk Azure Monitor og Application Insights effektivt
3. **Ytelsesjustering**: Optimaliser applikasjoner med lav ytelse
4. **Gjenopprettingsprosedyrer**: Implementer sikkerhetskopiering og nødgjenoppretting
5. **Sikker håndtering av feil**: Rediger bort private diagnostikkopplysninger; stopp og kontakt Azure-støtte ved en tjenestesidebegrensning for klargjøring, i stedet for å endre identiteter, regioner eller API-er for å omgå den

#### Vurderingsspørsmål
- Hva er de vanligste feilene ved AZD-utrulling?
- Hvordan feilsøker du problemer med autentisering og tillatelser?
- Hvilke overvåkingsstrategier bidrar til å forebygge produksjonsproblemer?
- Hvordan optimaliserer du applikasjonsytelsen i Azure?

---

### Kapittel 8: Produksjons- og virksomhetsmønstre (Uke 10–11)
**Varighet**: 2–3 timer | **Kompleksitet**: ⭐⭐⭐⭐

#### Læringsmål
- Implementere utrullingsstrategier på virksomhetsnivå
- Designe sikkerhetsmønstre og rammeverk for samsvar
- Etablere overvåking, styring og kostnadsadministrasjon
- Opprette skalerbare CI/CD-pipelines med AZD-integrering
- Bruke anbefalte fremgangsmåter for utrulling av containerapper til produksjon (sikkerhet, overvåking, kostnader, CI/CD)

#### Viktige begreper å mestre
- Krav til virksomhetssikkerhet og samsvar
- Styringsrammeverk og implementering av policyer
- Avansert overvåking og kostnadsadministrasjon
- CI/CD-integrering og automatiserte utrullingspipelines
- Blue-green- og canary-utrullingsstrategier for containeriserte arbeidsbelastninger

#### Praktiske øvelser
1. **Virksomhetssikkerhet**: Implementer omfattende sikkerhetsmønstre
2. **Styringsrammeverk**: Sett opp Azure Policy og ressursadministrasjon
3. **Avansert overvåking**: Opprett instrumentbord og automatisert varsling
4. **CI/CD-integrering**: Bygg automatiserte utrullingspipelines
5. **Container Apps for produksjon**: Bruk sikkerhet, overvåking og kostnadsoptimalisering på [mikrotjenestearkitektur](../../../examples/container-app/microservices) eksempelet

#### Vurderingsspørsmål
- Hvordan implementerer du sikkerhet på bedriftsnivå i AZD-distribusjoner?
- Hvilke styringsmønstre sikrer samsvar og kostnadskontroll?
- Hvordan utformer du skalerbar overvåking for produksjonssystemer?
- Hvilke CI/CD-mønstre fungerer best med AZD-arbeidsflyter?

#### Læringsmål
- Forstå grunnleggende Azure Developer CLI og sentrale konsepter
- Installer og konfigurer azd i utviklingsmiljøet ditt
- Fullfør din første distribusjon ved hjelp av en eksisterende mal
- Naviger i azd-prosjektstrukturen og forstå de viktigste komponentene

#### Viktige konsepter å mestre
- Maler, miljøer og tjenester
- Struktur for azure.yaml-konfigurasjon
- Grunnleggende azd-kommandoer (init, up, down, deploy)
- Prinsipper for infrastruktur som kode
- Azure-autentisering og autorisasjon

#### Praktiske øvelser

**Øvelse 1.1: Installasjon og oppsett**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Øvelse 1.2: Første distribusjon**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Øvelse 1.3: Analyse av prosjektstruktur**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Egenvurderingsspørsmål
1. Hva er de tre sentrale konseptene i azd-arkitekturen?
2. Hva er formålet med filen azure.yaml?
3. Hvordan bidrar miljøer til å administrere ulike distribusjonsmål?
4. Hvilke autentiseringsmetoder kan brukes med azd?
5. Hva skjer når du kjører `azd up` for første gang?

---

## Fremdriftssporing og vurderingsrammeverk
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Øvelse 2.2: Avansert konfigurasjon**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Øvelse 2.3: Sikkerhetskonfigurasjon**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Egenvurderingsspørsmål
1. Hvordan håndterer azd prioritering av miljøvariabler?
2. Hva er distribusjonskroker, og når bør du bruke dem?
3. Hvordan konfigurerer du ulike SKU-er for ulike miljøer?
4. Hvilke sikkerhetsmessige konsekvenser har ulike autentiseringsmetoder?
5. Hvordan administrerer du hemmeligheter og sensitive konfigurasjonsdata?

### Modul 3: Distribusjon og klargjøring (Uke 4)

#### Læringsmål
- Mestre distribusjonsarbeidsflyter og anbefalte fremgangsmåter
- Forstå infrastruktur som kode med Bicep-maler
- Implementere komplekse arkitekturer med flere tjenester
- Optimalisere distribusjonsytelse og -pålitelighet

#### Viktige konsepter å mestre
- Bicep-malstruktur og moduler
- Ressursavhengigheter og rekkefølge
- Distribusjonsstrategier (blue-green, rullerende oppdateringer)
- Distribusjoner i flere regioner
- Databasemigreringer og dataadministrasjon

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

**Øvelse 3.2: Applikasjon med flere tjenester**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Øvelse 3.3: Databaseintegrasjon**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Egenvurderingsspørsmål
1. Hva er fordelene ved å bruke Bicep fremfor ARM-maler?
2. Hvordan håndterer du databasemigreringer i azd-distribusjoner?
3. Hvilke strategier finnes for distribusjoner uten nedetid?
4. Hvordan administrerer du avhengigheter mellom tjenester?
5. Hva bør tas hensyn til ved distribusjoner i flere regioner?

### Modul 4: Validering før distribusjon (Uke 5)

#### Læringsmål
- Implementere omfattende kontroller før distribusjon
- Mestre kapasitetsplanlegging og ressursvalidering
- Forstå valg av SKU og kostnadsoptimalisering
- Bygge automatiserte valideringspipeliner

#### Viktige konsepter å mestre
- Azure-kvoter og ressursgrenser
- Kriterier for valg av SKU og kostnadskonsekvenser
- Automatiserte valideringsskript og -verktøy
- Metoder for kapasitetsplanlegging
- Ytelsestesting og optimalisering

#### Praktiske øvelser

**Øvelse 4.1: Kapasitetsplanlegging**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Øvelse 4.2: Validering før oppstart**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Øvelse 4.3: SKU-optimalisering**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Egenvurderingsspørsmål
1. Hvilke faktorer bør påvirke beslutninger om valg av SKU?
2. Hvordan validerer du tilgjengeligheten av Azure-ressurser før distribusjon?
3. Hva er de viktigste komponentene i et system for kontroller før oppstart?
4. Hvordan anslår og kontrollerer du distribusjonskostnader?
5. Hvilken overvåking er nødvendig for kapasitetsplanlegging?

### Modul 5: Feilsøking og feilsøking i kode (Uke 6)

#### Læringsmål
- Mestre systematiske feilsøkingsmetoder
- Utvikle ekspertise i feilsøking av komplekse distribusjonsproblemer
- Implementere omfattende overvåking og varsling
- Bygge prosedyrer for hendelsesrespons og gjenoppretting

#### Viktige konsepter å mestre
- Vanlige mønstre for distribusjonsfeil
- Teknikker for logganalyse og korrelasjon
- Ytelsesovervåking og optimalisering
- Oppdagelse og håndtering av sikkerhetshendelser
- Katastrofegjenoppretting og forretningskontinuitet

#### Praktiske øvelser

**Øvelse 5.1: Feilsøkingsscenarioer**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Øvelse 5.2: Implementering av overvåking**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Øvelse 5.3: Hendelsesrespons**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Egenvurderingsspørsmål
1. Hva er den systematiske fremgangsmåten for feilsøking av azd-distribusjoner?
2. Hvordan korrelerer du logger på tvers av flere tjenester og ressurser?
3. Hvilke overvåkingsmålinger er viktigst for tidlig problemdeteksjon?
4. Hvordan implementerer du effektive prosedyrer for katastrofegjenoppretting?
5. Hva er de viktigste komponentene i en plan for hendelsesrespons?

### Modul 6: Avanserte emner og anbefalte fremgangsmåter (Uke 7–8)

#### Læringsmål
- Implementere distribusjonsmønstre på bedriftsnivå
- Mestre CI/CD-integrasjon og automatisering
- Utvikle tilpassede maler og bidra til fellesskapet
- Forstå avanserte krav til sikkerhet og samsvar

#### Viktige konsepter å mestre
- CI/Mønstre for CD-pipelineintegrasjon
- Utvikling og distribusjon av tilpassede maler
- Styring og samsvar på bedriftsnivå
- Avanserte konfigurasjoner for nettverk og sikkerhet
- Ytelsesoptimalisering og kostnadsadministrasjon

#### Praktiske øvelser

**Øvelse 6.1: CI/CD-integrasjon**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Øvelse 6.2: Utvikling av tilpassede maler**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Øvelse 6.3: Implementering på bedriftsnivå**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Egenvurderingsspørsmål
1. Hvordan integrerer du azd i eksisterende CI/CD-arbeidsflyter?
2. Hva er de viktigste hensynene ved utvikling av tilpassede maler?
3. Hvordan implementerer du styring og samsvar i azd-distribusjoner?
4. Hva er anbefalt praksis for distribusjoner i stor skala på bedriftsnivå?
5. Hvordan bidrar du effektivt til azd-fellesskapet?

## Praktiske prosjekter

### Prosjekt 1: Personlig porteføljenettsted
**Kompleksitet**: Nybegynner  
**Varighet**: 1–2 uker

Bygg og distribuer et personlig porteføljenettsted ved hjelp av:
- Hosting av statiske nettsteder på Azure Storage
- Konfigurasjon av tilpasset domene
- CDN-integrasjon for global ytelse
- Automatisert distribusjonspipeline

**Leveranser**:
- Fungerende nettsted distribuert på Azure
- Tilpasset azd-mal for distribusjon av porteføljer
- Dokumentasjon av distribusjonsprosessen
- Kostnadsanalyse og anbefalinger for optimalisering

### Prosjekt 2: Oppgavebehandlingsapplikasjon
**Kompleksitet**: Middels  
**Varighet**: 2–3 uker

Lag en fullstack-applikasjon for oppgavebehandling med:
- React-grensesnitt distribuert til App Service
- Node.js-API-bakdel med autentisering
- PostgreSQL-database med migreringer
- Application Insights-overvåking

**Leveranser**:
- Komplett applikasjon med brukergodkjenning
- Databaseskjema og migreringsskript
- Overvåkingsinstrumentbord og varslingsregler
- Konfigurasjon for distribusjon i flere miljøer

### Prosjekt 3: E-handelsplattform med mikrotjenester
**Kompleksitet**: Avansert  
**Varighet**: 4–6 uker

Utform og implementer en e-handelsplattform basert på mikrotjenester:
- Flere API-tjenester (katalog, bestillinger, betalinger, brukere)
- Meldingskøintegrasjon med Service Bus
- Redis-hurtigbuffer for ytelsesoptimalisering
- Omfattende logging og overvåking

**Referanseeksempel**: Se [Mikrotjenestearkitektur](../../../examples/container-app/microservices) for et læringseksempel med to tjenester og en distribusjonsveiledning. Køer, datalagring, autentisering, betalingsbehandling og produksjonsherding er egne prosjektoppgaver.

**Leveranser**:
- Komplett mikrotjenestearkitektur
- Mønstre for kommunikasjon mellom tjenester
- Ytelsestesting og optimalisering
- Sikkerhetsimplementering klar for produksjon

## Vurdering og sertifisering

### Kunnskapskontroller

Fullfør disse vurderingene etter hver modul:

**Vurdering av modul 1**: Grunnleggende konsepter og installasjon
- Flervalgsoppgaver om sentrale konsepter
- Praktiske oppgaver i installasjon og konfigurasjon
- Enkel distribusjonsøvelse

**Vurdering av modul 2**: Konfigurasjon og miljøer
- Scenarioer for miljøadministrasjon
- Øvelser i feilsøking av konfigurasjon
- Implementering av sikkerhetskonfigurasjon

**Vurdering av modul 3**: Distribusjon og klargjøring
- Utfordringer innen infrastrukturdesign
- Scenarioer for distribusjon av flere tjenester
- Øvelser i ytelsesoptimalisering

**Vurdering av modul 4**: Validering før distribusjon
- Kasusstudier i kapasitetsplanlegging
- Scenarioer for kostnadsoptimalisering
- Implementering av valideringspipeline

**Vurdering av modul 5**: Feilsøking og feilsøking i kode
- Øvelser i problemdiagnostikk
- Oppgaver i implementering av overvåking
- Simuleringer av hendelsesrespons

**Vurdering av modul 6**: Avanserte emner
- CI/Utforming av CD-pipeline
- Utvikling av tilpassede maler
- Scenarioer for bedriftsarkitektur

### Avsluttende hovedprosjekt

Utform og implementer en komplett løsning som viser at du behersker alle konseptene:

**Krav**:
- Applikasjonsarkitektur med flere nivåer
- Flere distribusjonsmiljøer
- Omfattende overvåking og varsling
- Implementering av sikkerhet og samsvar
- Kostnadsoptimalisering og ytelsesjustering
- Fullstendig dokumentasjon og driftsveiledninger

**Vurderingskriterier**:
- Kvaliteten på den tekniske implementeringen
- Hvor fullstendig dokumentasjonen er
- Etterlevelse av sikkerhetskrav og anbefalt praksis
- Ytelses- og kostnadsoptimalisering
- Effektivitet i feilsøking og overvåking

## Studieressurser og referanser

### Offisiell dokumentasjon
- [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-dokumentasjon](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Ressurser fra fellesskapet
- [AZD-malgalleri](https://azure.github.io/awesome-azd/)
- [GitHub-organisasjonen Azure-Samples](https://github.com/Azure-Samples)
- [GitHub-repositoriet for Azure Developer CLI](https://github.com/Azure/azure-dev)

### Øvingsmiljøer
- [Gratis Azure-konto](https://azure.microsoft.com/free/)
- [Gratisnivået i Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Flere verktøy
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Utvidelsespakke for Azure-verktøy](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Anbefalte studieplaner

### Heltidsstudier (8 uker)
- **Uke 1–2**: Modul 1–2 (Komme i gang, konfigurasjon)
- **Uke 3–4**: Modul 3–4 (Distribusjon, validering før distribusjon)
- **Uke 5–6**: Modul 5–6 (Feilsøking, avanserte emner)
- **Uke 7–8**: Praktiske prosjekter og avsluttende vurdering

### Deltidsstudier (16 uker)
- **Uke 1–4**: Modul 1 (Komme i gang)
- **Uke 5–7**: Modul 2 (Konfigurasjon og miljøer)
- **Uke 8–10**: Modul 3 (Distribusjon og klargjøring)
- **Uke 11–12**: Modul 4 (Validering før distribusjon)
- **Uke 13–14**: Modul 5 (Feilsøking og feilsøking i kode)
- **Uke 15–16**: Modul 6 (Avanserte emner og vurdering)

---

## Fremdriftssporing og vurderingsrammeverk

### Sjekkliste for fullføring av kapitler

Følg fremdriften din gjennom hvert kapittel ved hjelp av disse målbare resultatene:

#### 📚 Kapittel 1: Grunnlag og hurtigstart
- [ ] **Installasjon fullført**: AZD installert og kontrollert på plattformen din
- [ ] **Første distribusjon**: Malen todo-nodejs-mongo distribuert
- [ ] **Miljøoppsett**: Første miljøvariabler konfigurert
- [ ] **Ressursnavigering**: Distribuerte ressurser utforsket i Azure-portalen
- [ ] **Kommandomestring**: Behersker grunnleggende AZD-kommandoer

#### 🤖 Kapittel 2: AI-først-utvikling  
- [ ] **Distribusjon av AI-mal**: azure-search-openai-demo distribuert
- [ ] **RAG-implementering**: Dokumentindeksering og -henting konfigurert
- [ ] **Modellkonfigurasjon**: Flere AI-modeller satt opp for ulike formål
- [ ] **AI-overvåking**: Application Insights implementert for AI-arbeidsbelastninger
- [ ] **Ytelsesoptimalisering**: Ytelsen til AI-applikasjonen finjustert

#### ⚙️ Kapittel 3: Konfigurasjon og autentisering
- [ ] **Oppsett av flere miljøer**: Utviklings-, test- og produksjonsmiljøer konfigurert
- [ ] **Sikkerhetsimplementering**: Autentisering med administrert identitet satt opp
- [ ] **Hemmelighetsadministrasjon**: Azure Key Vault integrert for sensitive data
- [ ] **Parameteradministrasjon**: Miljøspesifikke konfigurasjoner opprettet
- [ ] **Autentiseringsmestring**: Sikre tilgangsmønstre implementert

#### 🏗️ Kapittel 4: Infrastruktur som kode og distribusjon
- [ ] **Oppretting av tilpasset mal**: Mal for applikasjon med flere tjenester bygget
- [ ] **Bicep-mestring**: Modulære, gjenbrukbare infrastrukturkomponenter opprettet
- [ ] **Automatisering av distribusjon**: Implementerte kroker før/og etter distribusjon
- [ ] **Arkitekturdesign**: Kompleks mikrotjenestearkitektur distribuert
- [ ] **Optimalisering av maler**: Maler optimalisert for ytelse og kostnad

#### 🎯 Kapittel 5: AI-løsninger med flere agenter
- [ ] **Gjennomgang av detaljhandelsarkitektur**: Manglende applikasjonskomponenter identifisert, og implementering og validering av dem planlagt
- [ ] **Tilpasning av agenter**: Atferden til Customer- og Inventory-agentene endret
- [ ] **Skalering av arkitektur**: Lastbalansering og automatisk skalering implementert
- [ ] **Produksjonsovervåking**: Omfattende overvåking og varsling satt opp
- [ ] **Ytelsesjustering**: Ytelsen til systemet med flere agenter optimalisert

#### 🔍 Kapittel 6: Validering og planlegging før distribusjon
- [ ] **Kapasitetsanalyse**: Analyserte ressursbehovene for applikasjoner
- [ ] **SKU-optimalisering**: Valgte kostnadseffektive tjenestenivåer
- [ ] **Valideringsautomatisering**: Implementerte skript for kontroller før distribusjon
- [ ] **Kostnadsplanlegging**: Utarbeidet kostnadsoverslag og budsjetter for distribusjon
- [ ] **Risikovurdering**: Identifiserte og reduserte risikoer ved distribusjon

#### 🚨 Kapittel 7: Feilsøking og debugging
- [ ] **Diagnostiske ferdigheter**: Feilsøkte distribusjoner som med hensikt var ødelagt
- [ ] **Logganalyse**: Brukte Azure Monitor og Application Insights effektivt
- [ ] **Ytelsesjustering**: Optimaliserte applikasjoner med lav ytelse
- [ ] **Gjenopprettingsprosedyrer**: Implementerte sikkerhetskopiering og katastrofegjenoppretting
- [ ] **Oppsett av overvåking**: Opprettet proaktiv overvåking og varsling

#### 🏢 Kapittel 8: Produksjons- og virksomhetsmønstre
- [ ] **Virksomhetssikkerhet**: Implementerte omfattende sikkerhetsmønstre
- [ ] **Styringsrammeverk**: Konfigurerte Azure Policy og ressursadministrasjon
- [ ] **Avansert overvåking**: Opprettet instrumentbord og automatisert varsling
- [ ] **CI/CD-integrasjon**: Bygde automatiserte distribusjonspipelines
- [ ] **Implementering av samsvar**: Oppfylte krav til samsvar for virksomheter

### Læringsplan og milepæler

#### Uke 1–2: Bygg et grunnlag
- **Milepæl**: Distribuer den første AI-applikasjonen med AZD
- **Validering**: Fungerende applikasjon tilgjengelig via en offentlig URL
- **Ferdigheter**: Grunnleggende AZD-arbeidsflyter og integrering av AI-tjenester

#### Uke 3–4: Bli ekspert på konfigurasjon
- **Milepæl**: Distribusjon til flere miljøer med sikker autentisering
- **Validering**: Samme applikasjon distribuert til utviklingsmiljøet/testmiljøet/produksjonsmiljøet
- **Ferdigheter**: Miljøadministrasjon og implementering av sikkerhet

#### Uke 5–6: Infrastrukturkompetanse
- **Milepæl**: Tilpasset mal for en kompleks applikasjon med flere tjenester
- **Validering**: Gjenbrukbar mal distribuert av et annet teammedlem
- **Ferdigheter**: Ekspertise i Bicep og infrastrukturautomatisering

#### Uke 7–8: Avansert AI-implementering
- **Milepæl**: Produksjonsklar AI-løsning med flere agenter
- **Validering**: System som håndterer belastning fra den virkelige verden med overvåking
- **Ferdigheter**: Orkestrering av flere agenter og ytelsesoptimalisering

#### Uke 9–10: Klargjøring for produksjon
- **Milepæl**: Distribusjon på virksomhetsnivå med fullt samsvar
- **Validering**: Består sikkerhetsgjennomgang og revisjon av kostnadsoptimalisering
- **Ferdigheter**: Styring, overvåking og CI/CD-integrasjon

### Vurdering og sertifisering

#### Metoder for kunnskapsvalidering
1. **Praktiske distribusjoner**: Fungerende applikasjoner for hvert kapittel
2. **Kodegjennomganger**: Vurdering av kvaliteten på maler og konfigurasjon
3. **Problemløsning**: Feilsøkingsscenarioer og løsninger
4. **Undervisning av medstudenter**: Forklar konsepter til andre som lærer
5. **Bidrag til fellesskapet**: Del maler eller forbedringer

#### Resultater for faglig utvikling
- **Porteføljeprosjekter**: Læringsdistribusjoner og arkitekturøvelser; produksjonsberedskap krever separat implementering og gjennomgang
- **Tekniske ferdigheter**: Bransjestandardisert ekspertise innen AZD og AI-distribusjon
- **Problemløsningsevner**: Selvstendig feilsøking og optimalisering
- **Anerkjennelse i fellesskapet**: Aktiv deltakelse i Azure-utviklerfellesskapet
- **Karriereutvikling**: Ferdigheter som er direkte relevante for roller innen sky og AI

#### Suksessmålinger
- **Andel vellykkede distribusjoner**: >95 % vellykkede distribusjoner
- **Feilsøkingstid**: <30 minutter for vanlige problemer
- **Ytelsesoptimalisering**: Påviselige forbedringer i kostnader og ytelse
- **Sikkerhetsgjennomgang**: Dokumenter kontroller og gjenværende mangler opp mot kravene i organisasjonen din; fullført kurs sertifiserer ikke samsvar
- **Kunnskapsoverføring**: Evne til å veilede andre utviklere

### Kontinuerlig læring og engasjement i fellesskapet

#### Hold deg oppdatert
- **Azure-oppdateringer**: Følg versjonsmerknadene for Azure Developer CLI
- **Arrangementer i fellesskapet**: Delta på arrangementer for Azure- og AI-utviklere
- **Dokumentasjon**: Bidra til dokumentasjon og eksempler for fellesskapet
- **Tilbakemeldingssløyfe**: Gi tilbakemeldinger om kursinnhold og Azure-tjenester

#### Karriereutvikling
- **Profesjonelt nettverk**: Knytt kontakt med Azure- og AI-eksperter
- **Muligheter for å holde foredrag**: Presenter det du har lært på konferanser eller treff
- **Bidrag til åpen kildekode**: Bidra til AZD-maler og -verktøy
- **Mentorskap**: Veiled andre utviklere på læringsreisen deres med AZD

---

**Kapitelnavigasjon:**
- **📚 Kursoversikt**: [AZD for nybegynnere](../README.md)
- **📖 Begynn å lære**: [Kapittel 1: Grunnlag og rask start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Fremdriftssporing**: Følg fremgangen din gjennom det omfattende læringsløpet på 8 kapitler
- **🤝 Fellesskap**: [Azure Discord](https://discord.gg/microsoft-azure) for støtte og diskusjon

**Sporing av læringsfremdrift**: Bruk denne strukturerte veiledningen til å mestre Azure Developer CLI gjennom trinnvis, praktisk læring med målbare resultater og fordeler for faglig utvikling.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->