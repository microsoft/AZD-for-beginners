# Studiegids - Uitgebreide leerdoelen

**Navigatie door het leertraject**
- **📚 Startpagina van de cursus**: [AZD voor beginners](../README.md)
- **📖 Begin met leren**: [Hoofdstuk 1: Basis en snelle start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Voortgang bijhouden**: [Cursus afronden](../README.md#-course-completion--certification)

## Inleiding

Deze uitgebreide studiegids biedt gestructureerde leerdoelen, kernbegrippen, oefenopgaven en beoordelingsmateriaal om je te helpen Azure Developer CLI onder de knie te krijgen (azd). Gebruik deze gids om je voortgang bij te houden en ervoor te zorgen dat je alle essentiële onderwerpen hebt behandeld.

## Leerdoelen

Na het voltooien van deze studiegids kun je:
- Alle basis- en geavanceerde concepten van Azure Developer CLI beheersen
- Praktische vaardigheden ontwikkelen voor het implementeren en beheren van Azure-toepassingen
- Vertrouwen opbouwen in het oplossen van problemen met en optimaliseren van implementaties
- Inzicht krijgen in implementatiepraktijken die klaar zijn voor productie en in beveiligingsoverwegingen

## Leerresultaten

Na het voltooien van alle onderdelen van deze studiegids kun je:
- Volledige toepassingsarchitecturen ontwerpen, implementeren en beheren met azd
- Uitgebreide strategieën voor bewaking, beveiliging en kostenoptimalisatie implementeren
- Complexe implementatieproblemen zelfstandig oplossen
- Aangepaste sjablonen maken en bijdragen aan de azd-community

## Leerstructuur in 8 hoofdstukken

Gebruik het [gedateerde voorbeeldvalidatierapport](../examples/VALIDATION.md) samen met
deze gids. De decemberbasisversie is **azd 1.40.2**; de
**minimumversie 1.37.0** van de Foundry-bundel is geen bewering over de nieuwste versie. Een rooktest is een kleine controle
van een daadwerkelijk actieve service, zoals de gezondheidsstatusrespons. Een geslaagde build
bewijst op zichzelf niet dat de service wordt geïmplementeerd of werkt.

Begin met het [leertraject voor lokale toepassingen](../examples/README.md#recommended-learning-path).
Gebruik gegenereerde invoer en Microsoft Entra-identiteitsverificatie, geen opgeslagen API-sleutels
of echte klantgegevens. De retail-scaffold en externe projecten hebben
afzonderlijke beperkingen voor implementatie, pakketnetwerken en deployment; gebruik het
vastgelegde bewijs om een oefening te kiezen en ga er niet van uit dat elk voorbeeld
zonder aanpassingen direct kan worden uitgevoerd.

### Hoofdstuk 1: Basis en snelle start (Week 1)
**Duur**: 75-120 minuten, inclusief de eerste implementatie | **Complexiteit**: ⭐

#### Leerdoelen
- De belangrijkste concepten en terminologie van Azure Developer CLI begrijpen
- AZD op je ontwikkelplatform installeren en configureren
- Je eerste toepassing implementeren met een bestaande sjabloon
- Effectief navigeren door de AZD-opdrachtregelinterface

#### Belangrijkste concepten om te beheersen
- AZD-projectstructuur en -onderdelen (azure.yaml, infra/, src/)
- Implementatieworkflows op basis van sjablonen
- Basisprincipes van omgevingsconfiguratie
- Beheer van resourcegroepen en abonnementen

#### Praktische oefeningen
1. **Installatie controleren**: Installeer AZD en controleer de installatie met `azd version`
2. **Eerste implementatie**: Implementeer de [lokale Flask-API](../../../examples/container-app/simple-flask-api) en controleer de gezondheidsstatus- en CRUD-responsen; begin niet met de gearchiveerde todo-sjablonen
3. **Omgeving instellen**: Configureer je eerste omgevingsvariabelen
4. **Resources verkennen**: Navigeer naar de geïmplementeerde resources in Azure Portal
5. **Ontwikkelomgeving**: Controleer `azd version` in de [dev-container](../docs/chapter-01-foundation/dev-containers.md); maak onderscheid tussen een geslaagde imagebuild en de installatie na het aanmaken en interactief opstarten
6. **Controleren of opschonen is gelukt**: Bekijk `azd down` voor de geselecteerde omgeving en bevestig dat de resources zijn verdwenen; verwijder of wis hergebruikte projecten niet automatisch

#### Beoordelingsvragen
- Wat zijn de belangrijkste onderdelen van een AZD-project?
- Hoe initialiseer je een nieuw project vanuit een sjabloon?
- Wat is het verschil tussen `azd up` en `azd deploy`?
- Hoe beheer je meerdere omgevingen met AZD?

---

### Hoofdstuk 2: AI-gerichte ontwikkeling (Week 2)
**Duur**: 4-5 uur, inclusief de workshop | **Complexiteit**: ⭐⭐

#### Leerdoelen
- Microsoft Foundry-services integreren in AZD-workflows
- Gebruik de GA `microsoft.foundry` -bundel met AZD 1.37.0 of hoger voor ontwikkeling met gehoste agents
- AI-toepassingen implementeren en configureren
- RAG begrijpen (Retrieval-Augmented Generation) implementatiepatronen
- Implementaties en schaling van AI-modellen beheren

#### Belangrijkste concepten om te beheersen
- Integratie van de Microsoft Foundry Models-service en API-beheer
- AI Search configureren en vectorindexering
- Strategieën voor modelimplementatie en capaciteitsplanning
- Bewaking van AI-toepassingen en prestatieoptimalisatie
- Lokale Agent Inspector versus cloudtraces, implementatie van broncode en evaluatie-assets in versiebeheer

#### Praktische oefeningen
1. **Chat zonder wachtwoord**: Volg de [lokale chat-CLI](../../../examples/azure-openai-chat) om de daarvoor bestemde resources in te richten en een synthetisch antwoord en de gespreksgeschiedenis te controleren
2. **Optioneel RAG-project**: Bekijk het [implementatieplan voor Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) voordat je gegenereerde documenten indexeert; de imagebuild van de backend bevestigt niet dat de volledige toepassing werkt
3. **Modelconfiguratie**: Stel meerdere AI-modellen in voor verschillende doeleinden
4. **AI-bewaking**: Implementeer Application Insights voor AI-workloads
5. **Gehoste GA-agent**: Volg de [handleiding voor gehoste agents](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); vergelijk lokale en cloudreacties, bekijk een evaluatieresultaat en controleer wie verantwoordelijk is voor het opschonen

#### Beoordelingsvragen
- Hoe configureer je Microsoft Foundry Models-services in een AZD-sjabloon?
- Wat zijn de belangrijkste onderdelen van een RAG-architectuur?
- Hoe beheer je de capaciteit en schaling van AI-modellen?
- Welke bewakingsmetingen zijn belangrijk voor AI-toepassingen?
- Welke extensies zijn opgenomen in `microsoft.foundry`, en waarom worden evaluaties afzonderlijk geïnstalleerd?
- Waarom brengen lokale agenttests nog steeds Azure-modelkosten met zich mee?
- Wat laat `azd down` achter wanneer je een bestaand Foundry-project opnieuw gebruikt?
- Waarom bewijst een werkende lokale chat-CLI niet dat een toepassing met gehoste agents of een RAG-toepassing is geïmplementeerd?

---

### Hoofdstuk 3: Configuratie en verificatie (Week 3)
**Duur**: 90-150 minuten, inclusief integratieoefeningen | **Complexiteit**: ⭐⭐

#### Leerdoelen
- Strategieën voor omgevingsconfiguratie en -beheer beheersen
- Veilige verificatiepatronen en beheerde identiteiten implementeren
- Resources ordenen met de juiste naamgevingsconventies
- Implementaties in meerdere omgevingen configureren (dev, staging, prod)

#### Belangrijkste concepten om te beheersen
- Omgevingshiërarchie en prioriteit van configuratie
- Verificatie met beheerde identiteit en service-principal
- Integratie met Key Vault voor geheimenbeheer
- Beheer van omgevingsspecifieke parameters

#### Praktische oefeningen
1. **Omgevingen voor meerdere fasen instellen**: Configureer dev-, staging- en prod-omgevingen
2. **Beveiliging configureren**: Verificatie met beheerde identiteit implementeren
3. **Geheimen beheren**: Integreer Azure Key Vault voor gevoelige gegevens
4. **Parameters beheren**: Omgevingsspecifieke configuraties maken

#### Beoordelingsvragen
- Hoe configureer je verschillende omgevingen met AZD?
- Wat zijn de voordelen van beheerde identiteiten ten opzichte van service-principals?
- Hoe beheer je toepassingsgeheimen op een veilige manier?
- Wat is de configuratiehiërarchie in AZD?

---

### Hoofdstuk 4: Infrastructuur als code en implementatie (Week 4-5)
**Duur**: 2-3 uur lezen; houd rekening met extra tijd voor implementatie | **Complexiteit**: ⭐⭐⭐

#### Leerdoelen
- Bicep-infrastructuursjablonen maken en aanpassen
- Geavanceerde implementatiepatronen en workflows toepassen
- Strategieën voor het inrichten van resources begrijpen
- Schaalbare architecturen met meerdere services ontwerpen

- Containerized toepassingen implementeren met Azure Container Apps en AZD


#### Belangrijkste concepten om te beheersen
- Structuur en aanbevolen werkwijzen voor Bicep-sjablonen
- Afhankelijkheden tussen resources en implementatievolgorde
- Parameterbestanden en modulariteit van sjablonen
- Aangepaste hooks en automatisering van implementaties
- Implementatiepatronen voor container-apps (snelstart, productie, microservices)

#### Praktische oefeningen
1. **Aangepaste sjabloon maken**: Bouw een sjabloon voor een toepassing met meerdere services
2. **Bicep beheersen**: Maak modulaire, herbruikbare infrastructuuronderdelen
3. **Implementatie automatiseren**: Implementeer hooks vóór/en na de implementatie
4. **Architectuur ontwerpen**: Implementeer een complexe microservicesarchitectuur
5. **Container-app implementeren**: Implementeer de [eenvoudige Flask-API](../../../examples/container-app/simple-flask-api) en [microservicesarchitectuur](../../../examples/container-app/microservices) -voorbeelden met AZD

#### Beoordelingsvragen
- Hoe maak je aangepaste Bicep-sjablonen voor AZD?
- Wat zijn de aanbevolen werkwijzen voor het ordenen van infrastructuurcode?
- Hoe verwerk je afhankelijkheden tussen resources in sjablonen?
- Welke implementatiepatronen ondersteunen updates zonder downtime?

---

### Hoofdstuk 5: AI-oplossingen met meerdere agents (Week 6-7)
**Duur**: 2-3 uur | **Complexiteit**: ⭐⭐⭐⭐

#### Leerdoelen
- Architecturen met meerdere AI-agents ontwerpen en implementeren
- De coördinatie en communicatie tussen agents orkestreren
- Vaststellen welk implementatie- en bewakingswerk nodig is voordat de oplossing klaar is voor productie
- Specialisatie van agents en workflowpatronen begrijpen
- Microservices in containers integreren als onderdeel van oplossingen met meerdere agents

#### Belangrijkste concepten om te beheersen
- Architectuurpatronen voor meerdere agents en ontwerpprincipes
- Communicatieprotocollen voor agents en gegevensstromen
- Strategieën voor taakverdeling en schaling van AI-agents
- Bewaking van systemen met meerdere agents in productie
- Service-naar-servicecommunicatie in containeromgevingen

#### Praktische oefeningen
1. **Retailarchitectuur beoordelen**: Analyseer de retail-blauwdruk en stel vast welke toepassingsonderdelen moeten worden geïmplementeerd voordat de oplossing kan worden uitgerold
2. **Agents ontwerpen**: Beschrijf het gedrag van de Customer- en Inventory-agent als implementatiewerk; de retail-containers bevatten geen agentcode
3. **Architectuur schalen**: Stel tests op voor taakverdeling en failover in plaats van aan te nemen dat deze al beschikbaar zijn
4. **Productiebewaking**: Definieer vereisten voor bewaking en waarschuwingen; alleen Application Insights inrichten zorgt er niet voor dat een toepassing wordt geïnstrumenteerd
5. **Microservices integreren**: Breid het [microservicesarchitectuur](../../../examples/container-app/microservices) -voorbeeld uit ter ondersteuning van workflows op basis van agents
6. **Optionele modeltest**: Bekijk de retail- [synthetische inferentiecontrole](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) na afzonderlijk goedgekeurde inrichting; alle vier implementaties zijn vereist en modelinferentie is geen end-to-end-test van agents

#### Beoordelingsvragen
- Hoe ontwerp je effectieve communicatiepatronen voor meerdere agents?
- Wat zijn de belangrijkste aandachtspunten bij het schalen van AI-agentworkloads?
- Hoe bewaak en debug je AI-systemen met meerdere agents?
- Welke productiepatronen zorgen voor betrouwbaarheid van AI-agents?

---

### Hoofdstuk 6: Validatie en planning vóór implementatie (Week 8)
**Duur**: 2-4 uur lezen; houd rekening met extra tijd voor aangepaste labs | **Complexiteit**: ⭐⭐

#### Leerdoelen
- Uitgebreide capaciteitsplanning en resourcevalidatie uitvoeren
- Optimale Azure-SKU's kiezen met het oog op kosteneffectiviteit
- Geautomatiseerde controles en validatie vóór de implementatie toepassen
- Implementaties plannen met strategieën voor kostenoptimalisatie

#### Belangrijkste concepten om te beheersen
- Quota en capaciteitsbeperkingen van Azure-resources
- Criteria voor SKU-selectie en kostenoptimalisatie
- Geautomatiseerde validatiescripts en tests
- Implementatieplanning en risicobeoordeling

#### Praktische oefeningen
1. **Capaciteit analyseren**: Analyseer de resourcevereisten voor je toepassingen
2. **SKU's optimaliseren**: Vergelijk kosteneffectieve servicelagen en selecteer de juiste
3. **Validatie automatiseren**: Implementeer controlescripts voor de implementatie
4. **Kosten plannen**: Maak kostenramingen en budgetten voor implementaties

#### Beoordelingsvragen
- Hoe valideer je de Azure-capaciteit vóór de implementatie?
- Welke factoren beïnvloeden beslissingen over SKU-selectie?
- Hoe automatiseer je validatie vóór de implementatie?
- Welke strategieën helpen de implementatiekosten te optimaliseren?
- Waarom kunnen ARM-validatie en beschikbare modelquota slagen, terwijl een service de inrichting toch weigert?
- Wat moet je doen wanneer Azure een inrichtingsbeperking op accountniveau meldt in plaats van een capaciteitstekort?

---

### Hoofdstuk 7: Problemen oplossen en debuggen (Week 9)
**Duur**: 1-1,5 uur | **Complexiteit**: ⭐⭐

#### Leerdoelen
- Systematische benaderingen ontwikkelen voor het debuggen van AZD-implementaties
- Veelvoorkomende problemen met implementatie en configuratie oplossen
- AI-specifieke problemen en prestatieproblemen debuggen
- Bewaking en waarschuwingen toepassen om problemen proactief te detecteren

#### Belangrijkste concepten om te beheersen
- Diagnostische technieken en strategieën voor logboekregistratie
- Veelvoorkomende foutpatronen en hun oplossingen
- Prestatiebewaking en -optimalisatie
- Procedures voor incidentrespons en herstel

#### Praktische oefeningen
1. **Diagnostische vaardigheden**: Oefen met opzettelijk defecte implementaties
2. **Logboeken analyseren**: Azure Monitor en Application Insights effectief gebruiken
3. **Prestaties afstemmen**: Traag werkende toepassingen optimaliseren
4. **Herstelprocedures**: Back-up en herstel na calamiteiten implementeren
5. **Veilig omgaan met fouten**: Verwijder privégegevens uit diagnostische gegevens; stop en neem contact op met Azure-ondersteuning bij een inrichtingsbeperking aan de servicekant, in plaats van identiteiten, regio's of API's te wijzigen om de beperking te omzeilen

#### Beoordelingsvragen
- Wat zijn de meest voorkomende fouten bij AZD-implementaties?
- Hoe debug je problemen met verificatie en machtigingen?
- Welke bewakingsstrategieën helpen productieproblemen te voorkomen?
- Hoe optimaliseer je de prestaties van toepassingen in Azure?

---

### Hoofdstuk 8: Productie- en enterprise-patronen (Week 10-11)
**Duur**: 2-3 uur | **Complexiteit**: ⭐⭐⭐⭐

#### Leerdoelen
- Implementatiestrategieën op enterpriseniveau toepassen
- Beveiligingspatronen en compliancekaders ontwerpen
- Bewaking, governance en kostenbeheer opzetten
- Schaalbare CI/CD-pijplijnen met AZD-integratie maken
- Aanbevolen werkwijzen toepassen voor implementaties van container-apps in productie (beveiliging, bewaking, kosten, CI/CD)

#### Belangrijkste concepten om te beheersen
- Beveiligings- en complianc vereisten voor ondernemingen
- Governancekaders en beleidsimplementatie
- Geavanceerde bewaking en kostenbeheer
- CI/CD-integratie en geautomatiseerde implementatiepijplijnen
- Blue-green- en canary-implementatiestrategieën voor workloads in containers

#### Praktische oefeningen
1. **Beveiliging voor ondernemingen**: Uitgebreide beveiligingspatronen implementeren
2. **Governancekader**: Azure Policy en resourcebeheer instellen
3. **Geavanceerde bewaking**: Dashboards en geautomatiseerde waarschuwingen maken
4. **CI/CD-integratie**: Geautomatiseerde implementatiepijplijnen bouwen
5. **Container Apps in productie**: Pas beveiliging, monitoring en kostenoptimalisatie toe op de [Microservices-architectuur](../../../examples/container-app/microservices) voorbeeld

#### Beoordelingsvragen
- Hoe implementeer je beveiliging op ondernemingsniveau in AZD-implementaties?
- Welke governancepatronen zorgen voor naleving en kostenbeheersing?
- Hoe ontwerp je schaalbare monitoring voor productiesystemen?
- Welke CI/CD-patronen werken het best met AZD-workflows?

#### Leerdoelen
- De basisprincipes en kernconcepten van Azure Developer CLI begrijpen
- azd succesvol installeren en configureren in je ontwikkelomgeving
- Je eerste implementatie uitvoeren met een bestaande sjabloon
- De structuur van een azd-project verkennen en de belangrijkste onderdelen begrijpen

#### Belangrijke concepten om te beheersen
- Sjablonen, omgevingen en services
- Structuur van de configuratie in azure.yaml
- Basisopdrachten van azd (init, up, down, deploy)
- Principes van Infrastructure as Code
- Verificatie en autorisatie in Azure

#### Praktijkoefeningen

**Oefening 1.1: Installatie en configuratie**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Oefening 1.2: Eerste implementatie**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Oefening 1.3: Analyse van de projectstructuur**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Zelfbeoordelingsvragen
1. Wat zijn de drie kernconcepten van de azd-architectuur?
2. Wat is het doel van het bestand azure.yaml?
3. Hoe helpen omgevingen bij het beheren van verschillende implementatiedoelen?
4. Welke verificatiemethoden kun je gebruiken met azd?
5. Wat gebeurt er wanneer je `azd up` voor het eerst uitvoert?

---

## Voortgang bijhouden en beoordelingskader
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Oefening 2.2: Geavanceerde configuratie**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Oefening 2.3: Beveiligingsconfiguratie**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Zelfbeoordelingsvragen
1. Hoe behandelt azd de prioriteit van omgevingsvariabelen?
2. Wat zijn implementatiehooks en wanneer moet je ze gebruiken?
3. Hoe configureer je verschillende SKU's voor verschillende omgevingen?
4. Wat zijn de beveiligingsimplicaties van de verschillende verificatiemethoden?
5. Hoe beheer je geheimen en gevoelige configuratiegegevens?

### Module 3: Implementatie en inrichting (Week 4)

#### Leerdoelen
- Implementatieworkflows en best practices beheersen
- Infrastructure as Code begrijpen met Bicep-sjablonen
- Complexe architecturen met meerdere services implementeren
- De prestaties en betrouwbaarheid van implementaties optimaliseren

#### Belangrijke concepten om te beheersen
- Structuur en modules van Bicep-sjablonen
- Afhankelijkheden en volgorde van resources
- Implementatiestrategieën (blue-green, rolling updates)
- Implementaties in meerdere regio's
- Databasemigraties en gegevensbeheer

#### Praktijkoefeningen

**Oefening 3.1: Aangepaste infrastructuur**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Oefening 3.2: Applicatie met meerdere services**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Oefening 3.3: Database-integratie**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Zelfbeoordelingsvragen
1. Wat zijn de voordelen van Bicep ten opzichte van ARM-sjablonen?
2. Hoe behandel je databasemigraties in azd-implementaties?
3. Welke strategieën bestaan er voor implementaties zonder downtime?
4. Hoe beheer je afhankelijkheden tussen services?
5. Waar moet je rekening mee houden bij implementaties in meerdere regio's?

### Module 4: Validatie vóór implementatie (Week 5)

#### Leerdoelen
- Uitgebreide controles vóór implementatie uitvoeren
- Capaciteitsplanning en validatie van resources beheersen
- SKU-selectie en kostenoptimalisatie begrijpen
- Geautomatiseerde validatiepipelines bouwen

#### Belangrijke concepten om te beheersen
- Quota en limieten van Azure-resources
- Criteria voor SKU-selectie en gevolgen voor de kosten
- Geautomatiseerde validatiescripts en -hulpmiddelen
- Methoden voor capaciteitsplanning
- Prestatietests en optimalisatie

#### Praktijkoefeningen

**Oefening 4.1: Capaciteitsplanning**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Oefening 4.2: Validatie vóór de implementatie**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Oefening 4.3: SKU-optimalisatie**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Zelfbeoordelingsvragen
1. Welke factoren moeten van invloed zijn op SKU-selectiebeslissingen?
2. Hoe controleer je vóór de implementatie of Azure-resources beschikbaar zijn?
3. Wat zijn de belangrijkste onderdelen van een controlesysteem vóór de implementatie?
4. Hoe schat en beheers je de implementatiekosten?
5. Welke monitoring is essentieel voor capaciteitsplanning?

### Module 5: Problemen oplossen en debuggen (Week 6)

#### Leerdoelen
- Systematische methoden voor probleemoplossing beheersen
- Expertise ontwikkelen in het debuggen van complexe implementatieproblemen
- Uitgebreide monitoring en waarschuwingen implementeren
- Procedures voor incidentrespons en herstel opstellen

#### Belangrijke concepten om te beheersen
- Veelvoorkomende patronen van implementatiefouten
- Technieken voor loganalyse en correlatie
- Prestatiemonitoring en optimalisatie
- Detectie en respons bij beveiligingsincidenten
- Herstel na calamiteiten en bedrijfscontinuïteit

#### Praktijkoefeningen

**Oefening 5.1: Scenario's voor probleemoplossing**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Oefening 5.2: Monitoring implementeren**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Oefening 5.3: Incidentrespons**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Zelfbeoordelingsvragen
1. Wat is de systematische aanpak voor het oplossen van problemen met azd-implementaties?
2. Hoe correleer je logs van meerdere services en resources?
3. Welke bewakingsmetingen zijn het belangrijkst voor vroege detectie van problemen?
4. Hoe implementeer je effectieve procedures voor herstel na calamiteiten?
5. Wat zijn de belangrijkste onderdelen van een incidentresponsplan?

### Module 6: Geavanceerde onderwerpen en best practices (Week 7-8)

#### Leerdoelen
- Implementatiepatronen op ondernemingsniveau toepassen
- CI/CD-integratie en automatisering beheersen
- Aangepaste sjablonen ontwikkelen en bijdragen aan de community
- Geavanceerde beveiligings- en nalevingsvereisten begrijpen

#### Belangrijke concepten om te beheersen
- CI/Patronen voor CD-pipeline-integratie
- Ontwikkeling en distributie van aangepaste sjablonen
- Governance en naleving binnen ondernemingen
- Geavanceerde configuraties voor netwerken en beveiliging
- Prestatieoptimalisatie en kostenbeheer

#### Praktijkoefeningen

**Oefening 6.1: CI/CD-integratie**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Oefening 6.2: Ontwikkeling van aangepaste sjablonen**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Oefening 6.3: Implementatie op ondernemingsniveau**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Zelfbeoordelingsvragen
1. Hoe integreer je azd in bestaande CI/CD-workflows?
2. Wat zijn de belangrijkste aandachtspunten bij de ontwikkeling van aangepaste sjablonen?
3. Hoe implementeer je governance en naleving in azd-implementaties?
4. Wat zijn de best practices voor implementaties op ondernemingsschaal?
5. Hoe kun je effectief bijdragen aan de azd-community?

## Praktijkprojecten

### Project 1: Persoonlijke portfoliowebsite
**Complexiteit**: Beginner  
**Duur**: 1-2 weken

Bouw en implementeer een persoonlijke portfoliowebsite met:
- Statische websitehosting op Azure Storage
- Configuratie van een aangepast domein
- CDN-integratie voor wereldwijde prestaties
- Geautomatiseerde implementatiepipeline

**Op te leveren resultaten**:
- Werkende website geïmplementeerd op Azure
- Aangepaste azd-sjabloon voor portfolio-implementaties
- Documentatie van het implementatieproces
- Kostenanalyse en aanbevelingen voor optimalisatie

### Project 2: Applicatie voor taakbeheer
**Complexiteit**: Gemiddeld  
**Duur**: 2-3 weken

Maak een full-stackapplicatie voor taakbeheer met:
- React-frontend geïmplementeerd op App Service
- Node.js API-backend met verificatie
- PostgreSQL-database met migraties
- Application Insights-monitoring

**Op te leveren resultaten**:
- Volledige applicatie met gebruikersverificatie
- Databaseschema en migratiescripts
- Monitoringdashboards en waarschuwingsregels
- Configuratie voor implementatie in meerdere omgevingen

### Project 3: E-commerceplatform met microservices
**Complexiteit**: Gevorderd  
**Duur**: 4-6 weken

Ontwerp en implementeer een e-commerceplatform op basis van microservices:
- Meerdere API-services (catalogus, bestellingen, betalingen, gebruikers)
- Integratie van een berichtenwachtrij met Service Bus
- Redis-cache voor prestatieoptimalisatie
- Uitgebreide logging en monitoring

**Referentievoorbeeld**: Zie [Microservices-architectuur](../../../examples/container-app/microservices) voor een leervoorbeeld met twee services en een implementatiehandleiding. Wachtrijen, persistentie, verificatie, betalingsverwerking en productieversteviging zijn afzonderlijke projectonderdelen.

**Op te leveren resultaten**:
- Volledige microservices-architectuur
- Patronen voor communicatie tussen services
- Prestatietests en optimalisatie
- Beveiligingsimplementatie klaar voor productie

## Beoordeling en certificering

### Kennistoetsen

Voer deze beoordelingen na elke module uit:

**Beoordeling van module 1**: Basisconcepten en installatie
- Meerkeuzevragen over kernconcepten
- Praktische installatie- en configuratietaken
- Eenvoudige implementatieoefening

**Beoordeling van module 2**: Configuratie en omgevingen
- Scenario's voor omgevingsbeheer
- Oefeningen voor het oplossen van configuratieproblemen
- Implementatie van beveiligingsconfiguratie

**Beoordeling van module 3**: Implementatie en inrichting
- Uitdagingen op het gebied van infrastructuurontwerp
- Scenario's voor implementaties met meerdere services
- Oefeningen voor prestatieoptimalisatie

**Beoordeling van module 4**: Validatie vóór implementatie
- Casestudy's over capaciteitsplanning
- Scenario's voor kostenoptimalisatie
- Implementatie van een validatiepipeline

**Beoordeling van module 5**: Problemen oplossen en debuggen
- Oefeningen voor probleemanalyse
- Taken voor het implementeren van monitoring
- Simulaties van incidentrespons

**Beoordeling van module 6**: Geavanceerde onderwerpen
- CI/Ontwerp van CD-pipelines
- Ontwikkeling van aangepaste sjablonen
- Scenario's voor bedrijfsarchitectuur

### Afsluitend capstoneproject

Ontwerp en implementeer een volledige oplossing die aantoont dat je alle concepten beheerst:

**Vereisten**:
- Applicatiearchitectuur met meerdere lagen
- Meerdere implementatieomgevingen
- Uitgebreide monitoring en waarschuwingen
- Implementatie van beveiliging en naleving
- Kostenoptimalisatie en prestatieafstemming
- Volledige documentatie en draaiboeken

**Beoordelingscriteria**:
- Kwaliteit van de technische implementatie
- Volledigheid van de documentatie
- Naleving van beveiligingsrichtlijnen en best practices
- Prestatie- en kostenoptimalisatie
- Effectiviteit van probleemoplossing en monitoring

## Studiemateriaal en referenties

### Officiële documentatie
- [Documentatie van Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-documentatie](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Communitybronnen
- [Galerie met AZD-sjablonen](https://azure.github.io/awesome-azd/)
- [GitHub-organisatie Azure-Samples](https://github.com/Azure-Samples)
- [GitHub-repository van Azure Developer CLI](https://github.com/Azure/azure-dev)

### Oefenomgevingen
- [Gratis Azure-account](https://azure.microsoft.com/free/)
- [Gratis Azure DevOps-abonnement](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Aanvullende hulpmiddelen
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Aanbevolen studieschema's

### Voltijds studeren (8 weken)
- **Week 1-2**: Modules 1-2 (Aan de slag, configuratie)
- **Week 3-4**: Modules 3-4 (Implementatie, validatie vóór implementatie)
- **Week 5-6**: Modules 5-6 (Probleemoplossing, geavanceerde onderwerpen)
- **Week 7-8**: Praktijkprojecten en eindbeoordeling

### Deeltijds studeren (16 weken)
- **Week 1-4**: Module 1 (Aan de slag)
- **Week 5-7**: Module 2 (Configuratie en omgevingen)
- **Week 8-10**: Module 3 (Implementatie en inrichting)
- **Week 11-12**: Module 4 (Validatie vóór implementatie)
- **Week 13-14**: Module 5 (Problemen oplossen en debuggen)
- **Week 15-16**: Module 6 (Geavanceerde onderwerpen en beoordeling)

---

## Voortgang bijhouden en beoordelingskader

### Checklist voor het afronden van hoofdstukken

Houd je voortgang per hoofdstuk bij met deze meetbare resultaten:

#### 📚 Hoofdstuk 1: Basis en snelle start
- [ ] **Installatie voltooid**: AZD geïnstalleerd en gecontroleerd op je platform
- [ ] **Eerste implementatie**: De todo-nodejs-mongo-sjabloon succesvol geïmplementeerd
- [ ] **Omgeving instellen**: De eerste omgevingsvariabelen geconfigureerd
- [ ] **Resources verkennen**: Geïmplementeerde resources in Azure Portal verkend
- [ ] **Opdrachten beheersen**: Vertrouwd met de basisopdrachten van AZD

#### 🤖 Hoofdstuk 2: AI-gerichte ontwikkeling  
- [ ] **Implementatie van AI-sjabloon**: azure-search-openai-demo succesvol geïmplementeerd
- [ ] **RAG-implementatie**: Indexering en ophalen van documenten geconfigureerd
- [ ] **Modelconfiguratie**: Meerdere AI-modellen met verschillende doelen ingesteld
- [ ] **AI-monitoring**: Application Insights voor AI-workloads geïmplementeerd
- [ ] **Prestatieoptimalisatie**: De prestaties van de AI-applicatie afgestemd

#### ⚙️ Hoofdstuk 3: Configuratie en verificatie
- [ ] **Configuratie van meerdere omgevingen**: dev-, staging- en prod-omgevingen geconfigureerd
- [ ] **Beveiliging implementeren**: Verificatie met beheerde identiteit ingesteld
- [ ] **Geheimen beheren**: Azure Key Vault geïntegreerd voor gevoelige gegevens
- [ ] **Parameters beheren**: Omgevingsspecifieke configuraties gemaakt
- [ ] **Verificatie beheersen**: Veilige toegangspatronen geïmplementeerd

#### 🏗️ Hoofdstuk 4: Infrastructure as Code en implementatie
- [ ] **Aangepaste sjabloon maken**: Een sjabloon voor een applicatie met meerdere services gebouwd
- [ ] **Bicep beheersen**: Modulaire, herbruikbare infrastructuuronderdelen gemaakt
- [ ] **Implementatie automatiseren**: Pre-/en post-implementatiehooks geïmplementeerd
- [ ] **Architectuur ontwerpen**: Een complexe microservices-architectuur geïmplementeerd
- [ ] **Sjablonen optimaliseren**: Sjablonen geoptimaliseerd voor prestaties en kosten

#### 🎯 Hoofdstuk 5: AI-oplossingen met meerdere agents
- [ ] **Beoordeling van retailarchitectuur**: Ontbrekende applicatieonderdelen geïdentificeerd en de implementatie en validatie ervan gepland
- [ ] **Agents aanpassen**: Het gedrag van de Customer- en Inventory-agents gewijzigd
- [ ] **Architectuur schalen**: Taakverdeling en automatisch schalen geïmplementeerd
- [ ] **Productiemonitoring**: Uitgebreide monitoring en waarschuwingen ingesteld
- [ ] **Prestaties afstemmen**: De prestaties van het systeem met meerdere agents geoptimaliseerd

#### 🔍 Hoofdstuk 6: Validatie en planning vóór implementatie
- [ ] **Capaciteitsanalyse**: Resourcevereisten voor toepassingen geanalyseerd
- [ ] **SKU-optimalisatie**: Kosteneffectieve serviceniveaus geselecteerd
- [ ] **Validatieautomatisering**: Scripts voor controles vóór implementatie geïmplementeerd
- [ ] **Kostenplanning**: Kostenramingen en budgetten voor implementaties opgesteld
- [ ] **Risicobeoordeling**: Implementatierisico's geïdentificeerd en beperkt

#### 🚨 Hoofdstuk 7: Problemen oplossen en debuggen
- [ ] **Diagnostische vaardigheden**: Opzettelijk defecte implementaties succesvol gedebugd
- [ ] **Loganalyse**: Azure Monitor en Application Insights effectief gebruikt
- [ ] **Prestatieafstemming**: Trage toepassingen geoptimaliseerd
- [ ] **Herstelprocedures**: Back-up en herstel na noodgevallen geïmplementeerd
- [ ] **Monitoring instellen**: Proactieve monitoring en waarschuwingen ingesteld

#### 🏢 Hoofdstuk 8: Productie- en enterprisepatronen
- [ ] **Enterprisebeveiliging**: Uitgebreide beveiligingspatronen geïmplementeerd
- [ ] **Governancekader**: Azure Policy en resourcebeheer ingesteld
- [ ] **Geavanceerde monitoring**: Dashboards en geautomatiseerde waarschuwingen gemaakt
- [ ] **CI/CD-integratie**: Geautomatiseerde implementatiepijplijnen gebouwd
- [ ] **Compliance-implementatie**: Voldaan aan de compliancevereisten van de onderneming

### Leertijdlijn en mijlpalen

#### Week 1-2: De basis leggen
- **Mijlpaal**: Eerste AI-toepassing implementeren met AZD
- **Validatie**: Werkende toepassing bereikbaar via een openbare URL
- **Vaardigheden**: Basisworkflows met AZD en integratie van AI-services

#### Week 3-4: Configuratie beheersen
- **Mijlpaal**: Implementatie in meerdere omgevingen met veilige verificatie
- **Validatie**: Dezelfde toepassing geïmplementeerd in dev/staging/prod
- **Vaardigheden**: Omgevingsbeheer en beveiligingsimplementatie

#### Week 5-6: Expertise in infrastructuur
- **Mijlpaal**: Aangepaste sjabloon voor een complexe toepassing met meerdere services
- **Validatie**: Herbruikbare sjabloon geïmplementeerd door een ander teamlid
- **Vaardigheden**: Bicep beheersen en infrastructuur automatiseren

#### Week 7-8: Geavanceerde AI-implementatie
- **Mijlpaal**: Productierijpe AI-oplossing met meerdere agents
- **Validatie**: Systeem dat een belasting uit de praktijk aankan en wordt gemonitord
- **Vaardigheden**: Orkestratie van meerdere agents en prestatieoptimalisatie

#### Week 9-10: Klaar voor productie
- **Mijlpaal**: Implementatie op enterpriseniveau die volledig aan de compliancevereisten voldoet
- **Validatie**: Slaagt voor de beveiligingsbeoordeling en audit voor kostenoptimalisatie
- **Vaardigheden**: Governance, monitoring en CI/CD-integratie

### Beoordeling en certificering

#### Methoden voor kennisvalidatie
1. **Praktische implementaties**: Werkende toepassingen voor elk hoofdstuk
2. **Codebeoordelingen**: Beoordeling van de kwaliteit van sjablonen en configuraties
3. **Probleemoplossing**: Scenario's voor probleemoplossing en oplossingen
4. **Kennis delen met anderen**: Concepten uitleggen aan andere cursisten
5. **Bijdragen aan de community**: Sjablonen of verbeteringen delen

#### Resultaten voor professionele ontwikkeling
- **Portfolioprojecten**: Leerimplementaties en architectuuroefeningen; productiegereedheid vereist een afzonderlijke implementatie en beoordeling
- **Technische vaardigheden**: Expertise in AZD en AI-implementatie volgens industriestandaarden
- **Probleemoplossend vermogen**: Zelfstandig problemen oplossen en optimaliseren
- **Erkenning binnen de community**: Actieve deelname aan de Azure-community voor ontwikkelaars
- **Loopbaanontwikkeling**: Vaardigheden die direct toepasbaar zijn in cloud- en AI-functies

#### Successtatistieken
- **Succespercentage van implementaties**: >95% succesvolle implementaties
- **Tijd voor probleemoplossing**: <30 minuten voor veelvoorkomende problemen
- **Prestatieoptimalisatie**: Aantoonbare verbeteringen in kosten en prestaties
- **Beveiligingsbeoordeling**: Documenteer de maatregelen en resterende hiaten ten opzichte van de vereisten van uw organisatie; het voltooien van de cursus certificeert geen compliance
- **Kennisoverdracht**: Andere ontwikkelaars kunnen begeleiden

### Continu leren en betrokkenheid bij de community

#### Blijf op de hoogte
- **Azure-updates**: Volg de releaseopmerkingen van Azure Developer CLI
- **Community-evenementen**: Neem deel aan evenementen voor Azure- en AI-ontwikkelaars
- **Documentatie**: Draag bij aan communitydocumentatie en voorbeelden
- **Feedbackcyclus**: Geef feedback over de cursusinhoud en Azure-services

#### Loopbaanontwikkeling
- **Professioneel netwerk**: Kom in contact met Azure- en AI-experts
- **Spreekmogelijkheden**: Deel wat u hebt geleerd op conferenties of bijeenkomsten
- **Bijdragen aan opensourcesoftware**: Draag bij aan AZD-sjablonen en -hulpprogramma's
- **Mentorschap**: Begeleid andere ontwikkelaars tijdens hun leertraject met AZD

---

**Hoofdstuknavigatie:**
- **📚 Startpagina van de cursus**: [AZD voor beginners](../README.md)
- **📖 Begin met leren**: [Hoofdstuk 1: De basis en een snelle start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Voortgang bijhouden**: Volg uw voortgang in het uitgebreide leertraject van 8 hoofdstukken
- **🤝 Community**: [Azure Discord](https://discord.gg/microsoft-azure) voor ondersteuning en discussie

**Studievoortgang bijhouden**: Gebruik deze gestructureerde gids om Azure Developer CLI onder de knie te krijgen met stapsgewijs, praktisch leren, meetbare resultaten en voordelen voor uw professionele ontwikkeling.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->