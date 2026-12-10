# Sprievodca štúdiom – komplexné vzdelávacie ciele

**Navigácia vzdelávacou cestou**
- **📚 Domov kurzu**: [AZD pre začiatočníkov](../README.md)
- **📖 Začnite sa učiť**: [Kapitola 1: Základy a rýchly štart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledovanie pokroku**: [Dokončenie kurzu](../README.md#-course-completion--certification)

## Úvod

Tento komplexný študijný sprievodca obsahuje štruktúrované vzdelávacie ciele, kľúčové koncepty, praktické cvičenia a materiály na hodnotenie, ktoré vám pomôžu zvládnuť Azure Developer CLI (azd). Pomocou tohto sprievodcu môžete sledovať svoj pokrok a uistiť sa, že ste prebrali všetky dôležité témy.

## Vzdelávacie ciele

Po dokončení tohto študijného sprievodcu budete:
- Ovládať všetky základné aj pokročilé koncepty Azure Developer CLI
- Mať rozvinuté praktické zručnosti pri nasadzovaní a správe aplikácií v Azure
- Sebavedomo riešiť problémy nasadenia a optimalizovať ho
- Rozumieť postupom nasadzovania pripraveným na produkčné prostredie a bezpečnostným aspektom

## Vzdelávacie výstupy

Po dokončení všetkých častí tohto študijného sprievodcu budete vedieť:
- Navrhovať, nasadzovať a spravovať kompletné architektúry aplikácií pomocou azd
- Implementovať komplexné stratégie monitorovania, zabezpečenia a optimalizácie nákladov
- Samostatne riešiť zložité problémy s nasadzovaním
- Vytvárať vlastné šablóny a prispievať komunite azd

## Vzdelávacia štruktúra s 8 kapitolami

### Kapitola 1: Základy a rýchly štart (1. týždeň)
**Trvanie**: 30 – 45 minút | **Náročnosť**: ⭐

#### Vzdelávacie ciele
- Pochopiť základné koncepty a terminológiu Azure Developer CLI
- Úspešne nainštalovať a nakonfigurovať AZD na svojej vývojovej platforme
- Nasadiť svoju prvú aplikáciu pomocou existujúcej šablóny
- Efektívne sa orientovať v rozhraní príkazového riadka AZD

#### Kľúčové koncepty, ktoré si treba osvojiť
- Štruktúra a komponenty projektu AZD (azure.yaml, infra/, src/)
- Postupy nasadzovania založené na šablónach
- Základy konfigurácie prostredí
- Správa skupín prostriedkov a predplatných

#### Praktické cvičenia
1. **Overenie inštalácie**: Nainštalujte AZD a overte ho pomocou `azd version`
2. **Prvé nasadenie**: Úspešne nasaďte šablónu todo-nodejs-mongo
3. **Nastavenie prostredia**: Nakonfigurujte svoje prvé premenné prostredia
4. **Preskúmanie prostriedkov**: Prezrite si nasadené prostriedky na portáli Azure

#### Otázky na hodnotenie
- Aké sú základné komponenty projektu AZD?
- Ako inicializujete nový projekt zo šablóny?
- Aký je rozdiel medzi `azd up` a `azd deploy`?
- Ako pomocou AZD spravujete viacero prostredí?

---

### Kapitola 2: Vývoj s prístupom AI-first (2. týždeň)
**Trvanie**: 4 – 5 hodín vrátane workshopu | **Náročnosť**: ⭐⭐

#### Vzdelávacie ciele
- Integrovať služby Microsoft Foundry do pracovných postupov AZD
- Používať balík GA `microsoft.foundry` s AZD 1.37.0+ na vývoj s hostovanými agentmi
- Nasadzovať a konfigurovať aplikácie využívajúce umelú inteligenciu
- Pochopiť vzory implementácie RAG (generovania rozšíreného o vyhľadávanie)
- Spravovať nasadenia modelov AI a ich škálovanie

#### Kľúčové koncepty, ktoré si treba osvojiť
- Integrácia služby Microsoft Foundry Models a správa rozhraní API
- Konfigurácia AI Search a vektorové indexovanie
- Stratégie nasadzovania modelov a plánovanie kapacity
- Monitorovanie aplikácií AI a optimalizácia výkonu
- Local Agent Inspector v porovnaní so sledovaním v cloude, nasadzovanie zdrojového kódu a prostriedky na hodnotenie v systéme správy verzií

#### Praktické cvičenia
1. **Nasadenie AI chatu**: Nasaďte šablónu azure-search-openai-demo
2. **Implementácia RAG**: Nakonfigurujte indexovanie a vyhľadávanie dokumentov
3. **Konfigurácia modelov**: Nastavte viacero modelov AI na rôzne účely
4. **Monitorovanie AI**: Implementujte Application Insights pre úlohy AI
5. **Hostovaný agent GA**: Postupujte podľa [návodu na prácu s hostovaným agentom](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); porovnajte lokálne a cloudové odpovede, skontrolujte výsledok hodnotenia a overte, kto zodpovedá za vyčistenie prostriedkov

#### Otázky na hodnotenie
- Ako nakonfigurujete služby Microsoft Foundry Models v šablóne AZD?
- Aké sú kľúčové komponenty architektúry RAG?
- Ako spravujete kapacitu modelov AI a ich škálovanie?
- Ktoré metriky monitorovania sú dôležité pre aplikácie AI?
- Ktoré rozšírenia obsahuje `microsoft.foundry` a prečo sa hodnotenia inštalujú samostatne?
- Prečo sa za testovanie lokálnych agentov stále účtujú poplatky za modely Azure?
- Čo po sebe zanechá `azd down`, keď znova použijete existujúci projekt Foundry?

---

### Kapitola 3: Konfigurácia a overovanie (3. týždeň)
**Trvanie**: 45 – 60 minút | **Náročnosť**: ⭐⭐

#### Vzdelávacie ciele
- Osvojiť si stratégie konfigurácie a správy prostredí
- Implementovať bezpečné vzory overovania a spravovanú identitu
- Organizovať prostriedky pomocou vhodných konvencií pomenovania
- Konfigurovať nasadenia do viacerých prostredí (dev, staging, prod)

#### Kľúčové koncepty, ktoré si treba osvojiť
- Hierarchia prostredí a priorita konfigurácie
- Spravovaná identita a overovanie pomocou hlavného názvu služby
- Integrácia služby Key Vault na správu tajných údajov
- Správa parametrov špecifických pre jednotlivé prostredia

#### Praktické cvičenia
1. **Nastavenie viacerých prostredí**: Nakonfigurujte prostredia dev, staging a prod
2. **Konfigurácia zabezpečenia**: Implementujte overovanie pomocou spravovanej identity
3. **Správa tajných údajov**: Integrujte Azure Key Vault na ochranu citlivých údajov
4. **Správa parametrov**: Vytvorte konfigurácie špecifické pre jednotlivé prostredia

#### Otázky na hodnotenie
- Ako pomocou AZD nakonfigurujete rôzne prostredia?
- Aké výhody má spravovaná identita oproti hlavným názvom služieb?
- Ako bezpečne spravujete tajné údaje aplikácie?
- Aká je hierarchia konfigurácie v AZD?

---

### Kapitola 4: Infraštruktúra ako kód a nasadzovanie (4. – 5. týždeň)
**Trvanie**: 1 – 1,5 hodiny | **Náročnosť**: ⭐⭐⭐

#### Vzdelávacie ciele
- Vytvárať a prispôsobovať šablóny infraštruktúry v Bicepe
- Implementovať pokročilé vzory a pracovné postupy nasadzovania
- Pochopiť stratégie zriaďovania prostriedkov
- Navrhovať škálovateľné architektúry s viacerými službami

- Nasadzovať aplikácie v kontajneroch pomocou Azure Container Apps a AZD


#### Kľúčové koncepty, ktoré si treba osvojiť
- Štruktúra šablón Bicep a osvedčené postupy
- Závislosti medzi prostriedkami a poradie nasadzovania
- Súbory parametrov a modularita šablón
- Vlastné háky a automatizácia nasadzovania
- Vzory nasadzovania kontajnerových aplikácií (rýchly štart, produkčné prostredie, mikroslužby)

#### Praktické cvičenia
1. **Vytvorenie vlastnej šablóny**: Vytvorte šablónu aplikácie s viacerými službami
2. **Zvládnutie Bicepu**: Vytvorte modulárne a opakovane použiteľné komponenty infraštruktúry
3. **Automatizácia nasadzovania**: Implementujte háky pred nasadením a po ňom
4. **Návrh architektúry**: Nasaďte komplexnú architektúru mikroslužieb
5. **Nasadenie kontajnerových aplikácií**: Nasaďte príklady [Jednoduché Flask API](../../../examples/container-app/simple-flask-api) a [Architektúra mikroslužieb](../../../examples/container-app/microservices) pomocou AZD

#### Otázky na hodnotenie
- Ako vytvoríte vlastné šablóny Bicep pre AZD?
- Aké sú osvedčené postupy na organizáciu kódu infraštruktúry?
- Ako v šablónach riešite závislosti medzi prostriedkami?
- Ktoré vzory nasadzovania podporujú aktualizácie bez výpadkov?

---

### Kapitola 5: Riešenia AI s viacerými agentmi (6. – 7. týždeň)
**Trvanie**: 2 – 3 hodiny | **Náročnosť**: ⭐⭐⭐⭐

#### Vzdelávacie ciele
- Navrhovať a implementovať architektúry AI s viacerými agentmi
- Orchestráciou koordinovať a zabezpečovať komunikáciu medzi agentmi
- Nasadzovať produkčne pripravené riešenia AI s monitorovaním
- Pochopiť špecializáciu agentov a vzory pracovných postupov
- Integrovať mikroslužby v kontajneroch ako súčasť riešení s viacerými agentmi

#### Kľúčové koncepty, ktoré si treba osvojiť
- Vzory architektúr s viacerými agentmi a princípy návrhu
- Komunikačné protokoly agentov a tok údajov
- Vyvažovanie záťaže a stratégie škálovania agentov AI
- Monitorovanie produkčných systémov s viacerými agentmi
- Komunikácia medzi službami v prostrediach s kontajnermi

#### Praktické cvičenia
1. **Kontrola maloobchodnej architektúry**: Analyzujte maloobchodný návrh a určte, ktoré komponenty aplikácie treba implementovať pred nasadením
2. **Prispôsobenie agentov**: Upravte správanie agentov Customer a Inventory
3. **Škálovanie architektúry**: Implementujte vyvažovanie záťaže a automatické škálovanie
4. **Monitorovanie produkčného prostredia**: Nastavte komplexné monitorovanie a upozornenia
5. **Integrácia mikroslužieb**: Rozšírte príklad [Architektúra mikroslužieb](../../../examples/container-app/microservices) o podporu pracovných postupov založených na agentoch

#### Otázky na hodnotenie
- Ako navrhnete efektívne vzory komunikácie medzi viacerými agentmi?
- Aké sú kľúčové aspekty škálovania úloh agentov AI?
- Ako monitorujete a ladíte systémy AI s viacerými agentmi?
- Ktoré produkčné vzory zaručujú spoľahlivosť agentov AI?

---

### Kapitola 6: Overenie a plánovanie pred nasadením (8. týždeň)
**Trvanie**: 1 hodina | **Náročnosť**: ⭐⭐

#### Vzdelávacie ciele
- Vykonávať komplexné plánovanie kapacity a overovanie prostriedkov
- Vyberať optimálne SKU Azure s ohľadom na nákladovú efektívnosť
- Implementovať automatizované kontroly pred nasadením a overovanie
- Plánovať nasadenia pomocou stratégií optimalizácie nákladov

#### Kľúčové koncepty, ktoré si treba osvojiť
- Kvóty prostriedkov Azure a obmedzenia kapacity
- Kritériá výberu SKU a optimalizácia nákladov
- Automatizované overovacie skripty a testovanie
- Plánovanie nasadenia a posudzovanie rizík

#### Praktické cvičenia
1. **Analýza kapacity**: Analyzujte požiadavky svojich aplikácií na prostriedky
2. **Optimalizácia SKU**: Porovnajte a vyberte nákladovo efektívne úrovne služieb
3. **Automatizácia overovania**: Implementujte skripty na kontroly pred nasadením
4. **Plánovanie nákladov**: Vytvorte odhady nákladov a rozpočty nasadenia

#### Otázky na hodnotenie
- Ako pred nasadením overíte kapacitu Azure?
- Ktoré faktory ovplyvňujú výber SKU?
- Ako automatizujete overovanie pred nasadením?
- Ktoré stratégie pomáhajú optimalizovať náklady na nasadenie?

---

### Kapitola 7: Riešenie problémov a ladenie (9. týždeň)
**Trvanie**: 1 – 1,5 hodiny | **Náročnosť**: ⭐⭐

#### Vzdelávacie ciele
- Rozvíjať systematické postupy ladenia nasadení AZD
- Riešiť bežné problémy s nasadzovaním a konfiguráciou
- Ladiť špecifické problémy AI a problémy s výkonom
- Implementovať monitorovanie a upozorňovanie na proaktívne odhaľovanie problémov

#### Kľúčové koncepty, ktoré si treba osvojiť
- Diagnostické techniky a stratégie zaznamenávania
- Bežné vzory zlyhaní a ich riešenia
- Monitorovanie a optimalizácia výkonu
- Postupy reakcie na incidenty a obnovy

#### Praktické cvičenia
1. **Diagnostické zručnosti**: Precvičte si prácu s nasadeniami, v ktorých sú zámerne vytvorené chyby
2. **Analýza denníkov**: Efektívne používajte Azure Monitor a Application Insights
3. **Ladenie výkonu**: Optimalizujte pomaly pracujúce aplikácie
4. **Postupy obnovy**: Implementujte zálohovanie a obnovu po havárii

#### Otázky na hodnotenie
- Ktoré zlyhania nasadenia AZD sú najbežnejšie?
- Ako ladíte problémy s overovaním a povoleniami?
- Ktoré stratégie monitorovania pomáhajú predchádzať problémom v produkčnom prostredí?
- Ako optimalizujete výkon aplikácií v Azure?

---

### Kapitola 8: Produkčné a podnikové vzory (10. – 11. týždeň)
**Trvanie**: 2 – 3 hodiny | **Náročnosť**: ⭐⭐⭐⭐

#### Vzdelávacie ciele
- Implementovať stratégie nasadzovania na podnikovej úrovni
- Navrhovať vzory zabezpečenia a rámce súladu
- Zaviesť monitorovanie, správu a riadenie nákladov
- Vytvárať škálovateľné kanály CI/CD integrované s AZD
- Uplatňovať osvedčené postupy pri nasadzovaní kontajnerových aplikácií v produkčnom prostredí (zabezpečenie, monitorovanie, náklady, CI/CD)

#### Kľúčové koncepty, ktoré si treba osvojiť
- Požiadavky na podnikové zabezpečenie a súlad
- Rámce riadenia a implementácia politík
- Pokročilé monitorovanie a správa nákladov
- Integrácia CI/CD a automatizované kanály nasadzovania
- Stratégie nasadzovania blue-green a canary pre úlohy v kontajneroch

#### Praktické cvičenia
1. **Podnikové zabezpečenie**: Implementujte komplexné vzory zabezpečenia
2. **Rámec riadenia**: Nastavte Azure Policy a správu prostriedkov
3. **Pokročilé monitorovanie**: Vytvorte tabule a automatizované upozorňovanie
4. **Integrácia CI/CD**: Zostavte automatizované kanály nasadzovania
5. **Kontajnerové aplikácie v produkčnom prostredí**: Uplatnite zabezpečenie, monitorovanie a optimalizáciu nákladov na príklad [Architektúra mikroslužieb](../../../examples/container-app/microservices)

#### Otázky na hodnotenie
- Ako implementujete podnikové zabezpečenie v nasadeniach AZD?
- Ktoré vzory riadenia zabezpečujú súlad a kontrolu nákladov?
- Ako navrhnete škálovateľné monitorovanie produkčných systémov?
- Ktoré vzory CI/CD najlepšie fungujú s pracovnými postupmi AZD?

#### Vzdelávacie ciele
- Pochopiť základy Azure Developer CLI a jeho kľúčové koncepty
- Úspešne nainštalovať a nakonfigurovať azd vo svojom vývojovom prostredí
- Dokončiť svoje prvé nasadenie pomocou existujúcej šablóny
- Zorientovať sa v štruktúre projektu azd a pochopiť jeho kľúčové komponenty

#### Kľúčové koncepty, ktoré si treba osvojiť
- Šablóny, prostredia a služby
- Štruktúra konfigurácie azure.yaml
- Základné príkazy azd (init, up, down, deploy)
- Princípy infraštruktúry ako kódu
- Overovanie a autorizácia v Azure

#### Praktické cvičenia

**Cvičenie 1.1: Inštalácia a nastavenie**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Cvičenie 1.2: Prvé nasadenie**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**Cvičenie 1.3: Analýza štruktúry projektu**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Otázky na sebahodnotenie
1. Aké sú tri základné koncepty architektúry azd?
2. Na čo slúži súbor azure.yaml?
3. Ako prostredia pomáhajú spravovať rôzne ciele nasadenia?
4. Ktoré metódy overovania možno používať s azd?
5. Čo sa stane, keď prvýkrát spustíte `azd up`?

---

## Sledovanie pokroku a rámec hodnotenia
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Cvičenie 2.2: Pokročilá konfigurácia**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Cvičenie 2.3: Konfigurácia zabezpečenia**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Otázky na sebahodnotenie
1. Ako azd určuje prioritu premenných prostredia?
2. Čo sú háky nasadzovania a kedy by ste ich mali používať?
3. Ako nakonfigurujete rôzne SKU pre rôzne prostredia?
4. Aké bezpečnostné dôsledky majú rôzne metódy overovania?
5. Ako spravujete tajné údaje a citlivé konfiguračné údaje?

### Modul 3: Nasadzovanie a zriaďovanie prostriedkov (4. týždeň)

#### Vzdelávacie ciele
- Osvojiť si pracovné postupy nasadzovania a osvedčené postupy
- Pochopiť infraštruktúru ako kód pomocou šablón Bicep
- Implementovať zložité architektúry s viacerými službami
- Optimalizovať výkon a spoľahlivosť nasadzovania

#### Kľúčové koncepty, ktoré si treba osvojiť
- Štruktúra šablón Bicep a moduly
- Závislosti a poradie prostriedkov
- Stratégie nasadzovania (blue-green, priebežné aktualizácie)
- Nasadzovanie do viacerých oblastí
- Migrácie databáz a správa údajov

#### Praktické cvičenia

**Cvičenie 3.1: Vlastná infraštruktúra**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Cvičenie 3.2: Aplikácia s viacerými službami**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Cvičenie 3.3: Integrácia databázy**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Otázky na sebahodnotenie
1. Aké výhody má používanie Bicep v porovnaní so šablónami ARM?
2. Ako riešite migrácie databázy pri nasadzovaní pomocou azd?
3. Aké stratégie umožňujú nasadenie bez výpadku?
4. Ako spravujete závislosti medzi službami?
5. Čo treba zvážiť pri nasadzovaní vo viacerých oblastiach?

### Modul 4: Overenie pred nasadením (5. týždeň)

#### Ciele vzdelávania
- Implementovať komplexné kontroly pred nasadením
- Osvojiť si plánovanie kapacity a overovanie zdrojov
- Porozumieť výberu SKU a optimalizácii nákladov
- Vytvárať automatizované overovacie kanály

#### Kľúčové pojmy na osvojenie
- Kvóty a limity zdrojov Azure
- Kritériá výberu SKU a vplyv na náklady
- Automatizované overovacie skripty a nástroje
- Metodiky plánovania kapacity
- Testovanie výkonu a optimalizácia

#### Praktické cvičenia

**Cvičenie 4.1: Plánovanie kapacity**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Cvičenie 4.2: Kontrola pred spustením**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Cvičenie 4.3: Optimalizácia SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Otázky na sebahodnotenie
1. Aké faktory by mali ovplyvňovať rozhodnutia o výbere SKU?
2. Ako pred nasadením overíte dostupnosť zdrojov Azure?
3. Aké sú kľúčové súčasti systému kontrol pred spustením?
4. Ako odhadujete a kontrolujete náklady na nasadenie?
5. Aké monitorovanie je nevyhnutné pri plánovaní kapacity?

### Modul 5: Riešenie problémov a ladenie (6. týždeň)

#### Ciele vzdelávania
- Osvojiť si systematické metodiky riešenia problémov
- Získať odborné znalosti v ladení zložitých problémov s nasadením
- Implementovať komplexné monitorovanie a upozorňovanie
- Vytvoriť postupy reakcie na incidenty a obnovy

#### Kľúčové pojmy na osvojenie
- Bežné vzorce zlyhania nasadenia
- Techniky analýzy a korelácie protokolov
- Monitorovanie výkonu a optimalizácia
- Detekcia bezpečnostných incidentov a reakcia na ne
- Obnova po havárii a kontinuita podnikania

#### Praktické cvičenia

**Cvičenie 5.1: Scenáre riešenia problémov**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Cvičenie 5.2: Implementácia monitorovania**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Cvičenie 5.3: Reakcia na incident**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Otázky na sebahodnotenie
1. Aký je systematický postup pri riešení problémov s nasadeniami azd?
2. Ako korelujete protokoly naprieč viacerými službami a zdrojmi?
3. Ktoré metriky monitorovania sú najdôležitejšie na včasné odhalenie problémov?
4. Ako implementujete účinné postupy obnovy po havárii?
5. Aké sú kľúčové súčasti plánu reakcie na incidenty?

### Modul 6: Pokročilé témy a osvedčené postupy (7. – 8. týždeň)

#### Ciele vzdelávania
- Implementovať vzory nasadzovania na podnikovej úrovni
- Osvojiť si integráciu CI/CD a automatizáciu
- Vyvíjať vlastné šablóny a prispievať komunite
- Porozumieť pokročilým požiadavkám na zabezpečenie a súlad

#### Kľúčové pojmy na osvojenie
- Vzory integrácie kanálov CI/CD
- Vývoj a distribúcia vlastných šablón
- Podniková správa a súlad
- Pokročilé konfigurácie siete a zabezpečenia
- Optimalizácia výkonu a správa nákladov

#### Praktické cvičenia

**Cvičenie 6.1: Integrácia CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Cvičenie 6.2: Vývoj vlastnej šablóny**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Cvičenie 6.3: Podniková implementácia**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Otázky na sebahodnotenie
1. Ako integrujete azd do existujúcich pracovných postupov CI/CD?
2. Aké sú kľúčové aspekty vývoja vlastných šablón?
3. Ako implementujete správu a súlad pri nasadzovaní azd?
4. Aké sú osvedčené postupy pri nasadzovaní v podnikovom rozsahu?
5. Ako môžete účinne prispievať komunite azd?

## Praktické projekty

### Projekt 1: Osobná webová stránka portfólia
**Zložitosť**: Začiatočník  
**Trvanie**: 1 – 2 týždne

Vytvorte a nasaďte osobnú webovú stránku portfólia pomocou:
- Hostovania statickej webovej stránky v Azure Storage
- Konfigurácie vlastnej domény
- Integrácie CDN na zabezpečenie globálneho výkonu
- Automatizovaného kanála nasadzovania

**Výstupy**:
- Funkčná webová stránka nasadená v Azure
- Vlastná šablóna azd na nasadzovanie portfólií
- Dokumentácia procesu nasadzovania
- Analýza nákladov a odporúčania na optimalizáciu

### Projekt 2: Aplikácia na správu úloh
**Zložitosť**: Stredne pokročilý  
**Trvanie**: 2 – 3 týždne

Vytvorte komplexnú aplikáciu na správu úloh s týmito prvkami:
- Frontend React nasadený do App Service
- Backendové rozhranie API v Node.js s overovaním
- Databáza PostgreSQL s migráciami
- Monitorovanie pomocou Application Insights

**Výstupy**:
- Kompletná aplikácia s overovaním používateľov
- Schéma databázy a skripty migrácie
- Informačné panely monitorovania a pravidlá upozorňovania
- Konfigurácia nasadzovania vo viacerých prostrediach

### Projekt 3: Platforma elektronického obchodu založená na mikroslužbách
**Zložitosť**: Pokročilý  
**Trvanie**: 4 – 6 týždňov

Navrhnite a implementujte platformu elektronického obchodu založenú na mikroslužbách:
- Viaceré služby API (katalóg, objednávky, platby, používatelia)
- Integrácia frontu správ pomocou Service Bus
- Vyrovnávacia pamäť Redis na optimalizáciu výkonu
- Komplexné zaznamenávanie a monitorovanie

**Referenčný príklad**: Pozrite si [Architektúru mikroslužieb](../../../examples/container-app/microservices), kde nájdete vzorovú aplikáciu s dvoma službami na učenie a príručku k nasadeniu. Fronty, trvalé ukladanie, overovanie, spracovanie platieb a zabezpečenie pripravenosti na produkciu sú samostatné projektové úlohy.

**Výstupy**:
- Kompletná architektúra mikroslužieb
- Vzory komunikácie medzi službami
- Testovanie výkonu a optimalizácia
- Implementácia zabezpečenia pripravená na produkčné nasadenie

## Hodnotenie a certifikácia

### Overenie znalostí

Po dokončení každého modulu absolvujte tieto hodnotenia:

**Hodnotenie modulu 1**: Základné pojmy a inštalácia
- Otázky s výberom odpovede o základných pojmoch
- Praktické úlohy inštalácie a konfigurácie
- Jednoduché cvičenie nasadzovania

**Hodnotenie modulu 2**: Konfigurácia a prostredia
- Scenáre správy prostredí
- Cvičenia na riešenie problémov s konfiguráciou
- Implementácia konfigurácie zabezpečenia

**Hodnotenie modulu 3**: Nasadzovanie a zriaďovanie
- Výzvy v oblasti návrhu infraštruktúry
- Scenáre nasadzovania viacerých služieb
- Cvičenia na optimalizáciu výkonu

**Hodnotenie modulu 4**: Overenie pred nasadením
- Prípadové štúdie plánovania kapacity
- Scenáre optimalizácie nákladov
- Implementácia overovacieho kanála

**Hodnotenie modulu 5**: Riešenie problémov a ladenie
- Cvičenia na diagnostiku problémov
- Úlohy implementácie monitorovania
- Simulácie reakcie na incidenty

**Hodnotenie modulu 6**: Pokročilé témy
- Návrh kanála CI/CD
- Vývoj vlastnej šablóny
- Scenáre podnikovej architektúry

### Záverečný projekt

Navrhnite a implementujte kompletné riešenie, ktoré preukáže zvládnutie všetkých pojmov:

**Požiadavky**:
- Viacvrstvová architektúra aplikácie
- Viaceré prostredia nasadzovania
- Komplexné monitorovanie a upozorňovanie
- Implementácia zabezpečenia a súladu
- Optimalizácia nákladov a ladenie výkonu
- Kompletná dokumentácia a prevádzkové príručky

**Kritériá hodnotenia**:
- Kvalita technickej implementácie
- Úplnosť dokumentácie
- Dodržiavanie zabezpečenia a osvedčených postupov
- Optimalizácia výkonu a nákladov
- Účinnosť riešenia problémov a monitorovania

## Učebné zdroje a referencie

### Oficiálna dokumentácia
- [Dokumentácia Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentácia Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Zdroje komunity
- [Galéria šablón AZD](https://azure.github.io/awesome-azd/)
- [Organizácia Azure-Samples na GitHube](https://github.com/Azure-Samples)
- [Repozitár Azure Developer CLI na GitHube](https://github.com/Azure/azure-dev)

### Cvičné prostredia
- [Bezplatný účet Azure](https://azure.microsoft.com/free/)
- [Bezplatná úroveň Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ďalšie nástroje
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Balík rozšírení Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Odporúčania k harmonogramu štúdia

### Štúdium na plný úväzok (8 týždňov)
- **1. – 2. týždeň**: Moduly 1 – 2 (Začíname, Konfigurácia)
- **3. – 4. týždeň**: Moduly 3 – 4 (Nasadzovanie, Príprava pred nasadením)
- **5. – 6. týždeň**: Moduly 5 – 6 (Riešenie problémov, Pokročilé témy)
- **7. – 8. týždeň**: Praktické projekty a záverečné hodnotenie

### Štúdium na čiastočný úväzok (16 týždňov)
- **1. – 4. týždeň**: Modul 1 (Začíname)
- **5. – 7. týždeň**: Modul 2 (Konfigurácia a prostredia)
- **8. – 10. týždeň**: Modul 3 (Nasadzovanie a zriaďovanie)
- **11. – 12. týždeň**: Modul 4 (Overenie pred nasadením)
- **13. – 14. týždeň**: Modul 5 (Riešenie problémov a ladenie)
- **15. – 16. týždeň**: Modul 6 (Pokročilé témy a hodnotenie)

---

## Sledovanie pokroku a rámec hodnotenia

### Kontrolný zoznam na dokončenie kapitol

Sledujte svoj pokrok v jednotlivých kapitolách pomocou týchto merateľných výsledkov:

#### 📚 Kapitola 1: Základy a rýchly štart
- [ ] **Inštalácia dokončená**: AZD je nainštalované a overené na vašej platforme
- [ ] **Prvé nasadenie**: Šablóna todo-nodejs-mongo bola úspešne nasadená
- [ ] **Nastavenie prostredia**: Nakonfigurovali ste prvé premenné prostredia
- [ ] **Prehliadanie zdrojov**: Preskúmali ste nasadené zdroje na portáli Azure
- [ ] **Ovládanie príkazov**: Ovládate základné príkazy AZD

#### 🤖 Kapitola 2: Vývoj s dôrazom na AI  
- [ ] **Nasadenie šablóny AI**: Úspešne ste nasadili azure-search-openai-demo
- [ ] **Implementácia RAG**: Nakonfigurovali ste indexovanie a načítavanie dokumentov
- [ ] **Konfigurácia modelov**: Nastavili ste viacero modelov AI na rôzne účely
- [ ] **Monitorovanie AI**: Implementovali ste Application Insights pre úlohy AI
- [ ] **Optimalizácia výkonu**: Vyladili ste výkon aplikácie AI

#### ⚙️ Kapitola 3: Konfigurácia a overovanie
- [ ] **Nastavenie viacerých prostredí**: Nakonfigurovali ste prostredia dev, staging a prod
- [ ] **Implementácia zabezpečenia**: Nastavili ste overovanie pomocou spravovanej identity
- [ ] **Správa tajných údajov**: Integrovali ste Azure Key Vault na ochranu citlivých údajov
- [ ] **Správa parametrov**: Vytvorili ste konfigurácie špecifické pre jednotlivé prostredia
- [ ] **Zvládnutie overovania**: Implementovali ste bezpečné vzory riadenia prístupu

#### 🏗️ Kapitola 4: Infraštruktúra ako kód a nasadzovanie
- [ ] **Vytvorenie vlastnej šablóny**: Vytvorili ste šablónu aplikácie s viacerými službami
- [ ] **Zvládnutie Bicep**: Vytvorili ste modulárne, opakovane použiteľné komponenty infraštruktúry
- [ ] **Automatizácia nasadzovania**: Implementovali ste háky pred nasadením a po ňom
- [ ] **Návrh architektúry**: Nasadili ste zložitú architektúru mikroslužieb
- [ ] **Optimalizácia šablón**: Optimalizovali ste šablóny z hľadiska výkonu a nákladov

#### 🎯 Kapitola 5: Riešenia AI s viacerými agentmi
- [ ] **Kontrola maloobchodnej architektúry**: Identifikovali ste chýbajúce komponenty aplikácie a naplánovali ich implementáciu a overenie
- [ ] **Prispôsobenie agentov**: Upravili ste správanie agentov Customer a Inventory
- [ ] **Škálovanie architektúry**: Implementovali ste vyvažovanie záťaže a automatické škálovanie
- [ ] **Monitorovanie produkcie**: Nastavili ste komplexné monitorovanie a upozorňovanie
- [ ] **Ladenie výkonu**: Optimalizovali ste výkon systému s viacerými agentmi

#### 🔍 Kapitola 6: Overenie a plánovanie pred nasadením
- [ ] **Analýza kapacity**: Analyzovali ste požiadavky aplikácií na zdroje
- [ ] **Optimalizácia SKU**: Vybrali ste cenovo výhodné úrovne služieb
- [ ] **Automatizácia overovania**: Implementovali ste skripty kontrol pred nasadením
- [ ] **Plánovanie nákladov**: Vytvorili ste odhady nákladov a rozpočty na nasadenie
- [ ] **Hodnotenie rizík**: Identifikovali ste a zmiernili riziká nasadenia

#### 🚨 Kapitola 7: Riešenie problémov a ladenie
- [ ] **Diagnostické zručnosti**: Úspešne ste ladili zámerne pokazené nasadenia
- [ ] **Analýza protokolov**: Efektívne ste používali Azure Monitor a Application Insights
- [ ] **Ladenie výkonu**: Optimalizovali ste aplikácie s nízkym výkonom
- [ ] **Postupy obnovy**: Implementovali ste zálohovanie a obnovu po havárii
- [ ] **Nastavenie monitorovania**: Vytvorili ste proaktívne monitorovanie a upozorňovanie

#### 🏢 Kapitola 8: Produkčné a podnikové vzory
- [ ] **Podnikové zabezpečenie**: Implementovali ste komplexné vzory zabezpečenia
- [ ] **Rámec správy**: Nastavili ste Azure Policy a správu zdrojov
- [ ] **Pokročilé monitorovanie**: Vytvorili ste informačné panely a automatizované upozorňovanie
- [ ] **Integrácia CI/CD**: Vytvorili ste automatizované kanály nasadzovania
- [ ] **Implementácia súladu**: Splnili ste požiadavky na podnikový súlad

### Časový plán vzdelávania a míľniky

#### 1. – 2. týždeň: Budovanie základov
- **Míľnik**: Nasadiť prvú aplikáciu AI pomocou AZD
- **Overenie**: Funkčná aplikácia dostupná cez verejnú URL
- **Zručnosti**: Základné pracovné postupy AZD a integrácia služieb AI

#### 3. – 4. týždeň: Zvládnutie konfigurácie
- **Míľnik**: Nasadenie vo viacerých prostrediach so zabezpečeným overovaním
- **Overenie**: Rovnaká aplikácia nasadená do prostredí dev/staging/prod
- **Zručnosti**: Správa prostredí a implementácia zabezpečenia

#### 5. – 6. týždeň: Odbornosť v oblasti infraštruktúry
- **Míľnik**: Vlastná šablóna pre zložitú aplikáciu s viacerými službami
- **Overenie**: Opakovane použiteľnú šablónu nasadil ďalší člen tímu
- **Zručnosti**: Zvládnutie Bicep a automatizácia infraštruktúry

#### 7. – 8. týždeň: Pokročilá implementácia AI
- **Míľnik**: Produkčne pripravené riešenie AI s viacerými agentmi
- **Overenie**: Systém zvláda záťaž z reálneho sveta a je monitorovaný
- **Zručnosti**: Orchestrácia viacerých agentov a optimalizácia výkonu

#### 9. – 10. týždeň: Pripravenosť na produkčné nasadenie
- **Míľnik**: Nasadenie na podnikovej úrovni s úplným súladom
- **Overenie**: Úspešne prejde kontrolou zabezpečenia a auditom optimalizácie nákladov
- **Zručnosti**: Správa, monitorovanie a integrácia CI/CD

### Hodnotenie a certifikácia

#### Metódy overovania znalostí
1. **Praktické nasadenia**: Funkčné aplikácie pre každú kapitolu
2. **Kontroly kódu**: Posúdenie kvality šablón a konfigurácie
3. **Riešenie problémov**: Scenáre riešenia problémov a ich riešenia
4. **Vzájomné učenie**: Vysvetľovanie konceptov ostatným študentom
5. **Príspevky komunite**: Zdieľanie šablón alebo vylepšení

#### Výsledky profesijného rozvoja
- **Projekty do portfólia**: Nasadenia na účely učenia a cvičenia z oblasti architektúry; pripravenosť na produkčné prostredie si vyžaduje samostatnú implementáciu a kontrolu
- **Technické zručnosti**: Odborné znalosti Azure Developer CLI (AZD) a nasadzovania AI podľa priemyselných štandardov
- **Schopnosti riešiť problémy**: Samostatné riešenie problémov a optimalizácia
- **Uznanie komunitou**: Aktívna účasť v komunite vývojárov Azure
- **Kariérny rast**: Zručnosti priamo využiteľné v pracovných pozíciách zameraných na cloud a AI

#### Ukazovatele úspechu
- **Úspešnosť nasadení**: >95 % úspešných nasadení
- **Čas riešenia problémov**: <30 minút pri bežných problémoch
- **Optimalizácia výkonu**: Preukázateľné zlepšenia nákladov a výkonu
- **Kontrola zabezpečenia**: Zdokumentujte kontrolné opatrenia a zostávajúce nedostatky vzhľadom na požiadavky vašej organizácie; absolvovanie kurzu nepotvrdzuje súlad s požiadavkami
- **Odovzdávanie znalostí**: Schopnosť mentorovať ostatných vývojárov

### Neustále vzdelávanie a zapájanie sa do komunity

#### Majte aktuálne informácie
- **Aktualizácie Azure**: Sledujte poznámky k vydaniam Azure Developer CLI
- **Podujatia komunity**: Zúčastňujte sa podujatí pre vývojárov Azure a AI
- **Dokumentácia**: Prispievajte do komunitnej dokumentácie a príkladov
- **Spätná väzba**: Poskytujte spätnú väzbu k obsahu kurzu a službám Azure

#### Kariérny rozvoj
- **Profesijná sieť**: Nadväzujte kontakty s odborníkmi na Azure a AI
- **Príležitosti na vystúpenia**: Prezentujte svoje poznatky na konferenciách alebo stretnutiach
- **Príspevky do open source**: Prispievajte do šablón a nástrojov AZD
- **Mentorstvo**: Pomáhajte ostatným vývojárom na ich ceste za poznávaním AZD

---

**Navigácia v kapitolách:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../README.md)
- **📖 Začnite sa učiť**: [Kapitola 1: Základy a rýchly štart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledovanie pokroku**: Sledujte svoj pokrok v komplexnom vzdelávacom systéme s 8 kapitolami
- **🤝 Komunita**: [Azure Discord](https://discord.gg/microsoft-azure) na podporu a diskusiu

**Sledovanie pokroku v štúdiu**: Pomocou tejto štruktúrovanej príručky si postupným a praktickým učením osvojte Azure Developer CLI a dosiahnite merateľné výsledky a prínosy pre profesijný rozvoj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->