# Studijní průvodce – komplexní vzdělávací cíle

**Navigace vzdělávací cestou**
- **📚 Domovská stránka kurzu**: [AZD pro začátečníky](../README.md)
- **📖 Začít se učit**: [Kapitola 1: Základy a rychlý start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledování pokroku**: [Dokončení kurzu](../README.md#-course-completion--certification)

## Úvod

Tento komplexní studijní průvodce obsahuje strukturované vzdělávací cíle, klíčové koncepty, praktická cvičení a hodnoticí materiály, které vám pomohou zvládnout Azure Developer CLI (azd). Pomocí tohoto průvodce můžete sledovat svůj pokrok a ověřit, že jste probrali všechna zásadní témata.

## Vzdělávací cíle

Po dokončení tohoto studijního průvodce budete schopni:
- Zvládnout všechny základní i pokročilé koncepty Azure Developer CLI
- Rozvíjet praktické dovednosti při nasazování a správě aplikací Azure
- Získat jistotu při řešení problémů a optimalizaci nasazení
- Porozumět postupům nasazení připraveným pro produkční prostředí a bezpečnostním aspektům

## Výsledky vzdělávání

Po dokončení všech částí tohoto studijního průvodce budete schopni:
- Navrhovat, nasazovat a spravovat kompletní architektury aplikací pomocí azd
- Implementovat komplexní strategie monitorování, zabezpečení a optimalizace nákladů
- Samostatně řešit složité problémy s nasazením
- Vytvářet vlastní šablony a přispívat komunitě azd

## Vzdělávací struktura v 8 kapitolách

### Kapitola 1: Základy a rychlý start (1. týden)
**Délka**: 30–45 minut | **Složitost**: ⭐

#### Vzdělávací cíle
- Porozumět základním konceptům a terminologii Azure Developer CLI
- Úspěšně nainstalovat a nakonfigurovat AZD na své vývojové platformě
- Nasadit svou první aplikaci pomocí existující šablony
- Efektivně pracovat s rozhraním příkazového řádku AZD

#### Klíčové koncepty k osvojení
- Struktura a komponenty projektu AZD (azure.yaml, infra/, src/)
- Postupy nasazení založené na šablonách
- Základy konfigurace prostředí
- Správa skupin prostředků a předplatných

#### Praktická cvičení
1. **Ověření instalace**: Nainstalujte AZD a ověřte instalaci pomocí `azd version`
2. **První nasazení**: Úspěšně nasaďte šablonu todo-nodejs-mongo
3. **Nastavení prostředí**: Nakonfigurujte první proměnné prostředí
4. **Prozkoumání prostředků**: Procházejte nasazené prostředky na webu Azure Portal

#### Otázky k ověření znalostí
- Jaké jsou základní komponenty projektu AZD?
- Jak inicializujete nový projekt ze šablony?
- Jaký je rozdíl mezi `azd up` a `azd deploy`?
- Jak pomocí AZD spravujete více prostředí?

---

### Kapitola 2: Vývoj s AI na prvním místě (2. týden)
**Délka**: 4–5 hodin včetně workshopu | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Integrovat služby Microsoft Foundry do pracovních postupů AZD
- Používat GA `microsoft.foundry` balíček s AZD 1.37.0+ pro vývoj s hostovanými agenty
- Nasazovat a konfigurovat aplikace využívající AI
- Porozumět RAG (generování s rozšířeným vyhledáváním) a vzorům implementace
- Spravovat nasazení modelů AI a jejich škálování

#### Klíčové koncepty k osvojení
- Integrace služby Microsoft Foundry Models a správa rozhraní API
- Konfigurace AI Search a vektorové indexování
- Strategie nasazení modelů a plánování kapacity
- Monitorování aplikací AI a optimalizace výkonu
- Local Agent Inspector versus cloudové trasování, nasazení zdrojového kódu a prostředky pro vyhodnocování ve správě verzí

#### Praktická cvičení
1. **Nasazení chatovací aplikace AI**: Nasaďte šablonu azure-search-openai-demo
2. **Implementace RAG**: Nakonfigurujte indexování a vyhledávání dokumentů
3. **Konfigurace modelů**: Nastavte několik modelů AI pro různé účely
4. **Monitorování AI**: Implementujte Application Insights pro úlohy AI
5. **Hostovaný agent GA**: Postupujte podle [návodu k hostovanému agentovi](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); porovnejte místní a cloudové odpovědi, prohlédněte si výsledek vyhodnocení a ověřte, kdo odpovídá za vyčištění prostředků

#### Otázky k ověření znalostí
- Jak nakonfigurujete služby Microsoft Foundry Models v šabloně AZD?
- Jaké jsou klíčové komponenty architektury RAG?
- Jak spravujete kapacitu a škálování modelů AI?
- Které metriky monitorování jsou důležité pro aplikace AI?
- Která rozšíření jsou součástí `microsoft.foundry`a proč se vyhodnocování instaluje samostatně?
- Proč místní testy agentů stále způsobují poplatky za modely Azure?
- Co po sobě zanechá `azd down` při opětovném použití existujícího projektu Foundry?

---

### Kapitola 3: Konfigurace a ověřování (3. týden)
**Délka**: 45–60 minut | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Zvládnout strategie konfigurace a správy prostředí
- Implementovat bezpečné vzory ověřování a spravovanou identitu
- Uspořádat prostředky pomocí vhodných konvencí pojmenování
- Konfigurovat nasazení do více prostředí (dev, staging, prod)

#### Klíčové koncepty k osvojení
- Hierarchie prostředí a priorita konfigurace
- Ověřování pomocí spravované identity a instančního objektu
- Integrace služby Key Vault pro správu tajných kódů
- Správa parametrů specifických pro jednotlivá prostředí

#### Praktická cvičení
1. **Nastavení více prostředí**: Nakonfigurujte prostředí dev, staging a prod
2. **Konfigurace zabezpečení**: Implementujte ověřování pomocí spravované identity
3. **Správa tajných kódů**: Integrujte Azure Key Vault pro citlivá data
4. **Správa parametrů**: Vytvořte konfigurace specifické pro jednotlivá prostředí

#### Otázky k ověření znalostí
- Jak pomocí AZD nakonfigurujete různá prostředí?
- Jaké výhody má spravovaná identita oproti instančním objektům?
- Jak bezpečně spravujete tajné kódy aplikace?
- Jaká je hierarchie konfigurace v AZD?

---

### Kapitola 4: Infrastruktura jako kód a nasazení (4.–5. týden)
**Délka**: 1–1,5 hodiny | **Složitost**: ⭐⭐⭐

#### Vzdělávací cíle
- Vytvářet a upravovat šablony infrastruktury Bicep
- Implementovat pokročilé vzory a pracovní postupy nasazení
- Porozumět strategiím zřizování prostředků
- Navrhovat škálovatelné architektury s více službami

- Nasazovat kontejnerizované aplikace pomocí Azure Container Apps a AZD


#### Klíčové koncepty k osvojení
- Struktura šablon Bicep a osvědčené postupy
- Závislosti prostředků a pořadí nasazování
- Soubory parametrů a modularita šablon
- Vlastní hooky a automatizace nasazení
- Vzory nasazení kontejnerových aplikací (rychlý start, produkční prostředí, mikroslužby)

#### Praktická cvičení
1. **Vytvoření vlastní šablony**: Vytvořte šablonu aplikace s více službami
2. **Pokročilá práce s Bicep**: Vytvářejte modulární, opakovaně použitelné komponenty infrastruktury
3. **Automatizace nasazení**: Implementujte hooky před nasazením a/po nasazení
4. **Návrh architektury**: Nasaďte komplexní architekturu mikroslužeb
5. **Nasazení kontejnerové aplikace**: Nasaďte příklady [Simple Flask API](../../../examples/container-app/simple-flask-api) a [Microservices Architecture](../../../examples/container-app/microservices) pomocí AZD

#### Otázky k ověření znalostí
- Jak vytváříte vlastní šablony Bicep pro AZD?
- Jaké jsou osvědčené postupy pro organizaci kódu infrastruktury?
- Jak v šablonách řešíte závislosti mezi prostředky?
- Které vzory nasazení podporují aktualizace bez výpadku?

---

### Kapitola 5: Řešení AI s více agenty (6.–7. týden)
**Délka**: 2–3 hodiny | **Složitost**: ⭐⭐⭐⭐

#### Vzdělávací cíle
- Navrhovat a implementovat architektury AI s více agenty
- Orchestrace koordinace a komunikace agentů
- Nasazovat řešení AI připravená pro produkční prostředí a monitorovat je
- Porozumět specializaci agentů a vzorům pracovních postupů
- Integrovat kontejnerizované mikroslužby jako součást řešení s více agenty

#### Klíčové koncepty k osvojení
- Vzory architektur s více agenty a principy návrhu
- Komunikační protokoly agentů a tok dat
- Vyvažování zátěže a strategie škálování agentů AI
- Monitorování systémů s více agenty v produkčním prostředí
- Komunikace mezi službami v kontejnerizovaných prostředích

#### Praktická cvičení
1. **Přehled maloobchodní architektury**: Analyzujte návrh maloobchodního řešení a určete, které komponenty aplikace je třeba implementovat před nasazením
2. **Úpravy agentů**: Upravte chování agentů Customer a Inventory
3. **Škálování architektury**: Implementujte vyvažování zátěže a automatické škálování
4. **Monitorování produkčního prostředí**: Nastavte komplexní monitorování a upozorňování
5. **Integrace mikroslužeb**: Rozšiřte příklad [Microservices Architecture](../../../examples/container-app/microservices) o podporu pracovních postupů založených na agentech

#### Otázky k ověření znalostí
- Jak navrhujete efektivní vzory komunikace mezi agenty?
- Jaké jsou klíčové aspekty škálování úloh agentů AI?
- Jak monitorujete a ladíte systémy AI s více agenty?
- Které produkční vzory zajišťují spolehlivost agentů AI?

---

### Kapitola 6: Ověření a plánování před nasazením (8. týden)
**Délka**: 1 hodina | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Provádět komplexní plánování kapacity a ověřování prostředků
- Vybírat optimální SKU Azure s ohledem na nákladovou efektivitu
- Implementovat automatizované předběžné kontroly a ověřování
- Plánovat nasazení se strategiemi optimalizace nákladů

#### Klíčové koncepty k osvojení
- Kvóty prostředků Azure a omezení kapacity
- Kritéria výběru SKU a optimalizace nákladů
- Automatizované ověřovací skripty a testování
- Plánování nasazení a posouzení rizik

#### Praktická cvičení
1. **Analýza kapacity**: Analyzujte požadavky aplikací na prostředky
2. **Optimalizace SKU**: Porovnejte a vyberte cenově výhodné úrovně služeb
3. **Automatizace ověřování**: Implementujte kontrolní skripty před nasazením
4. **Plánování nákladů**: Vytvořte odhady nákladů na nasazení a rozpočty

#### Otázky k ověření znalostí
- Jak ověřujete kapacitu Azure před nasazením?
- Jaké faktory ovlivňují výběr SKU?
- Jak automatizujete ověřování před nasazením?
- Jaké strategie pomáhají optimalizovat náklady na nasazení?

---

### Kapitola 7: Řešení problémů a ladění (9. týden)
**Délka**: 1–1,5 hodiny | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Vytvořit systematické postupy ladění nasazení AZD
- Řešit běžné problémy s nasazením a konfigurací
- Ladit problémy specifické pro AI a problémy s výkonem
- Implementovat monitorování a upozorňování pro aktivní odhalování problémů

#### Klíčové koncepty k osvojení
- Diagnostické techniky a strategie protokolování
- Běžné vzory selhání a jejich řešení
- Monitorování a optimalizace výkonu
- Postupy reakce na incidenty a obnovy

#### Praktická cvičení
1. **Diagnostické dovednosti**: Procvičte si práci s nasazeními, která byla záměrně porušena
2. **Analýza protokolů**: Efektivně používejte Azure Monitor a Application Insights
3. **Vyladění výkonu**: Optimalizujte aplikace s nízkým výkonem
4. **Postupy obnovy**: Implementujte zálohování a zotavení po havárii

#### Otázky k ověření znalostí
- Jaká jsou nejběžnější selhání nasazení AZD?
- Jak ladíte problémy s ověřováním a oprávněními?
- Jaké strategie monitorování pomáhají předcházet problémům v produkčním prostředí?
- Jak optimalizujete výkon aplikací v Azure?

---

### Kapitola 8: Produkční a podnikové vzory (10.–11. týden)
**Délka**: 2–3 hodiny | **Složitost**: ⭐⭐⭐⭐

#### Vzdělávací cíle
- Implementovat strategie nasazení na podnikové úrovni
- Navrhovat vzory zabezpečení a rámce pro dodržování předpisů
- Zavést monitorování, správu a řízení a správu nákladů
- Vytvářet škálovatelné kanály CI/CD s integrací AZD
- Uplatňovat osvědčené postupy při nasazování kontejnerových aplikací do produkčního prostředí (zabezpečení, monitorování, náklady, CI/CD)

#### Klíčové koncepty k osvojení
- Požadavky na podnikové zabezpečení a dodržování předpisů
- Rámce správy a řízení a implementace zásad
- Pokročilé monitorování a správa nákladů
- CI/CD integrace a automatizované kanály nasazení
- Strategie blue-green a canary nasazení pro kontejnerizované úlohy

#### Praktická cvičení
1. **Podnikové zabezpečení**: Implementujte komplexní vzory zabezpečení
2. **Rámec správy a řízení**: Nastavte Azure Policy a správu prostředků
3. **Pokročilé monitorování**: Vytvořte řídicí panely a automatizované upozorňování
4. **CI/CD integrace**: Vytvořte automatizované kanály nasazení
5. **Kontejnerové aplikace v produkčním prostředí**: Uplatněte zabezpečení, monitorování a optimalizaci nákladů na příkladu [Microservices Architecture](../../../examples/container-app/microservices) příklad

#### Otázky k ověření znalostí
- Jak implementujete podnikové zabezpečení při nasazování pomocí AZD?
- Které vzory správy a řízení zajišťují dodržování předpisů a kontrolu nákladů?
- Jak navrhujete škálovatelné monitorování produkčních systémů?
- Které vzory CI/CD nejlépe fungují s pracovními postupy AZD?

#### Vzdělávací cíle
- Porozumět základům a klíčovým konceptům Azure Developer CLI
- Úspěšně nainstalovat a nakonfigurovat azd ve svém vývojovém prostředí
- Provést první nasazení pomocí existující šablony
- Zorientovat se ve struktuře projektu azd a porozumět klíčovým komponentám

#### Klíčové koncepty k osvojení
- Šablony, prostředí a služby
- Struktura konfigurace azure.yaml
- Základní příkazy azd (init, up, down, deploy)
- Principy infrastruktury jako kódu
- Ověřování a autorizace v Azure

#### Praktická cvičení

**Cvičení 1.1: Instalace a nastavení**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Cvičení 1.2: První nasazení**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**Cvičení 1.3: Analýza struktury projektu**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Otázky k sebehodnocení
1. Jaké jsou tři základní koncepty architektury azd?
2. K čemu slouží soubor azure.yaml?
3. Jak prostředí pomáhají spravovat různé cíle nasazení?
4. Které metody ověřování lze použít s azd?
5. Co se stane, když příkaz spustíte `azd up` poprvé?

---

## Sledování pokroku a rámec hodnocení
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Cvičení 2.2: Pokročilá konfigurace**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Cvičení 2.3: Konfigurace zabezpečení**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Otázky k sebehodnocení
1. Jak azd řeší prioritu proměnných prostředí?
2. Co jsou hooky nasazení a kdy je používat?
3. Jak nakonfigurujete různá SKU pro různá prostředí?
4. Jaké jsou bezpečnostní dopady různých metod ověřování?
5. Jak spravujete tajné kódy a citlivá konfigurační data?

### Modul 3: Nasazení a zřizování (4. týden)

#### Vzdělávací cíle
- Zvládnout pracovní postupy nasazení a osvědčené postupy
- Porozumět infrastruktuře jako kódu pomocí šablon Bicep
- Implementovat složité architektury s více službami
- Optimalizovat výkon a spolehlivost nasazení

#### Klíčové koncepty k osvojení
- Struktura šablon Bicep a moduly
- Závislosti prostředků a jejich pořadí
- Strategie nasazení (blue-green, průběžné aktualizace)
- Nasazení do více oblastí
- Migrace databází a správa dat

#### Praktická cvičení

**Cvičení 3.1: Vlastní infrastruktura**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Cvičení 3.2: Aplikace s více službami**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Cvičení 3.3: Integrace databáze**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Otázky pro sebehodnocení
1. Jaké výhody má použití Bicep oproti šablonám ARM?
2. Jak při nasazování pomocí azd řešíte migrace databází?
3. Jaké strategie umožňují nasazení bez výpadku?
4. Jak spravujete závislosti mezi službami?
5. Co je třeba zvážit při nasazování ve více oblastech?

### Modul 4: Ověření před nasazením (5. týden)

#### Cíle výuky
- Provádět komplexní kontroly před nasazením
- Zvládnout plánování kapacity a ověřování prostředků
- Porozumět výběru SKU a optimalizaci nákladů
- Vytvářet automatizované ověřovací kanály

#### Klíčové koncepty k osvojení
- Kvóty a limity prostředků Azure
- Kritéria výběru SKU a jejich dopad na náklady
- Automatizované ověřovací skripty a nástroje
- Metodiky plánování kapacity
- Testování a optimalizace výkonu

#### Praktická cvičení

**Cvičení 4.1: Plánování kapacity**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Cvičení 4.2: Ověření před nasazením**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Cvičení 4.3: Optimalizace SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Otázky pro sebehodnocení
1. Jaké faktory by měly ovlivňovat rozhodování o výběru SKU?
2. Jak před nasazením ověříte dostupnost prostředků Azure?
3. Jaké jsou klíčové součásti systému kontrol před nasazením?
4. Jak odhadujete a řídíte náklady na nasazení?
5. Jaké monitorování je zásadní pro plánování kapacity?

### Modul 5: Řešení potíží a ladění (6. týden)

#### Cíle výuky
- Zvládnout systematické metodiky řešení potíží
- Získat odborné znalosti v ladění složitých problémů s nasazením
- Zavést komplexní monitorování a upozorňování
- Vytvořit postupy reakce na incidenty a obnovy

#### Klíčové koncepty k osvojení
- Běžné vzorce selhání nasazení
- Techniky analýzy a korelace protokolů
- Monitorování a optimalizace výkonu
- Detekce bezpečnostních incidentů a reakce na ně
- Obnova po havárii a kontinuita provozu

#### Praktická cvičení

**Cvičení 5.1: Scénáře řešení potíží**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Cvičení 5.2: Implementace monitorování**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Cvičení 5.3: Reakce na incidenty**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Otázky pro sebehodnocení
1. Jaký je systematický přístup k řešení potíží s nasazeními azd?
2. Jak korelujete protokoly napříč několika službami a prostředky?
3. Které metriky monitorování jsou nejdůležitější pro včasné odhalení problémů?
4. Jak zavádíte účinné postupy obnovy po havárii?
5. Jaké jsou klíčové součásti plánu reakce na incidenty?

### Modul 6: Pokročilá témata a osvědčené postupy (7.–8. týden)

#### Cíle výuky
- Zavádět vzory nasazení na podnikové úrovni
- Zvládnout integraci CI/CD a automatizaci
- Vytvářet vlastní šablony a přispívat komunitě
- Porozumět pokročilým požadavkům na zabezpečení a dodržování předpisů

#### Klíčové koncepty k osvojení
- CI/Vzory integrace kanálů CD
- Vývoj a distribuce vlastních šablon
- Správa a dodržování předpisů v podniku
- Pokročilé konfigurace sítí a zabezpečení
- Optimalizace výkonu a správa nákladů

#### Praktická cvičení

**Cvičení 6.1: Integrace CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Cvičení 6.2: Vývoj vlastních šablon**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Cvičení 6.3: Podniková implementace**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Otázky pro sebehodnocení
1. Jak integrujete azd do stávajících pracovních postupů CI/CD?
2. Co je důležité zvážit při vývoji vlastních šablon?
3. Jak při nasazování pomocí azd zavádíte správu a dodržování předpisů?
4. Jaké jsou osvědčené postupy pro nasazení v podnikovém měřítku?
5. Jak efektivně přispívat komunitě azd?

## Praktické projekty

### Projekt 1: Osobní portfolio
**Složitost**: Začátečník  
**Doba trvání**: 1–2 týdny

Vytvořte a nasaďte osobní portfolio pomocí:
- Hostování statického webu v Azure Storage
- Konfigurace vlastní domény
- Integrace CDN pro globální výkon
- Automatizovaný kanál nasazení

**Výstupy**:
- Funkční web nasazený v Azure
- Vlastní šablona azd pro nasazování portfolií
- Dokumentace procesu nasazení
- Analýza nákladů a doporučení k optimalizaci

### Projekt 2: Aplikace pro správu úkolů
**Složitost**: Středně pokročilý  
**Doba trvání**: 2–3 týdny

Vytvořte plnohodnotnou aplikaci pro správu úkolů s těmito komponentami:
- Frontend React nasazený do App Service
- Backendové rozhraní API v Node.js s ověřováním
- Databáze PostgreSQL s migracemi
- Monitorování pomocí Application Insights

**Výstupy**:
- Kompletní aplikace s ověřováním uživatelů
- Schéma databáze a migrační skripty
- Řídicí panely monitorování a pravidla upozornění
- Konfigurace nasazení pro více prostředí

### Projekt 3: Platforma elektronického obchodu založená na mikroslužbách
**Složitost**: Pokročilý  
**Doba trvání**: 4–6 týdnů

Navrhněte a implementujte platformu elektronického obchodu založenou na mikroslužbách:
- Více služeb API (katalog, objednávky, platby, uživatelé)
- Integrace front zpráv pomocí Service Bus
- Mezipaměť Redis pro optimalizaci výkonu
- Komplexní protokolování a monitorování

**Referenční příklad**: Viz [Architektura mikroslužeb](../../../examples/container-app/microservices) pro ukázku se dvěma službami určenou k výuce a průvodce nasazením. Fronty, trvalé úložiště, ověřování, zpracování plateb a příprava pro produkční prostředí jsou samostatnou prací na projektu.

**Výstupy**:
- Kompletní architektura mikroslužeb
- Vzory komunikace mezi službami
- Testování a optimalizace výkonu
- Implementace zabezpečení připravená pro produkční prostředí

## Hodnocení a certifikace

### Ověření znalostí

Po dokončení každého modulu proveďte tato hodnocení:

**Hodnocení modulu 1**: Základní koncepty a instalace
- Otázky s výběrem odpovědí na základní koncepty
- Praktické úlohy instalace a konfigurace
- Jednoduché cvičení nasazení

**Hodnocení modulu 2**: Konfigurace a prostředí
- Scénáře správy prostředí
- Cvičení zaměřená na řešení potíží s konfigurací
- Implementace konfigurace zabezpečení

**Hodnocení modulu 3**: Nasazení a zřizování
- Úlohy návrhu infrastruktury
- Scénáře nasazení více služeb
- Cvičení zaměřená na optimalizaci výkonu

**Hodnocení modulu 4**: Ověření před nasazením
- Případové studie plánování kapacity
- Scénáře optimalizace nákladů
- Implementace ověřovacího kanálu

**Hodnocení modulu 5**: Řešení potíží a ladění
- Cvičení diagnostiky problémů
- Úlohy implementace monitorování
- Simulace reakce na incidenty

**Hodnocení modulu 6**: Pokročilá témata
- CI/Návrh kanálu CD
- Vývoj vlastních šablon
- Scénáře podnikové architektury

### Závěrečný projekt

Navrhněte a implementujte kompletní řešení, které prokáže zvládnutí všech konceptů:

**Požadavky**:
- Vícevrstvá architektura aplikace
- Více prostředí nasazení
- Komplexní monitorování a upozorňování
- Implementace zabezpečení a dodržování předpisů
- Optimalizace nákladů a ladění výkonu
- Kompletní dokumentace a provozní příručky

**Kritéria hodnocení**:
- Kvalita technické implementace
- Úplnost dokumentace
- Dodržování zásad zabezpečení a osvědčených postupů
- Optimalizace výkonu a nákladů
- Efektivita řešení potíží a monitorování

## Studijní materiály a odkazy

### Oficiální dokumentace
- [Dokumentace Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentace Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centrum architektury Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Komunitní zdroje
- [Galerie šablon AZD](https://azure.github.io/awesome-azd/)
- [Organizace Azure-Samples na GitHubu](https://github.com/Azure-Samples)
- [Repozitář Azure Developer CLI na GitHubu](https://github.com/Azure/azure-dev)

### Prostředí pro procvičování
- [Bezplatný účet Azure](https://azure.microsoft.com/free/)
- [Bezplatná úroveň Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Další nástroje
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Balíček rozšíření Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Doporučený studijní plán

### Prezenční studium (8 týdnů)
- **1.–2. týden**: Moduly 1–2 (Začínáme, konfigurace)
- **3.–4. týden**: Moduly 3–4 (Nasazení, ověření před nasazením)
- **5.–6. týden**: Moduly 5–6 (Řešení potíží, pokročilá témata)
- **7.–8. týden**: Praktické projekty a závěrečné hodnocení

### Kombinované studium (16 týdnů)
- **1.–4. týden**: Modul 1 (Začínáme)
- **5.–7. týden**: Modul 2 (Konfigurace a prostředí)
- **8.–10. týden**: Modul 3 (Nasazení a zřizování)
- **11.–12. týden**: Modul 4 (Ověření před nasazením)
- **13.–14. týden**: Modul 5 (Řešení potíží a ladění)
- **15.–16. týden**: Modul 6 (Pokročilá témata a hodnocení)

---

## Sledování pokroku a rámec hodnocení

### Kontrolní seznam dokončení kapitol

Sledujte svůj pokrok v každé kapitole pomocí těchto měřitelných výsledků:

#### 📚 Kapitola 1: Základy a rychlý start
- [ ] **Dokončení instalace**: AZD je na vaší platformě nainstalováno a ověřeno
- [ ] **První nasazení**: Úspěšně nasazena šablona todo-nodejs-mongo
- [ ] **Nastavení prostředí**: Nakonfigurovány první proměnné prostředí
- [ ] **Procházení prostředků**: Prozkoumány nasazené prostředky na webu Azure Portal
- [ ] **Zvládnutí příkazů**: Jistota při používání základních příkazů AZD

#### 🤖 Kapitola 2: Vývoj s AI na prvním místě  
- [ ] **Nasazení šablony AI**: Úspěšně nasazena šablona azure-search-openai-demo
- [ ] **Implementace RAG**: Nakonfigurováno indexování a vyhledávání dokumentů
- [ ] **Konfigurace modelů**: Nastaveno několik modelů AI pro různé účely
- [ ] **Monitorování AI**: Pro úlohy AI implementováno Application Insights
- [ ] **Optimalizace výkonu**: Vyladěn výkon aplikace AI

#### ⚙️ Kapitola 3: Konfigurace a ověřování
- [ ] **Nastavení více prostředí**: Nakonfigurována prostředí dev, staging a prod
- [ ] **Implementace zabezpečení**: Nastaveno ověřování pomocí spravované identity
- [ ] **Správa tajných kódů**: Pro citlivá data integrován Azure Key Vault
- [ ] **Správa parametrů**: Vytvořeny konfigurace pro jednotlivá prostředí
- [ ] **Zvládnutí ověřování**: Implementovány vzory zabezpečeného přístupu

#### 🏗️ Kapitola 4: Infrastruktura jako kód a nasazení
- [ ] **Vytvoření vlastní šablony**: Vytvořena šablona aplikace s více službami
- [ ] **Zvládnutí Bicep**: Vytvořeny modulární a opakovaně použitelné komponenty infrastruktury
- [ ] **Automatizace nasazení**: Implementovány háky před nasazením/a po nasazení
- [ ] **Návrh architektury**: Nasazena složitá architektura mikroslužeb
- [ ] **Optimalizace šablon**: Šablony optimalizovány z hlediska výkonu a nákladů

#### 🎯 Kapitola 5: Řešení AI s více agenty
- [ ] **Kontrola maloobchodní architektury**: Identifikovány chybějící komponenty aplikace a naplánována jejich implementace a ověření
- [ ] **Přizpůsobení agentů**: Upraveno chování agentů Customer a Inventory
- [ ] **Škálování architektury**: Implementováno vyrovnávání zátěže a automatické škálování
- [ ] **Monitorování produkčního prostředí**: Nastaveno komplexní monitorování a upozorňování
- [ ] **Ladění výkonu**: Optimalizován výkon systému s více agenty

#### 🔍 Kapitola 6: Ověření a plánování před nasazením
- [ ] **Analýza kapacity**: Analyzovány požadavky aplikací na prostředky
- [ ] **Optimalizace SKU**: Vybrány cenově výhodné úrovně služeb
- [ ] **Automatizace ověřování**: Implementovány skripty kontrol před nasazením
- [ ] **Plánování nákladů**: Vytvořeny odhady nákladů na nasazení a rozpočty
- [ ] **Posouzení rizik**: Identifikována a zmírněna rizika nasazení

#### 🚨 Kapitola 7: Řešení potíží a ladění
- [ ] **Diagnostické dovednosti**: Úspěšně odladěna záměrně rozbitá nasazení
- [ ] **Analýza protokolů**: Efektivně využity Azure Monitor a Application Insights
- [ ] **Ladění výkonu**: Optimalizovány aplikace s nízkým výkonem
- [ ] **Postupy obnovy**: Implementováno zálohování a obnova po havárii
- [ ] **Nastavení monitorování**: Vytvořeno proaktivní monitorování a upozorňování

#### 🏢 Kapitola 8: Produkční a podnikové vzory
- [ ] **Zabezpečení podniku**: Implementovány komplexní vzory zabezpečení
- [ ] **Rámec správy**: Nastaveny Azure Policy a správa prostředků
- [ ] **Pokročilé monitorování**: Vytvořeny řídicí panely a automatizované upozorňování
- [ ] **CI/Integrace CD**: Vytvořeny automatizované kanály nasazení
- [ ] **Implementace dodržování předpisů**: Splněny požadavky podniku na dodržování předpisů

### Časový plán studia a milníky

#### 1.–2. týden: Budování základů
- **Milník**: Nasazení první aplikace AI pomocí AZD
- **Ověření**: Funkční aplikace dostupná přes veřejnou adresu URL
- **Dovednosti**: Základní pracovní postupy AZD a integrace služeb AI

#### 3.–4. týden: Zvládnutí konfigurace
- **Milník**: Nasazení ve více prostředích se zabezpečeným ověřováním
- **Ověření**: Stejná aplikace nasazená do prostředí dev/staging/prod
- **Dovednosti**: Správa prostředí a implementace zabezpečení

#### 5.–6. týden: Odborná znalost infrastruktury
- **Milník**: Vlastní šablona pro složitou aplikaci s více službami
- **Ověření**: Opakovaně použitelná šablona nasazená dalším členem týmu
- **Dovednosti**: Zvládnutí Bicep a automatizace infrastruktury

#### 7.–8. týden: Pokročilá implementace AI
- **Milník**: Produkčně připravené řešení AI s více agenty
- **Ověření**: Systém zvládající reálné zatížení s monitorováním
- **Dovednosti**: Orchestrace více agentů a optimalizace výkonu

#### 9.–10. týden: Připravenost pro produkční prostředí
- **Milník**: Nasazení na podnikové úrovni s úplným dodržováním předpisů
- **Ověření**: Úspěšně prošel kontrolou zabezpečení a auditem optimalizace nákladů
- **Dovednosti**: Správa, monitorování a CI/Integrace CD

### Hodnocení a certifikace

#### Metody ověřování znalostí
1. **Praktická nasazení**: Funkční aplikace pro každou kapitolu
2. **Kontroly kódu**: Hodnocení kvality šablon a konfigurace
3. **Řešení problémů**: Scénáře řešení potíží a jejich řešení
4. **Výuka mezi účastníky**: Vysvětlete koncepty ostatním účastníkům
5. **Přínos komunitě**: Sdílejte šablony nebo vylepšení

#### Výsledky profesního rozvoje
- **Projekty do portfolia**: Nasazení pro výuku a cvičení v oblasti architektury; připravenost pro produkční prostředí vyžaduje samostatnou implementaci a kontrolu
- **Technické dovednosti**: Odborné znalosti AZD a nasazování AI podle oborových standardů
- **Schopnosti řešit problémy**: Samostatné řešení potíží a optimalizace
- **Uznání v komunitě**: Aktivní účast v komunitě vývojářů Azure
- **Kariérní postup**: Dovednosti přímo využitelné v cloudových a AI rolích

#### Ukazatele úspěchu
- **Úspěšnost nasazení**: >95 % úspěšných nasazení
- **Doba řešení potíží**: <30 minut u běžných problémů
- **Optimalizace výkonu**: Prokazatelné zlepšení nákladů a výkonu
- **Kontrola zabezpečení**: Zdokumentujte opatření a zbývající nedostatky s ohledem na požadavky vaší organizace; absolvování kurzu nepotvrzuje shodu s předpisy
- **Předávání znalostí**: Schopnost mentorovat ostatní vývojáře

### Průběžné vzdělávání a zapojení do komunity

#### Držte krok s novinkami
- **Aktualizace Azure**: Sledujte poznámky k vydání Azure Developer CLI
- **Komunitní akce**: Účastněte se akcí pro vývojáře Azure a AI
- **Dokumentace**: Přispívejte do komunitní dokumentace a příkladů
- **Zpětná vazba**: Poskytujte zpětnou vazbu k obsahu kurzu a službám Azure

#### Kariérní rozvoj
- **Profesní síť**: Navazujte kontakty s odborníky na Azure a AI
- **Příležitosti k přednášení**: Prezentujte své poznatky na konferencích nebo setkáních
- **Příspěvky do open source**: Přispívejte do šablon a nástrojů AZD
- **Mentorství**: Veďte ostatní vývojáře na jejich cestě k osvojení AZD

---

**Navigace mezi kapitolami:**
- **📚 Domovská stránka kurzu**: [AZD For Beginners](../README.md)
- **📖 Začněte se učit**: [Kapitola 1: Základy a rychlý start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledování pokroku**: Sledujte svůj postup v komplexním vzdělávacím programu o 8 kapitolách
- **🤝 Komunita**: [Azure Discord](https://discord.gg/microsoft-azure) pro podporu a diskusi

**Sledování studijního pokroku**: Pomocí tohoto strukturovaného průvodce si postupným a praktickým učením osvojte Azure Developer CLI a dosahujte měřitelných výsledků i přínosů pro profesní rozvoj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->