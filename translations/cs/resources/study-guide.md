# Studijní příručka – komplexní vzdělávací cíle

**Navigace vzdělávací cestou**
- **📚 Domovská stránka kurzu**: [AZD pro začátečníky](../README.md)
- **📖 Začít se učit**: [Kapitola 1: Základy a rychlý start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledování pokroku**: [Dokončení kurzu](../README.md#-course-completion--certification)

## Úvod

Tato komplexní studijní příručka obsahuje strukturované vzdělávací cíle, klíčové pojmy, praktická cvičení a hodnoticí materiály, které vám pomohou zvládnout Azure Developer CLI (azd). Pomocí této příručky sledujte svůj pokrok a ujistěte se, že jste probrali všechna zásadní témata.

## Vzdělávací cíle

Po dokončení této studijní příručky budete:
- ovládat všechny základní i pokročilé koncepty Azure Developer CLI
- mít praktické dovednosti v nasazování a správě aplikací Azure
- sebevědomě řešit potíže a optimalizovat nasazení
- rozumět postupům nasazení připraveným pro produkční prostředí a bezpečnostním aspektům

## Výsledky učení

Po dokončení všech částí této studijní příručky budete schopni:
- navrhovat, nasazovat a spravovat kompletní architektury aplikací pomocí azd
- zavádět komplexní strategie monitorování, zabezpečení a optimalizace nákladů
- samostatně řešit složité problémy s nasazením
- vytvářet vlastní šablony a přispívat komunitě azd

## Vzdělávací struktura o 8 kapitolách

Používejte [datovaný záznam o ověření vzorku](../examples/VALIDATION.md) společně s
touto příručkou. Prosincová výchozí verze je **azd 1.40.2**; minimální verze balíčku Foundry je
**1.37.0** a nejde o tvrzení, že se jedná o nejnovější verzi. Smoke test je jednoduchá kontrola
skutečně spuštěné služby, například její odpovědi na kontrolu stavu. Úspěšné sestavení
samo o sobě nedokazuje, že se služba nasadí nebo funguje.

Začněte [vzdělávací cestou pro místní aplikace](../examples/README.md#recommended-learning-path).
Používejte generované vstupy a ověřování identity Microsoft Entra, nikoli uložené klíče API
ani skutečná zákaznická data. Maloobchodní základní projekt a externí projekty mají
samostatná omezení týkající se implementace, síťového přístupu balíčků a nasazení; podle
zaznamenaných důkazů vyberte cvičení, místo abyste předpokládali, že každý příklad je
připraven ke spuštění beze změn.

### Kapitola 1: Základy a rychlý start (1. týden)
**Délka**: 75–120 minut včetně prvního nasazení | **Složitost**: ⭐

#### Vzdělávací cíle
- Porozumět základním konceptům a terminologii Azure Developer CLI
- Úspěšně nainstalovat a nakonfigurovat AZD na své vývojové platformě
- Nasadit první aplikaci pomocí existující šablony
- Efektivně se orientovat v rozhraní příkazového řádku AZD

#### Klíčové pojmy k osvojení
- Struktura a komponenty projektu AZD (azure.yaml, infra/, src/)
- Postupy nasazení založené na šablonách
- Základy konfigurace prostředí
- Správa skupin prostředků a předplatných

#### Praktická cvičení
1. **Ověření instalace**: Nainstalujte AZD a ověřte instalaci příkazem `azd version`
2. **První nasazení**: Nasaďte [místní Flask API](../../../examples/container-app/simple-flask-api) a ověřte jeho odpovědi na kontrolu stavu a CRUD požadavky; nezačínejte archivovanými šablonami todo
3. **Nastavení prostředí**: Nakonfigurujte první proměnné prostředí
4. **Prozkoumání prostředků**: Projděte nasazené prostředky na webu Azure Portal
5. **Vývojové prostředí**: Zkontrolujte `azd version` v [vývojovém kontejneru](../docs/chapter-01-foundation/dev-containers.md); rozlišujte úspěšné sestavení image od následného nastavení a interaktivního spuštění
6. **Ověření vyčištění**: Projděte si `azd down` pro zvolené prostředí a ověřte, že jeho prostředky zmizí; automaticky nemažte ani neodstraňujte opakovaně používané projekty

#### Kontrolní otázky
- Jaké jsou základní komponenty projektu AZD?
- Jak inicializujete nový projekt ze šablony?
- Jaký je rozdíl mezi `azd up` a `azd deploy`?
- Jak pomocí AZD spravujete více prostředí?

---

### Kapitola 2: Vývoj s AI na prvním místě (2. týden)
**Délka**: 4–5 hodin včetně workshopu | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Integrovat služby Microsoft Foundry do pracovních postupů AZD
- Používat obecně dostupný balíček `microsoft.foundry` s AZD 1.37.0 nebo novějším pro vývoj agentů hostovaných v cloudu
- Nasazovat a konfigurovat aplikace využívající AI
- Porozumět RAG (generování rozšířenému o vyhledávání) a jeho implementačním vzorům
- Spravovat nasazení modelů AI a jejich škálování

#### Klíčové pojmy k osvojení
- Integrace služby Microsoft Foundry Models a správa rozhraní API
- Konfigurace AI Search a vektorové indexování
- Strategie nasazování modelů a plánování kapacity
- Monitorování aplikací AI a optimalizace výkonu
- Local Agent Inspector versus cloudové trasování, nasazení zdrojového kódu a prostředky pro vyhodnocení ve správě verzí

#### Praktická cvičení
1. **Chat bez hesla**: Postupujte podle návodu pro [místní chatovací CLI](../../../examples/azure-openai-chat) a zřiďte jeho vyhrazené prostředky a ověřte syntetickou odpověď a historii konverzace
2. **Volitelný projekt RAG**: Před indexováním vygenerovaných dokumentů si projděte [plán nasazení Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ; sestavení image backendu nepotvrzuje funkčnost celé aplikace
3. **Konfigurace modelu**: Nastavte několik modelů AI pro různé účely
4. **Monitorování AI**: Zaveďte Application Insights pro úlohy AI
5. **Hostovaný agent ve verzi GA**: Postupujte podle návodu pro [hostovaného agenta](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); porovnejte místní a cloudové odpovědi, projděte výsledek vyhodnocení a ověřte, kdo odpovídá za vyčištění prostředků

#### Kontrolní otázky
- Jak nakonfigurujete služby Microsoft Foundry Models v šabloně AZD?
- Jaké jsou klíčové komponenty architektury RAG?
- Jak spravujete kapacitu a škálování modelů AI?
- Které metriky monitorování jsou pro aplikace AI důležité?
- Která rozšíření jsou součástí `microsoft.foundry`a proč se vyhodnocování instaluje samostatně?
- Proč místní testy agentů stále způsobují poplatky za modely Azure?
- Co po sobě zanechá příkaz `azd down` při opětovném použití existujícího projektu Foundry?
- Proč funkční místní chatovací CLI nedokazuje, že byla nasazena aplikace hostovaného agenta nebo RAG?

---

### Kapitola 3: Konfigurace a ověřování (3. týden)
**Délka**: 90–150 minut včetně integračního cvičení | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Osvojit si strategie konfigurace a správy prostředí
- Zavádět bezpečné vzory ověřování a spravovanou identitu
- Organizovat prostředky pomocí vhodných konvencí pojmenování
- Konfigurovat nasazení do více prostředí (dev, staging, prod)

#### Klíčové pojmy k osvojení
- Hierarchie prostředí a priorita konfigurace
- Ověřování pomocí spravované identity a instančního objektu
- Integrace služby Key Vault pro správu tajných údajů
- Správa parametrů specifických pro prostředí

#### Praktická cvičení
1. **Nastavení více prostředí**: Nakonfigurujte prostředí dev, staging a prod
2. **Konfigurace zabezpečení**: Zaveďte ověřování pomocí spravované identity
3. **Správa tajných údajů**: Integrujte Azure Key Vault pro citlivá data
4. **Správa parametrů**: Vytvářejte konfigurace specifické pro jednotlivá prostředí

#### Kontrolní otázky
- Jak pomocí AZD konfigurujete různá prostředí?
- Jaké výhody má použití spravované identity oproti instančním objektům?
- Jak bezpečně spravujete tajné údaje aplikace?
- Jaká je hierarchie konfigurace v AZD?

---

### Kapitola 4: Infrastruktura jako kód a nasazení (4.–5. týden)
**Délka**: 2–3 hodiny čtení; vyhraďte si více času na nasazení | **Složitost**: ⭐⭐⭐

#### Vzdělávací cíle
- Vytvářet a upravovat šablony infrastruktury Bicep
- Zavádět pokročilé vzory a pracovní postupy nasazení
- Porozumět strategiím zřizování prostředků
- Navrhovat škálovatelné architektury s více službami

- Nasazovat kontejnerizované aplikace pomocí Azure Container Apps a AZD


#### Klíčové pojmy k osvojení
- Struktura šablon Bicep a osvědčené postupy
- Závislosti prostředků a pořadí nasazení
- Soubory parametrů a modularita šablon
- Vlastní hooky a automatizace nasazení
- Vzory nasazení kontejnerových aplikací (rychlý start, produkční prostředí, mikroslužby)

#### Praktická cvičení
1. **Vytvoření vlastní šablony**: Vytvořte šablonu aplikace s více službami
2. **Pokročilé zvládnutí Bicep**: Vytvářejte modulární a opakovaně použitelné komponenty infrastruktury
3. **Automatizace nasazení**: Zaveďte hooky před/nasazením a po něm
4. **Návrh architektury**: Nasaďte komplexní architekturu mikroslužeb
5. **Nasazení kontejnerové aplikace**: Nasaďte [jednoduché Flask API](../../../examples/container-app/simple-flask-api) a [příklady architektury mikroslužeb](../../../examples/container-app/microservices) pomocí AZD

#### Kontrolní otázky
- Jak vytváříte vlastní šablony Bicep pro AZD?
- Jaké jsou osvědčené postupy pro organizaci kódu infrastruktury?
- Jak v šablonách řešíte závislosti prostředků?
- Které vzory nasazení podporují aktualizace bez výpadku?

---

### Kapitola 5: Řešení s více agenty AI (6.–7. týden)
**Délka**: 2–3 hodiny | **Složitost**: ⭐⭐⭐⭐

#### Vzdělávací cíle
- Navrhovat a implementovat architektury s více agenty AI
- Orchestrace koordinace a komunikace agentů
- Určit implementační a monitorovací práci potřebnou před produkčním nasazením
- Porozumět specializaci agentů a vzorům pracovních postupů
- Integrovat kontejnerizované mikroslužby jako součást řešení s více agenty

#### Klíčové pojmy k osvojení
- Vzory architektur s více agenty a principy návrhu
- Komunikační protokoly agentů a tok dat
- Vyvažování zátěže a strategie škálování agentů AI
- Monitorování systémů s více agenty v produkčním prostředí
- Komunikace mezi službami v kontejnerizovaných prostředích

#### Praktická cvičení
1. **Revize maloobchodní architektury**: Analyzujte maloobchodní návrh a určete, které komponenty aplikace je nutné implementovat před nasazením
2. **Návrh agentů**: Specifikujte chování agentů Customer a Inventory jako implementační úkol; maloobchodní kontejnery neobsahují žádný kód agentů
3. **Škálování architektury**: Připravte návrhy testů vyvažování zátěže a převzetí služeb místo předpokladu, že jsou již připravené
4. **Monitorování produkčního prostředí**: Definujte požadavky na monitorování a upozorňování; samotné zřízení Application Insights aplikaci neinstruuje
5. **Integrace mikroslužeb**: Rozšiřte příklad [architektury mikroslužeb](../../../examples/container-app/microservices) o podporu pracovních postupů založených na agentech
6. **Volitelný smoke test modelu**: Projděte si maloobchodní [syntetickou kontrolu inference](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) po samostatně schváleném zřízení prostředků; jsou nutná všechna čtyři nasazení a inference modelu není komplexním testem agenta

#### Kontrolní otázky
- Jak navrhujete efektivní vzory komunikace mezi agenty?
- Jaké jsou klíčové aspekty škálování úloh agentů AI?
- Jak monitorujete a ladíte systémy s více agenty AI?
- Které produkční vzory zajišťují spolehlivost agentů AI?

---

### Kapitola 6: Ověření a plánování před nasazením (8. týden)
**Délka**: 2–4 hodiny čtení; vyhraďte si více času na upravené laboratorní cvičení | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Provádět komplexní plánování kapacity a ověřování prostředků
- Vybírat optimální SKU Azure s ohledem na nákladovou efektivitu
- Zavádět automatizované předběžné kontroly a ověřování
- Plánovat nasazení s ohledem na optimalizaci nákladů

#### Klíčové pojmy k osvojení
- Kvóty prostředků Azure a omezení kapacity
- Kritéria výběru SKU a optimalizace nákladů
- Automatizované ověřovací skripty a testování
- Plánování nasazení a hodnocení rizik

#### Praktická cvičení
1. **Analýza kapacity**: Analyzujte požadavky aplikací na prostředky
2. **Optimalizace SKU**: Porovnejte a vyberte cenově výhodné úrovně služeb
3. **Automatizace ověřování**: Zaveďte skripty pro kontroly před nasazením
4. **Plánování nákladů**: Vytvářejte odhady nákladů a rozpočty nasazení

#### Kontrolní otázky
- Jak ověříte kapacitu Azure před nasazením?
- Jaké faktory ovlivňují výběr SKU?
- Jak automatizujete ověřování před nasazením?
- Jaké strategie pomáhají optimalizovat náklady na nasazení?
- Proč může ověření ARM a dostupná kvóta modelu projít, přestože služba zřizování odmítne?
- Co dělat, když Azure hlásí omezení zřizování na úrovni účtu, nikoli nedostatek kapacity?

---

### Kapitola 7: Řešení problémů a ladění (9. týden)
**Délka**: 1–1,5 hodiny | **Složitost**: ⭐⭐

#### Vzdělávací cíle
- Vytvářet systematické přístupy k ladění nasazení AZD
- Řešit běžné problémy s nasazením a konfigurací
- Ladit specifické problémy AI a potíže s výkonem
- Zavádět monitorování a upozorňování pro proaktivní odhalování problémů

#### Klíčové pojmy k osvojení
- Diagnostické techniky a strategie protokolování
- Běžné vzory selhání a jejich řešení
- Monitorování a optimalizace výkonu
- Postupy reakce na incidenty a obnovy

#### Praktická cvičení
1. **Diagnostické dovednosti**: Procvičte si práci se záměrně nefunkčními nasazeními
2. **Analýza protokolů**: Efektivně používejte Azure Monitor a Application Insights
3. **Ladění výkonu**: Optimalizujte pomalé aplikace
4. **Postupy obnovy**: Zaveďte zálohování a obnovu po havárii
5. **Bezpečné řešení selhání**: Anonymizujte soukromé diagnostické údaje; pokud služba na straně Azure omezuje zřizování, zastavte se a obraťte se na podporu Azure místo změny identit, oblastí nebo rozhraní API za účelem obejití omezení

#### Kontrolní otázky
- Které problémy s nasazením AZD jsou nejčastější?
- Jak ladíte problémy s ověřováním a oprávněními?
- Jaké strategie monitorování pomáhají předcházet problémům v produkčním prostředí?
- Jak optimalizujete výkon aplikací v Azure?

---

### Kapitola 8: Produkční a podnikové vzory (10.–11. týden)
**Délka**: 2–3 hodiny | **Složitost**: ⭐⭐⭐⭐

#### Vzdělávací cíle
- Zavádět strategie nasazení na podnikové úrovni
- Navrhovat bezpečnostní vzory a rámce pro dodržování předpisů
- Zavádět monitorování, správu a řízení nákladů
- Vytvářet škálovatelné kanály CI/CD integrované s AZD
- Uplatňovat osvědčené postupy pro nasazování kontejnerových aplikací do produkčního prostředí (zabezpečení, monitorování, náklady, CI/CD)

#### Klíčové pojmy k osvojení
- Požadavky na podnikové zabezpečení a dodržování předpisů
- Rámce správy a řízení a zavádění zásad
- Pokročilé monitorování a správa nákladů
- CI/CD integrace a automatizované kanály nasazení
- Strategie blue-green a canary nasazení pro kontejnerizované úlohy

#### Praktická cvičení
1. **Podnikové zabezpečení**: Zaveďte komplexní bezpečnostní vzory
2. **Rámec správy a řízení**: Nastavte Azure Policy a správu prostředků
3. **Pokročilé monitorování**: Vytvářejte řídicí panely a automatizovaná upozornění
4. **CI/CD integrace**: Vytvářejte automatizované kanály nasazení
5. **Produkční Container Apps**: Použijte zabezpečení, monitorování a optimalizaci nákladů pro [Architektura mikroslužeb](../../../examples/container-app/microservices) příklad

#### Otázky k ověření znalostí
- Jak implementujete zabezpečení na podnikové úrovni v nasazeních AZD?
- Jaké vzory správy zajišťují dodržování předpisů a kontrolu nákladů?
- Jak navrhnete škálovatelné monitorování produkčních systémů?
- Jaké vzory CI/CD nejlépe fungují s pracovními postupy AZD?

#### Cíle studia
- Porozumět základům Azure Developer CLI a klíčovým konceptům
- Úspěšně nainstalovat a nakonfigurovat azd ve vývojovém prostředí
- Dokončit první nasazení pomocí existující šablony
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
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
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
4. Jaké metody ověřování lze použít s azd?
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
2. Co jsou háčky nasazení a kdy byste je měli použít?
3. Jak nakonfigurujete různé SKU pro různá prostředí?
4. Jaké jsou bezpečnostní důsledky různých metod ověřování?
5. Jak spravujete tajné údaje a citlivá konfigurační data?

### Modul 3: Nasazení a zřizování (4. týden)

#### Cíle studia
- Osvojit si pracovní postupy nasazení a osvědčené postupy
- Porozumět infrastruktuře jako kódu pomocí šablon Bicep
- Implementovat složité architektury s více službami
- Optimalizovat výkon a spolehlivost nasazení

#### Klíčové koncepty k osvojení
- Struktura šablon a modulů Bicep
- Závislosti a pořadí prostředků
- Strategie nasazení (blue-green, průběžné aktualizace)
- Nasazení ve více oblastech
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

#### Otázky k sebehodnocení
1. Jaké výhody má použití Bicep oproti šablonám ARM?
2. Jak řešíte migrace databází v nasazeních azd?
3. Jaké existují strategie nasazení bez výpadku?
4. Jak spravujete závislosti mezi službami?
5. Co je třeba zvážit při nasazení ve více oblastech?

### Modul 4: Ověření před nasazením (5. týden)

#### Cíle studia
- Implementovat komplexní kontroly před nasazením
- Osvojit si plánování kapacity a ověřování prostředků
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

#### Otázky k sebehodnocení
1. Jaké faktory by měly ovlivnit rozhodování o výběru SKU?
2. Jak před nasazením ověříte dostupnost prostředků Azure?
3. Jaké jsou klíčové součásti systému kontrol před nasazením?
4. Jak odhadujete a řídíte náklady na nasazení?
5. Jaké monitorování je zásadní pro plánování kapacity?

### Modul 5: Řešení potíží a ladění (6. týden)

#### Cíle studia
- Osvojit si systematické metodiky řešení potíží
- Rozvinout odborné znalosti v ladění složitých problémů s nasazením
- Implementovat komplexní monitorování a upozorňování
- Vytvářet postupy reakce na incidenty a obnovy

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

#### Otázky k sebehodnocení
1. Jaký je systematický přístup k řešení potíží s nasazeními azd?
2. Jak korelujete protokoly napříč více službami a prostředky?
3. Které metriky monitorování jsou nejdůležitější pro včasné odhalení problémů?
4. Jak implementujete účinné postupy obnovy po havárii?
5. Jaké jsou klíčové součásti plánu reakce na incidenty?

### Modul 6: Pokročilá témata a osvědčené postupy (7.–8. týden)

#### Cíle studia
- Implementovat vzory nasazení na podnikové úrovni
- Osvojit si integraci CI/CD a automatizaci
- Vyvíjet vlastní šablony a přispívat komunitě
- Porozumět pokročilým požadavkům na zabezpečení a dodržování předpisů

#### Klíčové koncepty k osvojení
- CI/Vzory integrace kanálů CD
- Vývoj a distribuce vlastních šablon
- Správa a dodržování předpisů v podnikovém prostředí
- Pokročilá konfigurace sítí a zabezpečení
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

**Cvičení 6.3: Implementace v podnikovém prostředí**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Otázky k sebehodnocení
1. Jak začleníte azd do stávajících pracovních postupů CI/CD?
2. Jaké jsou klíčové aspekty vývoje vlastních šablon?
3. Jak v nasazeních azd implementujete správu a dodržování předpisů?
4. Jaké jsou osvědčené postupy pro nasazení v podnikovém měřítku?
5. Jak můžete účinně přispívat komunitě azd?

## Praktické projekty

### Projekt 1: Osobní portfolio web
**Složitost**: Začátečník  
**Doba trvání**: 1–2 týdny

Vytvořte a nasaďte osobní portfolio web s využitím:
- Hostování statického webu v Azure Storage
- Konfigurace vlastní domény
- Integrace CDN pro globální výkon
- Automatizovaný kanál nasazení

**Výstupy**:
- Funkční web nasazený v Azure
- Vlastní šablona azd pro nasazení portfolia
- Dokumentace procesu nasazení
- Analýza nákladů a doporučení k optimalizaci

### Projekt 2: Aplikace pro správu úkolů
**Složitost**: Středně pokročilý  
**Doba trvání**: 2–3 týdny

Vytvořte full-stack aplikaci pro správu úkolů s těmito prvky:
- Frontend React nasazený do App Service
- Backendové rozhraní API v Node.js s ověřováním
- Databáze PostgreSQL s migracemi
- Monitorování pomocí Application Insights

**Výstupy**:
- Kompletní aplikace s ověřováním uživatelů
- Schéma databáze a skripty migrace
- Řídicí panely monitorování a pravidla upozorňování
- Konfigurace nasazení pro více prostředí

### Projekt 3: Platforma elektronického obchodování založená na mikroslužbách
**Složitost**: Pokročilý  
**Doba trvání**: 4–6 týdnů

Navrhněte a implementujte platformu elektronického obchodování založenou na mikroslužbách:
- Více služeb API (katalog, objednávky, platby, uživatelé)
- Integrace front zpráv pomocí Service Bus
- Mezipaměť Redis pro optimalizaci výkonu
- Komplexní protokolování a monitorování

**Referenční příklad**: Viz [Architektura mikroslužeb](../../../examples/container-app/microservices) s ukázkou pro výuku se dvěma službami a průvodcem nasazením. Fronty, trvalé ukládání, ověřování, zpracování plateb a posílení zabezpečení pro produkční prostředí jsou samostatnou projektovou prací.

**Výstupy**:
- Kompletní architektura mikroslužeb
- Vzory komunikace mezi službami
- Testování a optimalizace výkonu
- Implementace zabezpečení připravená pro produkční prostředí

## Hodnocení a certifikace

### Ověření znalostí

Po každém modulu vypracujte tato hodnocení:

**Hodnocení modulu 1**: Základní koncepty a instalace
- Otázky s výběrem odpovědí zaměřené na základní koncepty
- Praktické úlohy instalace a konfigurace
- Jednoduché cvičení nasazení

**Hodnocení modulu 2**: Konfigurace a prostředí
- Scénáře správy prostředí
- Cvičení na řešení problémů s konfigurací
- Implementace konfigurace zabezpečení

**Hodnocení modulu 3**: Nasazení a zřizování
- Úlohy návrhu infrastruktury
- Scénáře nasazení více služeb
- Cvičení na optimalizaci výkonu

**Hodnocení modulu 4**: Ověření před nasazením
- Případové studie plánování kapacity
- Scénáře optimalizace nákladů
- Implementace ověřovacího kanálu

**Hodnocení modulu 5**: Řešení potíží a ladění
- Cvičení na diagnostiku problémů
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
- Dodržování zabezpečení a osvědčených postupů
- Optimalizace výkonu a nákladů
- Účinnost řešení potíží a monitorování

## Studijní zdroje a reference

### Oficiální dokumentace
- [Dokumentace Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentace Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Zdroje komunity
- [Galerie šablon AZD](https://azure.github.io/awesome-azd/)
- [Organizace Azure-Samples na GitHubu](https://github.com/Azure-Samples)
- [Úložiště Azure Developer CLI na GitHubu](https://github.com/Azure/azure-dev)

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

Pomocí těchto měřitelných výsledků sledujte svůj postup jednotlivými kapitolami:

#### 📚 Kapitola 1: Základy a rychlý start
- [ ] **Dokončená instalace**: AZD je nainstalováno a ověřeno na vaší platformě
- [ ] **První nasazení**: Úspěšně nasazena šablona todo-nodejs-mongo
- [ ] **Nastavení prostředí**: Nakonfigurovány první proměnné prostředí
- [ ] **Procházení prostředků**: Prozkoumány nasazené prostředky na portálu Azure
- [ ] **Zvládnutí příkazů**: Zvládáte základní příkazy AZD

#### 🤖 Kapitola 2: Vývoj s důrazem na AI  
- [ ] **Nasazení šablony AI**: Úspěšně nasazena šablona azure-search-openai-demo
- [ ] **Implementace RAG**: Nakonfigurováno indexování a načítání dokumentů
- [ ] **Konfigurace modelů**: Nastaveno několik modelů AI pro různé účely
- [ ] **Monitorování AI**: Implementováno Application Insights pro úlohy AI
- [ ] **Optimalizace výkonu**: Vyladěn výkon aplikace AI

#### ⚙️ Kapitola 3: Konfigurace a ověřování
- [ ] **Nastavení více prostředí**: Nakonfigurována prostředí dev, staging a prod
- [ ] **Implementace zabezpečení**: Nastaveno ověřování pomocí spravované identity
- [ ] **Správa tajných údajů**: Pro citlivá data byl integrován Azure Key Vault
- [ ] **Správa parametrů**: Vytvořeny konfigurace pro jednotlivá prostředí
- [ ] **Zvládnutí ověřování**: Implementovány vzory zabezpečeného přístupu

#### 🏗️ Kapitola 4: Infrastruktura jako kód a nasazení
- [ ] **Vytvoření vlastní šablony**: Vytvořena šablona aplikace s více službami
- [ ] **Zvládnutí Bicep**: Vytvořeny modulární a opakovaně použitelné komponenty infrastruktury
- [ ] **Automatizace nasazení**: Implementovány háčky před nasazením/a po něm
- [ ] **Návrh architektury**: Nasazena složitá architektura mikroslužeb
- [ ] **Optimalizace šablon**: Šablony optimalizovány z hlediska výkonu a nákladů

#### 🎯 Kapitola 5: Řešení AI s více agenty
- [ ] **Revize maloobchodní architektury**: Identifikovány chybějící komponenty aplikace a naplánována jejich implementace a ověření
- [ ] **Přizpůsobení agentů**: Upraveno chování agentů Customer a Inventory
- [ ] **Škálování architektury**: Implementováno vyvažování zátěže a automatické škálování
- [ ] **Monitorování produkčního prostředí**: Nastaveno komplexní monitorování a upozorňování
- [ ] **Ladění výkonu**: Optimalizován výkon systému s více agenty

#### 🔍 Kapitola 6: Ověření a plánování před nasazením
- [ ] **Analýza kapacity**: Analyzovali jste požadavky aplikací na zdroje
- [ ] **Optimalizace SKU**: Vybrali jste cenově výhodné úrovně služeb
- [ ] **Automatizace ověřování**: Implementovali jste kontrolní skripty spouštěné před nasazením
- [ ] **Plánování nákladů**: Vytvořili jste odhady nákladů na nasazení a rozpočty
- [ ] **Posouzení rizik**: Identifikovali jste rizika nasazení a zmírnili jejich dopad

#### 🚨 Kapitola 7: Řešení problémů a ladění
- [ ] **Diagnostické dovednosti**: Úspěšně jste odladili záměrně rozbité nasazení
- [ ] **Analýza protokolů**: Efektivně jste používali Azure Monitor a Application Insights
- [ ] **Ladění výkonu**: Optimalizovali jste pomalu běžící aplikace
- [ ] **Postupy obnovy**: Implementovali jste zálohování a zotavení po havárii
- [ ] **Nastavení monitorování**: Nastavili jste proaktivní monitorování a upozorňování

#### 🏢 Kapitola 8: Vzory pro produkční a podniková nasazení
- [ ] **Zabezpečení pro podnikové prostředí**: Implementovali jste komplexní vzory zabezpečení
- [ ] **Rámec správy**: Nastavili jste Azure Policy a správu prostředků
- [ ] **Pokročilé monitorování**: Vytvořili jste řídicí panely a automatizované upozorňování
- [ ] **CI/Integrace CD**: Vytvořili jste automatizované kanály nasazení
- [ ] **Implementace souladu s předpisy**: Splnili jste požadavky na soulad s předpisy v podnikovém prostředí

### Časová osa učení a milníky

#### 1.–2. týden: Budování základů
- **Milník**: Nasadit první aplikaci AI pomocí AZD
- **Ověření**: Funkční aplikace dostupná prostřednictvím veřejné adresy URL
- **Dovednosti**: Základní pracovní postupy AZD a integrace služeb AI

#### 3.–4. týden: Zvládnutí konfigurace
- **Milník**: Nasazení do více prostředí se zabezpečeným ověřováním
- **Ověření**: Stejná aplikace nasazená do vývojového prostředí/testovacího prostředí/produkčního prostředí
- **Dovednosti**: Správa prostředí a implementace zabezpečení

#### 5.–6. týden: Znalost infrastruktury
- **Milník**: Vlastní šablona pro komplexní aplikaci s více službami
- **Ověření**: Opakovaně použitelnou šablonu nasadil další člen týmu
- **Dovednosti**: Mistrovské zvládnutí Bicep a automatizace infrastruktury

#### 7.–8. týden: Pokročilá implementace AI
- **Milník**: Produkčně připravené řešení AI s více agenty
- **Ověření**: Systém zvládající reálnou zátěž s monitorováním
- **Dovednosti**: Orchestrace více agentů a optimalizace výkonu

#### 9.–10. týden: Příprava na produkční provoz
- **Milník**: Nasazení na podnikové úrovni s úplným souladem s předpisy
- **Ověření**: Projde bezpečnostní kontrolou a auditem optimalizace nákladů
- **Dovednosti**: Správa, monitorování a CI/Integrace CD

### Hodnocení a certifikace

#### Metody ověřování znalostí
1. **Praktická nasazení**: Funkční aplikace pro každou kapitolu
2. **Kontrola kódu**: Posouzení kvality šablon a konfigurace
3. **Řešení problémů**: Scénáře řešení problémů a jejich řešení
4. **Vzájemné předávání znalostí**: Vysvětlete koncepty ostatním účastníkům
5. **Příspěvky komunitě**: Sdílejte šablony nebo vylepšení

#### Výsledky profesního rozvoje
- **Projekty do portfolia**: Nasazení v rámci výuky a cvičení návrhu architektury; připravenost na produkční provoz vyžaduje samostatnou implementaci a kontrolu
- **Technické dovednosti**: Odborné znalosti AZD a nasazování AI podle oborových standardů
- **Schopnost řešit problémy**: Samostatné řešení problémů a optimalizace
- **Uznání v komunitě**: Aktivní účast v komunitě vývojářů Azure
- **Kariérní postup**: Dovednosti přímo využitelné v pracovních rolích zaměřených na cloud a AI

#### Ukazatele úspěchu
- **Úspěšnost nasazení**: >95% úspěšnost nasazení
- **Doba řešení problémů**: <30 minut u běžných problémů
- **Optimalizace výkonu**: Prokazatelné zlepšení nákladů a výkonu
- **Kontrola zabezpečení**: Zdokumentujte kontroly a zbývající nedostatky vzhledem k požadavkům vaší organizace; dokončení kurzu nepotvrzuje soulad s předpisy
- **Předávání znalostí**: Schopnost vést a podporovat ostatní vývojáře

### Průběžné vzdělávání a zapojení do komunity

#### Držte krok s novinkami
- **Aktualizace Azure**: Sledujte poznámky k vydáním Azure Developer CLI
- **Komunitní akce**: Účastněte se akcí pro vývojáře Azure a AI
- **Dokumentace**: Přispívejte do komunitní dokumentace a příkladů
- **Zpětná vazba**: Poskytujte zpětnou vazbu k obsahu kurzu a službám Azure

#### Kariérní rozvoj
- **Profesní síť**: Navazujte kontakty s odborníky na Azure a AI
- **Příležitosti k přednášení**: Prezentujte své poznatky na konferencích nebo setkáních
- **Příspěvky do open source**: Přispívejte do šablon a nástrojů AZD
- **Mentorství**: Pomáhejte ostatním vývojářům na jejich cestě ke zvládnutí AZD

---

**Navigace v kapitolách:**
- **📚 Domovská stránka kurzu**: [AZD pro začátečníky](../README.md)
- **📖 Začít se učit**: [Kapitola 1: Základy a rychlý start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledování pokroku**: Sledujte svůj postup v komplexním systému učení s 8 kapitolami
- **🤝 Komunita**: [Azure Discord](https://discord.gg/microsoft-azure) pro podporu a diskusi

**Sledování pokroku ve studiu**: Pomocí tohoto strukturovaného průvodce si postupným a praktickým učením osvojíte Azure Developer CLI a dosáhnete měřitelných výsledků i přínosů pro profesní rozvoj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->