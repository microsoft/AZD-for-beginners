# AZD pro začátečníky: strukturovaná cesta učením

![AZD pro začátečníky](../../translated_images/cs/azdbeginners.5527441dd9f74068.webp) 

[![Sledující na GitHubu](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forky na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Hvězdičky na GitHubu](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatické překlady (Vždy aktuální)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabština](../ar/README.md) | [Bengálština](../bn/README.md) | [Bulharština](../bg/README.md) | [Barmština (Myanmar)](../my/README.md) | [Čínština (zjednodušená)](../zh-CN/README.md) | [Čínština (tradiční, Hongkong)](../zh-HK/README.md) | [Čínština (tradiční, Macao)](../zh-MO/README.md) | [Čínština (tradiční, Tchaj-wan)](../zh-TW/README.md) | [Chorvatština](../hr/README.md) | [Čeština](./README.md) | [Dánština](../da/README.md) | [Nizozemština](../nl/README.md) | [Estonština](../et/README.md) | [Finština](../fi/README.md) | [Francouzština](../fr/README.md) | [Němčina](../de/README.md) | [Řečtina](../el/README.md) | [Hebrejština](../he/README.md) | [Hindština](../hi/README.md) | [Maďarština](../hu/README.md) | [Indonéština](../id/README.md) | [Italština](../it/README.md) | [Japonština](../ja/README.md) | [Kannadština](../kn/README.md) | [Khmerština](../km/README.md) | [Korejština](../ko/README.md) | [Litevština](../lt/README.md) | [Malajština](../ms/README.md) | [Malajálamština](../ml/README.md) | [Maráthština](../mr/README.md) | [Nepálština](../ne/README.md) | [Nigerijská pidžinová angličtina](../pcm/README.md) | [Norština](../no/README.md) | [Perština (Fársí)](../fa/README.md) | [Polština](../pl/README.md) | [Portugalština (Brazílie)](../pt-BR/README.md) | [Portugalština (Portugalsko)](../pt-PT/README.md) | [Paňdžábština (písmo gurmukhi)](../pa/README.md) | [Rumunština](../ro/README.md) | [Ruština](../ru/README.md) | [Srbština (cyrilice)](../sr/README.md) | [Slovenština](../sk/README.md) | [Slovinština](../sl/README.md) | [Španělština](../es/README.md) | [Svahilština](../sw/README.md) | [Švédština](../sv/README.md) | [Tagalog (Filipínština)](../tl/README.md) | [Tamilština](../ta/README.md) | [Telugština](../te/README.md) | [Thajština](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinština](../uk/README.md) | [Urdština](../ur/README.md) | [Vietnamština](../vi/README.md)

> **Raději klonuji lokálně?**
>
> Toto úložiště obsahuje překlady do více než 50 jazyků, což výrazně zvětšuje velikost stahování. Chcete-li klonovat bez překladů, použijte řídké načítání:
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
> Získáte tak vše potřebné k absolvování kurzu a stahování bude mnohem rychlejší.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Co je nového v azd Today

> **Základní stav ověření ukázek (2026-12-10):** Nejnovější stabilní hlavní vydání je
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Toto vydání mění substituci proměnných prostředí tak, aby zachovávala uvozovky, zpětná lomítka
> a nové řádky v parametrech Bicep/a Terraformu. Stávající kanály by měly být znovu spuštěny
> `azd pipeline config` a vygenerované změny zkontrolovány. Nová podpora
> `azd infra generate` poskytovatelů rozšíření zůstává ve stavu **verze Preview**.
> Podívejte se na [záznam ověření ukázek](examples/VALIDATION.md) a zjistěte, co bylo skutečně
> zkontrolováno; kontrola vydání není důkazem úspěšného nasazení do cloudu.

### Co znamenají prosincové kontroly ukázek pro vaše studium

Začněte se [čtyřmi ukázkami lokálních aplikací](examples/README.md), pro které jsou k dispozici
datované důkazy o ověření v Azure. Prošly také inventář maloobchodního zboží a volání embeddingů,
ale úplné nasazení maloobchodního řešení do více oblastí je stále blokováno;
jeho kontejnery jsou zástupné, nejde o funkční aplikaci s více agenty.

Úplný obraz Bookworm [vývojového kontejneru](docs/chapter-01-foundation/dev-containers.md)
se sestaví. Výchozí nastavení po vytvoření narazilo v ověřovací síti na chyby TLS veřejného PyPI;
nastavení dokončilo explicitní zrcadlo s ověřením certifikátu. Z deseti připnutých
externích úložišť bylo dokončeno 11 z 20 kontrol sestavení/a devět
jich zůstává blokováno. Tyto výsledky nepotvrzují nasazení externích řešení do Azure.
Použijte [studijní příručku](resources/study-guide.md) pro procvičování a
[záznam ověření](examples/VALIDATION.md) pro přesné důkazy a omezení.

> 📌 **Aktualizace Foundry GA (2026-11-09):** Balíček **`microsoft.foundry` verze 1.0 je obecně dostupný**, oznámeno [5. listopadu 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Použijte **`azd >= 1.37.0`** a nainstalujte jej pomocí `azd ext install microsoft.foundry`. Postupujte podle [návodu k hostovanému agentovi](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) pro nastavení, místní testování a nasazení. Tato aktualizace vychází z publikovaných pokynů, nikoli z živého nasazení Azure; dostupnost balíčku GA neznamená, že jsou obecně dostupné všechny volitelné funkce, rozšíření nebo sady SDK.

Azure Developer CLI podporuje mnoho typů aplikací, včetně webových aplikací, rozhraní API a agentů AI, prostřednictvím podporovaných hostitelů, šablon a rozšíření.

Co to znamená pro vás:

- **Balíček GA pro vývoj ve Foundry.** `microsoft.foundry` nainstaluje sedm základních rozšíření, včetně agentů, projektů a Agent Inspector. Kód agentů a nastavení nasazení zůstávají pohromadě v `azure.yaml`.
- **Testujte místně a potom nasaďte svůj kód.** Použijte `azd ai agent init --deploy-mode code`, `azd provision`, a `azd ai agent run` k prohlížení místních požadavků a odpovědí. Potom použijte `azd deploy` pro vzdálené sestavení ve Foundry bez místního sestavení kontejneru.
- **Měřte kvalitu samostatně.** Nainstalujte **`azure.ai.evaluations`** pro `azd ai eval generate`, `init`a `run start`; není součástí balíčku. Uchovávejte zkontrolované datové sady a hodnoticí kritéria spolu s kódem. U starších projektů postupujte podle [průvodce migrací vyhodnocování a optimalizace](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Znovu použijte konfiguraci v CI/CD.** Po úspěšném `azd up`nastavte kanál pomocí `azd pipeline config`. Nainstalujte balíček na runner a zachovejte vygenerované nastavení ověřování a prostředí.
- **Pohodlnější každodenní základy.** Nedávná vydání učinila příkaz `azd init` idempotentním (a bezpečným pro opakované spuštění), zajistila automatické `azd auth login` mazání zastaralých tokenů a přidala přívětivou `azd tool` výzvu při prvním nastavení.
- **Základní pracovní postup se nezměnil.** Ať nasazujete aplikaci úkolů, mikroslužbu nebo řešení AI s více agenty, příkazy jsou stejné.

> **Poznámka pro uživatele Aspire:** Microsoft nyní produkt označuje jednoduše jako **Aspire** (dříve „.NET Aspire“). Podpora Aspire v azd zůstává beze změny – změnil se pouze název.

Pokud jste azd už používali, podpora AI je přirozeným rozšířením, nikoli samostatným nástrojem nebo pokročilou cestou. Pokud začínáte od nuly, naučíte se jeden pracovní postup, který funguje pro všechno.

---

## 🚀 Co je Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** je nástroj příkazového řádku přívětivý pro vývojáře, který usnadňuje nasazování aplikací do Azure. Místo ručního vytváření a propojování desítek prostředků Azure můžete nasadit celé aplikace jediným příkazem.

### Kouzlo příkazu `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Šablona poskytuje konfiguraci aplikace a infrastruktury. Úspěšné nasazení přesto vyžaduje podporované služby,/modely, dostatečné kvóty a oprávnění, správné vstupy a ověření nasazené aplikace. `azd up` automaticky nezajistí, že bude šablona bezpečná, vyhovující předpisům nebo připravená pro produkční prostředí.

---

## ❓ Azure Developer CLI vs. Azure CLI: Jaký je rozdíl?

Tohle je nejčastější otázka začátečníků. Jednoduchá odpověď zní:

| Funkce | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Účel** | Správa jednotlivých prostředků Azure | Nasazování kompletních aplikací |
| **Přístup** | Zaměření na infrastrukturu | Zaměření na aplikace |
| **Příklad** | `az webapp create --name myapp...` | `azd up` |
| **Náročnost osvojení** | Je třeba znát služby Azure | Stačí znát svou aplikaci |
| **Nejvhodnější pro** | DevOps, infrastrukturu | Vývojáře, prototypování |

### Jednoduché přirovnání

- **Azure CLI** je jako mít všechny nástroje potřebné ke stavbě domu – kladiva, pily, hřebíky. Můžete postavit cokoli, ale musíte rozumět stavebnictví.
- **Azure Developer CLI** je jako najmout si dodavatele – popíšete, co chcete, a on se postará o realizaci.

### Kdy který použít

| Scénář | Použijte |
|----------|----------|
| „Chci rychle nasadit svou webovou aplikaci“ | `azd up` |
| „Potřebuji vytvořit pouze účet úložiště“ | `az storage account create` |
| „Vytvářím kompletní aplikaci AI“ | `azd init --template azure-search-openai-demo` |
| „Potřebuji ladit konkrétní prostředek Azure“ | `az resource show` |
| „Chci nasadit do nakonfigurovaného produkčního prostředí“ | Před nasazením zkontrolujte konfiguraci, přístup, náklady a provozní podmínky `azd up --environment production` |

### Spolupracují!

AZD a Azure CLI mají samostatné ověřování a konfiguraci. Pro AZD použijte `azd auth login` a `az login` v případě, že háček nebo diagnostický příkaz výslovně vyžaduje Azure CLI. Můžete používat oba nástroje:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Najděte šablony v Awesome AZD

Nezačínejte od nuly! **Awesome AZD** je komunitní sbírka šablon připravených k nasazení:

| Zdroj | Popis |
|----------|-------------|
| 🔗 [**Galerie Awesome AZD**](https://azure.github.io/awesome-azd/) | Procházejte více než 200 šablon s nasazením jediným kliknutím |
| 🔗 [**Odeslat šablonu**](https://github.com/Azure/awesome-azd/issues) | Přispějte komunitě vlastní šablonou |
| 🔗 [**Úložiště GitHub**](https://github.com/Azure/awesome-azd) | Dejte projektu hvězdičku a prozkoumejte zdrojový kód |

### Oblíbené šablony AI z Awesome AZD

Vyberte jednu šablonu a umístěte ji do jejího vlastního prázdného adresáře; níže uvedené příkazy jsou alternativy. Koncový `.` inicializuje daný adresář.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Začněte ve 3 krocích

Než začnete, ujistěte se, že je váš počítač připraven pro šablonu, kterou chcete nasadit:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Pokud některá požadovaná kontrola selže, nejprve problém vyřešte a pak pokračujte rychlým začátkem.

### Krok 1: Nainstalujte AZD (2 minuty)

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

### Krok 2: Ověřte se pro AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Pokud si nejste jisti, který z nich potřebujete, postupujte podle úplného průvodce nastavením v části [Instalace a nastavení](docs/chapter-01-foundation/installation.md#authentication-setup).

### Krok 3: Nasaďte svou první aplikaci

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Očekávaný výsledek: HTTP 200 s `"status": "healthy"`. Zpráva o dokončení nasazení
sama o sobě nedokazuje, že aplikace funguje. Starší `todo-nodejs-mongo`
šablona je archivovaná; pro tento rychlý start použijte udržovanou místní ukázku.

### Úklid (Nezapomeňte!)

```bash
# Review the resources before confirming their removal
azd down
```

Spusťte úklid z adresáře vybrané ukázky a před potvrzením zkontrolujte přesné prostředí
a skupinu prostředků. Ověřte odstranění v Azure; odeslaná žádost o
odstranění ještě neznamená, že bylo dokončeno. Opakovaně používané prostředky Foundry a maloobchodní nasazení ARM
vyžadují vlastní kontrolu [úklidu](examples/README.md#cleanup).
Přihlašovací údaje, soukromé identifikátory účtů a výpisy prostředí/a identifikátory prostředků
neukládejte do commitů, hlášení ani žádostí o přijetí změn.

---

## 📚 Jak používat tento kurz

Tento kurz je navržen pro **postupné učení** – začněte tam, kde se cítíte jistě, a postupujte dál:

| Vaše zkušenosti | Začněte zde |
|-----------------|------------|
| **V Azure jste úplní nováčci** | [Kapitola 1: Základy](#-chapter-1-foundation--quick-start) |
| **Azure znáte, AZD je pro vás nové** | [Kapitola 1: Základy](#-chapter-1-foundation--quick-start) |
| **Chcete nasazovat aplikace AI** | [Kapitola 2: Vývoj s důrazem na AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Chcete praktický nácvik** | [🎓 Interaktivní workshop](workshop/README.md) – řízené cvičení na 3–4 hodiny |
| **Potřebujete produkční vzory** | [Kapitola 8: Produkce a podnikové prostředí](#-chapter-8-production--enterprise-patterns) |

### Rychlé nastavení

1. **Vytvořte fork tohoto úložiště**: [![forky na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Naklonujte ho**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Získejte pomoc**: [Komunita Azure na Discordu](https://discord.com/invite/ByRwuEEgH4)

> **Chcete raději naklonovat úložiště místně??**

> Toto úložiště obsahuje více než 50 jazykových překladů, které výrazně zvětšují velikost stahování. Chcete-li naklonovat úložiště bez překladů, použijte řídké načtení:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Tím získáte vše potřebné k dokončení kurzu a stahování bude mnohem rychlejší.


## Přehled kurzu

Zvládněte Azure Developer CLI (azd) prostřednictvím strukturovaných kapitol navržených pro postupné učení. **Zvláštní důraz je kladen na nasazování aplikací AI s integrací Microsoft Foundry.**

### Proč je tento kurz pro moderní vývojáře nezbytný

Vývojáři nasazující úlohy AI obvykle potřebují rady ohledně:
- složitých architektur AI s více službami
- osvědčených postupů pro produkční nasazení AI  
- integrace a konfigurace služeb Azure AI
- optimalizace nákladů na úlohy AI
- řešení problémů specifických pro nasazení AI

### Cíle výuky

Po absolvování tohoto strukturovaného kurzu budete umět:
- **Zvládnout základy AZD**: Základní koncepty, instalace a konfigurace
- **Nasazovat aplikace AI**: Používat AZD se službami Microsoft Foundry
- **Implementovat infrastrukturu jako kód**: Spravovat prostředky Azure pomocí šablon Bicep
- **Řešit potíže s nasazením**: Řešit běžné problémy a ladit chyby
- **Optimalizovat pro produkční prostředí**: Zabezpečení, škálování, monitorování a správa nákladů
- **Vytvářet řešení s více agenty**: Nasazovat složité architektury AI

## Než začnete: účty, přístup a předpoklady

Než začnete kapitolou 1, připravte si následující. Postupy instalace uvedené dále v tomto průvodci předpokládají, že tyto základní požadavky již splňujete.

- **Předplatné Azure**: Můžete použít stávající pracovní nebo osobní předplatné, případně si vytvořit [bezplatnou zkušební verzi](https://aka.ms/azurefreetrial) a začít.
- **Oprávnění k vytváření prostředků Azure**: Pro většinu cvičení byste měli mít alespoň přístup **Přispěvatel** k cílovému předplatnému nebo skupině prostředků. Některé kapitoly mohou také předpokládat, že můžete vytvářet skupiny prostředků, spravované identity a přiřazení RBAC.
- [**Účet GitHub**](https://github.com): Hodí se k vytvoření forku úložiště, sledování vlastních změn a používání GitHub Codespaces pro workshop.
- **Předpoklady pro běhové prostředí šablon**: Některé šablony vyžadují místní nástroje, například Node.js, Python, Java nebo Docker. Před začátkem spusťte ověřovací nástroj nastavení, abyste včas odhalili chybějící nástroje.
- **Základní znalost terminálu**: Nemusíte být odborníkem, ale měli byste umět spouštět příkazy, jako jsou `git clone`, `azd auth login`a `azd up`.

> **Práce v podnikovém předplatném?**
> Pokud vaše prostředí Azure spravuje správce, předem si ověřte, že můžete nasazovat prostředky do předplatného nebo skupiny prostředků, které chcete použít. Pokud ne, požádejte před začátkem o izolované předplatné nebo přístup Přispěvatel.

> **Jste v Azure noví?**
> Začněte s vlastním zkušebním předplatným Azure nebo předplatným s platbou podle využití na adrese https://aka.ms/azurefreetrial abyste mohli dokončit všechna cvičení bez čekání na schválení na úrovni tenanta.

## 🗺️ Mapa kurzu: rychlá navigace podle kapitol

Každá kapitola má vlastní soubor README s cíli výuky, rychlým startem a cvičeními:

| Kapitola | Téma | Lekce | Délka | Náročnost |
|---------|-------|---------|----------|------------|
| **[Kapitola 1: Základy](docs/chapter-01-foundation/README.md)** | Začínáme | [Základy AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalace](docs/chapter-01-foundation/installation.md) &#124; [První projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Kapitola 2: Vývoj AI](docs/chapter-02-ai-development/README.md)** | Aplikace s důrazem na AI | [Integrace Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenti AI](docs/chapter-02-ai-development/agents.md) &#124; [Nasazení modelu](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 hod. | ⭐⭐ |
| **[Kapitola 3: Konfigurace](docs/chapter-03-configuration/README.md)** | Ověřování a zabezpečení | [Konfigurace](docs/chapter-03-configuration/configuration.md) &#124; [Ověřování a zabezpečení](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Kapitola 4: Infrastruktura](docs/chapter-04-infrastructure/README.md)** | IaC a nasazení | [Průvodce nasazením](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Zřizování](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 hod. | ⭐⭐⭐ |
| **[Kapitola 5: Více agentů](docs/chapter-05-multi-agent/README.md)** | Řešení s agenty AI | [Maloobchodní scénář](examples/retail-scenario.md) &#124; [Vzory koordinace](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 hod. | ⭐⭐⭐⭐ |
| **[Kapitola 6: Před nasazením](docs/chapter-06-pre-deployment/README.md)** | Plánování a ověřování | [Předběžné kontroly](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Plánování kapacity](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Výběr SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 hod. | ⭐⭐ |
| **[Kapitola 7: Řešení potíží](docs/chapter-07-troubleshooting/README.md)** | Ladění a opravy | [Běžné problémy](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Ladění](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problémy s AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 hod. | ⭐⭐ |
| **[Kapitola 8: Produkce](docs/chapter-08-production/README.md)** | Podnikové vzory | [Postupy pro produkční prostředí](docs/chapter-08-production/production-ai-practices.md) | 2–3 hod. | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktické cvičení | [Úvod](workshop/docs/instructions/0-Introduction.md) &#124; [Výběr](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Ověření](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Rozbor](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurace](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Přizpůsobení](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Odstranění nasazení](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Shrnutí](workshop/docs/instructions/7-Wrap-up.md) | 3–4 hod. | ⭐⭐ |

**Celková délka kurzu:** ~10–14 hodin | **Rozvoj dovedností:** Od začátečníka po připravenost na produkci

---

## 📚 Výukové kapitoly

*Vyberte si výukovou cestu podle svých zkušeností a cílů*

### 🚀 Kapitola 1: Základy a rychlý start
**Předpoklady**: Předplatné Azure, základní znalost příkazového řádku  
**Délka**: 30–45 minut  
**Náročnost**: ⭐

#### Co se naučíte
- Porozumět základům Azure Developer CLI
- Nainstalovat AZD na svou platformu
- Úspěšně provést první nasazení

#### Výukové zdroje
- **🎯 Začněte zde**: [Co je Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorie**: [Základy AZD](docs/chapter-01-foundation/azd-basics.md) – základní koncepty a terminologie
- **⚙Nastavení**: [Instalace a nastavení](docs/chapter-01-foundation/installation.md) – průvodci pro jednotlivé platformy
- **🛠Praktické cvičení**: [Váš první projekt](docs/chapter-01-foundation/first-project.md) – návod krok za krokem
- **📋 Rychlá referenční příručka**: [Přehled příkazů](resources/cheat-sheet.md)

#### Praktická cvičení
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Výsledek kapitoly**: Úspěšně nasadit jednoduchou webovou aplikaci do Azure pomocí AZD

**✅ Ověření úspěchu:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Časová náročnost:** 30–45 minut  
**📈 Úroveň dovedností po dokončení:** Umí samostatně nasazovat základní aplikace

---

### 🤖 Kapitola 2: Vývoj s důrazem na AI (Doporučeno vývojářům AI)
**Předpoklady**: Dokončená kapitola 1  
**Délka**: 1–2 hodiny  
**Náročnost**: ⭐⭐

#### Co se naučíte
- Integrace Microsoft Foundry s AZD
- Nasazování aplikací využívajících AI
- Porozumět konfiguraci služeb AI

#### Výukové zdroje
- **🎯 Začněte zde**: [Integrace Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenti AI**: [Průvodce agenty AI](docs/chapter-02-ai-development/agents.md) – nasazujte inteligentní agenty pomocí AZD
- **📖 Vzory**: [Nasazení modelů AI](docs/chapter-02-ai-development/ai-model-deployment.md) – nasazujte a spravujte modely AI
- **🛠Workshop**: [Praktické cvičení s AI](docs/chapter-02-ai-development/ai-workshop-lab.md) – připravte svá řešení AI pro AZD
- **🎥 Interaktivní průvodce**: [Materiály workshopu](workshop/README.md) – výuka v prohlížeči s MkDocs * Prostředí DevContainer
- **📋 Šablony**: [Šablony Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Příklady**: [Příklady nasazení AZD](examples/README.md)

#### Praktická cvičení
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Výsledek kapitoly**: Nasadit a nakonfigurovat chatovací aplikaci s AI a funkcemi RAG

**✅ Ověření úspěchu:**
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

**📊 Časová náročnost:** 1–2 hodiny  
**📈 Úroveň dovedností po dokončení:** Umí nasazovat výukové aplikace AI a určit další požadavky pro připravenost na produkční prostředí
**💰 Povědomí o nákladech:** Seznámíte se s náklady na vývoj za $80-150/měsíc a náklady na produkční prostředí za $300-3500/měsíc

#### 💰 Náklady na nasazení AI

**Vývojové prostředí (Odhadovaná cena $80-150/měsíc):**
- Modely Microsoft Foundry (Platba podle využití): $0-50/měsíc (podle využití tokenů)
- AI Search (Základní úroveň): $75/měsíc
- Container Apps (Spotřební plán): $0-20/měsíc
- Úložiště (Standardní): $1-5/měsíc

**Produkční prostředí (Odhadovaná cena $300-3,500+/měsíc):**
- Modely Microsoft Foundry (PTU pro stabilní výkon): $3,000+/měsíc NEBO platba podle využití při vysokém objemu
- AI Search (Standardní úroveň): $250/měsíc
- Container Apps (Vyhrazený plán): $50-100/měsíc
- Application Insights: $5-50/měsíc
- Úložiště (Premium): $10-50/měsíc

**💡 Tipy na optimalizaci nákladů:**
- Ověřte ceny odvozování modelů a kredity pro konkrétní účet; Azure OpenAI nenabízí univerzální bezplatný měsíční limit 50 000 tokenů
- Spusťte `azd down` a odstraňte prostředky, jakmile je přestanete potřebovat, po kontrole vybraného prostředí
- Začněte s účtováním podle spotřeby a na PTU přejděte pouze pro produkční prostředí
- Použijte `azd provision --preview` ke kontrole plánované infrastruktury a výsledné prostředky pak oceňte pomocí Cenové kalkulačky Azure
- Povolte automatické škálování: platíte pouze za skutečné využití

**Monitorování nákladů:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapitola 3: Konfigurace a ověřování
**Předpoklady**: Dokončená kapitola 1  
**Délka**: 45–60 minut  
**Složitost**: ⭐⭐

#### Co se naučíte
- Konfigurace a správa prostředí
- Osvědčené postupy ověřování a zabezpečení
- Pojmenování a uspořádání prostředků

#### Výukové zdroje
- **📖 Konfigurace**: [Průvodce konfigurací](docs/chapter-03-configuration/configuration.md) - Nastavení prostředí
- **🔐 Zabezpečení**: [Vzory ověřování a spravovaná identita](docs/chapter-03-configuration/authsecurity.md) - Vzory ověřování
- **📝 Příklady**: [Příklad databázové aplikace](examples/database-app/README.md) - Příklady databází AZD

#### Praktická cvičení
- Konfigurace více prostředí (dev, staging, prod)
- Nastavení ověřování pomocí spravované identity
- Implementace konfigurací specifických pro prostředí

**💡 Výsledek kapitoly**: Správa více prostředí se správným ověřováním a zabezpečením

---

### 🏗️ Kapitola 4: Infrastruktura jako kód a nasazení
**Předpoklady**: Dokončené kapitoly 1–3  
**Doba trvání**: 1–1,5 hodiny  
**Složitost**: ⭐⭐⭐

#### Co se naučíte
- Pokročilé vzory nasazení
- Infrastruktura jako kód pomocí Bicep
- Strategie zřizování prostředků

#### Výukové zdroje
- **📖 Nasazení**: [Průvodce nasazením](docs/chapter-04-infrastructure/deployment-guide.md) - Kompletní pracovní postupy
- **🏗️ Zřizování**: [Zřizování prostředků](docs/chapter-04-infrastructure/provisioning.md) - Správa prostředků Azure
- **📝 Příklady**: [Příklad aplikace Container App](../../examples/container-app) - Nasazení kontejnerů

#### Praktická cvičení
- Vytváření vlastních šablon Bicep
- Nasazení aplikací s více službami
- Implementace strategií nasazení blue-green

**💡 Výsledek kapitoly**: Nasazování složitých aplikací s více službami pomocí vlastních šablon infrastruktury

---

### 🎯 Kapitola 5: Řešení AI s více agenty (Pokročilé)
**Předpoklady**: Dokončené kapitoly 1–2  
**Doba trvání**: 2–3 hodiny  
**Složitost**: ⭐⭐⭐⭐

#### Co se naučíte
- Vzory architektury s více agenty
- Orchestrace a koordinace agentů
- Nasazení AI připravená pro produkční prostředí

#### Výukové zdroje
- **🤖 Doporučený návrh**: [Řešení pro maloobchod s více agenty](examples/retail-scenario.md) - Architektonický plán, nikoli kompletní aplikace
- **🛠️ Šablony ARM**: [Balíček šablon ARM](../../examples/retail-multiagent-arm-template) - Základ infrastruktury; zkontrolujte předpoklady a chybějící komponenty aplikace
- **📖 Architektura**: [Vzory koordinace více agentů](docs/chapter-06-pre-deployment/coordination-patterns.md) - Vzory

#### Praktická cvičení
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Výsledek kapitoly**: Porozumějte návrhu řešení s více agenty a určete implementační, validační a provozní práci potřebnou nad rámec základního řešení infrastruktury

---

### 🔍 Kapitola 6: Ověřování a plánování před nasazením
**Předpoklady**: Dokončená kapitola 4  
**Doba trvání**: 1 hodina  
**Složitost**: ⭐⭐

#### Co se naučíte
- Plánování kapacity a ověřování prostředků
- Strategie výběru SKU
- Předběžné kontroly a automatizace

#### Výukové zdroje
- **📊 Plánování**: [Plánování kapacity](docs/chapter-06-pre-deployment/capacity-planning.md) - Ověřování prostředků
- **💰 Výběr**: [Výběr SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Cenově výhodné možnosti
- **✅ Ověřování**: [Předběžné kontroly](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatizované skripty

#### Praktická cvičení
- Spuštění skriptů pro ověření kapacity
- Optimalizace výběru SKU s ohledem na náklady
- Implementace automatizovaných kontrol před nasazením

**💡 Výsledek kapitoly**: Ověření a optimalizace nasazení před jeho spuštěním

---

### 🚨 Kapitola 7: Řešení problémů a ladění
**Předpoklady**: Dokončená libovolná kapitola o nasazení  
**Doba trvání**: 1–1,5 hodiny  
**Složitost**: ⭐⭐

#### Co se naučíte
- Systematické přístupy k ladění
- Běžné problémy a jejich řešení
- Řešení problémů specifických pro AI

#### Výukové zdroje
- **🔧 Běžné problémy**: [Běžné problémy](docs/chapter-07-troubleshooting/common-issues.md) - Nejčastější dotazy a řešení
- **🕵️ Ladění**: [Průvodce laděním](docs/chapter-07-troubleshooting/debugging.md) - Strategie krok za krokem
- **🤖 Problémy s AI**: [Řešení problémů specifických pro AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problémy se službami AI

#### Praktická cvičení
- Diagnostika selhání nasazení
- Řešení problémů s ověřováním
- Ladění připojení ke službám AI

**💡 Výsledek kapitoly**: Samostatná diagnostika a řešení běžných problémů s nasazením

---

### 🏢 Kapitola 8: Produkční a podnikové vzory
**Předpoklady**: Dokončené kapitoly 1–4  
**Doba trvání**: 2–3 hodiny  
**Složitost**: ⭐⭐⭐⭐

#### Co se naučíte
- Strategie nasazení do produkčního prostředí
- Vzory podnikového zabezpečení
- Monitorování a optimalizace nákladů

#### Výukové zdroje
- **🏭 Produkční prostředí**: [Osvědčené postupy pro AI v produkčním prostředí](docs/chapter-08-production/production-ai-practices.md) - Podnikové vzory
- **📝 Příklady**: [Příklad mikroslužeb](../../examples/microservices) - Složité architektury
- **📊 Monitorování**: [Integrace Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitorování

#### Praktická cvičení
- Implementace vzorů podnikového zabezpečení
- Nastavení komplexního monitorování
- Nasazení do produkčního prostředí se správným řízením

**💡 Výsledek kapitoly**: Nasazování aplikací připravených pro podnikové prostředí s plnými produkčními možnostmi

---

## 🎓 Přehled workshopu: Praktická výuka

> **⚠️ STAV WORKSHOPU: Aktivní vývoj**  
> Materiály workshopu se nyní vytvářejí a dolaďují. Základní moduly jsou funkční, některé pokročilé části jsou však neúplné. Aktivně pracujeme na dokončení veškerého obsahu. [Sledovat průběh →](workshop/README.md)

### Interaktivní materiály workshopu
**Komplexní praktická výuka s nástroji v prohlížeči a řízenými cvičeními**

Materiály workshopu nabízejí strukturovanou interaktivní výuku, která doplňuje výše uvedené učební osnovy rozdělené do kapitol. Workshop je určen jak pro samostatné studium, tak pro výuku vedenou lektorem.

#### 🛠️ Funkce workshopu
- **Rozhraní v prohlížeči**: Kompletní workshop založený na MkDocs s vyhledáváním, kopírováním a možnostmi motivu
- **Integrace GitHub Codespaces**: Nastavení vývojového prostředí jedním kliknutím
- **Strukturovaná studijní cesta**: Cvičení vedená v 8 modulech (Celkem 3–4 hodiny)
- **Postupná metodika**: Úvod → Výběr → Ověření → Rozbor → Konfigurace → Přizpůsobení → Odstranění → Shrnutí
- **Interaktivní prostředí DevContainer**: Předkonfigurované nástroje a závislosti

#### 📚 Struktura modulů workshopu
Workshop využívá **postupnou metodiku v 8 modulech** která vás provede od objevování až po zvládnutí nasazení:

| Modul | Téma | Náplň | Doba trvání |
|--------|-------|----------------|----------|
| **0. Úvod** | Přehled workshopu | Seznámení s cíli výuky, předpoklady a strukturou workshopu | 15 min |
| **1. Výběr** | Objevování šablon | Prozkoumejte šablony AZD a vyberte správnou šablonu AI pro svůj scénář | 20 min |
| **2. Ověření** | Nasazení a ověření | Nasaďte šablonu pomocí `azd up` a ověřte, že infrastruktura funguje | 30 min |
| **3. Rozbor** | Porozumění struktuře | Pomocí GitHub Copilot prozkoumejte architekturu šablony, soubory Bicep a uspořádání kódu | 30 min |
| **4. Konfigurace** | Podrobný přehled azure.yaml | Zvládněte `azure.yaml` konfiguraci, háky životního cyklu a proměnné prostředí | 30 min |
| **5. Přizpůsobení** | Upravte si podle sebe | Povolte AI Search, trasování a vyhodnocování a přizpůsobte řešení svému scénáři | 45 min |
| **6. Odstranění** | Vyčištění | Bezpečně zrušte zřízení prostředků pomocí `azd down --purge` | 15 min |
| **7. Shrnutí** | Další kroky | Zrekapitulujte dosažené výsledky a klíčové pojmy a pokračujte ve studiu | 15 min |

**Průběh workshopu:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Začínáme s workshopem
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Výsledky učení workshopu
Po dokončení workshopu budou účastníci schopni:
- **Nasazovat produkční aplikace AI**: Používat AZD se službami Microsoft Foundry
- **Zvládat architektury s více agenty**: Implementovat koordinovaná řešení s agenty AI
- **Implementovat osvědčené postupy zabezpečení**: Konfigurovat ověřování a řízení přístupu
- **Optimalizovat pro škálování**: Navrhovat cenově efektivní a výkonná nasazení
- **Řešit problémy s nasazením**: Samostatně řešit běžné problémy

#### 📖 Zdroje workshopu
- **🎥 Interaktivní průvodce**: [Materiály workshopu](workshop/README.md) - Výukové prostředí v prohlížeči
- **📋 Pokyny po jednotlivých modulech**:
  - [0. Úvod](workshop/docs/instructions/0-Introduction.md) - Přehled a cíle workshopu
  - [1. Výběr](workshop/docs/instructions/1-Select-AI-Template.md) - Vyhledání a výběr šablon AI
  - [2. Ověření](workshop/docs/instructions/2-Validate-AI-Template.md) - Nasazení a ověření šablon
  - [3. Rozbor](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Prozkoumání architektury šablony
  - [4. Konfigurace](workshop/docs/instructions/4-Configure-AI-Template.md) - Zvládnutí azure.yaml
  - [5. Přizpůsobení](workshop/docs/instructions/5-Customize-AI-Template.md) - Přizpůsobení pro váš scénář
  - [6. Odstranění](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Vyčištění prostředků
  - [7. Shrnutí](workshop/docs/instructions/7-Wrap-up.md) - Rekapitulace a další kroky
- **🛠️ Laboratoř workshopu AI**: [Laboratoř workshopu AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Cvičení zaměřená na AI
- **💡 Rychlý start**: [Průvodce nastavením workshopu](workshop/README.md#browser-based-guide) - Konfigurace prostředí

**Ideální pro**: Firemní školení, univerzitní kurzy, samostatné studium a intenzivní kurzy pro vývojáře.

---

## 📖 Podrobně: Možnosti AZD

Kromě základních funkcí nabízí AZD výkonné možnosti pro nasazení do produkčního prostředí:

- **Nasazení založená na šablonách** - Používejte předem připravené šablony pro běžné vzory aplikací
- **Infrastruktura jako kód** - Spravujte prostředky Azure pomocí Bicep nebo Terraformu  
- **Integrované pracovní postupy** - Bezproblémové zřizování, nasazování a monitorování aplikací
- **Přívětivé pro vývojáře** - Optimalizováno pro produktivitu a uživatelský komfort vývojářů

### **AZD + Microsoft Foundry: ideální pro nasazování AI**

**Proč používat AZD pro řešení AI?** AZD řeší hlavní problémy, se kterými se potýkají vývojáři AI:

- **Šablony připravené pro AI** - Předkonfigurované šablony pro modely Microsoft Foundry, Azure AI Services a úlohy strojového učení
- **Zabezpečená nasazení AI** - Vestavěné vzory zabezpečení pro služby AI, klíče API a koncové body modelů  
- **Produkční vzory pro AI** - Osvědčené postupy pro škálovatelná a cenově efektivní nasazení aplikací AI
- **Komplexní pracovní postupy AI** - Od vývoje modelů po produkční nasazení s odpovídajícím monitorováním
- **Optimalizace nákladů** - Inteligentní přidělování prostředků a strategie škálování pro úlohy AI
- **Integrace Microsoft Foundry** - Bezproblémové připojení ke katalogu modelů a koncovým bodům Microsoft Foundry

---

## 🎯 Knihovna šablon a příkladů

### Doporučené: šablony Microsoft Foundry
**Začněte zde, pokud nasazujete aplikace AI!**

> **Poznámka:** Tyto šablony představují různé vzory AI. Některé pocházejí z externích Azure Samples, jiné jsou místní implementace.

| Šablona | Kapitola | Složitost | Služby | Typ |
|----------|---------|------------|----------|------|
| [**Začínáme s chatem AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapitola 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Externí |
| [**Začínáme s agenty AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitola 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Externí |
| [**Ukázka Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitola 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (výchozí) + Storage | Externí |
| [**Rychlý start aplikace OpenAI Chat**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitola 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Externí |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitola 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Externí |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapitola 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Externí |
| [**Řešení pro maloobchod s více agenty**](examples/retail-scenario.md) | Kapitola 5 | ⭐⭐⭐⭐ | Navržená architektura a základ infrastruktury; je nutná implementace aplikace | **Místní návrh** |

### Doporučené: kompletní výukové scénáře
**Výukové šablony přiřazené ke kapitolám; ověřte stav každého nadřazeného projektu**

Následující `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, a `contoso-chat` úložiště byla **archivována**
při kontrole 10. prosince 2026. Níže uvedené odkazy jsou historické reference,
nikoli doporučení pro udržovaná nasazení. Použijte
[místní aplikace](examples/README.md) nebo aktivní šablonu, jejíž předpoklady
jste zkontrolovali. Žádná externí šablona zde není certifikována jako připravená pro produkční prostředí.

| Šablona | Výuková kapitola | Složitost | Klíčové poznatky |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitola 2 | ⭐ | Základní vzory nasazení AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitola 2 | ⭐⭐ | Implementace RAG pomocí Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitola 2 | ⭐⭐ | Chat s podporou agentů a testy vyhodnocení specifické pro ukázku |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitola 5 | ⭐⭐⭐ | Framework agentů a volání funkcí |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapitola 8 | ⭐⭐⭐ | Orchestrace podnikové AI |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapitola 5 | ⭐⭐⭐⭐ | Architektura s více agenty Customer a Inventory |

### Typy příkladů pro výuku

> **📌 Místní vs. externí příklady:**  
> **Místní příklady** (v tomto repozitáři) = Informace o stavu implementace a předpokladech najdete v souboru README příkladu
> **Externí příklady** (Ukázky Azure) = Naklonujte repozitáře z odkazů

#### Místní příklady (Připraveno k použití)
- [**Řešení s více agenty pro maloobchod**](examples/retail-scenario.md) - Návrh architektury s kostrou infrastruktury ARM
  - Navržené role agentů Customer a Inventory
  - Monitorování, vyhodnocování a kód aplikace je nutné implementovat a ověřit
  - Samotné zřízení prostředků nevytvoří funkční maloobchodní aplikaci

#### Místní příklady – kontejnerové aplikace (Kapitoly 2–5)
**Komplexní příklady nasazení kontejnerů v tomto repozitáři:**
- [**Příklady aplikací kontejnerů**](examples/container-app/README.md) - Kompletní průvodce nasazením v kontejnerech
  - [Jednoduché rozhraní API Flask](../../examples/container-app/simple-flask-api) - Základní REST API se škálováním na nulu
  - [Architektura mikroslužeb](../../examples/container-app/microservices) - Ukázka se dvěma službami pro výuku; zabezpečení pro produkční prostředí vyžaduje další práci
  - Vzory nasazení pro rychlý start, produkční prostředí a pokročilé scénáře
  - Pokyny k monitorování, zabezpečení a optimalizaci nákladů

#### Externí příklady – jednoduché aplikace (Kapitoly 1–2)
**Historické reference a aktivní příklad kontejnerové aplikace (před použitím ověřte stav):**
- [Jednoduchá webová aplikace – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Základní vzory nasazení
- [Statický web – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Nasazení statického obsahu
- [Aplikace kontejneru – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Nasazení REST API

#### Externí příklady – integrace s databází (Kapitoly 3–4)  
- [Databázová aplikace – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Vzory připojení k databázi
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Bezserverový datový pracovní postup

#### Externí příklady – pokročilé vzory (Kapitoly 4–8)
- [Mikroslužby v Javě](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architektury s více službami
- [Úlohy aplikací kontejnerů](https://github.com/Azure-Samples/container-apps-jobs) - Zpracování na pozadí  
- [Podnikový kanál ML](https://github.com/Azure/mlops-v2) - Referenční vzory MLOps; nejde o šablonu AZD připravenou k okamžitému použití

### Kolekce externích šablon
- [**Oficiální galerie šablon AZD**](https://azure.github.io/awesome-azd/) - Výběr oficiálních šablon a šablon komunity
- [**Šablony Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentace šablon v Microsoft Learn
- [**Adresář s příklady**](examples/README.md) - Místní výukové příklady s podrobným vysvětlením

---

## 📚 Výukové zdroje a reference

### Rychlé referenční příručky
- [**Přehled příkazů**](resources/cheat-sheet.md) - Základní příkazy azd uspořádané podle kapitol
- [**Slovníček**](resources/glossary.md) - Terminologie Azure a azd  
- [**Časté dotazy**](resources/faq.md) - Časté otázky uspořádané podle výukových kapitol
- [**Studijní příručka**](resources/study-guide.md) - Komplexní praktická cvičení

### Praktické workshopy
- [**Praktická laboratoř AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Připravte svá řešení AI k nasazení pomocí AZD (2–3 hodiny)
- [**Interaktivní workshop**](workshop/README.md) - 8 modulů s vedenými cvičeními v MkDocs a GitHub Codespaces
  - Postup: Úvod → Výběr → Ověření → Rozbor → Konfigurace → Přizpůsobení → Odebrání → Shrnutí

### Externí výukové zdroje
- [Dokumentace Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrum architektury Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulačka cen Azure](https://azure.microsoft.com/pricing/calculator/)
- [Stav Azure](https://status.azure.com/)

### Dovednosti agenta AI pro váš editor
- [**Dovednosti Microsoft Azure na skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 otevřených dovedností agentů pro Azure AI, Foundry, nasazování, diagnostiku, optimalizaci nákladů a další. Nainstalujte si je v GitHub Copilot, Cursor, Claude Code nebo libovolném podporovaném agentovi:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Stručný průvodce řešením potíží

**Běžné problémy začátečníků a okamžitá řešení:**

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
<summary><strong>❌ „No subscription found“ nebo „Subscription not set“</strong></summary>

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
<summary><strong>❌ „InsufficientQuota“ nebo „Quota exceeded“</strong></summary>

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
<summary><strong>❌ „azd up“ se zastaví v polovině</strong></summary>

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
<summary><strong>❌ „Authentication failed“ nebo „Token expired“</strong></summary>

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
<summary><strong>❌ „Resource already exists“ nebo konflikty názvů</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Nasazení šablony trvá příliš dlouho</strong></summary>

**Obvyklé doby čekání:**
- Jednoduchá webová aplikace: 5–10 minut
- Aplikace s databází: 10–15 minut
- Aplikace AI: 15–25 minut (Zřízení OpenAI probíhá pomalu)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Permission denied“ nebo „Forbidden“</strong></summary>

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
<summary><strong>❌ Nelze najít adresu URL nasazené aplikace</strong></summary>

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

### 📚 Kompletní zdroje pro řešení potíží

- **Průvodce běžnými problémy:** [Podrobná řešení](docs/chapter-07-troubleshooting/common-issues.md)
- **Problémy specifické pro AI:** [Řešení potíží s AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Průvodce laděním:** [Ladění krok za krokem](docs/chapter-07-troubleshooting/debugging.md)
- **Získejte pomoc:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Dokončení kurzu a certifikace

### Sledování pokroku
Sledujte svůj pokrok ve studiu jednotlivých kapitol:

- [ ] **Kapitola 1**: Základy a rychlý start ✅
- [ ] **Kapitola 2**: Vývoj s důrazem na AI ✅  
- [ ] **Kapitola 3**: Konfigurace a ověřování ✅
- [ ] **Kapitola 4**: Infrastruktura jako kód a nasazení ✅
- [ ] **Kapitola 5**: Řešení AI s více agenty ✅
- [ ] **Kapitola 6**: Ověření a plánování před nasazením ✅
- [ ] **Kapitola 7**: Řešení potíží a ladění ✅
- [ ] **Kapitola 8**: Vzory pro produkční a podniková prostředí ✅

### Ověření znalostí
Po dokončení každé kapitoly si ověřte své znalosti takto:
1. **Praktické cvičení**: Proveďte praktické nasazení z dané kapitoly
2. **Ověření znalostí**: Projděte si část častých dotazů pro danou kapitolu
3. **Diskuze v komunitě**: Podělte se o své zkušenosti na Azure Discord
4. **Další kapitola**: Přejděte na další úroveň složitosti

### Výhody dokončení kurzu
Po dokončení všech kapitol budete mít:
- **Zkušenosti s produkčním prostředím**: Nasazené skutečné aplikace AI v Azure
- **Odborné dovednosti**: Schopnosti nasazování připravené pro podnikové prostředí  
- **Uznání komunity**: Aktivní členství v komunitě vývojářů Azure
- **Kariérní růst**: Žádané odborné znalosti AZD a nasazování AI

---

## 🤝 Komunita a podpora

### Získejte pomoc a podporu
- **Technické problémy**: [Nahlaste chyby a požádejte o nové funkce](https://github.com/microsoft/azd-for-beginners/issues)
- **Otázky k výuce**: [Komunita Microsoft Azure na Discordu](https://discord.gg/microsoft-azure) a [![Microsoft Foundry na Discordu](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pomoc s AI**: Připojte se k [![Microsoft Foundry na Discordu](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentace**: [Oficiální dokumentace Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Postřehy komunity z Microsoft Foundry na Discordu

**Témata probíraná komunitou:**
- Nasazení více služeb, správa přihlašovacích údajů a připravenost pro produkční prostředí
- Šablony specifické pro AI, průvodci řešením potíží a osvědčené postupy

**Připojte se ke komunitě a můžete:**
- Sdílet své zkušenosti s AZD + AI a získat pomoc
- Získat předběžný přístup k novým šablonám AI
- Přispět k osvědčeným postupům při nasazování AI
- Ovlivnit vývoj budoucích funkcí AI + AZD

### Přispívání do kurzu
Příspěvky jsou vítány! Přečtěte si prosím našeho [Průvodce přispíváním](CONTRIBUTING.md) s podrobnostmi o:
- **Vylepšení obsahu**: Vylepšete stávající kapitoly a příklady
- **Nové příklady**: Přidejte scénáře a šablony z praxe  
- **Překlad**: Pomozte udržovat podporu více jazyků
- **Hlášení chyb**: Zlepšete přesnost a srozumitelnost
- **Zásady komunity**: Dodržujte naše zásady inkluzivní komunity

---

## 📄 Informace o kurzu

### Licence
Tento projekt je licencován pod licencí MIT – podrobnosti najdete v souboru [LICENSE](../../LICENSE) .

### Související výukové zdroje Microsoftu

Náš tým vytváří další komplexní výukové kurzy:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pro začátečníky](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pro začátečníky](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pro začátečníky](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD pro začátečníky](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pro začátečníky](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pro začátečníky](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti AI pro začátečníky](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série o generativní AI
[![Generativní AI pro začátečníky](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Základy
[![ML pro začátečníky](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datová věda pro začátečníky](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pro začátečníky](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kybernetická bezpečnost pro začátečníky](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Tvorba webu pro začátečníky](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pro začátečníky](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Vývoj XR pro začátečníky](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot pro párové programování s AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pro C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Dobrodružství s Copilotem](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigace kurzem

**🚀 Jste připraveni začít se učit?**

**Začátečníci**: Začněte kapitolou [Kapitola 1: Základy a rychlý start](#-chapter-1-foundation--quick-start)  
**Vývojáři AI**: Přejděte na [Kapitola 2: Vývoj s AI na prvním místě](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Zkušení vývojáři**: Začněte kapitolou [Kapitola 3: Konfigurace a ověřování](#️-chapter-3-configuration--authentication)

**Další kroky**: [Začít kapitolou 1 – základy AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->