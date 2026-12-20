# Študijná príručka – komplexné vzdelávacie ciele

**Navigácia vzdelávacou cestou**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../README.md)
- **📖 Začať sa učiť**: [Kapitola 1: Základy a rýchly začiatok](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledovanie pokroku**: [Dokončenie kurzu](../README.md#-course-completion--certification)

## Úvod

Táto komplexná študijná príručka poskytuje štruktúrované vzdelávacie ciele, kľúčové koncepty, praktické cvičenia a materiály na hodnotenie, ktoré vám pomôžu zvládnuť Azure Developer CLI (azd). Pomocou tejto príručky sledujte svoj pokrok a overte si, že ste prebrali všetky dôležité témy.

## Ciele vzdelávania

Po dokončení tejto študijnej príručky budete:
- Ovládať všetky základné aj pokročilé koncepty Azure Developer CLI
- Mať praktické zručnosti pri nasadzovaní a správe aplikácií Azure
- Istí pri riešení problémov a optimalizácii nasadení
- Rozumieť postupom nasadzovania pripraveným na produkčné prostredie a bezpečnostným aspektom

## Výsledky vzdelávania

Po dokončení všetkých častí tejto študijnej príručky budete vedieť:
- Navrhovať, nasadzovať a spravovať kompletné architektúry aplikácií pomocou azd
- Implementovať komplexné stratégie monitorovania, zabezpečenia a optimalizácie nákladov
- Samostatne riešiť zložité problémy s nasadením
- Vytvárať vlastné šablóny a prispievať do komunity azd

## Vzdelávacia štruktúra s 8 kapitolami

Použite [záznam overenia vzorky s dátumom](../examples/VALIDATION.md) spolu s
touto príručkou. Jeho decembrová základná verzia je **azd 1.40.2**; zatiaľ čo minimálna verzia balíka Foundry
**1.37.0** neznamená tvrdenie, že ide o najnovšiu verziu. Smoke test je jednoduchá kontrola
skutočne spustenej služby, napríklad jej odpovede na kontrolu stavu. Úspešné zostavenie
samo osebe nedokazuje, že sa služba nasadí alebo funguje.

Začnite s [vzdelávacou cestou lokálnej aplikácie](../examples/README.md#recommended-learning-path).
Používajte generované vstupy a overovanie pomocou identity Microsoft Entra, nie uložené kľúče API
ani skutočné údaje zákazníkov. Maloobchodná kostra aplikácie a externé projekty majú
samostatné obmedzenia týkajúce sa implementácie, siete balíkov a nasadzovania; použite ich
zaznamenané dôkazy na výber cvičenia namiesto predpokladu, že každý príklad je
pripravený na spustenie bez úprav.

### Kapitola 1: Základy a rýchly začiatok (1. týždeň)
**Trvanie**: 75 – 120 minút vrátane prvého nasadenia | **Náročnosť**: ⭐

#### Ciele vzdelávania
- Porozumieť základným konceptom a terminológii Azure Developer CLI
- Úspešne nainštalovať a nakonfigurovať AZD na svojej vývojovej platforme
- Nasadiť svoju prvú aplikáciu pomocou existujúcej šablóny
- Efektívne sa orientovať v rozhraní príkazového riadka AZD

#### Kľúčové koncepty, ktoré si treba osvojiť
- Štruktúra a komponenty projektu AZD (azure.yaml, infra/, src/)
- Pracovné postupy nasadzovania založené na šablónach
- Základy konfigurácie prostredia
- Správa skupín prostriedkov a predplatných

#### Praktické cvičenia
1. **Overenie inštalácie**: Nainštalujte AZD a overte ho pomocou `azd version`
2. **Prvé nasadenie**: Nasaďte [lokálne rozhranie API Flask](../../../examples/container-app/simple-flask-api) a overte jeho stav a odpovede CRUD; nezačínajte archivovanými šablónami todo
3. **Nastavenie prostredia**: Nakonfigurujte prvé premenné prostredia
4. **Preskúmanie prostriedkov**: Prejdite si nasadené prostriedky na portáli Azure
5. **Vývojové prostredie**: Skontrolujte `azd version` v [vývojovom kontajneri](../docs/chapter-01-foundation/dev-containers.md); rozlišujte medzi úspešným zostavením obrazu, nastavením po vytvorení a interaktívnym spustením
6. **Overenie vyčistenia**: Skontrolujte `azd down` pre vybraté prostredie a potvrďte, že jeho prostriedky zmizli; opätovne používané projekty automaticky nevyprázdňujte ani neodstraňujte

#### Otázky na overenie vedomostí
- Aké sú základné komponenty projektu AZD?
- Ako inicializujete nový projekt zo šablóny?
- Aký je rozdiel medzi `azd up` a `azd deploy`?
- Ako spravujete viacero prostredí pomocou AZD?

---

### Kapitola 2: Vývoj s dôrazom na AI (2. týždeň)
**Trvanie**: 4 – 5 hodín vrátane workshopu | **Náročnosť**: ⭐⭐

#### Ciele vzdelávania
- Integrovať služby Microsoft Foundry do pracovných postupov AZD
- Používať všeobecne dostupný `microsoft.foundry` balík s AZD 1.37.0+ na vývoj hosťovaných agentov
- Nasadzovať a konfigurovať aplikácie s podporou AI
- Porozumieť implementačným vzorom RAG (generovania s rozšíreným vyhľadávaním) získaných informácií
- Spravovať nasadenia modelov AI a ich škálovanie

#### Kľúčové koncepty, ktoré si treba osvojiť
- Integrácia služby Microsoft Foundry Models a správa rozhraní API
- Konfigurácia AI Search a vektorové indexovanie
- Stratégie nasadzovania modelov a plánovanie kapacity
- Monitorovanie aplikácií AI a optimalizácia výkonu
- Local Agent Inspector oproti cloudovým trasám, nasadzovanie zdrojového kódu a uchovávanie hodnotiacich podkladov v systéme správy verzií

#### Praktické cvičenia
1. **Chat bez hesla**: Postupujte podľa pokynov pre [lokálne rozhranie príkazového riadka chatu](../../../examples/azure-openai-chat) na vytvorenie vyhradených prostriedkov a overenie syntetickej odpovede a histórie konverzácie
2. **Voliteľný projekt RAG**: Pred indexovaním generovaných dokumentov si prečítajte [plán nasadenia Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ; zostavenie obrazu jeho backendu nepotvrdzuje funkčnosť celej aplikácie
3. **Konfigurácia modelov**: Nastavte viacero modelov AI na rôzne účely
4. **Monitorovanie AI**: Implementujte Application Insights pre úlohy AI
5. **Hosťovaný agent vo všeobecnej dostupnosti**: Postupujte podľa pokynov pre [hosťovaného agenta](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); porovnajte lokálne a cloudové odpovede, prezrite si výsledok hodnotenia a overte, kto zodpovedá za vyčistenie

#### Otázky na overenie vedomostí
- Ako nakonfigurujete služby Microsoft Foundry Models v šablóne AZD?
- Aké sú kľúčové komponenty architektúry RAG?
- Ako spravujete kapacitu a škálovanie modelov AI?
- Ktoré metriky monitorovania sú dôležité pre aplikácie AI?
- Ktoré rozšírenia sú súčasťou `microsoft.foundry`, a prečo sa hodnotiace nástroje inštalujú samostatne?
- Prečo sa za lokálne testy agentov stále účtujú poplatky za modely Azure?
- Čo po sebe zanechá `azd down` pri opätovnom použití existujúceho projektu Foundry?
- Prečo funkčné lokálne rozhranie príkazového riadka chatu nedokazuje, že bola nasadená aplikácia hosťovaného agenta alebo RAG?

---

### Kapitola 3: Konfigurácia a overovanie (3. týždeň)
**Trvanie**: 90 – 150 minút vrátane praktického integračného cvičenia | **Náročnosť**: ⭐⭐

#### Ciele vzdelávania
- Osvojiť si stratégie konfigurácie a správy prostredí
- Implementovať bezpečné vzory overovania a spravovanú identitu
- Usporiadať prostriedky pomocou vhodných konvencií pomenúvania
- Konfigurovať nasadenia do viacerých prostredí (dev, staging, prod)

#### Kľúčové koncepty, ktoré si treba osvojiť
- Hierarchia prostredí a priorita konfigurácie
- Spravovaná identita a overovanie pomocou hlavného názvu služby
- Integrácia Key Vault na správu tajných údajov
- Správa parametrov špecifických pre jednotlivé prostredia

#### Praktické cvičenia
1. **Nastavenie viacerých prostredí**: Nakonfigurujte prostredia dev, staging a prod
2. **Konfigurácia zabezpečenia**: Implementujte overovanie pomocou spravovanej identity
3. **Správa tajných údajov**: Integrujte Azure Key Vault na ochranu citlivých údajov
4. **Správa parametrov**: Vytvorte konfigurácie špecifické pre jednotlivé prostredia

#### Otázky na overenie vedomostí
- Ako nakonfigurujete rôzne prostredia pomocou AZD?
- Aké výhody má spravovaná identita oproti hlavným názvom služieb?
- Ako bezpečne spravujete tajné údaje aplikácie?
- Aká je hierarchia konfigurácie v AZD?

---

### Kapitola 4: Infraštruktúra ako kód a nasadzovanie (4. – 5. týždeň)
**Trvanie**: 2 – 3 hodiny čítania; vyhraďte si čas navyše na nasadenie | **Náročnosť**: ⭐⭐⭐

#### Ciele vzdelávania
- Vytvárať a prispôsobovať šablóny infraštruktúry Bicep
- Implementovať pokročilé vzory a pracovné postupy nasadzovania
- Porozumieť stratégiám zriaďovania prostriedkov
- Navrhovať škálovateľné architektúry s viacerými službami

- Nasadzovať kontajnerizované aplikácie pomocou Azure Container Apps a AZD


#### Kľúčové koncepty, ktoré si treba osvojiť
- Štruktúra šablón Bicep a osvedčené postupy
- Závislosti prostriedkov a poradie nasadzovania
- Súbory parametrov a modularita šablón
- Vlastné háky a automatizácia nasadzovania
- Vzory nasadzovania kontajnerových aplikácií (rýchly začiatok, produkčné prostredie, mikroslužby)

#### Praktické cvičenia
1. **Vytvorenie vlastnej šablóny**: Vytvorte šablónu aplikácie s viacerými službami
2. **Pokročilé zvládnutie Bicep**: Vytvorte modulárne a opakovane použiteľné komponenty infraštruktúry
3. **Automatizácia nasadzovania**: Implementujte háky pred/a po nasadení
4. **Návrh architektúry**: Nasaďte komplexnú architektúru mikroslužieb
5. **Nasadenie kontajnerovej aplikácie**: Nasaďte [jednoduché rozhranie API Flask](../../../examples/container-app/simple-flask-api) a [príklady architektúry mikroslužieb](../../../examples/container-app/microservices) pomocou AZD

#### Otázky na overenie vedomostí
- Ako vytvárate vlastné šablóny Bicep pre AZD?
- Aké sú osvedčené postupy pri organizovaní kódu infraštruktúry?
- Ako riešite závislosti prostriedkov v šablónach?
- Ktoré vzory nasadzovania podporujú aktualizácie bez výpadku?

---

### Kapitola 5: Riešenia s viacerými agentmi AI (6. – 7. týždeň)
**Trvanie**: 2 – 3 hodiny | **Náročnosť**: ⭐⭐⭐⭐

#### Ciele vzdelávania
- Navrhovať a implementovať architektúry AI s viacerými agentmi
- Orchestráciou koordinovať komunikáciu agentov
- Určiť implementačné a monitorovacie úlohy potrebné pred nasadením do produkcie
- Porozumieť špecializácii agentov a vzorom pracovných postupov
- Integrovať kontajnerizované mikroslužby ako súčasť riešení s viacerými agentmi

#### Kľúčové koncepty, ktoré si treba osvojiť
- Vzory architektúry s viacerými agentmi a princípy návrhu
- Komunikačné protokoly agentov a tok údajov
- Vyvažovanie záťaže a stratégie škálovania agentov AI
- Monitorovanie systémov s viacerými agentmi v produkčnom prostredí
- Komunikácia medzi službami v kontajnerizovaných prostrediach

#### Praktické cvičenia
1. **Kontrola maloobchodnej architektúry**: Analyzujte maloobchodný plán a určte, ktoré komponenty aplikácie treba implementovať pred nasadením
2. **Návrh agentov**: Špecifikujte správanie agentov Customer a Inventory ako implementačnú úlohu; maloobchodné kontajnery neobsahujú kód agentov
3. **Škálovanie architektúry**: Navrhnite testy vyvažovania záťaže a prepnutia pri zlyhaní namiesto predpokladu, že sú už pripravené
4. **Monitorovanie produkčného prostredia**: Definujte požiadavky na monitorovanie a upozornenia; samotné zriadenie Application Insights nezabezpečí instrumentáciu aplikácie
5. **Integrácia mikroslužieb**: Rozšírte príklad [architektúry mikroslužieb](../../../examples/container-app/microservices) o podporu pracovných postupov založených na agentoch
6. **Voliteľná kontrola modelu**: Prezrite si maloobchodnú [syntetickú kontrolu odvodzovania](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) po samostatne schválenom zriadení; sú potrebné všetky štyri nasadenia a odvodzovanie modelu nie je komplexným testom agenta

#### Otázky na overenie vedomostí
- Ako navrhujete efektívne vzory komunikácie medzi viacerými agentmi?
- Aké sú hlavné aspekty škálovania úloh agentov AI?
- Ako monitorujete a ladíte systémy AI s viacerými agentmi?
- Ktoré produkčné vzory zaisťujú spoľahlivosť agentov AI?

---

### Kapitola 6: Overenie a plánovanie pred nasadením (8. týždeň)
**Trvanie**: 2 – 4 hodiny čítania; vyhraďte si čas navyše na upravené laboratórne cvičenie | **Náročnosť**: ⭐⭐

#### Ciele vzdelávania
- Vykonávať komplexné plánovanie kapacity a overovanie prostriedkov
- Vyberať optimálne SKU Azure s ohľadom na nákladovú efektívnosť
- Implementovať automatizované kontroly a overovanie pred nasadením
- Plánovať nasadenia so stratégiami optimalizácie nákladov

#### Kľúčové koncepty, ktoré si treba osvojiť
- Kvóty prostriedkov Azure a obmedzenia kapacity
- Kritériá výberu SKU a optimalizácia nákladov
- Automatizované skripty na overovanie a testovanie
- Plánovanie nasadenia a hodnotenie rizík

#### Praktické cvičenia
1. **Analýza kapacity**: Analyzujte požiadavky aplikácií na prostriedky
2. **Optimalizácia SKU**: Porovnajte a vyberte nákladovo efektívne úrovne služieb
3. **Automatizácia overovania**: Implementujte skripty na kontroly pred nasadením
4. **Plánovanie nákladov**: Vytvorte odhady nákladov a rozpočty nasadenia

#### Otázky na overenie vedomostí
- Ako overíte kapacitu Azure pred nasadením?
- Ktoré faktory ovplyvňujú výber SKU?
- Ako automatizujete overovanie pred nasadením?
- Ktoré stratégie pomáhajú optimalizovať náklady na nasadenie?
- Prečo môžu overenie ARM a dostupná kvóta modelu prejsť, no služba napriek tomu odmietne zriadenie?
- Čo robiť, keď Azure nahlási obmedzenie zriaďovania na úrovni účtu namiesto nedostatku kapacity?

---

### Kapitola 7: Riešenie problémov a ladenie (9. týždeň)
**Trvanie**: 1 – 1,5 hodiny | **Náročnosť**: ⭐⭐

#### Ciele vzdelávania
- Rozvíjať systematické prístupy k ladeniu nasadení AZD
- Riešiť bežné problémy s nasadzovaním a konfiguráciou
- Ladiť problémy špecifické pre AI a problémy s výkonom
- Implementovať monitorovanie a upozornenia na proaktívne odhaľovanie problémov

#### Kľúčové koncepty, ktoré si treba osvojiť
- Diagnostické techniky a stratégie zaznamenávania údajov
- Bežné vzory zlyhaní a ich riešenia
- Monitorovanie a optimalizácia výkonu
- Postupy reakcie na incidenty a obnovy

#### Praktické cvičenia
1. **Diagnostické zručnosti**: Precvičte si prácu s úmyselne pokazenými nasadeniami
2. **Analýza protokolov**: Efektívne používajte Azure Monitor a Application Insights
3. **Ladenie výkonu**: Optimalizujte aplikácie s nízkym výkonom
4. **Postupy obnovy**: Implementujte zálohovanie a obnovu po havárii
5. **Bezpečné spracovanie zlyhaní**: Redigujte súkromné diagnostické údaje; ak služba odmietne zriadenie z dôvodov na svojej strane, zastavte sa a kontaktujte podporu Azure namiesto zmeny identít, oblastí alebo rozhraní API s cieľom obísť obmedzenie

#### Otázky na overenie vedomostí
- Aké sú najčastejšie zlyhania nasadenia AZD?
- Ako ladíte problémy s overovaním a povoleniami?
- Ktoré stratégie monitorovania pomáhajú predchádzať problémom v produkcii?
- Ako optimalizujete výkon aplikácií v Azure?

---

### Kapitola 8: Produkčné a podnikové vzory (10. – 11. týždeň)
**Trvanie**: 2 – 3 hodiny | **Náročnosť**: ⭐⭐⭐⭐

#### Ciele vzdelávania
- Implementovať stratégie nasadzovania na podnikovej úrovni
- Navrhovať bezpečnostné vzory a rámce súladu
- Zaviesť monitorovanie, riadenie a správu nákladov
- Vytvárať škálovateľné kanály CI/CD s integráciou AZD
- Uplatňovať osvedčené postupy pri nasadzovaní kontajnerových aplikácií do produkčného prostredia (zabezpečenie, monitorovanie, náklady, CI/CD)

#### Kľúčové koncepty, ktoré si treba osvojiť
- Požiadavky na podnikové zabezpečenie a súlad
- Rámce riadenia a implementácia politík
- Pokročilé monitorovanie a správa nákladov
- CI/CD integrácia a automatizované kanály nasadzovania
- Stratégie nasadzovania blue-green a canary pre kontajnerizované úlohy

#### Praktické cvičenia
1. **Podnikové zabezpečenie**: Implementujte komplexné bezpečnostné vzory
2. **Rámec riadenia**: Nastavte Azure Policy a správu prostriedkov
3. **Pokročilé monitorovanie**: Vytvorte informačné panely a automatizované upozornenia
4. **CI/CD integrácia**: Vytvorte automatizované kanály nasadzovania
5. **Produkčné Container Apps**: Použite zabezpečenie, monitorovanie a optimalizáciu nákladov na [Architektúra mikroslužieb](../../../examples/container-app/microservices) príklad

#### Otázky na preverenie
- Ako implementujete zabezpečenie na podnikovej úrovni v nasadeniach AZD?
- Aké vzory riadenia zabezpečujú súlad s predpismi a kontrolu nákladov?
- Ako navrhnete škálovateľné monitorovanie produkčných systémov?
- Aké vzory CI/CD najlepšie fungujú s pracovnými postupmi AZD?

#### Ciele vzdelávania
- Pochopiť základy Azure Developer CLI a kľúčové koncepty
- Úspešne nainštalovať a nakonfigurovať azd vo vývojovom prostredí
- Dokončiť prvé nasadenie pomocou existujúcej šablóny
- Orientovať sa v štruktúre projektu azd a pochopiť jeho kľúčové komponenty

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
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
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
4. Aké metódy overovania možno použiť s azd?
5. Čo sa stane, keď prvýkrát spustíte `azd up` ?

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

**Cvičenie 2.2: Rozšírená konfigurácia**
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
1. Ako azd spracúva prioritu premenných prostredia?
2. Čo sú háčiky nasadenia a kedy ich treba použiť?
3. Ako nakonfigurujete rôzne SKU pre rôzne prostredia?
4. Aké bezpečnostné dôsledky majú rôzne metódy overovania?
5. Ako spravujete tajomstvá a citlivé konfiguračné údaje?

### Modul 3: Nasadzovanie a zriaďovanie (4. týždeň)

#### Ciele vzdelávania
- Osvojiť si pracovné postupy nasadzovania a osvedčené postupy
- Pochopiť infraštruktúru ako kód pomocou šablón Bicep
- Implementovať zložité architektúry s viacerými službami
- Optimalizovať výkon a spoľahlivosť nasadzovania

#### Kľúčové koncepty, ktoré si treba osvojiť
- Štruktúra a moduly šablón Bicep
- Závislosti a poradie zdrojov
- Stratégie nasadzovania (blue-green, priebežné aktualizácie)
- Nasadenia vo viacerých oblastiach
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
1. Aké výhody má používanie Bicep oproti šablónam ARM?
2. Ako spracúvate migrácie databáz v nasadeniach azd?
3. Aké stratégie umožňujú nasadzovanie bez prestojov?
4. Ako spravujete závislosti medzi službami?
5. Čo treba zvážiť pri nasadzovaní vo viacerých oblastiach?

### Modul 4: Overenie pred nasadením (5. týždeň)

#### Ciele vzdelávania
- Implementovať komplexné kontroly pred nasadením
- Osvojiť si plánovanie kapacity a overovanie zdrojov
- Pochopiť výber SKU a optimalizáciu nákladov
- Vytvárať automatizované validačné kanály

#### Kľúčové koncepty, ktoré si treba osvojiť
- Kvóty a limity zdrojov Azure
- Kritériá výberu SKU a vplyv na náklady
- Automatizované validačné skripty a nástroje
- Metodiky plánovania kapacity
- Testovanie a optimalizácia výkonu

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
1. Aké faktory by mali ovplyvniť rozhodnutia o výbere SKU?
2. Ako pred nasadením overíte dostupnosť zdrojov Azure?
3. Aké sú kľúčové súčasti systému kontrol pred spustením?
4. Ako odhadujete a kontrolujete náklady na nasadenie?
5. Aké monitorovanie je nevyhnutné na plánovanie kapacity?

### Modul 5: Riešenie problémov a ladenie (6. týždeň)

#### Ciele vzdelávania
- Osvojiť si systematické metodiky riešenia problémov
- Rozvíjať odborné znalosti v ladení zložitých problémov s nasadením
- Implementovať komplexné monitorovanie a upozorňovanie
- Vytvárať postupy reakcie na incidenty a obnovy

#### Kľúčové koncepty, ktoré si treba osvojiť
- Bežné vzory zlyhania nasadenia
- Techniky analýzy a korelácie protokolov
- Monitorovanie a optimalizácia výkonu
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

**Cvičenie 5.3: Reakcia na incidenty**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Otázky na sebahodnotenie
1. Aký je systematický prístup k riešeniu problémov s nasadeniami azd?
2. Ako korelujete protokoly naprieč viacerými službami a zdrojmi?
3. Ktoré metriky monitorovania sú najdôležitejšie na včasné odhalenie problémov?
4. Ako implementujete účinné postupy obnovy po havárii?
5. Aké sú kľúčové súčasti plánu reakcie na incidenty?

### Modul 6: Pokročilé témy a osvedčené postupy (7. – 8. týždeň)

#### Ciele vzdelávania
- Implementovať vzory nasadzovania na podnikovej úrovni
- Osvojiť si integráciu CI/CD a automatizáciu
- Vytvárať vlastné šablóny a prispievať komunite
- Pochopiť pokročilé požiadavky na zabezpečenie a súlad

#### Kľúčové koncepty, ktoré si treba osvojiť
- CI/Vzory integrácie kanálov CD
- Vývoj a distribúcia vlastných šablón
- Riadenie a súlad na podnikovej úrovni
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

**Cvičenie 6.3: Implementácia na podnikovej úrovni**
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
2. Čo treba zvážiť pri vývoji vlastných šablón?
3. Ako implementujete riadenie a súlad v nasadeniach azd?
4. Aké sú osvedčené postupy pri nasadzovaní v podnikovom rozsahu?
5. Ako môžete účinne prispievať komunite azd?

## Praktické projekty

### Projekt 1: Osobná webová stránka portfólia
**Náročnosť**: Začiatočník  
**Trvanie**: 1 – 2 týždne

Vytvorte a nasaďte osobnú webovú stránku portfólia pomocou:
- Hostovania statickej webovej stránky v Azure Storage
- Konfigurácie vlastnej domény
- Integrácie CDN na dosiahnutie globálneho výkonu
- Automatizovaného kanála nasadzovania

**Výstupy**:
- Funkčná webová stránka nasadená v Azure
- Vlastná šablóna azd na nasadzovanie portfólií
- Dokumentácia procesu nasadzovania
- Analýza nákladov a odporúčania na optimalizáciu

### Projekt 2: Aplikácia na správu úloh
**Náročnosť**: Stredne pokročilý  
**Trvanie**: 2 – 3 týždne

Vytvorte full-stack aplikáciu na správu úloh s týmito súčasťami:
- Frontend v Reacte nasadený do App Service
- Backendové rozhranie API v Node.js s overovaním
- Databáza PostgreSQL s migráciami
- Monitorovanie pomocou Application Insights

**Výstupy**:
- Kompletná aplikácia s overovaním používateľov
- Schéma databázy a skripty migrácie
- Informačné panely monitorovania a pravidlá upozorňovania
- Konfigurácia nasadzovania vo viacerých prostrediach

### Projekt 3: Platforma elektronického obchodu založená na mikroslužbách
**Náročnosť**: Pokročilý  
**Trvanie**: 4 – 6 týždňov

Navrhnite a implementujte platformu elektronického obchodu založenú na mikroslužbách:
- Viaceré služby API (katalóg, objednávky, platby, používatelia)
- Integrácia fronty správ pomocou Service Bus
- Vyrovnávacia pamäť Redis na optimalizáciu výkonu
- Komplexné zaznamenávanie a monitorovanie

**Referenčný príklad**: Pozrite si [Architektúru mikroslužieb](../../../examples/container-app/microservices) pre ukážku na učenie s dvoma službami a príručku nasadenia. Fronty, trvalé úložisko, overovanie, spracovanie platieb a zabezpečenie pre produkčné prostredie sú samostatnou súčasťou projektu.

**Výstupy**:
- Kompletná architektúra mikroslužieb
- Vzory komunikácie medzi službami
- Testovanie a optimalizácia výkonu
- Implementácia zabezpečenia pripravená na produkčné prostredie

## Hodnotenie a certifikácia

### Testy vedomostí

Po dokončení každého modulu absolvujte tieto hodnotenia:

**Hodnotenie modulu 1**: Základné koncepty a inštalácia
- Otázky s výberom odpovede o základných konceptoch
- Praktické úlohy inštalácie a konfigurácie
- Jednoduché cvičenie nasadenia

**Hodnotenie modulu 2**: Konfigurácia a prostredia
- Scenáre správy prostredí
- Cvičenia na riešenie problémov s konfiguráciou
- Implementácia konfigurácie zabezpečenia

**Hodnotenie modulu 3**: Nasadzovanie a zriaďovanie
- Výzvy v návrhu infraštruktúry
- Scenáre nasadenia viacerých služieb
- Cvičenia na optimalizáciu výkonu

**Hodnotenie modulu 4**: Overenie pred nasadením
- Prípadové štúdie plánovania kapacity
- Scenáre optimalizácie nákladov
- Implementácia validačného kanála

**Hodnotenie modulu 5**: Riešenie problémov a ladenie
- Cvičenia na diagnostiku problémov
- Úlohy implementácie monitorovania
- Simulácie reakcie na incidenty

**Hodnotenie modulu 6**: Pokročilé témy
- CI/Návrh kanála CD
- Vývoj vlastnej šablóny
- Scenáre podnikovej architektúry

### Záverečný projekt

Navrhnite a implementujte kompletné riešenie, ktoré preukáže zvládnutie všetkých konceptov:

**Požiadavky**:
- Architektúra viacvrstvovej aplikácie
- Viaceré prostredia nasadenia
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

## Študijné zdroje a referencie

### Oficiálna dokumentácia
- [Dokumentácia Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentácia Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centrum architektúry Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Zdroje komunity
- [Galéria šablón AZD](https://azure.github.io/awesome-azd/)
- [Organizácia Azure-Samples na GitHube](https://github.com/Azure-Samples)
- [Repozitár Azure Developer CLI na GitHube](https://github.com/Azure/azure-dev)

### Prostredia na precvičovanie
- [Bezplatné konto Azure](https://azure.microsoft.com/free/)
- [Bezplatná úroveň Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ďalšie nástroje
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Balík rozšírení Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Odporúčané študijné plány

### Štúdium na plný úväzok (8 týždňov)
- **1. – 2. týždeň**: Moduly 1 – 2 (Začíname, konfigurácia)
- **3. – 4. týždeň**: Moduly 3 – 4 (Nasadzovanie, overenie pred nasadením)
- **5. – 6. týždeň**: Moduly 5 – 6 (Riešenie problémov, pokročilé témy)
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

### Kontrolný zoznam dokončenia kapitol

Sledujte svoj pokrok v každej kapitole pomocou týchto merateľných výsledkov:

#### 📚 Kapitola 1: Základy a rýchly začiatok
- [ ] **Dokončená inštalácia**: AZD je nainštalované a overené na vašej platforme
- [ ] **Prvé nasadenie**: Šablóna todo-nodejs-mongo bola úspešne nasadená
- [ ] **Nastavenie prostredia**: Nakonfigurované prvé premenné prostredia
- [ ] **Orientácia v zdrojoch**: Preskúmané nasadené zdroje na portáli Azure
- [ ] **Zvládnutie príkazov**: Zvládate základné príkazy AZD

#### 🤖 Kapitola 2: Vývoj s AI na prvom mieste  
- [ ] **Nasadenie šablóny AI**: azure-search-openai-demo bolo úspešne nasadené
- [ ] **Implementácia RAG**: Nakonfigurované indexovanie a vyhľadávanie dokumentov
- [ ] **Konfigurácia modelov**: Nastavených viacero modelov AI na rôzne účely
- [ ] **Monitorovanie AI**: Implementované Application Insights pre úlohy AI
- [ ] **Optimalizácia výkonu**: Vyladený výkon aplikácie AI

#### ⚙️ Kapitola 3: Konfigurácia a overovanie
- [ ] **Nastavenie viacerých prostredí**: Nakonfigurované prostredia dev, staging a prod
- [ ] **Implementácia zabezpečenia**: Nastavené overovanie pomocou spravovanej identity
- [ ] **Správa tajomstiev**: Integrovaný Azure Key Vault na citlivé údaje
- [ ] **Správa parametrov**: Vytvorené konfigurácie špecifické pre jednotlivé prostredia
- [ ] **Zvládnutie overovania**: Implementované vzory zabezpečeného prístupu

#### 🏗️ Kapitola 4: Infraštruktúra ako kód a nasadzovanie
- [ ] **Vytvorenie vlastnej šablóny**: Vytvorená šablóna aplikácie s viacerými službami
- [ ] **Zvládnutie Bicep**: Vytvorené modulárne a opakovane použiteľné komponenty infraštruktúry
- [ ] **Automatizácia nasadzovania**: Implementované háčiky pred nasadením/a po nasadení
- [ ] **Návrh architektúry**: Nasadená zložitá architektúra mikroslužieb
- [ ] **Optimalizácia šablón**: Šablóny optimalizované z hľadiska výkonu a nákladov

#### 🎯 Kapitola 5: Riešenia AI s viacerými agentmi
- [ ] **Preskúmanie maloobchodnej architektúry**: Identifikované chýbajúce komponenty aplikácie a naplánovaná ich implementácia a overenie
- [ ] **Prispôsobenie agentov**: Upravené správanie agentov Customer a Inventory
- [ ] **Škálovanie architektúry**: Implementované vyvažovanie záťaže a automatické škálovanie
- [ ] **Monitorovanie produkčného prostredia**: Nastavené komplexné monitorovanie a upozorňovanie
- [ ] **Ladenie výkonu**: Optimalizovaný výkon systému s viacerými agentmi

#### 🔍 Kapitola 6: Overovanie a plánovanie pred nasadením
- [ ] **Analýza kapacity**: Analyzovali ste požiadavky aplikácií na zdroje
- [ ] **Optimalizácia SKU**: Vybrali ste cenovo výhodné úrovne služieb
- [ ] **Automatizácia validácie**: Implementovali ste skripty na kontroly pred nasadením
- [ ] **Plánovanie nákladov**: Vytvorili ste odhady nákladov a rozpočty na nasadenie
- [ ] **Hodnotenie rizík**: Identifikovali ste a zmiernili riziká nasadenia

#### 🚨 Kapitola 7: Riešenie problémov a ladenie
- [ ] **Diagnostické zručnosti**: Úspešne ste odladili zámerne pokazené nasadenia
- [ ] **Analýza protokolov**: Efektívne ste využívali Azure Monitor a Application Insights
- [ ] **Ladenie výkonu**: Optimalizovali ste aplikácie s nízkym výkonom
- [ ] **Postupy obnovy**: Implementovali ste zálohovanie a obnovu po havárii
- [ ] **Nastavenie monitorovania**: Vytvorili ste proaktívne monitorovanie a upozornenia

#### 🏢 Kapitola 8: Produkčné a podnikové vzory
- [ ] **Podnikové zabezpečenie**: Implementovali ste komplexné vzory zabezpečenia
- [ ] **Rámec riadenia**: Nastavili ste Azure Policy a správu prostriedkov
- [ ] **Pokročilé monitorovanie**: Vytvorili ste tabule a automatizované upozornenia
- [ ] **CI/Integrácia CD**: Vytvorili ste automatizované kanály nasadenia
- [ ] **Implementácia súladu**: Splnili ste požiadavky podnikového súladu

### Časová os učenia a míľniky

#### 1. – 2. týždeň: Budovanie základov
- **Míľnik**: Nasadenie prvej aplikácie AI pomocou AZD
- **Overenie**: Funkčná aplikácia dostupná prostredníctvom verejnej URL adresy
- **Zručnosti**: Základné pracovné postupy AZD a integrácia služieb AI

#### 3. – 4. týždeň: Zvládnutie konfigurácie
- **Míľnik**: Nasadenie vo viacerých prostrediach so zabezpečeným overovaním
- **Overenie**: Rovnaká aplikácia nasadená do prostredia dev/staging/prod
- **Zručnosti**: Správa prostredí a implementácia zabezpečenia

#### 5. – 6. týždeň: Odbornosť v oblasti infraštruktúry
- **Míľnik**: Vlastná šablóna pre komplexnú aplikáciu s viacerými službami
- **Overenie**: Opakovane použiteľná šablóna nasadená ďalším členom tímu
- **Zručnosti**: Zvládnutie Bicep a automatizácia infraštruktúry

#### 7. – 8. týždeň: Pokročilá implementácia AI
- **Míľnik**: Produkčne pripravené riešenie AI s viacerými agentmi
- **Overenie**: Systém zvládajúci reálne zaťaženie s monitorovaním
- **Zručnosti**: Orchestrácia viacerých agentov a optimalizácia výkonu

#### 9. – 10. týždeň: Príprava na produkciu
- **Míľnik**: Nasadenie na podnikovej úrovni s úplným súladom
- **Overenie**: Úspešne prejde bezpečnostnou kontrolou a auditom optimalizácie nákladov
- **Zručnosti**: Riadenie, monitorovanie a CI/Integrácia CD

### Hodnotenie a certifikácia

#### Metódy overovania znalostí
1. **Praktické nasadenia**: Funkčné aplikácie pre každú kapitolu
2. **Kontroly kódu**: Posúdenie kvality šablón a konfigurácie
3. **Riešenie problémov**: Scenáre riešenia problémov a ich riešenia
4. **Vzájomné učenie**: Vysvetlite koncepty ostatným študentom
5. **Príspevky komunite**: Zdieľajte šablóny alebo vylepšenia

#### Výsledky profesijného rozvoja
- **Projekty do portfólia**: Výukové nasadenia a cvičenia z oblasti architektúry; pripravenosť na produkciu si vyžaduje samostatnú implementáciu a kontrolu
- **Technické zručnosti**: Odbornosť v nasadzovaní AZD a AI podľa priemyselných štandardov
- **Schopnosť riešiť problémy**: Samostatné riešenie problémov a optimalizácia
- **Uznanie komunity**: Aktívna účasť v komunite vývojárov Azure
- **Kariérny postup**: Zručnosti priamo uplatniteľné v pozíciách zameraných na cloud a AI

#### Ukazovatele úspechu
- **Miera úspešnosti nasadenia**: >95 % úspešných nasadení
- **Čas riešenia problémov**: <30 minút pri bežných problémoch
- **Optimalizácia výkonu**: Preukázateľné zlepšenia nákladov a výkonu
- **Bezpečnostná kontrola**: Zdokumentujte opatrenia a zostávajúce nedostatky vzhľadom na požiadavky vašej organizácie; absolvovanie kurzu nepotvrdzuje súlad
- **Odovzdávanie znalostí**: Schopnosť mentorovať ostatných vývojárov

### Priebežné vzdelávanie a zapájanie sa do komunity

#### Udržiavajte si prehľad
- **Aktualizácie Azure**: Sledujte poznámky k vydaniu Azure Developer CLI
- **Podujatia komunity**: Zúčastňujte sa podujatí pre vývojárov Azure a AI
- **Dokumentácia**: Prispievajte do komunitnej dokumentácie a príkladov
- **Spätná väzba**: Poskytujte spätnú väzbu k obsahu kurzu a službám Azure

#### Rozvoj kariéry
- **Profesijná sieť**: Nadviažte kontakty s odborníkmi na Azure a AI
- **Možnosti vystupovania**: Prezentujte získané poznatky na konferenciách alebo stretnutiach
- **Príspevky do open source**: Prispievajte do šablón a nástrojov AZD
- **Mentorstvo**: Veďte ostatných vývojárov na ich ceste za zvládnutím AZD

---

**Navigácia v kapitolách:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../README.md)
- **📖 Začať učenie**: [Kapitola 1: Základy a rýchly štart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Sledovanie pokroku**: Sledujte svoj pokrok v komplexnom vzdelávacom programe s 8 kapitolami
- **🤝 Komunita**: [Azure Discord](https://discord.gg/microsoft-azure) na podporu a diskusiu

**Sledovanie pokroku v štúdiu**: Pomocou tohto štruktúrovaného sprievodcu si postupným a praktickým učením osvojte Azure Developer CLI a dosiahnite merateľné výsledky aj prínosy pre profesijný rozvoj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->