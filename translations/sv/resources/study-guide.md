# Studiehandledning – omfattande lärandemål

**Navigering i lärvägen**
- **📚 Kursens startsida**: [AZD för nybörjare](../README.md)
- **📖 Börja lära dig**: [Kapitel 1: Grunder och snabbstart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Uppföljning av framsteg**: [Slutförande av kursen](../README.md#-course-completion--certification)

## Introduktion

Den här omfattande studiehandledningen innehåller strukturerade lärandemål, nyckelbegrepp, övningar och bedömningsmaterial som hjälper dig att behärska Azure Developer CLI (azd). Använd den här handledningen för att följa dina framsteg och se till att du har gått igenom alla viktiga ämnen.

## Lärandemål

När du har slutfört den här studiehandledningen kommer du att kunna:
- Behärska alla grundläggande och avancerade begrepp i Azure Developer CLI
- Utveckla praktiska färdigheter i att distribuera och hantera Azure-appar
- Bygga upp självförtroende när du felsöker och optimerar distributioner
- Förstå produktionsklara distributionsmetoder och säkerhetsöverväganden

## Läranderesultat

När du har slutfört alla avsnitt i den här studiehandledningen kommer du att kunna:
- Utforma, distribuera och hantera kompletta programarkitekturer med azd
- Implementera omfattande strategier för övervakning, säkerhet och kostnadsoptimering
- Felsöka komplexa distributionsproblem på egen hand
- Skapa anpassade mallar och bidra till azd-communityn

## Lärandestruktur med 8 kapitel

Använd [den daterade valideringsposten för exempel](../examples/VALIDATION.md) tillsammans med
den här handledningen. Baslinjen från december är **azd 1.40.2**; Foundry-paketets
**minimikrav på version 1.37.0** är inget påstående om den senaste versionen. Ett röktest är en enkel kontroll
av en verklig tjänst som körs, till exempel dess hälsosvar. En lyckad byggåtgärd
bevisar inte i sig att tjänsten distribueras eller fungerar.

Börja med [lärvägen för lokala appar](../examples/README.md#recommended-learning-path).
Använd genererade indata och autentisering med Microsoft Entra-identitet, inte sparade API
nycklar eller verkliga kunddata. Retail-stommen och externa projekt har
separata begränsningar för implementering, paketnätverk och distribution; använd deras
dokumenterade belägg för att välja en övning i stället för att anta att varje exempel är
redo att köras utan ändringar.

### Kapitel 1: Grunder och snabbstart (Vecka 1)
**Tidsåtgång**: 75–120 minuter inklusive den första distributionen | **Komplexitet**: ⭐

#### Lärandemål
- Förstå grundläggande begrepp och terminologi i Azure Developer CLI
- Installera och konfigurera AZD på din utvecklingsplattform
- Distribuera din första app med en befintlig mall
- Navigera effektivt i AZD:s kommandoradsgränssnitt

#### Viktiga begrepp att behärska
- AZD-projektstruktur och komponenter (azure.yaml, infra/, src/)
- Mallbaserade distributionsflöden
- Grunderna i miljökonfiguration
- Hantering av resursgrupper och prenumerationer

#### Praktiska övningar
1. **Verifiera installationen**: Installera AZD och verifiera med `azd version`
2. **Första distributionen**: Distribuera [det lokala Flask-API:et](../../../examples/container-app/simple-flask-api) och verifiera dess hälso- och CRUD-svar; utgå inte från de arkiverade todo-mallarna
3. **Miljökonfiguration**: Konfigurera dina första miljövariabler
4. **Utforska resurser**: Navigera bland distribuerade resurser i Azure Portal
5. **Utvecklingsmiljö**: Kontrollera `azd version` i [dev-containern](../docs/chapter-01-foundation/dev-containers.md); skilj mellan att avbildningen har byggts och att efterföljande konfiguration och interaktiv start har lyckats
6. **Verifiera rensning**: Granska `azd down` för den valda miljön och bekräfta att dess resurser försvinner; rensa eller ta inte automatiskt bort projekt som används igen

#### Bedömningsfrågor
- Vilka är kärnkomponenterna i ett AZD-projekt?
- Hur initierar du ett nytt projekt från en mall?
- Vad är skillnaden mellan `azd up` och `azd deploy`?
- Hur hanterar du flera miljöer med AZD?

---

### Kapitel 2: AI-först-utveckling (Vecka 2)
**Tidsåtgång**: 4–5 timmar inklusive workshopen | **Komplexitet**: ⭐⭐

#### Lärandemål
- Integrera Microsoft Foundry-tjänster med AZD-arbetsflöden
- Använd det allmänt tillgängliga `microsoft.foundry` paketet med AZD 1.37.0 eller senare för utveckling med värdbaserade agenter
- Distribuera och konfigurera AI-drivna appar
- Förstå RAG- (mönster för Retrieval-Augmented Generation) implementation
- Hantera distribution och skalning av AI-modeller

#### Viktiga begrepp att behärska
- Integration av Microsoft Foundry Models-tjänsten och API-hantering
- Konfiguration av AI Search och vektorindexering
- Strategier för modelldistribution och kapacitetsplanering
- Övervakning av AI-appar och prestandaoptimering
- Local Agent Inspector jämfört med molnspårningar, distribution av källkod och utvärderingstillgångar i versionshantering

#### Praktiska övningar
1. **Chatt utan lösenord**: Följ [det lokala chatt-CLI:et](../../../examples/azure-openai-chat) för att etablera dess dedikerade resurser och verifiera ett syntetiskt svar och konversationshistorik
2. **Valfritt RAG-projekt**: Granska [distributionsplanen för Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) innan du indexerar genererade dokument; byggandet av backend-avbildningen intygar inte att hela appen fungerar
3. **Modellkonfiguration**: Konfigurera flera AI-modeller med olika användningsområden
4. **AI-övervakning**: Implementera Application Insights för AI-arbetsbelastningar
5. **Värdbaserad agent med allmän tillgänglighet**: Följ [genomgången av den värdbaserade agenten](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); jämför lokala svar med molnsvar, granska ett utvärderingsresultat och kontrollera vem som ansvarar för rensningen

#### Bedömningsfrågor
- Hur konfigurerar du Microsoft Foundry Models-tjänster i en AZD-mall?
- Vilka är huvudkomponenterna i en RAG-arkitektur?
- Hur hanterar du kapacitet och skalning för AI-modeller?
- Vilka övervakningsmått är viktiga för AI-appar?
- Vilka tillägg ingår i `microsoft.foundry`, och varför installeras utvärderingar separat?
- Varför medför lokala agenttester fortfarande kostnader för Azure-modeller?
- Vad lämnar `azd down` kvar när du återanvänder ett befintligt Foundry-projekt?
- Varför innebär ett fungerande lokalt chatt-CLI inte att en värdbaserad agent eller RAG-app har distribuerats?

---

### Kapitel 3: Konfiguration och autentisering (Vecka 3)
**Tidsåtgång**: 90–150 minuter inklusive integrationsövning | **Komplexitet**: ⭐⭐

#### Lärandemål
- Behärska strategier för miljökonfiguration och miljöhantering
- Implementera säkra autentiseringsmönster och hanterad identitet
- Organisera resurser med lämpliga namngivningskonventioner
- Konfigurera distributioner med flera miljöer (dev, staging, prod)

#### Viktiga begrepp att behärska
- Miljöernas hierarki och konfigurationsprioritet
- Autentisering med hanterad identitet och tjänstehuvudnamn
- Key Vault-integrering för hantering av hemligheter
- Hantering av miljöspecifika parametrar

#### Praktiska övningar
1. **Konfiguration av flera miljöer**: Konfigurera dev-, staging- och prod-miljöer
2. **Säkerhetskonfiguration**: Implementera autentisering med hanterad identitet
3. **Hantering av hemligheter**: Integrera Azure Key Vault för känsliga data
4. **Parameterhantering**: Skapa miljöspecifika konfigurationer

#### Bedömningsfrågor
- Hur konfigurerar du olika miljöer med AZD?
- Vilka är fördelarna med att använda hanterad identitet i stället för tjänstehuvudnamn?
- Hur hanterar du programhemligheter på ett säkert sätt?
- Hur ser konfigurationshierarkin ut i AZD?

---

### Kapitel 4: Infrastruktur som kod och distribution (Vecka 4–5)
**Tidsåtgång**: 2–3 timmars läsning; avsätt extra tid för distributionen | **Komplexitet**: ⭐⭐⭐

#### Lärandemål
- Skapa och anpassa Bicep-infrastrukturmallar
- Implementera avancerade distributionsmönster och arbetsflöden
- Förstå strategier för etablering av resurser
- Utforma skalbara arkitekturer med flera tjänster

- Distribuera containerbaserade appar med Azure Container Apps och AZD


#### Viktiga begrepp att behärska
- Bicep-mallstruktur och bästa praxis
- Resursberoenden och distributionsordning
- Parameterfiler och modularitet i mallar
- Anpassade hooks och automatisering av distribution
- Distributionsmönster för containerappar (snabbstart, produktion, mikrotjänster)

#### Praktiska övningar
1. **Skapa en anpassad mall**: Bygg en mall för en app med flera tjänster
2. **Bemästra Bicep**: Skapa modulära, återanvändbara infrastrukturkomponenter
3. **Automatisering av distribution**: Implementera hooks före/och efter distribution
4. **Arkitekturdesign**: Distribuera en komplex mikrotjänstarkitektur
5. **Distribution av containerappar**: Distribuera [det enkla Flask-API:et](../../../examples/container-app/simple-flask-api) och [exemplen på mikrotjänstarkitektur](../../../examples/container-app/microservices) med AZD

#### Bedömningsfrågor
- Hur skapar du anpassade Bicep-mallar för AZD?
- Vilken är bästa praxis för att organisera infrastrukturkod?
- Hur hanterar du resursberoenden i mallar?
- Vilka distributionsmönster stöder uppdateringar utan driftstopp?

---

### Kapitel 5: AI-lösningar med flera agenter (Vecka 6–7)
**Tidsåtgång**: 2–3 timmar | **Komplexitet**: ⭐⭐⭐⭐

#### Lärandemål
- Utforma och implementera AI-arkitekturer med flera agenter
- Samordna agenters samverkan och kommunikation
- Identifiera det implementerings- och övervakningsarbete som krävs före produktion
- Förstå agenters specialisering och arbetsflödesmönster
- Integrera containerbaserade mikrotjänster som en del av lösningar med flera agenter

#### Viktiga begrepp att behärska
- Arkitekturmönster och designprinciper för flera agenter
- Kommunikationsprotokoll och dataflöde mellan agenter
- Strategier för lastbalansering och skalning av AI-agenter
- Produktionsövervakning av system med flera agenter
- Kommunikation mellan tjänster i containerbaserade miljöer

#### Praktiska övningar
1. **Granskning av retail-arkitekturen**: Analysera retail-ritningen och identifiera vilka appkomponenter som måste implementeras före distribution
2. **Agentdesign**: Beskriv beteendet för Customer- och Inventory-agenterna som implementeringsarbete; retail-containrarna innehåller ingen agentkod
3. **Skalning av arkitektur**: Ta fram tester för lastbalansering och redundans i stället för att anta att de redan finns
4. **Produktionsövervakning**: Definiera krav på övervakning och aviseringar; etablering av Application Insights innebär inte att en app instrumenteras
5. **Integrering av mikrotjänster**: Utöka [exemplet med mikrotjänstarkitektur](../../../examples/container-app/microservices) så att det stöder agentbaserade arbetsflöden
6. **Valfri modellkontroll**: Granska retail-projektets [syntetiska inferenskontroll](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) efter separat godkänd etablering; alla fyra distributionerna krävs, och modellsinferens är inte ett agenttest från början till slut

#### Bedömningsfrågor
- Hur utformar du effektiva kommunikationsmönster för flera agenter?
- Vilka är de viktigaste övervägandena när AI-agenters arbetsbelastning skalas?
- Hur övervakar och felsöker du AI-system med flera agenter?
- Vilka produktionsmönster säkerställer tillförlitlighet för AI-agenter?

---

### Kapitel 6: Validering och planering före distribution (Vecka 8)
**Tidsåtgång**: 2–4 timmars läsning; avsätt extra tid för anpassade labbövningar | **Komplexitet**: ⭐⭐

#### Lärandemål
- Genomföra omfattande kapacitetsplanering och resursvalidering
- Välja optimala Azure-SKU:er för kostnadseffektivitet
- Implementera automatiserade kontroller och validering före distribution
- Planera distributioner med strategier för kostnadsoptimering

#### Viktiga begrepp att behärska
- Azure-resurskvoter och kapacitetsbegränsningar
- Kriterier för val av SKU och kostnadsoptimering
- Automatiserade valideringsskript och tester
- Distributionsplanering och riskbedömning

#### Praktiska övningar
1. **Kapacitetsanalys**: Analysera resursbehoven för dina appar
2. **SKU-optimering**: Jämför och välj kostnadseffektiva tjänstenivåer
3. **Automatiserad validering**: Implementera kontrollskript före distribution
4. **Kostnadsplanering**: Ta fram kostnadsberäkningar och budgetar för distribution

#### Bedömningsfrågor
- Hur validerar du Azure-kapacitet före distribution?
- Vilka faktorer påverkar valet av SKU?
- Hur automatiserar du validering före distribution?
- Vilka strategier hjälper till att optimera distributionskostnader?
- Varför kan ARM-validering och tillgänglig modellkvot godkännas samtidigt som en tjänst ändå avvisar etableringen?
- Vad ska du göra när Azure rapporterar en begränsning på kontonivå för etablering i stället för kapacitetsbrist?

---

### Kapitel 7: Felsökning och felavhjälpning (Vecka 9)
**Tidsåtgång**: 1–1,5 timmar | **Komplexitet**: ⭐⭐

#### Lärandemål
- Utveckla systematiska felsökningsmetoder för AZD-distributioner
- Lösa vanliga distributions- och konfigurationsproblem
- Felsöka AI-specifika problem och prestandaproblem
- Implementera övervakning och aviseringar för proaktiv problemidentifiering

#### Viktiga begrepp att behärska
- Diagnostiktekniker och loggningsstrategier
- Vanliga felmönster och lösningar
- Prestandaövervakning och optimering
- Incidenthantering och återställningsrutiner

#### Praktiska övningar
1. **Diagnostiska färdigheter**: Öva med avsiktligt felkonfigurerade distributioner
2. **Logganalys**: Använd Azure Monitor och Application Insights effektivt
3. **Prestandaoptimering**: Optimera appar med låg prestanda
4. **Återställningsrutiner**: Implementera säkerhetskopiering och haveriberedskap
5. **Säker felhantering**: Redigera bort privata diagnostikuppgifter; avbryt och kontakta Azure-supporten vid en etableringsbegränsning på tjänstesidan i stället för att ändra identiteter, regioner eller API:er för att kringgå den

#### Bedömningsfrågor
- Vilka är de vanligaste AZD-distributionsfelen?
- Hur felsöker du autentiserings- och behörighetsproblem?
- Vilka övervakningsstrategier hjälper till att förebygga produktionsproblem?
- Hur optimerar du programprestanda i Azure?

---

### Kapitel 8: Produktions- och företagsmönster (Vecka 10–11)
**Tidsåtgång**: 2–3 timmar | **Komplexitet**: ⭐⭐⭐⭐

#### Lärandemål
- Implementera distributionsstrategier på företagsnivå
- Utforma säkerhetsmönster och ramverk för regelefterlevnad
- Etablera övervakning, styrning och kostnadshantering
- Skapa skalbara CI/CD-pipelines med AZD-integrering
- Tillämpa bästa praxis för distribution av containerappar i produktion (säkerhet, övervakning, kostnad, CI/CD)

#### Viktiga begrepp att behärska
- Krav på säkerhet och regelefterlevnad för företag
- Ramverk för styrning och implementering av principer
- Avancerad övervakning och kostnadshantering
- CI/CD-integrering och automatiserade distributionspipelines
- Blue-green- och canary-distributionsstrategier för containerbaserade arbetsbelastningar

#### Praktiska övningar
1. **Säkerhet för företag**: Implementera omfattande säkerhetsmönster
2. **Ramverk för styrning**: Konfigurera Azure Policy och resurshantering
3. **Avancerad övervakning**: Skapa instrumentpaneler och automatiserade aviseringar
4. **CI/CD-integrering**: Bygg automatiserade distributionspipelines
5. **Container Apps i produktion**: Tillämpa säkerhet, övervakning och kostnadsoptimering på [Mikrotjänstarkitektur](../../../examples/container-app/microservices) exemplet

#### Bedömningsfrågor
- Hur implementerar du företagssäkerhet i AZD-distributioner?
- Vilka styrningsmönster säkerställer efterlevnad och kostnadskontroll?
- Hur utformar du skalbar övervakning för produktionssystem?
- Vilka CI-/CD-mönster fungerar bäst med AZD-arbetsflöden?

#### Lärandemål
- Förstå grunderna och kärnkoncepten i Azure Developer CLI
- Installera och konfigurera azd på din utvecklingsmiljö
- Genomför din första distribution med en befintlig mall
- Navigera i azd-projektstrukturen och förstå viktiga komponenter

#### Viktiga koncept att behärska
- Mallar, miljöer och tjänster
- Strukturen i konfigurationen azure.yaml
- Grundläggande azd-kommandon (init, up, down, deploy)
- Principer för infrastruktur som kod
- Autentisering och auktorisering i Azure

#### Praktiska övningar

**Övning 1.1: Installation och konfiguration**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Övning 1.2: Första distributionen**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Övning 1.3: Analys av projektstruktur**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Självbedömningsfrågor
1. Vilka är de tre centrala koncepten i azd-arkitekturen?
2. Vad är syftet med filen azure.yaml?
3. Hur hjälper miljöer till att hantera olika distributionsmål?
4. Vilka autentiseringsmetoder kan användas med azd?
5. Vad händer när du kör `azd up` för första gången?

---

## Ramverk för uppföljning av framsteg och bedömning
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Övning 2.2: Avancerad konfiguration**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Övning 2.3: Säkerhetskonfiguration**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Självbedömningsfrågor
1. Hur hanterar azd företrädesordningen för miljövariabler?
2. Vad är distributionshooks och när bör du använda dem?
3. Hur konfigurerar du olika SKU:er för olika miljöer?
4. Vilka säkerhetskonsekvenser får olika autentiseringsmetoder?
5. Hur hanterar du hemligheter och känsliga konfigurationsdata?

### Modul 3: Distribution och etablering (Vecka 4)

#### Lärandemål
- Behärska distributionsarbetsflöden och bästa praxis
- Förstå infrastruktur som kod med Bicep-mallar
- Implementera komplexa arkitekturer med flera tjänster
- Optimera distributionens prestanda och tillförlitlighet

#### Viktiga koncept att behärska
- Bicep-mallars struktur och moduler
- Resursberoenden och ordningsföljd
- Distributionsstrategier (blue-green, löpande uppdateringar)
- Distributioner i flera regioner
- Databasmigreringar och datahantering

#### Praktiska övningar

**Övning 3.1: Anpassad infrastruktur**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Övning 3.2: Applikation med flera tjänster**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Övning 3.3: Databasintegration**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Självbedömningsfrågor
1. Vilka fördelar har Bicep jämfört med ARM-mallar?
2. Hur hanterar du databasmigreringar i azd-distributioner?
3. Vilka strategier finns för distributioner utan avbrott?
4. Hur hanterar du beroenden mellan tjänster?
5. Vad bör man tänka på vid distributioner i flera regioner?

### Modul 4: Validering före distribution (Vecka 5)

#### Lärandemål
- Implementera omfattande kontroller före distribution
- Behärska kapacitetsplanering och resursvalidering
- Förstå SKU-val och kostnadsoptimering
- Skapa automatiserade valideringspipelines

#### Viktiga koncept att behärska
- Azure-resurskvoter och begränsningar
- Kriterier för SKU-val och kostnadskonsekvenser
- Automatiserade valideringsskript och verktyg
- Metoder för kapacitetsplanering
- Prestandatestning och optimering

#### Praktiska övningar

**Övning 4.1: Kapacitetsplanering**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Övning 4.2: Validering före distribution**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Övning 4.3: SKU-optimering**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Självbedömningsfrågor
1. Vilka faktorer bör påverka beslut om SKU-val?
2. Hur validerar du tillgängligheten för Azure-resurser före distribution?
3. Vilka är de viktigaste komponenterna i ett system för kontroller före distribution?
4. Hur uppskattar och kontrollerar du distributionskostnader?
5. Vilken övervakning är nödvändig för kapacitetsplanering?

### Modul 5: Felsökning och avlusning (Vecka 6)

#### Lärandemål
- Behärska systematiska felsökningsmetoder
- Utveckla expertis i att felsöka komplexa distributionsproblem
- Implementera omfattande övervakning och aviseringar
- Skapa rutiner för incidenthantering och återställning

#### Viktiga koncept att behärska
- Vanliga mönster för distributionsfel
- Logganalys och korrelationstekniker
- Prestandaövervakning och optimering
- Upptäckt och hantering av säkerhetsincidenter
- Katastrofåterställning och verksamhetskontinuitet

#### Praktiska övningar

**Övning 5.1: Felsökningsscenarier**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Övning 5.2: Implementering av övervakning**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Övning 5.3: Incidenthantering**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Självbedömningsfrågor
1. Vilket systematiskt tillvägagångssätt bör användas för att felsöka azd-distributioner?
2. Hur korrelerar du loggar mellan flera tjänster och resurser?
3. Vilka övervakningsmått är viktigast för att upptäcka problem tidigt?
4. Hur implementerar du effektiva rutiner för katastrofåterställning?
5. Vilka är de viktigaste komponenterna i en incidenthanteringsplan?

### Modul 6: Avancerade ämnen och bästa praxis (Vecka 7–8)

#### Lärandemål
- Implementera distributionsmönster för företag
- Behärska integrering av CI-/CD och automatisering
- Utveckla anpassade mallar och bidra till communityn
- Förstå avancerade krav på säkerhet och regelefterlevnad

#### Viktiga koncept att behärska
- CI-/CD-pipelines och integrationsmönster
- Utveckling och distribution av anpassade mallar
- Styrning och efterlevnad för företag
- Avancerade nätverks- och säkerhetskonfigurationer
- Prestandaoptimering och kostnadshantering

#### Praktiska övningar

**Övning 6.1: CI-/CD-integration**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Övning 6.2: Utveckling av anpassade mallar**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Övning 6.3: Implementering i företag**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Självbedömningsfrågor
1. Hur integrerar du azd i befintliga CI-/CD-arbetsflöden?
2. Vilka är de viktigaste aspekterna att tänka på vid utveckling av anpassade mallar?
3. Hur implementerar du styrning och efterlevnad i azd-distributioner?
4. Vilken bästa praxis gäller för distributioner i företagsskala?
5. Hur bidrar du effektivt till azd-communityn?

## Praktiska projekt

### Projekt 1: Personlig portföljwebbplats
**Svårighetsgrad**: Nybörjare  
**Varaktighet**: 1–2 veckor

Bygg och distribuera en personlig portföljwebbplats med hjälp av:
- Statisk webbplatshotellösning på Azure Storage
- Konfiguration av anpassad domän
- CDN-integration för global prestanda
- Automatiserad distributionspipeline

**Leveranser**:
- Fungerande webbplats distribuerad på Azure
- Anpassad azd-mall för distribution av portföljwebbplatser
- Dokumentation av distributionsprocessen
- Kostnadsanalys och rekommendationer för optimering

### Projekt 2: Uppgiftshanteringsapplikation
**Svårighetsgrad**: Medel  
**Varaktighet**: 2–3 veckor

Skapa en uppgiftshanteringsapplikation med full stack och:
- React-frontend distribuerad till App Service
- Node.js API-backend med autentisering
- PostgreSQL-databas med migreringar
- Övervakning med Application Insights

**Leveranser**:
- Komplett applikation med användarautentisering
- Databasschema och migreringsskript
- Övervakningsinstrumentpaneler och aviseringsregler
- Distributionskonfiguration för flera miljöer

### Projekt 3: E-handelsplattform med mikrotjänster
**Svårighetsgrad**: Avancerad  
**Varaktighet**: 4–6 veckor

Utforma och implementera en e-handelsplattform baserad på mikrotjänster:
- Flera API-tjänster (katalog, beställningar, betalningar, användare)
- Meddelandeköintegration med Service Bus
- Redis-cache för prestandaoptimering
- Omfattande loggning och övervakning

**Referensexempel**: Se [Mikrotjänstarkitektur](../../../examples/container-app/microservices) för ett exempel med två tjänster för inlärning och en distributionsguide. Köer, beständig lagring, autentisering, betalningshantering och produktionshärdning är separata projektuppgifter.

**Leveranser**:
- Komplett mikrotjänstarkitektur
- Mönster för kommunikation mellan tjänster
- Prestandatestning och optimering
- Säkerhetsimplementation redo för produktion

## Bedömning och certifiering

### Kunskapskontroller

Genomför dessa bedömningar efter varje modul:

**Bedömning av modul 1**: Grundläggande koncept och installation
- Flervalsfrågor om centrala koncept
- Praktiska uppgifter för installation och konfiguration
- Enkel distributionsövning

**Bedömning av modul 2**: Konfiguration och miljöer
- Scenarier för miljöhantering
- Övningar i felsökning av konfiguration
- Implementering av säkerhetskonfiguration

**Bedömning av modul 3**: Distribution och etablering
- Utmaningar inom infrastrukturdesign
- Distributionsscenarier med flera tjänster
- Övningar i prestandaoptimering

**Bedömning av modul 4**: Validering före distribution
- Fallstudier i kapacitetsplanering
- Scenarier för kostnadsoptimering
- Implementering av valideringspipeline

**Bedömning av modul 5**: Felsökning och avlusning
- Övningar i problemdiagnostik
- Uppgifter för implementering av övervakning
- Simuleringar av incidenthantering

**Bedömning av modul 6**: Avancerade ämnen
- CI-/CD-pipelinedesign
- Utveckling av anpassade mallar
- Scenarier för företagsarkitektur

### Avslutande projekt

Utforma och implementera en komplett lösning som visar att du behärskar alla koncept:

**Krav**:
- Applikationsarkitektur i flera nivåer
- Flera distributionsmiljöer
- Omfattande övervakning och aviseringar
- Implementering av säkerhet och efterlevnad
- Kostnadsoptimering och prestandajustering
- Fullständig dokumentation och driftinstruktioner

**Utvärderingskriterier**:
- Kvalitet på den tekniska implementeringen
- Dokumentationens fullständighet
- Efterlevnad av säkerhetskrav och bästa praxis
- Prestanda- och kostnadsoptimering
- Effektivitet i felsökning och övervakning

## Studiematerial och referenser

### Officiell dokumentation
- [Dokumentation för Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-dokumentation](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Communityresurser
- [AZD-mallgalleri](https://azure.github.io/awesome-azd/)
- [Azure-Samples-organisationen på GitHub](https://github.com/Azure-Samples)
- [Azure Developer CLI-databasen på GitHub](https://github.com/Azure/azure-dev)

### Övningsmiljöer
- [Kostnadsfritt Azure-konto](https://azure.microsoft.com/free/)
- [Kostnadsfri nivå för Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ytterligare verktyg
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Tilläggspaketet Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Rekommenderat studieschema

### Heltidsstudier (8 veckor)
- **Vecka 1–2**: Modul 1–2 (Kom igång, konfiguration)
- **Vecka 3–4**: Modul 3–4 (Distribution, validering före distribution)
- **Vecka 5–6**: Modul 5–6 (Felsökning, avancerade ämnen)
- **Vecka 7–8**: Praktiska projekt och slutbedömning

### Deltidsstudier (16 veckor)
- **Vecka 1–4**: Modul 1 (Kom igång)
- **Vecka 5–7**: Modul 2 (Konfiguration och miljöer)
- **Vecka 8–10**: Modul 3 (Distribution och etablering)
- **Vecka 11–12**: Modul 4 (Validering före distribution)
- **Vecka 13–14**: Modul 5 (Felsökning och avlusning)
- **Vecka 15–16**: Modul 6 (Avancerade ämnen och bedömning)

---

## Ramverk för uppföljning av framsteg och bedömning

### Checklista för kapitelavslut

Följ dina framsteg genom varje kapitel med dessa mätbara resultat:

#### 📚 Kapitel 1: Grunder och snabbstart
- [ ] **Installationen klar**: AZD installerat och verifierat på din plattform
- [ ] **Första distributionen**: Mallen todo-nodejs-mongo har distribuerats
- [ ] **Miljökonfiguration**: De första miljövariablerna har konfigurerats
- [ ] **Resursnavigering**: Distribuerade resurser har utforskats i Azure Portal
- [ ] **Behärskning av kommandon**: Bekväm med grundläggande AZD-kommandon

#### 🤖 Kapitel 2: AI-först-utveckling  
- [ ] **Distribution av AI-mall**: azure-search-openai-demo har distribuerats
- [ ] **RAG-implementering**: Dokumentindexering och hämtning har konfigurerats
- [ ] **Modellkonfiguration**: Flera AI-modeller med olika syften har konfigurerats
- [ ] **AI-övervakning**: Application Insights har implementerats för AI-arbetsbelastningar
- [ ] **Prestandaoptimering**: AI-applikationens prestanda har finjusterats

#### ⚙️ Kapitel 3: Konfiguration och autentisering
- [ ] **Konfiguration av flera miljöer**: Miljöerna dev, staging och prod har konfigurerats
- [ ] **Säkerhetsimplementering**: Autentisering med hanterad identitet har konfigurerats
- [ ] **Hantering av hemligheter**: Azure Key Vault har integrerats för känsliga data
- [ ] **Parameterhantering**: Miljöspecifika konfigurationer har skapats
- [ ] **Behärskning av autentisering**: Säkra åtkomstmönster har implementerats

#### 🏗️ Kapitel 4: Infrastruktur som kod och distribution
- [ ] **Skapande av anpassad mall**: En mall för en applikation med flera tjänster har byggts
- [ ] **Bicep-behärskning**: Modulära, återanvändbara infrastrukturkomponenter har skapats
- [ ] **Automatisering av distribution**: Kontroller före/och efter distribution har implementerats
- [ ] **Arkitekturdesign**: En komplex mikrotjänstarkitektur har distribuerats
- [ ] **Malloptimering**: Mallar har optimerats för prestanda och kostnad

#### 🎯 Kapitel 5: AI-lösningar med flera agenter
- [ ] **Granskning av detaljhandelsarkitektur**: Saknade applikationskomponenter har identifierats, och deras implementering och validering har planerats
- [ ] **Anpassning av agenter**: Beteendena hos Customer- och Inventory-agenterna har ändrats
- [ ] **Skalning av arkitekturen**: Lastbalansering och automatisk skalning har implementerats
- [ ] **Produktionsövervakning**: Omfattande övervakning och aviseringar har konfigurerats
- [ ] **Prestandajustering**: Prestandan för systemet med flera agenter har optimerats

#### 🔍 Kapitel 6: Validering och planering före distribution
- [ ] **Kapacitetsanalys**: Analyserade resurskrav för program
- [ ] **SKU-optimering**: Valde kostnadseffektiva tjänstenivåer
- [ ] **Valideringsautomatisering**: Implementerade kontrollskript före distribution
- [ ] **Kostnadsplanering**: Tog fram kostnadsberäkningar och budgetar för distribution
- [ ] **Riskbedömning**: Identifierade och minskade risker vid distribution

#### 🚨 Kapitel 7: Felsökning och avlusning
- [ ] **Diagnostiska färdigheter**: Felsökte framgångsrikt distributioner som avsiktligt gjorts felaktiga
- [ ] **Logganalys**: Använde Azure Monitor och Application Insights effektivt
- [ ] **Prestandajustering**: Optimerade program med långsam prestanda
- [ ] **Återställningsprocedurer**: Implementerade säkerhetskopiering och haveriberedskap
- [ ] **Konfiguration av övervakning**: Skapade proaktiv övervakning och aviseringar

#### 🏢 Kapitel 8: Produktions- och företagsmönster
- [ ] **Företagssäkerhet**: Implementerade omfattande säkerhetsmönster
- [ ] **Styrningsramverk**: Konfigurerade Azure Policy och resurshantering
- [ ] **Avancerad övervakning**: Skapade instrumentpaneler och automatiserade aviseringar
- [ ] **CI/CD-integrering**: Byggde automatiserade distributionspipelines
- [ ] **Implementering av efterlevnad**: Uppfyllde företagets efterlevnadskrav

### Lärandetidslinje och milstolpar

#### Vecka 1–2: Bygga grunden
- **Milstolpe**: Distribuera det första AI-programmet med AZD
- **Validering**: Fungerande program tillgängligt via offentlig URL
- **Färdigheter**: Grundläggande AZD-arbetsflöden och integrering av AI-tjänster

#### Vecka 3–4: Bemästra konfigurationen
- **Milstolpe**: Distribution i flera miljöer med säker autentisering
- **Validering**: Samma program distribuerat till utvecklingsmiljön/testmiljön/produktionsmiljön
- **Färdigheter**: Miljöhantering och implementering av säkerhet

#### Vecka 5–6: Infrastrukturkompetens
- **Milstolpe**: Anpassad mall för ett komplext program med flera tjänster
- **Validering**: Återanvändbar mall distribuerad av en annan teammedlem
- **Färdigheter**: Bemästra Bicep och automatisera infrastrukturen

#### Vecka 7–8: Avancerad AI-implementering
- **Milstolpe**: Produktionsklar AI-lösning med flera agenter
- **Validering**: System som hanterar verklig belastning med övervakning
- **Färdigheter**: Orkestrering av flera agenter och prestandaoptimering

#### Vecka 9–10: Produktionsberedskap
- **Milstolpe**: Distribution på företagsnivå med fullständig efterlevnad
- **Validering**: Klarar säkerhetsgranskning och granskning av kostnadsoptimering
- **Färdigheter**: Styrning, övervakning och CI/CD-integrering

### Bedömning och certifiering

#### Metoder för kunskapsvalidering
1. **Praktiska distributioner**: Fungerande program för varje kapitel
2. **Kodgranskningar**: Bedömning av mallars och konfigurationers kvalitet
3. **Problemlösning**: Felsökningsscenarier och lösningar
4. **Undervisa andra deltagare**: Förklara begrepp för andra kursdeltagare
5. **Bidrag till communityn**: Dela mallar eller förbättringar

#### Resultat för yrkesutveckling
- **Portföljprojekt**: Lärandedistributioner och arkitekturövningar; produktionsberedskap kräver separat implementering och granskning
- **Tekniska färdigheter**: Branschstandardiserad expertis inom AZD och AI-distribution
- **Problemlösningsförmåga**: Självständig felsökning och optimering
- **Erkännande från communityn**: Aktivt deltagande i Azure-utvecklargemenskapen
- **Karriärutveckling**: Färdigheter som är direkt tillämpliga på roller inom moln och AI

#### Framgångsmått
- **Andel lyckade distributioner**: >95 % lyckade distributioner
- **Felsökningstid**: <30 minuter för vanliga problem
- **Prestandaoptimering**: Påvisbara förbättringar av kostnader och prestanda
- **Säkerhetsgranskning**: Dokumentera kontroller och återstående brister i förhållande till din organisations krav; genomförd kurs innebär inte att efterlevnad är certifierad
- **Kunskapsöverföring**: Förmåga att handleda andra utvecklare

### Kontinuerligt lärande och engagemang i communityn

#### Håll dig uppdaterad
- **Azure-uppdateringar**: Följ versionsinformationen för Azure Developer CLI
- **Communityevenemang**: Delta i evenemang för Azure- och AI-utvecklare
- **Dokumentation**: Bidra till communityns dokumentation och exempel
- **Återkopplingsloop**: Ge återkoppling om kursinnehåll och Azure-tjänster

#### Karriärutveckling
- **Professionellt nätverk**: Knyt kontakter med experter på Azure och AI
- **Möjligheter att tala**: Presentera dina kunskaper på konferenser eller träffar
- **Bidrag till öppen källkod**: Bidra till AZD-mallar och verktyg
- **Mentorskap**: Vägled andra utvecklare på deras väg mot att lära sig AZD

---

**Kapitelnavigering:**
- **📚 Kursens startsida**: [AZD för nybörjare](../README.md)
- **📖 Börja lära dig**: [Kapitel 1: Grunder och snabbstart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Framstegsspårning**: Följ dina framsteg genom det omfattande lärsystemet med åtta kapitel
- **🤝 Community**: [Azure Discord](https://discord.gg/microsoft-azure) för support och diskussioner

**Spårning av studieframsteg**: Använd den här strukturerade guiden för att bemästra Azure Developer CLI genom progressivt, praktiskt lärande med mätbara resultat och fördelar för yrkesutvecklingen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->