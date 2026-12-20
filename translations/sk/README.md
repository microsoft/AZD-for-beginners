# AZD pre začiatočníkov: štruktúrovaná cesta učenia

![AZD pre začiatočníkov](../../translated_images/sk/azdbeginners.5527441dd9f74068.webp) 

[![Pozorovatelia na GitHube](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forky na GitHube](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Hviezdičky na GitHube](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatické preklady (Vždy aktuálne)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabčina](../ar/README.md) | [Bengálčina](../bn/README.md) | [Bulharčina](../bg/README.md) | [Barmčina (Mjanmarsko)](../my/README.md) | [Čínština (zjednodušená)](../zh-CN/README.md) | [Čínština (tradičná, Hongkong)](../zh-HK/README.md) | [Čínština (tradičná, Macao)](../zh-MO/README.md) | [Čínština (tradičná, Taiwan)](../zh-TW/README.md) | [Chorvátčina](../hr/README.md) | [Čeština](../cs/README.md) | [Dánčina](../da/README.md) | [Holandčina](../nl/README.md) | [Estónčina](../et/README.md) | [Fínčina](../fi/README.md) | [Francúzština](../fr/README.md) | [Nemčina](../de/README.md) | [Gréčtina](../el/README.md) | [Hebrejčina](../he/README.md) | [Hindčina](../hi/README.md) | [Maďarčina](../hu/README.md) | [Indonézština](../id/README.md) | [Taliančina](../it/README.md) | [Japončina](../ja/README.md) | [Kannadčina](../kn/README.md) | [Khmerčina](../km/README.md) | [Kórejčina](../ko/README.md) | [Litovčina](../lt/README.md) | [Malajčina](../ms/README.md) | [Malajálamčina](../ml/README.md) | [Marátčina](../mr/README.md) | [Nepálčina](../ne/README.md) | [Nigérijský pidžin](../pcm/README.md) | [Nórčina](../no/README.md) | [Perzština (Fársí)](../fa/README.md) | [Poľština](../pl/README.md) | [Portugalčina (Brazília)](../pt-BR/README.md) | [Portugalčina (Portugalsko)](../pt-PT/README.md) | [Pandžábčina (gurmukhi)](../pa/README.md) | [Rumunčina](../ro/README.md) | [Ruština](../ru/README.md) | [Srbčina (cyrilika)](../sr/README.md) | [Slovenčina](./README.md) | [Slovinčina](../sl/README.md) | [Španielčina](../es/README.md) | [Swahilčina](../sw/README.md) | [Švédčina](../sv/README.md) | [Tagalčina (Filipínčina)](../tl/README.md) | [Tamilčina](../ta/README.md) | [Telugčina](../te/README.md) | [Thajčina](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinčina](../uk/README.md) | [Urdčina](../ur/README.md) | [Vietnamčina](../vi/README.md)

> **Uprednostňujete lokálne klonovanie??**
>
> Toto úložisko obsahuje preklady do viac ako 50 jazykov, čo výrazne zväčšuje veľkosť sťahovania. Ak chcete klonovať bez prekladov, použite čiastočné načítanie:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Získate tak všetko potrebné na absolvovanie kurzu a sťahovanie bude oveľa rýchlejšie.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Čo je nové v azd

> **Východiskový stav overenia ukážok (2026-12-10):** Najnovšia stabilná hlavná verzia je
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Táto verzia mení substitúciu premenných prostredia tak, aby zachovávala úvodzovky, spätné lomky
> a nové riadky v parametroch Bicep/a Terraform. Existujúce kanály by sa mali spustiť znova
> `azd pipeline config` a skontrolovať vygenerované zmeny. Nová podpora
> `azd infra generate` poskytovateľov rozšírení zostáva vo verzii **preview**.
> Pozrite si [záznam overenia ukážok](examples/VALIDATION.md) a zistite, čo sa skutočne
> overilo; kontrola vydania nedokazuje úspešné nasadenie do cloudu.

### Čo znamenajú decembrové kontroly ukážok pre vaše učenie

Začnite so [štyrmi ukážkami lokálnych aplikácií](examples/README.md), ktoré majú
dôkazy o overení v Azure s uvedeným dátumom. Prešli aj testy inventára maloobchodného tovaru a volaní na vytváranie vektorových reprezentácií,
no úplné nasadenie maloobchodného riešenia vo viacerých oblastiach je naďalej zablokované;
jeho kontajnery sú zástupné prvky, nie funkčná aplikácia s viacerými agentmi.

Úplný obraz Bookworm [kontajnera pre vývojové prostredie](docs/chapter-01-foundation/dev-containers.md)
sa zostaví. Predvolený krok po vytvorení narazil v overovacej sieti na chyby TLS verejného PyPI;
nastavenie sa dokončilo po výslovnom použití zrkadla s overením certifikátu. V desiatich pripnutých
externých úložiskách bolo dokončených 11 z 20 kontrol zostavenia/komponentov a deväť
zostáva zablokovaných. Tieto výsledky nepotvrdzujú nasadenia externých riešení v Azure.
Využite [študijnú príručku](resources/study-guide.md) na precvičenie a
[záznam overenia](examples/VALIDATION.md) na presné informácie o dôkazoch a obmedzeniach.

> 📌 **Aktualizácia o všeobecnej dostupnosti Foundry (2026-11-09):** Balík **`microsoft.foundry` 1.0 je všeobecne dostupný**, oznámené [5. novembra 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Použite **`azd >= 1.37.0`** a nainštalujte ho pomocou `azd ext install microsoft.foundry`. Postupujte podľa [návodu na prácu s hosťovaným agentom](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) na nastavenie, lokálne testovanie a nasadenie. Táto aktualizácia vychádza zo zverejnených pokynov, nie zo živého nasadenia v Azure; všeobecná dostupnosť balíka neznamená, že sú všeobecne dostupné všetky voliteľné funkcie, rozšírenia či súpravy SDK.

Azure Developer CLI podporuje mnoho typov aplikácií vrátane webových aplikácií, rozhraní API a agentov AI prostredníctvom podporovaných hostiteľov, šablón a rozšírení.

Čo to znamená pre vás:

- **Balík pre vývoj vo Foundry so všeobecnou dostupnosťou.** `microsoft.foundry` nainštaluje sedem základných rozšírení vrátane agentov, projektov a nástroja Agent Inspector. Kód agentov a nastavenia nasadenia zostávajú spolu v `azure.yaml`.
- **Najprv testujte lokálne a až potom nasaďte kód.** Použite `azd ai agent init --deploy-mode code`, `azd provision`a `azd ai agent run` na kontrolu lokálnych požiadaviek a odpovedí. Potom použite `azd deploy` na vzdialené zostavenie vo Foundry bez lokálneho zostavovania kontajnera.
- **Kvalitu vyhodnocujte samostatne.** Nainštalujte **`azure.ai.evaluations`** pre `azd ai eval generate`, `init`a `run start`; nie je súčasťou balíka. Skontrolované súbory údajov a hodnotiace kritériá uchovávajte spolu s kódom. Pri starších projektoch postupujte podľa [príručky na migráciu vyhodnocovania a optimalizácie](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Opätovné použitie konfigurácie v CI/a CD.** Po úspešnom `azd up`nastavte kanál pomocou `azd pipeline config`. Nainštalujte balík na spúšťacom zariadení a zachovajte vygenerované nastavenia overovania a prostredia.
- **Jednoduchšia každodenná práca.** Nedávne vydania zabezpečili, že operácie sú `azd init` idempotentné (a možno ich bezpečne zopakovať), umožnili `azd auth login` automatické mazanie neplatných tokenov a pridali prívetivú `azd tool` úvodnú výzvu pri prvom spustení.
- **Základný pracovný postup sa nezmenil.** Či nasadzujete aplikáciu na správu úloh, mikroslužbu alebo riešenie AI s viacerými agentmi, príkazy sú rovnaké.

> **Poznámka pre používateľov Aspire:** Microsoft teraz produkt označuje jednoducho ako **Aspire** (predtým „.NET Aspire“). Podpora Aspire v azd sa nezmenila – zmenil sa iba názov.

Ak ste už azd používali, podpora AI je prirodzeným rozšírením, nie samostatným nástrojom ani pokročilou učebnou cestou. Ak začínate od začiatku, naučíte sa jeden pracovný postup použiteľný na všetko.

---

## 🚀 Čo je Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** je nástroj príkazového riadka vhodný pre vývojárov, ktorý zjednodušuje nasadzovanie aplikácií do Azure. Namiesto manuálneho vytvárania a prepájania desiatok prostriedkov Azure môžete nasadiť celé aplikácie jediným príkazom.

### Kúzlo nástroja `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Šablóna poskytuje aplikáciu a konfiguráciu infraštruktúry. Úspešné nasadenie si stále vyžaduje podporované služby,/modely, dostatočnú kvótu a oprávnenia, správne vstupy a overenie nasadenej aplikácie. `azd up` nezabezpečuje automaticky, že je šablóna bezpečná, vyhovuje predpisom alebo je pripravená na produkčné nasadenie.

---

## ❓ Azure Developer CLI vs. Azure CLI: Aký je rozdiel?

Toto je najčastejšia otázka začiatočníkov. Jednoduchá odpoveď je:

| Funkcia | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Účel** | Správa jednotlivých prostriedkov Azure | Nasadzovanie celých aplikácií |
| **Prístup** | Zameranie na infraštruktúru | Zameranie na aplikácie |
| **Príklad** | `az webapp create --name myapp...` | `azd up` |
| **Náročnosť učenia** | Treba poznať služby Azure | Stačí poznať svoju aplikáciu |
| **Najvhodnejšie pre** | DevOps, infraštruktúru | Vývojárov, prototypovanie |

### Jednoduché prirovnanie

- **Azure CLI** je ako mať všetko náradie na stavbu domu – kladivá, píly, klince. Môžete postaviť čokoľvek, ale musíte rozumieť stavebníctvu.
- **Azure Developer CLI** je ako najať si dodávateľa – opíšete, čo chcete, a on sa postará o realizáciu.

### Kedy použiť ktorý nástroj

| Scenár | Použite |
|----------|----------|
| „Chcem rýchlo nasadiť svoju webovú aplikáciu“ | `azd up` |
| „Potrebujem vytvoriť iba účet úložiska“ | `az storage account create` |
| „Vytváram úplnú aplikáciu AI“ | `azd init --template azure-search-openai-demo` |
| „Potrebujem ladiť konkrétny prostriedok Azure“ | `az resource show` |
| „Chcem nasadiť do nakonfigurovaného produkčného prostredia“ | Pred nasadením skontrolujte konfiguráciu, prístup, náklady a prevádzkové kontroly `azd up --environment production` |

### Spolupracujú!

AZD a Azure CLI majú samostatné overovanie a konfiguráciu. Pre AZD použite `azd auth login` a `az login` vtedy, keď hák alebo diagnostický príkaz výslovne potrebuje Azure CLI. Môžete používať oba nástroje:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Nájdite šablóny v Awesome AZD

Nezačínajte od nuly! **Awesome AZD** je komunitná zbierka šablón pripravených na nasadenie:

| Zdroj | Popis |
|----------|-------------|
| 🔗 [**Galéria Awesome AZD**](https://azure.github.io/awesome-azd/) | Prezrite si viac ako 200 šablón s nasadením jediným kliknutím |
| 🔗 [**Odoslať šablónu**](https://github.com/Azure/awesome-azd/issues) | Prispejte vlastnou šablónou do komunity |
| 🔗 [**Úložisko na GitHube**](https://github.com/Azure/awesome-azd) | Označte hviezdičkou a preskúmajte zdrojový kód |

### Obľúbené šablóny AI z Awesome AZD

Každú šablónu vyberte do jej vlastného prázdneho adresára; nižšie uvedené príkazy sú alternatívami. Záverečný parameter `.` inicializuje daný adresár.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Začíname v 3 krokoch

Skôr než začnete, skontrolujte, či je váš počítač pripravený na nasadenie požadovanej šablóny:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ak niektorá požadovaná kontrola zlyhá, najprv to napravte a až potom pokračujte rýchlym úvodom.

### Krok 1: Inštalácia AZD (2 minúty)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Krok 2: Overenie pre AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Ak neviete, ktorý z nich potrebujete, postupujte podľa úplného procesu nastavenia v časti [Inštalácia a nastavenie](docs/chapter-01-foundation/installation.md#authentication-setup).

### Krok 3: Nasadenie prvej aplikácie

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Očakávaný výsledok: HTTP 200 s `"status": "healthy"`. Samotná správa o dokončení nasadenia
nie je dôkazom, že aplikácia funguje. Staršia `todo-nodejs-mongo`
šablóna je archivovaná; na tento rýchly začiatok použite udržiavanú lokálnu ukážku.

### Vyčistenie (Nezabudnite!)

```bash
# Review the resources before confirming their removal
azd down
```

Spustite vyčistenie z adresára vybranej ukážky a pred potvrdením skontrolujte presné prostredie
a skupinu prostriedkov. Overte odstránenie v Azure; odoslanie požiadavky na
odstránenie neznamená, že bolo odstránenie dokončené. Opätovne použité prostriedky Foundry a nasadenia ARM pre maloobchod
vyžadujú samostatnú kontrolu [vyčistenia](examples/README.md#cleanup).
Poverenia, súkromné identifikátory prostriedkov/účtov a výpisy prostredí neuvádzajte
v odovzdaniach zmien, problémoch ani požiadavkách na stiahnutie.

---

## 📚 Ako používať tento kurz

Tento kurz je určený na **postupné učenie** – začnite tam, kde sa cítite pohodlne, a postupne napredujte:

| Vaše skúsenosti | Začnite tu |
|-----------------|------------|
| **Úplný nováčik v Azure** | [Kapitola 1: Základy](#-chapter-1-foundation--quick-start) |
| **Poznáte Azure, ale nie AZD** | [Kapitola 1: Základy](#-chapter-1-foundation--quick-start) |
| **Chcete nasadzovať aplikácie umelej inteligencie** | [Kapitola 2: Vývoj zameraný na AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Chcete praktické skúsenosti** | [🎓 Interaktívny workshop](workshop/README.md) – vedené laboratórne cvičenie v trvaní 3 – 4 hodín |
| **Potrebujete vzory pre produkčné prostredie** | [Kapitola 8: Produkcia a podnikové prostredie](#-chapter-8-production--enterprise-patterns) |

### Rýchle nastavenie

1. **Vytvorte forkovanú kópiu tohto úložiska**: [![Forky GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Naklonujte ho**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Získajte pomoc**: [Komunita Azure na Discorde](https://discord.com/invite/ByRwuEEgH4)

> **Radšej klonujete lokálne??**

> Toto úložisko obsahuje viac ako 50 jazykových prekladov, čo výrazne zväčšuje veľkosť sťahovania. Ak chcete klonovať bez prekladov, použite sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Získate tak všetko potrebné na absolvovanie kurzu a sťahovanie bude oveľa rýchlejšie.


## Prehľad kurzu

Ovládnite Azure Developer CLI (azd) prostredníctvom štruktúrovaných kapitol navrhnutých na postupné učenie. **Osobitný dôraz sa kladie na nasadzovanie aplikácií AI s integráciou Microsoft Foundry.**

### Prečo je tento kurz dôležitý pre moderných vývojárov

Vývojári nasadzujúci úlohy AI často potrebujú pomoc s týmito témami:
- Zložité architektúry AI s viacerými službami
- Osvedčené postupy nasadzovania AI do produkcie  
- Integrácia a konfigurácia služieb Azure AI
- Optimalizácia nákladov na úlohy AI
- Riešenie problémov špecifických pre nasadzovanie AI

### Ciele vzdelávania

Po absolvovaní tohto štruktúrovaného kurzu budete vedieť:
- **Ovládnuť základy AZD**: Základné koncepty, inštalácia a konfigurácia
- **Nasadzovať aplikácie AI**: Používať AZD so službami Microsoft Foundry
- **Implementovať infraštruktúru ako kód**: Spravovať prostriedky Azure pomocou šablón Bicep
- **Riešiť problémy s nasadzovaním**: Riešiť bežné problémy a ladiť chyby
- **Optimalizovať pre produkčné prostredie**: Zabezpečenie, škálovanie, monitorovanie a správa nákladov
- **Vytvárať riešenia s viacerými agentmi**: Nasadzovať zložité architektúry AI

## Pred začiatkom: účty, prístup a predpoklady

Pred začatím 1. kapitoly sa uistite, že máte pripravené nasledujúce veci. Kroky inštalácie v ďalšej časti tejto príručky predpokladajú, že tieto základné požiadavky už máte splnené.

- **Predplatné Azure**: Môžete použiť existujúce pracovné predplatné alebo vlastný účet, prípadne si vytvoriť [bezplatnú skúšobnú verziu](https://aka.ms/azurefreetrial) a začať.
- **Povolenie na vytváranie prostriedkov Azure**: Pre väčšinu cvičení by ste mali mať aspoň prístup **Contributor** k cieľovému predplatnému alebo skupine prostriedkov. V niektorých kapitolách sa môže predpokladať aj možnosť vytvárať skupiny prostriedkov, spravované identity a priradenia RBAC.
- [**Účet GitHub**](https://github.com): Hodí sa na vytvorenie forkovanej kópie úložiska, sledovanie vlastných zmien a používanie GitHub Codespaces vo workshope.
- **Predpoklady pre spustenie šablón**: Niektoré šablóny vyžadujú lokálne nástroje, napríklad Node.js, Python, Java alebo Docker. Pred začiatkom spustite overovací nástroj nastavenia, aby ste včas odhalili chýbajúce nástroje.
- **Základná znalosť terminálu**: Nemusíte byť odborníkom, no mali by ste vedieť spúšťať príkazy, ako napríklad `git clone`, `azd auth login`a `azd up`.

> **Práca v podnikovom predplatnom?**
> Ak vaše prostredie Azure spravuje správca, vopred si overte, či môžete nasadzovať prostriedky v predplatnom alebo skupine prostriedkov, ktoré chcete použiť. Ak nie, pred začiatkom požiadajte o testovacie predplatné alebo prístup Contributor.

> **Ste v Azure noví??**
> Začnite s vlastnou skúšobnou verziou Azure alebo predplatným s platbou podľa používania na stránke https://aka.ms/azurefreetrial a budete môcť dokončiť všetky cvičenia bez čakania na schválenia na úrovni tenanta.

## 🗺️ Mapa kurzu: rýchla navigácia podľa kapitol

Každá kapitola má vlastný súbor README s cieľmi vzdelávania, rýchlym začiatkom a cvičeniami:

| Kapitola | Téma | Lekcie | Trvanie | Náročnosť |
|---------|-------|---------|----------|------------|
| **[Kapitola 1: Základy](docs/chapter-01-foundation/README.md)** | Začíname | [Základy AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Inštalácia](docs/chapter-01-foundation/installation.md) &#124; [Prvý projekt](docs/chapter-01-foundation/first-project.md) | 30 – 45 min | ⭐ |
| **[Kapitola 2: Vývoj AI](docs/chapter-02-ai-development/README.md)** | Aplikácie zamerané na AI | [Integrácia Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenti AI](docs/chapter-02-ai-development/agents.md) &#124; [Nasadenie modelov](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1 – 2 h | ⭐⭐ |
| **[Kapitola 3: Konfigurácia](docs/chapter-03-configuration/README.md)** | Overovanie a zabezpečenie | [Konfigurácia](docs/chapter-03-configuration/configuration.md) &#124; [Overovanie a zabezpečenie](docs/chapter-03-configuration/authsecurity.md) | 45 – 60 min | ⭐⭐ |
| **[Kapitola 4: Infraštruktúra](docs/chapter-04-infrastructure/README.md)** | IaC a nasadzovanie | [Príručka nasadzovania](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Zriaďovanie](docs/chapter-04-infrastructure/provisioning.md) | 1 – 1,5 h | ⭐⭐⭐ |
| **[Kapitola 5: Viacerí agenti](docs/chapter-05-multi-agent/README.md)** | Riešenia s agentmi AI | [Scenár maloobchodu](examples/retail-scenario.md) &#124; [Vzory koordinácie](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2 – 3 h | ⭐⭐⭐⭐ |
| **[Kapitola 6: Príprava pred nasadením](docs/chapter-06-pre-deployment/README.md)** | Plánovanie a overovanie | [Predbežné kontroly](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Plánovanie kapacity](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Výber SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 h | ⭐⭐ |
| **[Kapitola 7: Riešenie problémov](docs/chapter-07-troubleshooting/README.md)** | Ladenie a opravy | [Bežné problémy](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Ladenie](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problémy s AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1 – 1,5 h | ⭐⭐ |
| **[Kapitola 8: Produkcia](docs/chapter-08-production/README.md)** | Podnikové vzory | [Postupy pre produkčné prostredie](docs/chapter-08-production/production-ai-practices.md) | 2 – 3 h | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktické laboratórne cvičenie | [Úvod](workshop/docs/instructions/0-Introduction.md) &#124; [Výber](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Overovanie](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Rozbor](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurácia](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Prispôsobenie](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Odstránenie nasadenia](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Zhrnutie](workshop/docs/instructions/7-Wrap-up.md) | 3 – 4 h | ⭐⭐ |

**Celkové trvanie kurzu:** ~10 – 14 hodín | **Postupné rozvíjanie zručností:** Začiatočník → pripravený na produkčné prostredie

---

## 📚 Vzdelávacie kapitoly

*Vyberte si študijnú cestu podľa svojich skúseností a cieľov*

### 🚀 Kapitola 1: Základy a rýchly začiatok
**Predpoklady**: Predplatné Azure, základná znalosť príkazového riadka  
**Trvanie**: 30 – 45 minút  
**Náročnosť**: ⭐

#### Čo sa naučíte
- Pochopiť základy Azure Developer CLI
- Nainštalovať AZD na svoju platformu
- Úspešne vykonať prvé nasadenie

#### Vzdelávacie zdroje
- **🎯 Začnite tu**: [Čo je Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teória**: [Základy AZD](docs/chapter-01-foundation/azd-basics.md) – základné koncepty a terminológia
- **⚙️ Nastavenie**: [Inštalácia a nastavenie](docs/chapter-01-foundation/installation.md) – príručky pre konkrétne platformy
- **🛠️ Praktické cvičenie**: [Váš prvý projekt](docs/chapter-01-foundation/first-project.md) – návod krok za krokom
- **📋 Rýchla referencia**: [Prehľad príkazov](resources/cheat-sheet.md)

#### Praktické cvičenia
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Výsledok kapitoly**: Úspešne nasadiť jednoduchú webovú aplikáciu do Azure pomocou AZD

**✅ Overenie úspešného dokončenia:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Časová náročnosť:** 30 – 45 minút  
**📈 Úroveň zručností po dokončení:** Dokáže samostatne nasadzovať základné aplikácie

---

### 🤖 Kapitola 2: Vývoj zameraný na AI (Odporúčané pre vývojárov AI)
**Predpoklady**: Dokončená kapitola 1  
**Trvanie**: 1 – 2 hodiny  
**Náročnosť**: ⭐⭐

#### Čo sa naučíte
- Integrácia Microsoft Foundry s AZD
- Nasadzovanie aplikácií využívajúcich AI
- Pochopenie konfigurácií služieb AI

#### Vzdelávacie zdroje
- **🎯 Začnite tu**: [Integrácia Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenti AI**: [Príručka k agentom AI](docs/chapter-02-ai-development/agents.md) – nasadzujte inteligentných agentov pomocou AZD
- **📖 Vzory**: [Nasadenie modelov AI](docs/chapter-02-ai-development/ai-model-deployment.md) – nasadzujte a spravujte modely AI
- **🛠️ Workshop**: [Laboratórne cvičenie AI](docs/chapter-02-ai-development/ai-workshop-lab.md) – pripravte svoje riešenia AI na používanie s AZD
- **🎥 Interaktívna príručka**: [Materiály workshopu](workshop/README.md) – výučba v prehliadači pomocou MkDocs * Prostredie DevContainer
- **📋 Šablóny**: [Šablóny Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Príklady**: [Príklady nasadenia AZD](examples/README.md)

#### Praktické cvičenia
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Výsledok kapitoly**: Nasadiť a nakonfigurovať chatovaciu aplikáciu využívajúcu AI s funkciami RAG

**✅ Overenie úspešného dokončenia:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Časová náročnosť:** 1 – 2 hodiny  
**📈 Úroveň zručností po dokončení:** Dokáže nasadzovať aplikácie AI a identifikovať ďalšie požiadavky na pripravenosť do produkcie
**💰 Prehľad nákladov:** Pochopiť $80-150/mesačné náklady na vývoj a $300-3500/mesačné náklady na produkčnú prevádzku

#### 💰 Náklady na nasadzovanie AI

**Vývojové prostredie (Odhadované $80-150/mesiac):**
- Modely Microsoft Foundry (Platba podľa používania): $0-50/mesiac (podľa využitia tokenov)
- AI Search (Základná úroveň): $75/mesiac
- Container Apps (Spotrebná úroveň): $0-20/mesiac
- Úložisko (Štandardné): $1-5/mesiac

**Produkčné prostredie (Odhadované $300-3,500+/mesiac):**
- Modely Microsoft Foundry (PTU pre konzistentný výkon): $3,000+/mesiac ALEBO platba podľa používania pri vysokom objeme
- AI Search (Štandardná úroveň): $250/mesiac
- Container Apps (Vyhradené): $50-100/mesiac
- Application Insights: $5-50/mesiac
- Úložisko (Premium): $10-50/mesiac

**💡 Tipy na optimalizáciu nákladov:**
- Skontrolujte ceny inferencie modelov a kredity priradené k vášmu účtu; Azure OpenAI neposkytuje univerzálny bezplatný mesačný limit 50 000 tokenov
- Spustite `azd down` na odstránenie prostriedkov, keď ich už nepotrebujete, po kontrole vybraného prostredia
- Začnite s fakturáciou podľa spotreby a na PTU prejdite až v produkčnom prostredí
- Použite `azd provision --preview` na kontrolu plánovanej infraštruktúry a potom vypočítajte cenu výsledných prostriedkov pomocou kalkulačky cien Azure
- Zapnite automatické škálovanie: platíte iba za skutočné využitie

**Monitorovanie nákladov:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapitola 3: Konfigurácia a overovanie
**Predpoklady**: Dokončená kapitola 1  
**Trvanie**: 45 – 60 minút  
**Náročnosť**: ⭐⭐

#### Čo sa naučíte
- Konfigurácia a správa prostredí
- Osvedčené postupy autentifikácie a zabezpečenia
- Pomenúvanie a organizácia prostriedkov

#### Vzdelávacie zdroje
- **📖 Konfigurácia**: [Príručka konfigurácie](docs/chapter-03-configuration/configuration.md) - Nastavenie prostredia
- **🔐 Zabezpečenie**: [Vzory autentifikácie a spravovaná identita](docs/chapter-03-configuration/authsecurity.md) - Vzory autentifikácie
- **📝 Príklady**: [Príklad databázovej aplikácie](examples/database-app/README.md) - Príklady databázových aplikácií AZD

#### Praktické cvičenia
- Konfigurácia viacerých prostredí (dev, staging, prod)
- Nastavenie autentifikácie pomocou spravovanej identity
- Implementácia konfigurácií špecifických pre jednotlivé prostredia

**💡 Výsledok kapitoly**: Správa viacerých prostredí so správnou autentifikáciou a zabezpečením

---

### 🏗️ Kapitola 4: Infraštruktúra ako kód a nasadzovanie
**Požiadavky**: Dokončené kapitoly 1 – 3  
**Trvanie**: 1 – 1,5 hodiny  
**Náročnosť**: ⭐⭐⭐

#### Čo sa naučíte
- Pokročilé vzory nasadzovania
- Infraštruktúra ako kód pomocou Bicep
- Stratégie zriaďovania prostriedkov

#### Vzdelávacie zdroje
- **📖 Nasadzovanie**: [Príručka nasadzovania](docs/chapter-04-infrastructure/deployment-guide.md) - Kompletné pracovné postupy
- **🏗️ Zriaďovanie**: [Zriaďovanie prostriedkov](docs/chapter-04-infrastructure/provisioning.md) - Správa prostriedkov Azure
- **📝 Príklady**: [Príklad aplikácie Container App](../../examples/container-app) - Nasadzovanie kontajnerizovaných aplikácií

#### Praktické cvičenia
- Vytváranie vlastných šablón Bicep
- Nasadzovanie aplikácií s viacerými službami
- Implementácia stratégií nasadzovania blue-green

**💡 Výsledok kapitoly**: Nasadzovanie komplexných aplikácií s viacerými službami pomocou vlastných šablón infraštruktúry

---

### 🎯 Kapitola 5: Riešenia s viacerými agentmi AI (Pokročilé)
**Požiadavky**: Dokončené kapitoly 1 – 2  
**Trvanie**: 2 – 3 hodiny  
**Náročnosť**: ⭐⭐⭐⭐

#### Čo sa naučíte
- Vzory architektúry s viacerými agentmi
- Orchestrácia a koordinácia agentov
- Nasadzovanie AI pripravené na produkčné prostredie

#### Vzdelávacie zdroje
- **🤖 Odporúčaný návrh**: [Riešenie pre maloobchod s viacerými agentmi](examples/retail-scenario.md) - Návrh architektúry, nie kompletná aplikácia
- **🛠️ Šablóny ARM**: [Balík šablón ARM](../../examples/retail-multiagent-arm-template) - Základ infraštruktúry; skontrolujte požiadavky a chýbajúce súčasti aplikácie
- **📖 Architektúra**: [Vzory koordinácie viacerých agentov](docs/chapter-06-pre-deployment/coordination-patterns.md) - Vzory

#### Praktické cvičenia
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Výsledok kapitoly**: Pochopenie návrhu systémov s viacerými agentmi a identifikácia implementačných, validačných a prevádzkových úloh, ktoré treba vykonať nad rámec základu infraštruktúry

---

### 🔍 Kapitola 6: Overovanie a plánovanie pred nasadením
**Požiadavky**: Dokončená kapitola 4  
**Trvanie**: 1 hodina  
**Náročnosť**: ⭐⭐

#### Čo sa naučíte
- Plánovanie kapacity a overovanie prostriedkov
- Stratégie výberu SKU
- Kontroly pred nasadením a automatizácia

#### Vzdelávacie zdroje
- **📊 Plánovanie**: [Plánovanie kapacity](docs/chapter-06-pre-deployment/capacity-planning.md) - Overovanie prostriedkov
- **💰 Výber**: [Výber SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Cenovo výhodné možnosti
- **✅ Overovanie**: [Kontroly pred nasadením](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatizované skripty

#### Praktické cvičenia
- Spustenie skriptov na overenie kapacity
- Optimalizácia výberu SKU z hľadiska nákladov
- Implementácia automatizovaných kontrol pred nasadením

**💡 Výsledok kapitoly**: Overenie a optimalizácia nasadení pred ich spustením

---

### 🚨 Kapitola 7: Riešenie problémov a ladenie
**Požiadavky**: Dokončená ľubovoľná kapitola o nasadzovaní  
**Trvanie**: 1 – 1,5 hodiny  
**Náročnosť**: ⭐⭐

#### Čo sa naučíte
- Systematické prístupy k ladeniu
- Bežné problémy a riešenia
- Riešenie problémov špecifických pre AI

#### Vzdelávacie zdroje
- **🔧 Bežné problémy**: [Bežné problémy](docs/chapter-07-troubleshooting/common-issues.md) - Často kladené otázky a riešenia
- **🕵️ Ladenie**: [Príručka ladenia](docs/chapter-07-troubleshooting/debugging.md) - Postupy krok za krokom
- **🤖 Problémy s AI**: [Riešenie problémov špecifických pre AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problémy so službami AI

#### Praktické cvičenia
- Diagnostika zlyhaní nasadenia
- Riešenie problémov s autentifikáciou
- Ladenie pripojenia k službám AI

**💡 Výsledok kapitoly**: Samostatná diagnostika a riešenie bežných problémov s nasadzovaním

---

### 🏢 Kapitola 8: Produkčné a podnikové vzory
**Požiadavky**: Dokončené kapitoly 1 – 4  
**Trvanie**: 2 – 3 hodiny  
**Náročnosť**: ⭐⭐⭐⭐

#### Čo sa naučíte
- Stratégie nasadzovania do produkčného prostredia
- Vzory podnikového zabezpečenia
- Monitorovanie a optimalizácia nákladov

#### Vzdelávacie zdroje
- **🏭 Produkčné prostredie**: [Osvedčené postupy pre produkčné prostredie AI](docs/chapter-08-production/production-ai-practices.md) - Podnikové vzory
- **📝 Príklady**: [Príklad mikroslužieb](../../examples/microservices) - Komplexné architektúry
- **📊 Monitorovanie**: [Integrácia služby Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitorovanie

#### Praktické cvičenia
- Implementácia vzorov podnikového zabezpečenia
- Nastavenie komplexného monitorovania
- Nasadenie do produkčného prostredia so správnym riadením

**💡 Výsledok kapitoly**: Nasadzovanie aplikácií pripravených pre podnikové prostredie s kompletnými produkčnými funkciami

---

## 🎓 Prehľad workshopu: Praktické vzdelávanie

> **⚠️ STAV WORKSHOPU: Aktívny vývoj**  
> Materiály workshopu sa v súčasnosti vyvíjajú a dolaďujú. Základné moduly sú funkčné, niektoré pokročilé časti však ešte nie sú dokončené. Aktívne pracujeme na doplnení celého obsahu. [Sledovať priebeh →](workshop/README.md)

### Interaktívne materiály workshopu
**Komplexné praktické vzdelávanie s nástrojmi v prehliadači a riadenými cvičeniami**

Naše materiály workshopu poskytujú štruktúrovanú, interaktívnu vzdelávaciu skúsenosť, ktorá dopĺňa vyššie uvedené učebné osnovy rozdelené do kapitol. Workshop je určený na samostatné štúdium aj na lekcie vedené lektorom.

#### 🛠️ Funkcie workshopu
- **Rozhranie v prehliadači**: Kompletný workshop založený na MkDocs s vyhľadávaním, kopírovaním a motívmi
- **Integrácia s GitHub Codespaces**: Nastavenie vývojového prostredia jedným kliknutím
- **Štruktúrovaná vzdelávacia cesta**: Cvičenia vedené v 8 moduloch (Celkovo 3 – 4 hodiny)
- **Postupná metodika**: Úvod → Výber → Overenie → Rozbor → Konfigurácia → Prispôsobenie → Odstránenie → Zhrnutie
- **Interaktívne prostredie DevContainer**: Vopred nakonfigurované nástroje a závislosti

#### 📚 Štruktúra modulov workshopu
Workshop využíva **postupnú metodiku s 8 modulmi** ktorá vás prevedie od objavovania až po zvládnutie nasadzovania:

| Modul | Téma | Čo budete robiť | Trvanie |
|--------|-------|----------------|----------|
| **0. Úvod** | Prehľad workshopu | Oboznámenie sa s cieľmi vzdelávania, požiadavkami a štruktúrou workshopu | 15 min |
| **1. Výber** | Objavovanie šablón | Preskúmanie šablón AZD a výber správnej šablóny AI pre váš scenár | 20 min |
| **2. Overenie** | Nasadenie a overenie | Nasadenie šablóny pomocou `azd up` a overenie funkčnosti infraštruktúry | 30 min |
| **3. Rozbor** | Pochopenie štruktúry | Preskúmanie architektúry šablóny, súborov Bicep a organizácie kódu pomocou GitHub Copilot | 30 min |
| **4. Konfigurácia** | Podrobný prehľad azure.yaml | Zvládnutie `azure.yaml` konfigurácie, hákov životného cyklu a premenných prostredia | 30 min |
| **5. Prispôsobenie** | Prispôsobte si ho | Povolenie AI Search, trasovania a vyhodnocovania a prispôsobenie pre váš scenár | 45 min |
| **6. Odstránenie** | Vyčistenie | Bezpečné zrušenie zriadenia prostriedkov pomocou `azd down --purge` | 15 min |
| **7. Zhrnutie** | Ďalšie kroky | Zhrnutie dosiahnutých výsledkov a kľúčových pojmov a pokračovanie vo vzdelávaní | 15 min |

**Priebeh workshopu:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Začíname s workshopom
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Výsledky vzdelávania vo workshope
Po absolvovaní workshopu budú účastníci vedieť:
- **Nasadzovať produkčné aplikácie AI**: Používať AZD so službami Microsoft Foundry
- **Zvládnuť architektúry s viacerými agentmi**: Implementovať koordinované riešenia s agentmi AI
- **Implementovať osvedčené postupy zabezpečenia**: Konfigurovať autentifikáciu a riadenie prístupu
- **Optimalizovať škálovanie**: Navrhovať cenovo efektívne a výkonné nasadenia
- **Riešiť problémy s nasadzovaním**: Samostatne riešiť bežné problémy

#### 📖 Zdroje workshopu
- **🎥 Interaktívna príručka**: [Materiály workshopu](workshop/README.md) - Vzdelávacie prostredie v prehliadači
- **📋 Pokyny pre jednotlivé moduly**:
  - [0. Úvod](workshop/docs/instructions/0-Introduction.md) - Prehľad a ciele workshopu
  - [1. Výber](workshop/docs/instructions/1-Select-AI-Template.md) - Vyhľadanie a výber šablón AI
  - [2. Overenie](workshop/docs/instructions/2-Validate-AI-Template.md) - Nasadenie a overenie šablón
  - [3. Rozbor](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Preskúmanie architektúry šablóny
  - [4. Konfigurácia](workshop/docs/instructions/4-Configure-AI-Template.md) - Zvládnutie azure.yaml
  - [5. Prispôsobenie](workshop/docs/instructions/5-Customize-AI-Template.md) - Prispôsobenie pre váš scenár
  - [6. Odstránenie](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Vyčistenie prostriedkov
  - [7. Zhrnutie](workshop/docs/instructions/7-Wrap-up.md) - Prehľad a ďalšie kroky
- **🛠️ Laboratórium workshopu AI**: [Laboratórium workshopu AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Cvičenia zamerané na AI
- **💡 Rýchly štart**: [Príručka nastavenia workshopu](workshop/README.md#browser-based-guide) - Konfigurácia prostredia

**Ideálne pre**: Podnikové školenia, univerzitné kurzy, samostatné štúdium a intenzívne kurzy pre vývojárov.

---

## 📖 Podrobný prehľad: Možnosti AZD

Okrem základných funkcií ponúka AZD výkonné možnosti pre nasadzovanie do produkčného prostredia:

- **Nasadzovanie založené na šablónach** - Používajte vopred vytvorené šablóny pre bežné vzory aplikácií
- **Infraštruktúra ako kód** - Spravujte prostriedky Azure pomocou Bicep alebo Terraform  
- **Integrované pracovné postupy** - Jednoducho zriaďujte, nasadzujte a monitorujte aplikácie
- **Prispôsobené vývojárom** - Optimalizované pre produktivitu a používateľskú skúsenosť vývojárov

### **AZD + Microsoft Foundry: ideálne pre nasadzovanie AI**

**Prečo používať AZD pre riešenia AI?** AZD pomáha riešiť hlavné výzvy, ktorým čelia vývojári AI:

- **Šablóny pripravené na AI** - Vopred nakonfigurované šablóny pre modely Microsoft Foundry, služby Azure AI a úlohy strojového učenia
- **Zabezpečené nasadzovanie AI** - Zabudované vzory zabezpečenia pre služby AI, kľúče API a koncové body modelov  
- **Produkčné vzory AI** - Osvedčené postupy pre škálovateľné a cenovo efektívne nasadzovanie aplikácií AI
- **Komplexné pracovné postupy AI** - Od vývoja modelu až po nasadenie do produkcie so správnym monitorovaním
- **Optimalizácia nákladov** - Inteligentné prideľovanie prostriedkov a stratégie škálovania pre úlohy AI
- **Integrácia Microsoft Foundry** - Jednoduché pripojenie ku katalógu modelov a koncovým bodom Microsoft Foundry

---

## 🎯 Knižnica šablón a príkladov

### Odporúčané: Šablóny Microsoft Foundry
**Začnite tu, ak nasadzujete aplikácie AI!**

> **Poznámka:** Tieto šablóny predstavujú rôzne vzory AI. Niektoré pochádzajú z externého projektu Azure Samples, iné sú lokálne implementácie.

| Šablóna | Kapitola | Náročnosť | Služby | Typ |
|----------|---------|------------|----------|------|
| [**Začíname s četom AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapitola 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Externá |
| [**Začíname s agentmi AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitola 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Externá |
| [**Ukážka Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitola 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (predvolené) + Storage | Externá |
| [**Rýchly štart aplikácie OpenAI Chat**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitola 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Externá |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitola 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Externá |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapitola 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Externá |
| [**Riešenie pre maloobchod s viacerými agentmi**](examples/retail-scenario.md) | Kapitola 5 | ⭐⭐⭐⭐ | Navrhovaná architektúra a základ infraštruktúry; vyžaduje implementáciu aplikácie | **Lokálny návrh** |

### Odporúčané: Kompletné vzdelávacie scenáre
**Vzdelávacie šablóny priradené ku kapitolám; overte stav každého nadradeného projektu**

Úložiská `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, ako aj `contoso-chat` boli **archivované**
pri kontrole 10. decembra 2026. Ich odkazy uvedené nižšie sú historické referencie,
nie odporúčaniami pre udržiavané nasadenie. Použite
[lokálne aplikácie](examples/README.md) alebo aktívnu šablónu, ktorej požiadavky
ste si preverili. Žiadna externá šablóna tu nie je certifikovaná ako pripravená na produkčné prostredie.

| Šablóna | Vzdelávacia kapitola | Náročnosť | Kľúčové poznatky |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitola 2 | ⭐ | Základné vzory nasadzovania AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitola 2 | ⭐⭐ | Implementácia RAG pomocou Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitola 2 | ⭐⭐ | Chat s podporou agentov a testy vyhodnocovania špecifické pre ukážku |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitola 5 | ⭐⭐⭐ | Rámec agentov a volanie funkcií |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapitola 8 | ⭐⭐⭐ | Orchestrácia podnikovej AI |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapitola 5 | ⭐⭐⭐⭐ | Architektúra viacerých agentov so zákazníckym agentom a agentom zásob |

### Typ učenia na príkladoch

> **📌 Lokálne a externé príklady:**  
> **Lokálne príklady** (v tomto repozitári) = Pozrite si súbor README príkladu, kde nájdete stav implementácie a požiadavky
> **Externé príklady** (Ukážky Azure) = Klonujte z prepojených repozitárov

#### Lokálne príklady (Pripravené na použitie)
- [**Riešenie s viacerými maloobchodnými agentmi**](examples/retail-scenario.md) - Návrh architektúry s kostrou infraštruktúry ARM
  - Navrhované roly zákazníckeho agenta a agenta zásob
  - Monitorovanie, vyhodnocovanie a kód aplikácie treba implementovať a overiť
  - Samotné zriadenie prostriedkov nevytvorí funkčnú maloobchodnú aplikáciu

#### Lokálne príklady – kontajnerové aplikácie (Kapitoly 2 – 5)
**Komplexné príklady nasadenia kontajnerov v tomto repozitári:**
- [**Príklady aplikácií v kontajneroch**](examples/container-app/README.md) - Kompletný sprievodca nasadzovaním kontajnerizovaných aplikácií
  - [Jednoduché rozhranie Flask API](../../examples/container-app/simple-flask-api) - Základné REST API s automatickým škálovaním na nulu
  - [Architektúra mikroslužieb](../../examples/container-app/microservices) - Ukážka na učenie s dvoma službami; ďalšie úpravy sú potrebné na pripravenosť do produkcie
  - Vzory rýchleho spustenia, produkčného a pokročilého nasadenia
  - Pokyny na monitorovanie, zabezpečenie a optimalizáciu nákladov

#### Externé príklady – jednoduché aplikácie (Kapitoly 1 – 2)
**Historické referencie a aktívny príklad kontajnerovej aplikácie (pred použitím skontrolujte stav):**
- [Jednoduchá webová aplikácia – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Základné vzory nasadenia
- [Statická webová lokalita – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Nasadenie statického obsahu
- [Kontajnerová aplikácia – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Nasadenie REST API

#### Externé príklady – integrácia databáz (Kapitoly 3 – 4)  
- [Databázová aplikácia – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Vzory pripojenia k databáze
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Bezserverový pracovný postup s údajmi

#### Externé príklady – pokročilé vzory (Kapitoly 4 – 8)
- [Mikroslužby v jazyku Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architektúry s viacerými službami
- [Úlohy Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Spracovanie úloh na pozadí  
- [Podnikový kanál ML](https://github.com/Azure/mlops-v2) - Referenčné vzory MLOps; nejde o šablónu AZD pripravenú na okamžité použitie

### Kolekcie externých šablón
- [**Oficiálna galéria šablón AZD**](https://azure.github.io/awesome-azd/) - Vybraná kolekcia oficiálnych šablón a šablón od komunity
- [**Šablóny Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentácia šablón v Microsoft Learn
- [**Adresár s príkladmi**](examples/README.md) - Lokálne učebné príklady s podrobnými vysvetleniami

---

## 📚 Učebné zdroje a referencie

### Rýchle referencie
- [**Prehľad príkazov**](resources/cheat-sheet.md) - Základné príkazy azd usporiadané podľa kapitol
- [**Slovník pojmov**](resources/glossary.md) - Terminológia Azure a azd  
- [**Časté otázky**](resources/faq.md) - Bežné otázky usporiadané podľa učebných kapitol
- [**Študijná príručka**](resources/study-guide.md) - Komplexné praktické cvičenia

### Praktické workshopy
- [**Laboratórium AI workshopu**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Umožnite nasadzovanie riešení AI pomocou AZD (2 – 3 hodiny)
- [**Interaktívny workshop**](workshop/README.md) - Riadené cvičenia v 8 moduloch s MkDocs a GitHub Codespaces
  - Postup: Úvod → Výber → Overenie → Rozbor → Konfigurácia → Prispôsobenie → Odstránenie → Zhrnutie

### Externé učebné zdroje
- [Dokumentácia Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrum architektúry Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulačka cien Azure](https://azure.microsoft.com/pricing/calculator/)
- [Stav Azure](https://status.azure.com/)

### Zručnosti AI agentov pre váš editor
- [**Zručnosti Microsoft Azure na skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 otvorených zručností agentov pre Azure AI, Foundry, nasadzovanie, diagnostiku, optimalizáciu nákladov a ďalšie oblasti. Nainštalujte si ich v GitHub Copilot, Cursor, Claude Code alebo v ľubovoľnom podporovanom agentovi:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Stručný sprievodca riešením problémov

**Bežné problémy začiatočníkov a okamžité riešenia:**

<details>
<summary><strong>❌ „azd: command not found“</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ „No subscription found“ alebo „Subscription not set“</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ „InsufficientQuota“ alebo „Quota exceeded“</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ Príkaz „azd up“ zlyhá v polovici</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ „Authentication failed“ alebo „Token expired“</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ „Resource already exists“ alebo konflikt názvov</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Nasadzovanie šablóny trvá príliš dlho</strong></summary>

**Bežné čakacie doby:**
- Jednoduchá webová aplikácia: 5 – 10 minút
- Aplikácia s databázou: 10 – 15 minút
- Aplikácie AI: 15 – 25 minút (Zriadenie OpenAI je pomalé)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Permission denied“ alebo „Forbidden“</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Nedá sa nájsť URL nasadenej aplikácie</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Úplné zdroje na riešenie problémov

- **Sprievodca bežnými problémami:** [Podrobné riešenia](docs/chapter-07-troubleshooting/common-issues.md)
- **Problémy špecifické pre AI:** [Riešenie problémov s AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Sprievodca ladením:** [Ladenie krok za krokom](docs/chapter-07-troubleshooting/debugging.md)
- **Získajte pomoc:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Dokončenie kurzu a certifikácia

### Sledovanie pokroku
Sledujte svoj učebný pokrok v jednotlivých kapitolách:

- [ ] **Kapitola 1**: Základy a rýchly štart ✅
- [ ] **Kapitola 2**: Vývoj s prioritou AI ✅  
- [ ] **Kapitola 3**: Konfigurácia a overovanie totožnosti ✅
- [ ] **Kapitola 4**: Infraštruktúra ako kód a nasadenie ✅
- [ ] **Kapitola 5**: Riešenia AI s viacerými agentmi ✅
- [ ] **Kapitola 6**: Overenie a plánovanie pred nasadením ✅
- [ ] **Kapitola 7**: Riešenie problémov a ladenie ✅
- [ ] **Kapitola 8**: Produkčné a podnikové vzory ✅

### Overenie znalostí
Po dokončení každej kapitoly si overte svoje znalosti takto:
1. **Praktické cvičenie**: Dokončite praktické nasadenie z kapitoly
2. **Kontrola znalostí**: Pozrite si časť s častými otázkami pre svoju kapitolu
3. **Diskusia v komunite**: Podeľte sa o svoje skúsenosti na Azure Discord
4. **Nasledujúca kapitola**: Prejdite na ďalšiu úroveň náročnosti

### Výhody dokončenia kurzu
Po dokončení všetkých kapitol budete mať:
- **Produkčné skúsenosti**: Nasadili ste skutočné aplikácie AI v Azure
- **Odborné zručnosti**: Schopnosti nasadzovania pripravené pre podnikové prostredie  
- **Uznanie komunity**: Aktívne členstvo v komunite vývojárov Azure
- **Kariérny postup**: Žiadané odborné znalosti v oblasti nasadzovania AZD a AI

---

## 🤝 Komunita a podpora

### Získajte pomoc a podporu
- **Technické problémy**: [Nahláste chyby a požiadajte o nové funkcie](https://github.com/microsoft/azd-for-beginners/issues)
- **Otázky týkajúce sa učenia**: [Komunita Microsoft Azure na Discorde](https://discord.gg/microsoft-azure) a [![Microsoft Foundry na Discorde](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pomoc so špecifickými otázkami o AI**: Pridajte sa na [![Microsoft Foundry na Discorde](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentácia**: [Oficiálna dokumentácia Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Postrehy komunity z Microsoft Foundry na Discorde

**Témy, o ktorých diskutuje komunita:**
- Nasadenia viacerých služieb, správa poverení a pripravenosť do produkcie
- Šablóny špecifické pre AI, príručky na riešenie problémov a osvedčené postupy

**Pridajte sa k našej komunite a:**
- Podeľte sa o svoje skúsenosti s AZD + AI a získajte pomoc
- Získajte predbežný prístup k novým šablónam AI
- Prispejte k osvedčeným postupom nasadzovania AI
- Ovplyvnite budúci vývoj funkcií AI + AZD

### Prispievanie do kurzu
Radi privítame vaše príspevky! Prečítajte si [Príručku pre prispievateľov](CONTRIBUTING.md) kde nájdete podrobnosti o týchto oblastiach:
- **Vylepšenia obsahu**: Vylepšite existujúce kapitoly a príklady
- **Nové príklady**: Pridajte scenáre a šablóny z reálneho sveta  
- **Preklad**: Pomôžte udržiavať podporu viacerých jazykov
- **Hlásenia chýb**: Zlepšite presnosť a zrozumiteľnosť
- **Normy komunity**: Dodržiavajte naše pravidlá inkluzívnej komunity

---

## 📄 Informácie o kurze

### Licencia
Tento projekt je licencovaný pod licenciou MIT – podrobnosti nájdete v súbore [LICENSE](../../LICENSE) .

### Súvisiace vzdelávacie zdroje od Microsoftu

Náš tím vytvára aj ďalšie komplexné vzdelávacie kurzy:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pre začiatočníkov](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pre začiatočníkov](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pre začiatočníkov](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD pre začiatočníkov](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pre začiatočníkov](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pre začiatočníkov](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agenti pre začiatočníkov](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Séria o generatívnej AI
[![Generatívna AI pre začiatočníkov](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Základy vzdelávania
[![Strojové učenie pre začiatočníkov](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Dátová veda pre začiatočníkov](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pre začiatočníkov](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kybernetická bezpečnosť pre začiatočníkov](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Vývoj webových aplikácií pre začiatočníkov](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pre začiatočníkov](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Vývoj XR pre začiatočníkov](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Séria Copilot
[![Copilot na párové programovanie s AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pre C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Dobrodružstvo s Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigácia v kurze

**🚀 Ste pripravení začať sa učiť?**

**Začiatočníci**: Začnite s [Kapitola 1: Základy a rýchly štart](#-chapter-1-foundation--quick-start)  
**Vývojári AI**: Prejdite na [Kapitola 2: Vývoj s AI na prvom mieste](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Skúsení vývojári**: Začnite s [Kapitola 3: Konfigurácia a overovanie](#️-chapter-3-configuration--authentication)

**Ďalšie kroky**: [Začnite 1. kapitolu – Základy AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->