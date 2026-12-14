# Záznam změn – AZD pro začátečníky

## Úvod

Tento záznam změn dokumentuje všechny významné změny, aktualizace a vylepšení repozitáře AZD for Beginners. Řídíme se principy sémantického verzování a tento záznam udržujeme, aby uživatelé věděli, co se mezi jednotlivými verzemi změnilo.

## Cíle vzdělávání

Po přečtení tohoto záznamu změn budete:
- informováni o nových funkcích a přidaném obsahu
- rozumět vylepšením stávající dokumentace
- moci sledovat opravy chyb a nepřesností
- moci sledovat, jak se výukové materiály postupem času vyvíjejí

## Výsledky vzdělávání

Po přečtení záznamů změn budete schopni:
- rozpoznat nový obsah a dostupné výukové zdroje
- porozumět tomu, které části byly aktualizovány nebo vylepšeny
- naplánovat si studijní cestu podle nejaktuálnějších materiálů
- poskytovat zpětnou vazbu a návrhy na budoucí vylepšení

## Historie verzí

### [Unreleased] - 2026-12-10

#### Modernizace ukázkových aplikací a ověření
- Zaznamenána verze azd **1.40.2**, aktuální závislosti místních aplikací a rozdíl mezi aktuální hlavní verzí a minimální verzí balíčku Foundry.
- Modernizovány čtyři místní aplikace a ověřeno jejich zdokumentované chování využívající Azure: CRUD ve Flasku, požadavky na produkt přes bránu/a korelovaná telemetrie, ukládání do SQL se správnou spravovanou identitou a chat bez hesla s historií konverzace.
- Opraveny výchozí hodnoty SKU pro maloobchodní model/verze/a přidán syntetický ověřovač odvozování založený na Entra s kontrolami úplné odpovědi, přesné shody, tvaru vektorů, přesměrování a chyb chránících soukromí. Jedenáct regresních testů pro maloobchodní scénáře proběhne v CI dokumentace bez přihlašovacích údajů Azure.
- Sestaven kompletní obraz funkcí vývojového kontejneru Bookworm a opraveny problémy s funkcemi Dockeru, volitelnou instalací balíčků Node a balením Azure CLI.
- Připnuto deset externích repozitářů a zdokumentováno všech 20 výsledků komponent: čtyři obrazy, dvě kompilace C# API a pět kontrol sestavení modulů Java/; devět jednotek zůstává blokováno.

#### Dokumentace a studijní cesta
- Propojili jsme [záznam o ověření ukázek](examples/VALIDATION.md) z kurzu a vstupních stránek kapitol a oddělili historické recenze kapitol od nově provedených kontrol ukázek.
- Aktualizovali jsme [studijní příručku](resources/study-guide.md) a rychlé úvody pro začátečníky tak, aby používaly udržovanou ukázku Flask namísto archivovaných šablon todo.
- Rozlišili jsme spustitelné místní aplikace, zástupné položky maloobchodních scénářů, sestavení externích zdrojů, odvozování modelů a práci na připravenosti pro produkční prostředí.
- Zdokumentovali jsme pět samostatných plánů externího nasazení, výhradně syntetické vstupy, ověřování bez hesla a výslovně určenou odpovědnost za úklid.

#### Omezení a ochrana soukromí
- Úplné zřizování maloobchodních prostředků ve více oblastech zůstává blokováno kapacitou služby a omezením na straně služby při zřizování. Úspěšné odvozování vektorů/pro vkládání položek do inventáře nepotvrzuje funkčnost celé maloobchodní aplikace.
- Výchozí krok post-create vývojového kontejneru narazil na chyby TLS veřejného PyPI; výslovně zvolená cesta přes ověřenou zrcadlovou kopii certifikátu prošla. Privilegovaný běh Docker-in-Docker a interaktivní spuštění v Codespaces nebyly testovány.
- Kontroly externích sestavení používaly čistý veřejný zdrojový kód a alternativní veřejné způsoby přenosu balíčků byly výslovně označeny; nebyla použita žádná externí cloudová nasazení, soukromá data, uložené klíče API ani hesla.
- Veřejné záznamy neobsahují soukromé identifikátory účtů a/prostředků, hodnoty koncových bodů, výpisy prostředí, tokeny, výstupy modelu ani vektory. Archivované odkazy a starší záznamy změn jsou historické, nikoli aktuálními doporučeními pro nasazení.
- Samostatně schválený úklid maloobchodních prostředků je dokončen a nepřítomnost skupiny prostředků byla výslovně ověřena. Vyhrazená skupina chatu Foundry zůstává zachována; původní dočasné skupiny a nepoužívaná záložní skupina chybí. Nebylo znovu odesláno žádné odstranění a neproběhlo odstranění nesouvisejících prostředků ani vyprázdnění úložiště soft-delete.

### [v3.25.0] - 2026-11-09

#### Rozšíření Microsoft Foundry 1.0 je nyní všeobecně dostupné

Balíček `microsoft.foundry` 1.0 je **vydán a všeobecně dostupný**, jak bylo oznámeno [5. listopadu 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurz nyní učí vydaný postup GA, nikoli připravované vydání. Začněte s AZD **1.37.0 nebo novějším** a `azd ext install microsoft.foundry`.

#### Dostupné v této aktualizaci kurzu
- Pokyny v angličtině používají balíček GA jako výchozí způsob instalace a vysvětlují jeho sedm nezávisle verzovaných hlavních rozšíření.
- Průvodce [hostovaným agentem](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) popisuje ukázku Responses API z upstreamového Python Agent Framework, aktuální verzi uv, Python 3.13 nebo novější, výběr nového či/stávajícího projektu, opětovné použití modelu a kontrolu `azure.yaml`.
- Pracovní postup od místního prostředí ke cloudu zahrnuje testování pomocí Agent Inspector, náklady na volání modelu využívajícího Azure, sestavení vzdáleného kódu, vyvolání nasazené aplikace, trasování v cloudu, náhled nasazení, protokoly a diagnostiku.
- Samostatné pokyny k vyhodnocování popisují generování a kontrolu datových sad/rubrik, konfiguraci pojmenovaného vyhodnocení, registraci prostředků a kontrolu výsledků. Starší pokyny k optimalizaci vyhodnocování/zůstávají součástí historie migrace, nikoli výchozím stavem aktuální verze.
- CI Foundry/a pokyny k CD zahrnují instalaci rozšíření na běhovém prostředí, ověřené nasazení a přístup k prostředkům vyhodnocování/a výslovnou bránu kvality.
- Pokyny k úklidu rozlišují nově vytvořené a znovu použité projekty Foundry. Workshop odkazuje na samostatné cvičení GA, aniž by nahrazoval testy určené pro konkrétní ukázku.
- Navigace kurzu, studijní cíle, předpoklady nastavení, tahák, časté dotazy a studijní příručka odpovídají pracovnímu postupu GA. Automaticky vytvořené překlady nejsou ručně upravovány.

#### Rozsah kontroly
- Vychází z oznámení GA, odkazovaných pokynů Microsoft Learn a konfigurace upstreamové ukázky. Nebylo provedeno žádné živé zřizování prostředků v Azure, nasazení, vyvolání modelu ani vyhodnocení.
- GA balíčku neznamená GA pro každou volitelnou funkci, samostatné rozšíření či sadu SDK a nepotvrzuje připravenost ukázek pro produkční prostředí.

### [v3.24.0]- 2026-11-04

#### Opraveno
- Opravena anglická navigace kurzu, cesty ke stránkám po přesunu, chybějící kotvy a zastaralé externí odkazy, včetně odkazu z kapitoly 2 na průvodce produkční AI.
- Aktuální pokyny byly porovnány s vydanými verzemi AZD 1.37.2, agents 1.0.0-beta.23 a evaluations 1.0.0-beta.2. Zdokumentována samostatná `azd ai eval` migrace pracovního postupu a konfigurace optimalizace.
- Opraveny nepodporované příznaky CLI, hranice ověřování, pokyny k tajným údajům v prostém textu v prostředí/aktualizace infrastruktury, konfigurace modelů a ukázky destruktivní obnovy.
- Workshop byl aktualizován podle aktuální ukázky AI Agents, včetně skutečných hooků, konfiguračních vstupů, testů vyhodnocování, vstupních bodů red-team testování a pozorovatelnosti.
- Opraveny nepřesné popisy implementace ukázek a související problémy s konfigurací aplikací/a infrastruktury/. Materiál o architektuře pro maloobchodní scénáře je výslovně odlišen od plně funkční aplikace.
- Obnovena matice jazyků CodeQL, pro vývojový kontejner byla zvolena podporovaná verze Node.js 24 a validátory nastavení nyní oznamují neúspěšné příkazy pro zjištění verze.

#### Přidána
- kontrola odkazů v angličtině, která funguje offline/, regresní testy a pracovní postup dokumentace, který také sestavuje workshop v přísném režimu. Automaticky generované překlady a přeložené obrázky jsou vyloučeny.

#### Rozsah ověření
- Kontroly zdrojového kódu, syntaxe, konfigurace, místního chování a síťových odkazů nepotvrzují možnost živého nasazení v Azure, kvóty, RBAC, dostupnost modelů v oblastech, fakturaci, soulad s bezpečnostními požadavky ani připravenost pro produkční prostředí.
- Starší záznamy níže jsou historické, nikoli aktuální pokyny k příkazům nebo vydáním.

### [v3.23.0] - 2026-07-13

#### Aktualizace AZD 1.27.1: aktualizace verze
**Tato verze znovu ověřuje kurz s ohledem na `azd` `1.27.1` (nejnovější stabilní vydání z července 2026) a aktuální rozšíření AI agenta ve verzi preview `azure.ai.agents` `1.0.0-beta.5`, a aktualizuje tak všechny bannery „ověřeno podle“ po vydání verzí 1.26.0, 1.27.0 a 1.27.1.**

#### Změny
- **✅ Aktualizována základní verze ověření** z `azd 1.25.6` (června 2026) na `azd 1.27.1` (červenec 2026) v kořenovém souboru README, souborech README všech kapitol, lekci vývojového kontejneru v kapitole 1 (včetně příkladů s připnutými verzemi), lekci vlastních šablon v kapitole 4, lekci o více agentech v kapitole 5 a dokumentaci workshopu
- **🤖 Aktualizována základní verze kapitoly 2** z `azd 1.23.12` (března 2026) na `azd 1.27.1` v `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`a `microsoft-foundry-integration.md`; data poznámek k ověření aktualizována na 2026-07-13
- **🧩 Aktualizováno rozšíření AI agenta** z verze `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` na aktuální `1.0.0-beta.5` verzi v souboru README kapitoly 2 a `agents.md`
- **🧪 Příklad ověření workshopu** (`azd version` výstup) aktualizován na `1.27.1`

#### Poznámky k relevantním vydáním azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Podpora Go pro Azure Functions při využití Flex Consumption, `azd config sub-filter` filtry předplatného podle tenanta, samostatné balíčky rozšíření (`azd x pack --bundle`)a `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modelování projektů Azure AI Foundry/a agentů přímo v `azure.yaml` (inicializaci bez Bicep/inicializaci bez Terraformu), podpora nasazování kontejnerů do App Service (`host: appservice` + `language: docker`), přímé `-s/--source` pro `azd extension` příkazy a `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` příznak pro `azd extension install`, vyřazení zastaralých modelů z katalogu/ve výchozím nastavení v dotazech na kvótu a několik oprav chyb

#### Aktualizované soubory
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Doplnění mezer ve znalostech začátečníků #2: Tvorba šablon, vývojové kontejnery, Pulumi, Azure DevOps, instanční objekty a další
**Tato verze doplňuje zbývající mezery pro pokročilejší uživatele odhalené analýzou azd-coverage: jak vytvořit a publikovat vlastní šablonu, reprodukovatelná prostředí vývojových kontejnerů/a Codespaces, poskytovatel infrastruktury Pulumi, průvodce CI/a CD v Azure DevOps, ověřování pomocí instančního objektu, pokyny k výběru hostitele (pro AKS/a Spring Apps), `azd restore`/`azd package` vysvětlení zpracování chyb v hookách a postupy pro sdílená prostředí týmu/a postupy pro sdílená prostředí.**

#### Přidáno
- **🧱 Nová lekce kapitoly 4** `docs/chapter-04-infrastructure/custom-templates.md` — tvorba vlastní šablony azd: požadovaná struktura (`azure.yaml`, `infra/`, `src/`), `metadata.template` pole, parametrizace infrastruktury pomocí tokenu `uniqueString()` prostředku a značky `azd-env-name` , místní testování pomocí `azd init --template <local-path>`, publikování na GitHubu a odeslání do galerie Awesome AZD
- **📦 Nová lekce kapitoly 1** `docs/chapter-01-foundation/dev-containers.md` — reprodukovatelná prostředí azd s vývojovými kontejnery a GitHub Codespaces: minimální konfigurace `.devcontainer/devcontainer.json` s využitím oficiální `ghcr.io/azure/azure-dev/azd` funkce, funkcí pro konkrétní jazyky, `docker-in-docker` pro hostitele kontejnerů a `azd auth login --use-device-code` pro vzdálené přihlášení
- **🧩 Pulumi s azd** část v `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, rozložení složek Pulumi, zásobníky přiřazené prostředím azd, požadované výstupy/a značkování a stejný pracovní postup `azd up` / `azd down` pracovní postup
- **🎯 Pokyny k výběru hostitele** v `docs/chapter-04-infrastructure/provisioning.md` — srovnání `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`vhodné pro začátečníky `springapp`a pokyny, kdy zvolit AKS nebo Azure Spring Apps
- **🛠️ Průvodce CI/a CD v Azure DevOps** v `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, připojení služby s federací identit úloh (OIDC), generovaný `azure-dev.yml`a nastavení skupiny proměnných
- **🔑 Instanční objekty (vzor 4)** přidán do `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, neinteraktivní ověřování `azd auth login` pomocí tajného klíče klienta oproti federovaným/přihlašovacím údajům OIDC, informace o tom, kdy je použít, a bezpečném ukládání přihlašovacích údajů
- **🪝 Zpracování chyb v hookách** podsekce v `docs/chapter-04-infrastructure/deployment-guide.md` — návratové kódy a `set -e`, `continueOnError`, samostatné testování hooků pomocí `azd hooks run`, prostředí OS a `--debug`
- **👥 Týmová / sdílená prostředí** část v `docs/chapter-03-configuration/configuration.md` — co patří do `.azure/`, co přidat do gitignore, prostředí pro jednotlivé vývojáře `azd env list`/`select`a předávání hodnot prostředí v CI/a CD
- **🧰 `azd restore` a rozšířená `azd package`** vysvětlení v `resources/cheat-sheet.md` — obnovení závislostí a sestavení artefaktu připraveného k nasazení bez jeho nasazení

#### Změněno
- **🧭 tabulka lekcí kapitoly 4** aktualizována o novou lekci „Vytvoření vlastní šablony“ (lekce 3)
- **🧭 tabulka lekcí kapitoly 1** aktualizována o novou lekci „Vývojové kontejnery a Codespaces“ (lekce 5); navigační zápatí propojena mezi `bring-your-own-app.md` a `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Doplnění mezer ve výuce pro začátečníky: praktická lekce o multiagentních systémech, „Použijte vlastní aplikaci“, Terraform a průvodce CI/CD
**Tato verze odstraňuje největší mezery v úplném průvodci pro začátečníky přidáním dvou nových praktických lekcí (praktického průvodce multiagentním nasazením a přidáním azd do existující aplikace), úvod do hooks pro začátečníky, část o Terraformu s azd, podrobný průvodce kanálem GitHub Actions, vysvětlení nových rozšíření ve verzi preview a výslovný kontrolní seznam pro ověření nasazení.**

#### Přidáno
- **🤝 Nová lekce kapitoly 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — plně praktický průvodce nasazením dvou agentů (orchestrátor + specialisté) s využitím skutečné šablony (`contoso-creative-writer`), který popisuje, kdy použít multiagentní řešení, `azd up` pracovní postup, pochopení nasazených prostředků, trasování mezi agenty, přizpůsobení a úklid
- **📦 Nová lekce kapitoly 1** `docs/chapter-01-foundation/bring-your-own-app.md` — jak přidat azd do existujícího projektu pomocí možnosti `azd init` („použít kód v aktuálním adresáři“), pochopení `azure.yaml` a `infra/`, `azd infra generate`, detekce hostitele a nasazení pomocí `azd up`
- **🌐 Terraform s azd** doplněna do části `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfigurační soubor, `.tf` struktura složek, povinné `AZURE_*` výstupy a `azd-env-name` označování značkami a totožný `azd up` / `azd down` pracovní postup (odstraňuje mezeru mezi tvrzením o podpoře Terraformu a ukázkou, která dosud pokrývala pouze Bicep)
- **⚙️ Podrobný průvodce GitHub Actions** v `docs/chapter-08-production/production-ai-practices.md` — od úložiště GitHub po automatizovaná nasazení: `azd pipeline config`, federované přihlašovací údaje OIDC (bez uložených tajných údajů), generované `azure-dev.yml`a pokyny k tajným údajům a proměnným
- **🪝 Úvod pro začátečníky „Začínáte s hooks?“** v `docs/chapter-04-infrastructure/deployment-guide.md` — co je hook, tabulka fází hooků, první jednoduchý hook a ruční spouštění hooků pomocí `azd hooks run`
- **✅ "Kontrolní seznam „Ověření nasazení“** přidán ke kroku 5 v `docs/chapter-01-foundation/first-project.md` — rychlý test, kontrola koncového bodu stavu a výslovná kritéria úspěchu
- **🧩 Vysvětlení nových rozšíření ve verzi preview** `azure.ai.skills` a `azure.ai.connections` (co jsou a kdy je použít) v `docs/chapter-08-production/production-ai-practices.md`

#### Změněno
- **🧭 tabulka lekcí kapitoly 5** opravena: `multi-agent-basics.md` nyní je lekcí 1 (jediná plně praktická lekce), přičemž je jasně uvedeno, že lekce 2 je v kapitole 6 a scénář Retail je návrhem architektury, nikoli šablonou nasaditelnou jediným příkazem
- **🧭 tabulka lekcí kapitoly 1** nyní obsahuje novou lekci „Použijte vlastní aplikaci“ (lekce 4)
- **🔗 Navigační zápatí** aktualizována: `first-project.md` nyní odkazuje dál na `bring-your-own-app.md`

#### Opraveno
- **🧱 Doplněna chybějící ukázka podpory Terraformu, o které se dosud pouze tvrdilo** — kurz dříve zmiňoval podporu Terraformu, ale neukazoval ji
- **🔀 Opraveny zavádějící křížové odkazy v kapitole 5** které naznačovaly, že existuje plnohodnotná implementace multiagentního řešení, přestože byl k dispozici pouze návrh architektury

#### Aktualizované soubory
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nová)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nová)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Aktualizace AZD 1.25.6, úplné příkazy pro životní cyklus agentů a přejmenování Aspire
**Tato verze znovu ověřuje kurz podle `azd` `1.25.6` (června 2026) a `azure.ai.agents` `0.1.40-preview` rozšíření, rozšiřuje pokyny k AI od „vytvoření kostry agenta“ až po celý životní cyklus agenta (testování → vyhodnocení → optimalizace → kontrola → odstranění), představuje nová `azure.ai.skills` a `azure.ai.connections` rozšíření ve verzi preview a zmiňuje přejmenování produktu z „.NET Aspire“ na „Aspire“.**

#### Přidáno
- **🔁 Pokrytí celého životního cyklu agentů** pro začátečníky a AI inženýry v celé dokumentaci:
  - `docs/chapter-01-foundation/azd-basics.md` — tabulka životního cyklu (vytvoření kostry → testování → měření → vylepšení → kontrola → úklid) přidána do části Rozšíření a příkazy AI
  - `docs/chapter-08-production/production-ai-practices.md` — nová část „Správa životního cyklu agenta“ popisuje `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, a `delete --force`
  - `resources/cheat-sheet.md` — příkazy AI Agent rozšířeny o `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, a `delete --force`
- **🧩 Nová rozšíření ve verzi preview** zdokumentována: `azure.ai.skills` (opakovaně použitelné dovednosti agentů) a `azure.ai.connections` (připojení Foundry) přidány do tabulky rozšíření a přehledu příkazů
- **⏱️ Pokyny k době odezvy** — `azd ai agent invoke` příklady nyní uvádějí, že se vypisuje celková latence a doba do prvního bajtu
- **📌 Banner verze** v kořenovém souboru README upozorňující studenty na `azd version` a `azd upgrade`

#### Změněno
- **✅ Aktualizována základní sada pro ověřování** z `azd 1.23.12` (března 2026) na `azd 1.25.6` (června 2026) ve všech souborech README kapitol a dokumentech workshopu
- **🤖 Poznámka k rozšíření v kapitole 2** aktualizována z verze `azure.ai.agents` `0.1.18-preview` na verzi `0.1.40-preview`
- **🧪 Příklad ověření workshopu** (`azd version` výstup) aktualizován tak, aby `1.25.6`
- **🧭 README „Co je nového v azd dnes“"** aktualizován tak, aby zdůrazňoval kompletní životní cyklus agenta, nová rozšíření AI a nedávná vylepšení použitelnosti (`azd init` idempotenci, `azd auth login` mazání zastaralých tokenů, `azd tool` výzvu při prvním spuštění)
- **📖 agents.md v kapitole 2 (možnost 4)** nyní odkazuje studenty na příkazy pro životní cyklus po nasazení, místo aby končilo u `azd up`

#### Opraveno
- **🏷️ Názvy produktů** — doplněna poznámka o přejmenování Aspire („.NET Aspire“ se nyní nazývá jednoduše „Aspire“); podpora Aspire v azd se nemění
- **🔎 Ověření aktuální verze** potvrzeno podle kanálu vydání Azure Developer CLI: stabilní CLI `1.25.6` (2026-06-12) a `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Aktualizované soubory
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Upřesnění úvodních pokynů pro začátečníky, ověření nastavení a závěrečný úklid příkazů AZD
**Tato verze navazuje na ověřovací kontrolu AZD 1.23 a zaměřuje se na dokumentaci pro začátečníky: upřesňuje pokyny k ověřování přednostně pomocí AZD, přidává skripty pro ověření místního nastavení, kontroluje klíčové příkazy podle aktuálního rozhraní AZD CLI a odstraňuje poslední zastaralé odkazy na příkazy v anglickém zdrojovém textu mimo protokol změn.**

#### Přidáno
- **🧪 Skripty pro ověření nastavení pro začátečníky** s `validate-setup.ps1` a `validate-setup.sh` aby si studenti mohli před začátkem kapitoly 1 ověřit, že mají potřebné nástroje
- **✅ Úvodní kroky ověření nastavení** v kořenovém souboru README a v souboru README kapitoly 1, aby se chybějící předpoklady zjistily před `azd up`

#### Změněno
- **🔐 Pokyny k ověřování pro začátečníky** nyní důsledně uvádějí `azd auth login` jako hlavní způsob ověřování pro pracovní postupy AZD, přičemž `az login` je označeno jako volitelné, pokud se příkazy Azure CLI nepoužívají přímo
- **📚 Úvodní postup v kapitole 1** nyní studentům doporučuje ověřit místní nastavení před instalací, ověřením a prvními kroky nasazení
- **🛠️ Zprávy validátoru** nyní jasně rozlišují mezi povinnými požadavky a volitelnými upozorněními Azure CLI pro cestu začátečníka využívající pouze AZD
- **📖 Dokumentace ke konfiguraci, řešení potíží a příkladům** nyní rozlišuje mezi povinným ověřením AZD a volitelným přihlášením k Azure CLI, které byly dříve uváděny bez vysvětlení

#### Opraveno
- **📋 Zbývající odkazy na příkazy v anglickém zdrojovém textu** aktualizovány na současné podoby AZD, včetně `azd config show` v přehledu příkazů a `azd monitor --overview` tam, kde byly zamýšleny pokyny k přehledu v Azure Portal
- **🧭 Tvrzení pro začátečníky v kapitole 1** zmírněna, aby neslibovala zaručený provoz bez chyb ani možnost vrácení změn u všech šablon a prostředků Azure
- **🔎 Ověření aktuálního rozhraní CLI** potvrdilo aktuální podporu pro `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, a `azd down --force --purge`

#### Aktualizované soubory
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Ověření AZD 1.23.12, rozšíření prostředí workshopu a aktualizace modelů AI
**Tato verze provádí kontrolu dokumentace podle `azd` `1.23.12`, aktualizuje zastaralé příklady příkazů AZD, obnovuje pokyny k modelům AI podle současných výchozích hodnot a rozšiřuje pokyny k workshopu za hranice GitHub Codespaces tak, aby podporovaly také vývojové kontejnery a místní klony.**

#### Přidáno
- **✅ Poznámky k ověření v hlavních kapitolách a dokumentech workshopu** aby studenti jasně věděli, jaká základní verze AZD byla testována, ať používají novější nebo starší sestavení CLI
- **⏱️ Pokyny k časovému limitu nasazení** pro dlouho trvající nasazení aplikací AI pomocí `azd deploy --timeout 1800`
- **🔎 Postup kontroly rozšíření** pomocí `azd extension show azure.ai.agents` v dokumentaci k pracovním postupům AI
- **🌐 Širší pokyny k prostředí workshopu** pokrývající GitHub Codespaces, vývojové kontejnery a místní klony s MkDocs

#### Změněno
- **📚 Úvodní soubory README kapitol** nyní důsledně uvádějí ověření podle `azd 1.23.12` v částech o základech, konfiguraci, infrastruktuře, multiagentních systémech, přípravě před nasazením, řešení potíží a produkčním prostředí
- **🛠️ Odkazy na příkazy AZD** aktualizovány na současné podoby v celé dokumentaci:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` nebo `azd env get-value(s)` podle kontextu
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` v případech, kdy je zamýšlen přehled Application Insights
- **🧪 Příklady zřizování prostředí preview** zjednodušeny na aktuálně podporované použití, například `azd provision --preview` a `azd provision --preview -e production`
- **🧭 Postup workshopu** aktualizován tak, aby studenti mohli cvičení dokončit v Codespaces, vývojovém kontejneru nebo místním klonu, místo aby se předpokládalo výhradní použití Codespaces
- **🔐 Pokyny k ověřování** nyní upřednostňují `azd auth login` pro pracovní postupy AZD, přičemž `az login` je označeno jako volitelné, pokud se příkazy Azure CLI používají přímo

#### Opraveno
- **🪟 Příkazy pro instalaci ve Windows** sjednoceny podle aktuálního `winget` psaní názvu balíčku v instalační příručce
- **🐧 Pokyny k instalaci v Linuxu** opraveny tak, aby neobsahovaly nepodporované pokyny pro konkrétní distribuce k použití `azd` správce balíčků a místo toho podle potřeby odkazovaly na soubory vydání
- **📦 Příklady modelů AI** aktualizovány ze starších výchozích hodnot, jako `gpt-35-turbo` a `text-embedding-ada-002` na aktuální příklady, například `gpt-4.1-mini`, `gpt-4.1`, a `text-embedding-3-large`
- **📋 Úryvky pro nasazení a diagnostiku** opraveny tak, aby v protokolech, skriptech a postupech řešení problémů používaly aktuální příkazy pro prostředí a stav
- **⚙Pokyny pro GitHub Actions** aktualizovány z `Azure/setup-azd@v1.0.0` na `Azure/setup-azd@v2`
- **🤖 Pokyny k souhlasu s/MCP/Copilotem** aktualizovány z `azd mcp consent` na `azd copilot consent list`

#### Vylepšení
- **🧠 pokynů v kapitole o AI** nyní lépe vysvětlují chování citlivé na verzi preview, `azd ai` chování, přihlašování specifické pro tenanta, aktuální používání rozšíření a aktualizovaná doporučení pro nasazování modelů
- **🧪 Pokyny k workshopu** nyní používají realističtější příklady verzí a srozumitelnější pokyny k nastavení prostředí pro praktická cvičení
- **📈 Dokumentace pro produkční prostředí a řešení problémů** nyní lépe odpovídá aktuálním příkladům monitorování, záložních modelů a cenových úrovní

#### Aktualizované soubory
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Příkazy AZD AI CLI, ověřování obsahu a rozšíření šablon
**Tato verze přidává `azd ai`, `azd extension`, a `azd mcp` pokrytí příkazů ve všech kapitolách týkajících se AI, opravuje nefunkční odkazy a zastaralý kód v agents.md, aktualizuje tahák a přepracovává část Příklady šablon s ověřenými popisy a novými šablonami Azure AI AZD.**

#### Přidáno
- **🤖 Pokrytí AZD AI CLI** v 7 souborech (dříve pouze v kapitole 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nová část „Rozšíření a příkazy AI“ představuje `azd extension`, `azd ai agent init`, a `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Možnost 4: `azd ai agent init` srovnávací tabulka (přístupu založeného na šabloně a manifestu)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Podčásti „Rozšíření AZD pro Foundry“ a „Nasazení zaměřené na agenty“
  - `docs/chapter-05-multi-agent/README.md` — Rychlý start nyní ukazuje cesty nasazení založené na šabloně i manifestu
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Část Nasazení nyní obsahuje `azd ai agent init` možnost
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Podčást „Příkazy rozšíření AZD AI pro diagnostiku“
  - `resources/cheat-sheet.md` — Nová část „Příkazy AI a rozšíření“ s příkazy `azd extension`, `azd ai agent init`, `azd mcp`, a `azd infra generate`
- **📦 Nové ukázkové šablony AZD AI** v `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG chat s Blazor WebAssembly, Semantic Kernel a podporou hlasového chatu
  - **azure-search-openai-demo-java** — Java RAG chat využívající Langchain4J s ACA/a možnostmi nasazení do AKS
  - **contoso-creative-writer** — Kreativní aplikace pro psaní s více agenty, využívající Azure AI Agent Service, Bing Grounding a Prompty
  - **serverless-chat-langchainjs** — Bezserverové RAG využívající Azure Functions + LangChain.js + Cosmos DB s podporou lokálního vývoje pomocí Ollama
  - **chat-with-your-data-solution-accelerator** — Podnikový akcelerátor RAG s portálem pro správu, integrací Teams a PostgreSQL/a možnostmi Cosmos DB
  - **azure-ai-travel-agents** — Referenční aplikace pro orchestraci MCP s více agenty a servery v .NET, Pythonu, Javě a TypeScriptu
  - **azd-ai-starter** — Minimální úvodní šablona infrastruktury Azure AI Bicep
  - **🔗 Odkaz na galerii Awesome AZD AI** — Odkaz na [galerii awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (více než 80 šablon)

#### Opraveno
- **🔗 Navigace v agents.md**: Odkazy Předchozí/a Další nyní odpovídají pořadí lekcí v souboru README kapitoly 2 (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 Nefunkční odkazy v agents.md**: `production-ai-practices.md` opraveny na `../chapter-08-production/production-ai-practices.md` (3 výskytech)
- **📦 Zastaralý kód v agents.md**: Nahrazeno `opencensus` za `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 Neplatné API v agents.md**: Přesunuto `max_tokens` z `create_agent()` do `create_run()` jako `max_completion_tokens`
- **🔢 Počítání tokenů v agents.md**: Hrubý odhad `len//4` nahrazen odhadem pomocí `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Opraveny služby z „Cognitive Search + App Service“ na „Azure AI Search + Azure Container Apps“ (výchozí hostitel změněn v říjnu 2024)
- **contoso-chat**: Aktualizován popis tak, aby uváděl Azure AI Foundry + Prompty a odpovídal skutečnému názvu a technologickému zásobníku úložiště

#### Odebráno
- **ai-document-processing**: Odkaz na nefunkční šablonu byl odebrán (úložiště není veřejně dostupné jako šablona AZD)

#### Vylepšena
- **📝 cvičení v agents.md**: Cvičení 1 nyní ukazuje očekávaný výstup a `azd monitor` krok; cvičení 2 obsahuje kompletní registrační `FunctionTool` kód; cvičení 3 nahrazuje vágní pokyny konkrétními `prepdocs.py` příkazy
- **📚 Zdroje v agents.md**: Odkazy na dokumentaci byly aktualizovány na aktuální dokumentaci a rychlý start pro Azure AI Agent Service
- **📋 Tabulka Další kroky v agents.md**: Přidán odkaz na AI Workshop Lab pro úplné pokrytí kapitoly

#### Aktualizované soubory
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Vylepšení navigace kurzem
**Tato verze vylepšuje navigaci po kapitolách v README.md pomocí zdokonaleného formátu tabulky.**

#### Změněno
- **Tabulka přehledu kurzu**: Vylepšena přímými odkazy na lekce, odhady délky a hodnocením náročnosti
- **Vyčištění složek**: Odstraněny nadbytečné staré složky (nasazení/, začínáme/, před nasazením/, řešení problémů/)
- **Ověření odkazů**: Ověřeno všech více než 21 interních odkazů v tabulce přehledu kurzu

### [v3.16.0] - 2026-02-05

#### Aktualizace názvů produktů
**Tato verze aktualizuje názvy produktů podle aktuálního brandingu Microsoftu.**

#### Změněno
- **Microsoft Foundry → Microsoft Foundry**: Všechny odkazy aktualizovány v netranslačních souborech
- **Azure AI Agent Service → Foundry Agents**: Název služby aktualizován podle aktuálního brandingu

#### Aktualizované soubory
- `README.md` - Hlavní úvodní stránka kurzu
- `changelog.md` - Historie verzí
- `course-outline.md` - Struktura kurzu
- `docs/chapter-02-ai-development/agents.md` - Průvodce agenty AI
- `examples/README.md` - Dokumentace k příkladům
- `workshop/README.md` - Úvodní stránka workshopu
- `workshop/docs/index.md` - Rejstřík workshopu
- `workshop/docs/instructions/*.md` - Všechny soubory s pokyny k workshopu

---

### [v3.15.0] - 2026-02-05

#### Zásadní restrukturalizace úložiště: názvy složek podle kapitol
**Tato verze restrukturalizuje dokumentaci do samostatných složek kapitol, aby byla navigace přehlednější.**

#### Přejmenování složek
Staré složky byly nahrazeny složkami očíslovanými podle kapitol:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Přidáno nové: `docs/chapter-05-multi-agent/`

#### Přesuny souborů
| Soubor | Z | Do |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Všechny soubory před nasazením | pre-deployment/ | chapter-06-pre-deployment/ |
| Všechny soubory pro řešení problémů | troubleshooting/ | chapter-07-troubleshooting/ |

#### Přidáno
- **📚 Soubory README kapitol**: V každé složce kapitoly byl vytvořen soubor README.md obsahující:
  - Výukové cíle a délku
  - Tabulku lekcí s popisy
  - Příkazy rychlého startu
  - Navigaci do ostatních kapitol

#### Změněno
- **🔗 Aktualizovány všechny interní odkazy**: Ve všech souborech dokumentace bylo aktualizováno více než 78 cest
- **🗺Hlavní soubor README.md**: Aktualizován přehled kurzu podle nové struktury kapitol
- **📝 Příklady/README.md**: Aktualizovány křížové odkazy na složky kapitol

#### Odebráno
- Stará struktura složek (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Restrukturalizace úložiště: navigace po kapitolách
**Tato verze přidala soubory README pro navigaci po kapitolách (nahrazeno verzí v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Nový průvodce agenty AI
**Tato verze přidává komplexního průvodce nasazováním agentů AI pomocí Azure Developer CLI.**

#### Přidáno
- **🤖 docs/microsoft-foundry/agents.md**: Kompletní průvodce pokrývající:
  - Co jsou agenti AI a jak se liší od chatbotů
  - Tři šablony agentů pro rychlý start (Foundry Agents, Prompty, RAG)
  - Vzory architektury agentů (jeden agent, RAG, více agentů)
  - Konfigurace a přizpůsobení nástrojů
  - Monitorování a sledování metrik
  - Náklady a optimalizace
  - Běžné scénáře řešení problémů
  - Tři praktická cvičení s kritérii úspěšnosti

#### Struktura obsahu
- **Úvod**: Základy agentů pro začátečníky
- **Rychlý start**: Nasazení agentů pomocí `azd init --template get-started-with-ai-agents`
- **Vzory architektury**: Vizuální diagramy vzorů agentů
- **Konfigurace**: Nastavení nástrojů a proměnných prostředí
- **Monitorování**: Integrace s Application Insights
- **Cvičení**: Postupné praktické učení (20–45 minut každé)

---

### [v3.12.0] - 2026-02-05

#### Aktualizace prostředí DevContainer
**Tato verze aktualizuje konfiguraci vývojového kontejneru o moderní nástroje a lepší výchozí nastavení pro výuku AZD.**

#### Změněno
- **🐳 Základní image**: Aktualizováno z `python:3.12-bullseye` na `python:3.12-bookworm` (nejnovější stabilní verzi Debianu)
- **📛 Název kontejneru**: Přejmenováno z „Python 3“ na „AZD pro začátečníky“ pro větší srozumitelnost

#### Přidáno
- **🔧 Nové funkce Dev Containeru**:
  - `azure-cli` s povolenou podporou Bicep
  - `node:20` (verze LTS pro šablony AZD)
  - `github-cli` pro správu šablon
  - `docker-in-docker` pro nasazení aplikací v kontejnerech

- **🔌 Předávání portů**: Přednastavené porty pro běžný vývoj:
  - 8000 (Náhled MkDocs)
  - 3000 (Webové aplikace)
  - 5000 (Python Flask)
  - 8080 (Rozhraní API)

- **🧩 Nová rozšíření VS Code**:
  - `ms-python.vscode-pylance` - Vylepšené doplňování kódu Pythonu
  - `ms-azuretools.vscode-azurefunctions` - Podpora Azure Functions
  - `ms-azuretools.vscode-docker` - Podpora Dockeru
  - `ms-azuretools.vscode-bicep` - Podpora jazyka Bicep
  - `ms-azure-devtools.azure-resource-groups` - Správa prostředků Azure
  - `yzhang.markdown-all-in-one` - Úpravy Markdownu
  - `DavidAnson.vscode-markdownlint` - Kontrola syntaxe Markdownu
  - `bierner.markdown-mermaid` - Podpora diagramů Mermaid
  - `redhat.vscode-yaml` - Podpora YAML (pro azure.yaml)
  - `eamodio.gitlens` - Vizualizace Gitu
  - `mhutchie.git-graph` - Historie Gitu

- **⚙️ Nastavení VS Code**: Přidána výchozí nastavení pro interpret Pythonu, formátování při uložení a odstraňování nadbytečných mezer

- **📦 Aktualizován soubor requirements-dev.txt**:
  - Přidán plugin MkDocs minify
  - Přidán pre-commit pro zajištění kvality kódu
  - Přidány balíčky Azure SDK (azure-identity, azure-mgmt-resource)

#### Opraveno
- **Příkaz po vytvoření**: Nyní při spuštění kontejneru ověřuje instalaci AZD a Azure CLI

---

### [v3.11.0] - 2026-02-05

#### Kompletní přepracování README pro začátečníky
**Tato verze výrazně vylepšuje soubor README.md, aby byl přístupnější pro začátečníky, a přidává základní zdroje pro vývojáře AI.**

#### Přidáno
- **🆚 Srovnání Azure CLI a AZD**: Jasné vysvětlení, kdy použít jednotlivé nástroje, doplněné praktickými příklady
- **🌟 Odkazy na skvělé zdroje AZD**: Přímé odkazy na galerii komunitních šablon a zdroje pro přispěvatele:
  - [Galerie Awesome AZD](https://azure.github.io/awesome-azd/) - Více než 200 šablon připravených k nasazení
  - [Odeslat šablonu](https://github.com/Azure/awesome-azd/issues) - Příspěvek komunitě
- **🎯 Průvodce rychlým začátkem**: Zjednodušená tříkroková část pro začátek (Instalace → Přihlášení → Nasazení)
- **📊 Tabulka s navigací podle zkušeností**: Jasné pokyny, kde začít podle zkušeností vývojáře

#### Změněno
- **Struktura README**: Přeorganizováno pro postupné odhalování informací – nejdříve ty nejdůležitější
- **Úvodní část**: Přepracováno tak, aby vysvětlovala „Kouzlo `azd up`“ úplným začátečníkům
- **Odstranění duplicitního obsahu**: Odstraněna duplicitní část o řešení potíží
- **Příkazy pro řešení potíží**: Opraveno `azd logs` odkaz s použitím platného `azd monitor --logs`

#### Opraveno
- **🔐 Příkazy pro ověřování**: Přidány `azd auth login` a `azd auth logout` do souboru cheat-sheet.md
- **Neplatné odkazy na příkazy**: Zbývající výskyty `azd logs` odstraněny z části README věnované řešení potíží

#### Poznámky
- **Rozsah**: Změny se týkají hlavního souboru README.md a souboru resources/cheat-sheet.md
- **Cílová skupina**: Vylepšení jsou určena zejména vývojářům, kteří s AZD teprve začínají

---

### [v3.10.0] - 2026-02-05

#### Aktualizace správnosti příkazů Azure Developer CLI
**Tato verze opravuje v dokumentaci neexistující příkazy AZD a zajišťuje, že všechny ukázky kódu používají platnou syntaxi Azure Developer CLI.**

#### Opraveno
- **🔧 Odstraněny neexistující příkazy AZD**: Komplexní kontrola a oprava neplatných příkazů:
  - `azd logs` (neexistuje) → nahrazeno příkazem `azd monitor --logs` nebo alternativami Azure CLI
  - `azd service` podpříkazy (neexistují) → nahrazeny příkazem `azd show` a příkazy Azure CLI
  - `azd infra import/export/validate` (neexistují) → odstraněny nebo nahrazeny platnými alternativami
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` příznaky (neexistují) → odstraněny
  - `azd provision --what-if/--rollback` příznaky (neexistují) → aktualizováno na použití `--preview`
  - `azd config validate` (neexistuje) → nahrazeno příkazem `azd config list`
  - `azd info`, `azd history`, `azd metrics` (neexistují) → odstraněny

- **📚 Soubory aktualizované opravami příkazů**:
  - `resources/cheat-sheet.md`: Výrazně přepracovaný přehled příkazů
  - `docs/deployment/deployment-guide.md`: Opraveny strategie vrácení změn a nasazení
  - `docs/troubleshooting/debugging.md`: Opraveny části věnované analýze protokolů
  - `docs/troubleshooting/common-issues.md`: Aktualizovány příkazy pro řešení potíží
  - `docs/troubleshooting/ai-troubleshooting.md`: Opravena část o ladění AZD
  - `docs/getting-started/azd-basics.md`: Opraveny příkazy pro monitorování
  - `docs/getting-started/first-project.md`: Aktualizovány příklady monitorování a ladění
  - `docs/getting-started/installation.md`: Opraveny příklady nápovědy a verzí
  - `docs/pre-deployment/application-insights.md`: Opraveny příkazy pro zobrazování protokolů
  - `docs/pre-deployment/coordination-patterns.md`: Opraveny příkazy pro ladění agentů

- **📝 Aktualizace odkazu na verzi**: 
  - `docs/getting-started/installation.md`: Natvrdo zadaná verze `1.5.0` změněna na obecné označení `1.x.x` s odkazem na vydání

#### Změněno
- **Strategie vrácení změn**: Dokumentace aktualizována tak, aby používala vrácení změn založené na Gitu (AZD nemá nativní funkci pro vrácení změn)
- **Zobrazování protokolů**: Odkazy na `azd logs` nahrazeny příkazy `azd monitor --logs`, `azd monitor --live`, a příkazy Azure CLI
- **Část o výkonu**: Odstraněny neexistující příznaky paralelního/a přírůstkového nasazení; uvedeny platné alternativy

#### Technické podrobnosti
- **Platné příkazy AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Platné příznaky azd monitor**: `--live`, `--logs`, `--overview`
- **Odstraněné funkce**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Poznámky
- **Ověření**: Příkazy ověřeny oproti Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Dokončení workshopu a aktualizace kvality dokumentace
**Tato verze dokončuje interaktivní moduly workshopu, opravuje všechny nefunkční odkazy v dokumentaci a zlepšuje celkovou kvalitu obsahu pro vývojáře AI používající Microsoft AZD.**

#### Přidáno
- **📝 CONTRIBUTING.md**: Nový dokument s pokyny pro přispěvatele obsahuje:
  - Jasné pokyny pro hlášení problémů a navrhování změn
  - Standardy dokumentace pro nový obsah
  - Pokyny pro ukázky kódu a konvence zpráv při potvrzení změn
  - Informace o zapojení do komunity

#### Dokončeno
- **🎯 Modul workshopu 7 (Závěrečné shrnutí)**: Plně dokončený modul závěrečného shrnutí obsahuje:
  - Komplexní souhrn výsledků workshopu
  - Část o zvládnutých klíčových konceptech AZD, šablon a Microsoft Foundry
  - Doporučení, jak pokračovat v cestě za dalším vzděláváním
  - Výzvy workshopu s hodnocením obtížnosti
  - Odkazy na zpětnou vazbu a podporu komunity

- **📚 Modul workshopu 3 (Rozbor)**: Aktualizované vzdělávací cíle zahrnují:
  - Pokyny k aktivaci GitHub Copilotu se servery MCP
  - Porozumění struktuře složek šablon AZD
  - Infrastruktura jako kód (Bicep) vzory organizace
  - Pokyny k praktickému cvičení

- **🔧 Modul workshopu 6 (Odstranění nasazení)**: Dokončeno, obsahuje:
  - Cíle zaměřené na vyčištění prostředků a správu nákladů
  - `azd down` používání pro bezpečné zrušení zřízení infrastruktury
  - Pokyny k obnovení softwarově odstraněných kognitivních služeb
  - Náměty na bonusové prozkoumání GitHub Copilotu a Azure Portal

#### Opraveno
- **🔗 Opravy nefunkčních odkazů**: Opraveno více než 15 nefunkčních interních odkazů v dokumentaci:
  - `docs/ai-foundry/ai-model-deployment.md`: Opraveny cesty k microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Opraveny cesty k ai-model-deployment.md a production-ai-practices.md
  - `docs/getting-started/first-project.md`: Neexistující cicd-integration.md nahrazeno souborem deployment-guide.md
  - `examples/retail-scenario.md`: Opraveny cesty k průvodcům FAQ a řešením potíží
  - `examples/container-app/microservices/README.md`: Opraveny cesty na domovskou stránku kurzu a průvodce nasazením
  - `resources/faq.md` a `resources/glossary.md`: Aktualizovány odkazy na kapitolu o AI
  - `course-outline.md`: Opraveny odkazy na příručku pro lektory a cvičení workshopu AI

- **📅 Stavový banner workshopu**: Stav změněn z „Ve výstavbě“ na aktivní workshop s datem února 2026

- **🔗 Navigace workshopu**: Opraveny nefunkční navigační odkazy v souboru workshop README.md, které směřovaly do neexistující složky lab-1-azd-basics

#### Změněno
- **Prezentace workshopu**: Odstraněno upozornění „ve výstavbě“; workshop je nyní dokončený a připravený k použití
- **Konzistentní navigace**: Zajištěna správná navigace mezi všemi moduly workshopu
- **Odkazy na studijní cestu**: Aktualizovány odkazy mezi kapitolami tak, aby používaly správné cesty microsoft-foundry

#### Ověřeno
- ✅ Všechny anglické soubory Markdown obsahují platné interní odkazy
- ✅ Moduly workshopu 0–7 jsou dokončené a obsahují vzdělávací cíle
- ✅ Navigace mezi kapitolami a moduly funguje správně
- ✅ Obsah je vhodný pro vývojáře AI používající Microsoft AZD
- ✅ V celém materiálu je zachován jazyk a struktura vhodné pro začátečníky
- ✅ Soubor CONTRIBUTING.md poskytuje jasné pokyny pro přispěvatele z komunity

#### Technická implementace
- **Ověřování odkazů**: Automatizovaný skript PowerShellu ověřil všechny interní odkazy na soubory .md
- **Kontrola obsahu**: Ruční kontrola úplnosti workshopu a vhodnosti pro začátečníky
- **Navigační systém**: Použity konzistentní vzory navigace mezi kapitolami a moduly

#### Poznámky
- **Rozsah**: Změny se týkají pouze dokumentace v angličtině
- **Překlady**: Složky s překlady nebyly v této verzi aktualizovány (automatický překlad bude synchronizován později)
- **Délka workshopu**: Kompletní workshop nyní nabízí 3–4 hodiny praktického studia

---

### [v3.8.0] - 2025-11-19

#### Pokročilá dokumentace: monitorování, zabezpečení a vzory pro více agentů
**Tato verze přidává komplexní lekce nejvyšší kvality o integraci Application Insights, vzorech ověřování a koordinaci více agentů pro nasazení v produkčním prostředí.**

#### Přidáno
- **📊 Lekce o integraci Application Insights**: v `docs/pre-deployment/application-insights.md`:
  - Nasazení zaměřené na AZD s automatickým zřízením prostředků
  - Kompletní šablony Bicep pro Application Insights a Log Analytics
  - Funkční aplikace v Pythonu s vlastní telemetrií (Více než 1 200 řádků)
  - AI/vzory monitorování LLM (Tokeny modelů Microsoft Foundry/sledování nákladů)
  - 6 diagramů Mermaid (architektura, distribuované trasování, tok telemetrie)
  - 3 praktická cvičení (upozornění, řídicí panely, monitorování AI)
  - Příklady dotazů Kusto a strategie optimalizace nákladů
  - Živé streamování metrik a ladění v reálném čase
  - Délka studia 40–50 minut a vzory připravené pro produkční prostředí

- **🔐 Lekce o vzorech ověřování a zabezpečení**: v `docs/getting-started/authsecurity.md`:
  - 3 vzory ověřování (připojovací řetězce, Key Vault, spravovaná identita)
  - Kompletní šablony infrastruktury Bicep pro zabezpečená nasazení
  - Kód aplikace Node.js s integrací Azure SDK
  - 3 kompletní cvičení (povolení spravované identity, identita přiřazená uživatelem, obměna klíčů Key Vault)
  - Osvědčené postupy zabezpečení a konfigurace RBAC
  - Průvodce řešením potíží a analýza nákladů
  - Vzory ověřování bez hesla připravené pro produkční prostředí

- **🤖 Lekce o vzorech koordinace více agentů**: v `docs/pre-deployment/coordination-patterns.md`:
  - 5 vzorů koordinace (sekvenční, paralelní, hierarchické, řízené událostmi, konsenzuální)
  - Kompletní implementace služby orchestrátoru (Python/Flask, více než 1 500 řádků)
  - 3 specializované implementace agentů (Výzkumník, autor, editor)
  - Integrace Service Bus pro řazení zpráv do fronty
  - Správa stavu v Cosmos DB pro distribuované systémy
  - 6 diagramů Mermaid zobrazujících interakce agentů
  - 3 pokročilá cvičení (zpracování vypršení časového limitu, logika opakování, jistič)
  - Rozpis nákladů ($240-565/měsíc) se strategiemi optimalizace
  - Integrace Application Insights pro monitorování

#### Vylepšeno
- **Kapitola před nasazením**: Nyní zahrnuje komplexní vzory monitorování a koordinace
- **Kapitola Začínáme**: Rozšířena o profesionální vzory ověřování
- **Připravenost pro produkční prostředí**: Kompletní pokrytí od zabezpečení po observabilitu
- **Osnova kurzu**: Aktualizována tak, aby odkazovala na nové lekce v kapitolách 3 a 6

#### Změněno
- **Postup ve studiu**: Lepší začlenění zabezpečení a monitorování do celého kurzu
- **Kvalita dokumentace**: Konzistentní standardy nejvyšší kvality (95-97%) v nových lekcích
- **Vzory pro produkční prostředí**: Kompletní pokrytí nasazení od začátku do konce pro podniková řešení

#### Vylepšeno
- **Zkušenost vývojáře**: Jasná cesta od vývoje k monitorování v produkčním prostředí
- **Bezpečnostní standardy**: Profesionální vzory pro správu ověřování a tajných klíčů
- **Observabilita**: Kompletní integrace Application Insights s AZD
- **Úlohy AI**: Specializované monitorování modelů Microsoft Foundry a systémů s více agenty

#### Ověřeno
- ✅ Všechny lekce obsahují kompletní funkční kód (nikoli jen úryvky)
- ✅ Diagramy Mermaid pro názorné studium (celkem 19 ve 3 lekcích)
- ✅ Praktická cvičení s kroky ověření (celkem 9)
- ✅ Šablony Bicep připravené pro produkční prostředí, nasaditelné prostřednictvím `azd up`
- ✅ Analýza nákladů a strategie optimalizace
- ✅ Průvodci řešením potíží a osvědčené postupy
- ✅ Kontrolní body znalostí s příkazy pro ověření

#### Výsledky hodnocení dokumentace
- **docs/pre-deployment/application-insights.md**: - Komplexní průvodce monitorováním
- **docs/getting-started/authsecurity.md**: - Profesionální vzory zabezpečení
- **docs/pre-deployment/coordination-patterns.md**: - Pokročilé architektury s více agenty
- **Celkově nový obsah**: - Důsledně vysoké standardy kvality

#### Technická implementace
- **Application Insights**: Log Analytics + vlastní telemetrie + distribuované trasování
- **Ověřování**: Spravovaná identita + Key Vault + vzory RBAC
- **Více agentů**: Service Bus + Cosmos DB + Container Apps + orchestraci
- **Monitorování**: Živé metriky + dotazy Kusto + výstrahy + řídicí panely
- **Správa nákladů**: Strategie vzorkování, zásady uchovávání, řízení rozpočtu

### [v3.7.0] - 2025-11-19

#### Vylepšení kvality dokumentace a nový příklad s modely Microsoft Foundry
**Tato verze zvyšuje kvalitu dokumentace v celém úložišti a přidává kompletní příklad nasazení modelů Microsoft Foundry s chatovacím rozhraním gpt-4.1.**

#### Přidáno
- **🤖 Ukázková chatovací aplikace s modely Microsoft Foundry**: Kompletní nasazení gpt-4.1 s funkční implementací v `examples/azure-openai-chat/`:
  - Kompletní infrastruktura Microsoft Foundry Models (nasazení modelu gpt-4.1)
  - Rozhraní chatu příkazového řádku v Pythonu s historií konverzace
  - Integrace Key Vault pro bezpečné ukládání klíčů API
  - Sledování využití tokenů a odhad nákladů
  - Omezování rychlosti požadavků a zpracování chyb
  - Komplexní README s průvodcem nasazením na 35–45 minut
  - 11 souborů připravených pro produkční prostředí (Šablony Bicep, aplikace Python, konfigurace)
- **📚 Cvičení k dokumentaci**: Do průvodce konfigurací byla přidána praktická cvičení:
  - Cvičení 1: Konfigurace více prostředí (15 minut)
  - Cvičení 2: Procvičení správy tajných údajů (10 minut)
  - Jasná kritéria úspěchu a postupy ověření
- **✅ Ověření nasazení**: Do průvodce nasazením byla přidána část věnovaná ověření:
  - Postupy kontroly stavu
  - Kontrolní seznam kritérií úspěchu
  - Očekávané výstupy všech příkazů nasazení
  - Stručná referenční příručka pro řešení potíží

#### Vylepšeno
- **Příklady/README.md**: Aktualizováno na úroveň kvality A (93%):
  - Přidáno azure-openai-chat do všech příslušných částí
  - Počet lokálních příkladů aktualizován z 3 na 4
  - Přidáno do tabulky příkladů aplikací AI
  - Začleněno do rychlého startu pro pokročilejší uživatele
  - Přidáno do části Šablony Microsoft Foundry
  - Aktualizovány matice porovnání a části věnované výběru technologií
- **Kvalita dokumentace**: Vylepšeno z B+ (87%) → A- (92%) v celé složce docs:
  - K důležitým ukázkám příkazů byly přidány očekávané výstupy
  - U změn konfigurace byly doplněny kroky ověření
  - Praktická cvičení vylepšila učení založené na procvičování

#### Změněno
- **Postup učení**: Lepší začlenění ukázek AI pro pokročilejší studenty
- **Struktura dokumentace**: Praktičtější cvičení s jasnými výsledky
- **Proces ověřování**: Do klíčových pracovních postupů byla přidána výslovná kritéria úspěchu

#### Vylepšeno
- **Vývojářská zkušenost**: Nasazení Microsoft Foundry Models nyní trvá 35–45 minut (oproti 60–90 minutám u složitých alternativ)
- **Transparentnost nákladů**: Jasné odhady nákladů ($50-200/měsíc) pro příklad Microsoft Foundry Models
- **Studijní cesta**: Vývojáři AI mají jasný výchozí bod v podobě azure-openai-chat
- **Standardy dokumentace**: Konzistentní očekávané výstupy a kroky ověření

#### Ověřeno
- ✅ Příklad Microsoft Foundry Models plně funkční s `azd up`
- ✅ Všech 11 implementačních souborů je syntakticky správných
- ✅ Pokyny v README odpovídají skutečné zkušenosti s nasazením
- ✅ Odkazy v dokumentaci aktualizovány na více než 8 místech
- ✅ Rejstřík příkladů správně uvádí 4 lokální příklady
- ✅ V tabulkách nejsou duplicitní externí odkazy
- ✅ Všechny navigační odkazy jsou správné

#### Technická implementace
- **Architektura Microsoft Foundry Models**: Vzor gpt-4.1 + Key Vault + Container Apps
- **Zabezpečení**: Připraveno pro spravovanou identitu, tajné údaje v Key Vault
- **Monitorování**: Integrace Application Insights
- **Správa nákladů**: Sledování tokenů a optimalizace využití
- **Nasazení**: Jeden `azd up` příkaz pro kompletní nastavení

### [v3.6.0] - 2025-11-19

#### Významná aktualizace: příklady nasazení Container Apps
**Tato verze přináší komplexní příklady nasazení kontejnerových aplikací připravené pro produkční prostředí, které využívají Azure Developer CLI (AZD)a to včetně úplné dokumentace a začlenění do studijní cesty.**

#### Přidáno
- **🚀 Příklady Container Apps**: Nové lokální příklady v `examples/container-app/`:
  - [Hlavní příručka](examples/container-app/README.md): Kompletní přehled nasazení v kontejnerech, rychlý start, produkční a pokročilé vzory
  - [Jednoduché rozhraní API Flask](../../examples/container-app/simple-flask-api): REST API vhodné pro začátečníky s automatickým škálováním na nulu, kontrolami stavu, monitorováním a řešením potíží
  - [Architektura mikroslužeb](../../examples/container-app/microservices): Nasazení více služeb připravené pro produkční prostředí (API Gateway, Product, Order, User, Notification), asynchronní zasílání zpráv, Service Bus, Cosmos DB, Azure SQL, distribuované trasování, modrozelené nasazení/kanárkové nasazení
- **Osvědčené postupy**: Zabezpečení, monitorování, optimalizace nákladů a CI/CD pro kontejnerové úlohy
- **Ukázky kódu**: Kompletní `azure.yaml`, šablony Bicep a implementace služeb ve více jazycích (Python, Node.js, C#, Go)
- **Testování a řešení potíží**: Scénáře testů od začátku do konce, příkazy pro monitorování, pokyny k řešení potíží

#### Změněno
- **README.md**: Aktualizováno: nové příklady Container Apps jsou uvedeny a propojeny v části „Lokální příklady – kontejnerové aplikace“
- **Příklady/README.md**: Aktualizováno: zvýrazněny příklady Container Apps, doplněny položky do matice porovnání a upraveny odkazy na technologie/a architekturu
- **Osnova kurzu a studijní průvodce**: Aktualizováno: v příslušných kapitolách jsou uvedeny nové příklady Container Apps a vzory nasazení

#### Ověřeno
- ✅ Všechny nové příklady lze nasadit pomocí `azd up` a řídí se osvědčenými postupy
- ✅ Aktualizovány křížové odkazy a navigace v dokumentaci
- ✅ Příklady pokrývají scénáře od začátečnických po pokročilé, včetně produkčních mikroslužeb

#### Poznámky
- **Rozsah**: Pouze dokumentace a příklady v angličtině
- **Další kroky**: V budoucích vydáních rozšířit o další pokročilé vzory kontejnerů a automatizaci CI/CD

### [v3.5.0] - 2025-11-19

#### Změna značky produktu: Microsoft Foundry
**Tato verze zavádí rozsáhlou změnu názvu produktu z „Microsoft Foundry“ na „Microsoft Foundry“ v celé anglické dokumentaci, v souladu s oficiální změnou značky společnosti Microsoft.**

#### Změněno
- **🔄 Aktualizace názvu produktu**: Kompletní změna značky z „Microsoft Foundry“ na „Microsoft Foundry“
  - Aktualizovány všechny odkazy v anglické dokumentaci ve složce `docs/` složka
  - Přejmenovaná složka: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Přejmenovaný soubor: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Celkem: aktualizováno 23 odkazů v obsahu napříč 7 soubory dokumentace

- **📁 Změny struktury složek**:
  - `docs/ai-foundry/` přejmenována na `docs/microsoft-foundry/`
  - Všechny křížové odkazy aktualizovány podle nové struktury složek
  - Navigační odkazy ověřeny napříč celou dokumentací

- **📄 Přejmenování souborů**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Všechny interní odkazy aktualizovány tak, aby odkazovaly na nový název souboru

#### Aktualizované soubory
- **Dokumentace kapitol** (7 souborů):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Aktualizovány 3 navigační odkazy
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Aktualizovány 4 odkazy na název produktu
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Již používá Microsoft Foundry (z předchozích aktualizací)
  - `docs/microsoft-foundry/production-ai-practices.md` - Aktualizovány 3 odkazy (přehled, zpětná vazba komunity, dokumentace)
  - `docs/getting-started/azd-basics.md` - Aktualizovány 4 křížové odkazy
  - `docs/getting-started/first-project.md` - Aktualizovány 2 navigační odkazy na kapitoly
  - `docs/getting-started/installation.md` - Aktualizovány 2 odkazy na následující kapitolu
  - `docs/troubleshooting/ai-troubleshooting.md` - Aktualizovány 3 odkazy (navigace, komunita Discord)
  - `docs/troubleshooting/common-issues.md` - Aktualizován 1 navigační odkaz
  - `docs/troubleshooting/debugging.md` - Aktualizován 1 navigační odkaz

- **Soubory struktury kurzu** (2 soubory):
  - `README.md` - Aktualizováno 17 odkazů (přehled kurzu, názvy kapitol, část se šablonami, poznatky komunity)
  - `course-outline.md` - Aktualizováno 14 odkazů (přehled, vzdělávací cíle, zdroje ke kapitolám)

#### Ověřeno
- ✅ V anglické dokumentaci nezůstaly žádné odkazy na cestu ke složce „ai-foundry“
- ✅ V anglické dokumentaci nezůstaly žádné odkazy na název produktu „Microsoft Foundry“
- ✅ Všechny navigační odkazy fungují s novou strukturou složek
- ✅ Soubory a složky byly úspěšně přejmenovány
- ✅ Křížové odkazy mezi kapitolami byly ověřeny

#### Poznámky
- **Rozsah**: Změny byly provedeny pouze v anglické dokumentaci ve složce `docs/` pouze
- **Překlady**: Složky s překlady (`translations/`) v této verzi nebyly aktualizovány
- **Workshop**: Materiály workshopu (`workshop/`) v této verzi nebyly aktualizovány
- **Příklady**: Soubory příkladů mohou stále obsahovat starší názvy (budou upraveny v budoucí aktualizaci)
- **Externí odkazy**: Externí adresy URL a odkazy na úložiště GitHub zůstávají beze změny

#### Průvodce migrací pro přispěvatele
Pokud máte místní větve nebo dokumentaci odkazující na starou strukturu:
1. Aktualizujte odkazy na složky: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Aktualizujte odkazy na soubory: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Nahraďte název produktu: „Microsoft Foundry“ → „Microsoft Foundry“
4. Ověřte, že všechny interní odkazy v dokumentaci stále fungují

---

### [v3.4.0] - 2025-10-24

#### Vylepšení náhledu infrastruktury a ověřování
**Tato verze přináší komplexní podporu nové funkce náhledu v Azure Developer CLI a vylepšuje uživatelskou zkušenost s workshopem.**

#### Přidáno
- **🧪 Dokumentace k funkci azd provision --preview**: Komplexní popis nové funkce náhledu infrastruktury
  - Referenční příručka příkazů a příklady použití v taháku
  - Podrobná integrace do průvodce zřizováním včetně případů použití a výhod
  - Integrace předběžných kontrol pro bezpečnější ověření nasazení
  - Aktualizace úvodního průvodce s postupy nasazení zaměřenými na bezpečnost
- **🚧 Stavový banner workshopu**: Profesionální HTML banner informující o stavu vývoje workshopu
  - Přechodový design s vizuálními prvky stavby pro srozumitelnou komunikaci s uživateli
  - Časové razítko poslední aktualizace pro transparentnost
  - Responzivní design pro mobilní zařízení všech typů

#### Vylepšeno
- **Bezpečnost infrastruktury**: Funkce náhledu je integrována do celé dokumentace k nasazení
- **Ověření před nasazením**: Automatizované skripty nyní zahrnují testování náhledu infrastruktury
- **Pracovní postup vývojářů**: Aktualizované posloupnosti příkazů nyní zahrnují náhled jako osvědčený postup
- **Zkušenost s workshopem**: Uživatelé mají jasnou představu o stavu vývoje obsahu

#### Změněno
- **Osvědčené postupy nasazení**: Jako doporučený postup se nyní upřednostňuje nejprve náhled
- **Průběh dokumentace**: Ověřování infrastruktury bylo přesunuto na dřívější fázi výuky
- **Prezentace workshopu**: Profesionální informování o stavu s jasným harmonogramem vývoje

#### Vylepšeno
- **Přístup zaměřený na bezpečnost**: Změny infrastruktury lze nyní ověřit před nasazením
- **Týmová spolupráce**: Výsledky náhledu lze sdílet za účelem kontroly a schválení
- **Povědomí o nákladech**: Lepší přehled o nákladech na prostředky před jejich zřízením
- **Zmírnění rizik**: Díky předběžnému ověření dochází k menšímu počtu selhání nasazení

#### Technická implementace
- **Integrace napříč dokumenty**: Funkce náhledu je zdokumentována ve 4 klíčových souborech
- **Vzory příkazů**: Konzistentní syntaxe a příklady napříč dokumentací
- **Začlenění osvědčených postupů**: Náhled je součástí pracovních postupů a skriptů ověřování
- **Vizuální označení**: Jasné označení nové funkce usnadňuje její nalezení

#### Infrastruktura workshopu
- **Informování o stavu**: Profesionální HTML banner s přechodovým stylem
- **Uživatelská zkušenost**: Jasné informace o stavu vývoje předcházejí nejasnostem
- **Profesionální prezentace**: Zachovává důvěryhodnost úložiště a zároveň nastavuje očekávání
- **Transparentní harmonogram**: Časové razítko poslední aktualizace z října 2025 zajišťuje odpovědnost

### [v3.3.0] - 2025-09-24

#### Vylepšené materiály workshopu a interaktivní výuka
**Tato verze přináší komplexní materiály workshopu s interaktivními průvodci v prohlížeči a strukturovanými studijními cestami.**

#### Přidáno
- **🎥 Interaktivní průvodce workshopem**: Workshop v prohlížeči s možností náhledu MkDocs
- **📝 Strukturované pokyny k workshopu**: Studijní cesta se 7 vedenými kroky od objevování po přizpůsobení
  - 0-Úvod: Přehled a nastavení workshopu
  - 1-Výběr-šablony-AI: Objevování a výběr šablony
  - 2-Ověření-šablony-AI: Postupy nasazení a ověřování
  - 3-Rozbor-šablony-AI: Porozumění architektuře šablony
  - 4-Konfigurace-šablony-AI: Konfigurace a přizpůsobení
  - 5-Přizpůsobení-šablony-AI: Pokročilé úpravy a iterace
  - 6-Odstranění-infrastruktury: Vyčištění a správa prostředků
  - 7-Závěr: Shrnutí a další kroky
- **🛠️ Nástroje workshopu**: Konfigurace MkDocs s motivem Material pro lepší studijní zkušenost
- **🎯 Praktická studijní cesta**: Metodika ve 3 krocích (Objevování → Nasazení → Přizpůsobení)
- **📱 Integrace s GitHub Codespaces**: Snadné nastavení vývojového prostředí

#### Vylepšeno
- **Laboratoř workshopu AI**: Rozšířeno o komplexní strukturovanou studijní zkušenost na 2–3 hodiny
- **Dokumentace workshopu**: Profesionální prezentace s navigací a vizuálními pomůckami
- **Postup učení**: Jasné pokyny krok za krokem od výběru šablony po nasazení do produkce
- **Vývojářská zkušenost**: Integrované nástroje pro zjednodušení vývojových pracovních postupů

#### Vylepšeno
- **Přístupnost**: Rozhraní v prohlížeči s vyhledáváním, funkcí kopírování a přepínáním motivů
- **Učení vlastním tempem**: Flexibilní struktura workshopu přizpůsobená různému tempu učení
- **Praktické využití**: Scénáře nasazení šablon AI z reálného světa
- **Zapojení komunity**: Integrace s Discordem pro podporu workshopu a spolupráci

#### Funkce workshopu
- **Vestavěné vyhledávání**: Rychlé vyhledávání klíčových slov a lekcí
- **Kopírování bloků kódu**: Funkce kopírování po najetí kurzorem u všech ukázek kódu
- **Přepínání motivu**: Tmavý/podpora světlého režimu pro různé preference
- **Vizuální materiály**: Snímky obrazovky a diagramy pro lepší porozumění
- **Integrace nápovědy**: Přímý přístup na Discord pro podporu komunity

### [v3.2.0] - 2025-09-17

#### Zásadní přepracování navigace a systém výuky založený na kapitolách
**Tato verze zavádí komplexní výukovou strukturu založenou na kapitolách a vylepšuje navigaci v celém repozitáři.**

#### Přidáno
- **📚 Výuka založená na kapitolách**: Celý kurz byl přepracován do 8 postupně navazujících výukových kapitol
  - Kapitola 1: Základy a rychlý začátek (⭐ – 30–45 min)
  - Kapitola 2: Vývoj s AI na prvním místě (⭐⭐ – 1–2 hodiny)
  - Kapitola 3: Konfigurace a ověřování identity (⭐⭐ – 45–60 min)
  - Kapitola 4: Infrastruktura jako kód a nasazení (⭐⭐⭐ – 1–1,5 hodiny)
  - Kapitola 5: Řešení s více agenty AI (⭐⭐⭐⭐ – 2–3 hodiny)
  - Kapitola 6: Ověření a plánování před nasazením (⭐⭐ – 1 hodina)
  - Kapitola 7: Řešení problémů a ladění (⭐⭐ – 1–1,5 hodiny)
  - Kapitola 8: Vzory pro produkční a podniková řešení (⭐⭐⭐⭐ – 2–3 hodiny)
- **📚 Komplexní navigační systém**: Jednotná navigační záhlaví a zápatí v celé dokumentaci
- **🎯 Sledování pokroku**: Kontrolní seznam dokončení kurzu a systém ověřování znalostí
- **🗺️ Pokyny k výukové cestě**: Jasné výchozí body pro různé úrovně zkušeností a cíle
- **🔗 Navigace mezi souvisejícími tématy**: Související kapitoly a předpoklady jsou přehledně propojeny

#### Vylepšeno
- **Struktura souboru README**: Přepracována na strukturovanou výukovou platformu s organizací podle kapitol
- **Navigace v dokumentaci**: Každá stránka nyní obsahuje kontext kapitoly a pokyny k dalšímu postupu
- **Organizace šablon**: Příklady a šablony jsou přiřazeny k příslušným výukovým kapitolám
- **Integrace zdrojů**: Taháky, časté dotazy a studijní příručky jsou propojeny s příslušnými kapitolami
- **Integrace workshopů**: Praktická cvičení jsou přiřazena k výukovým cílům několika kapitol

#### Změněno
- **Postup ve výuce**: Přechod od lineární dokumentace k flexibilní výuce po kapitolách
- **Umístění konfigurace**: Průvodce konfigurací byl přesunut do kapitoly 3, aby lépe navazoval na výuku
- **Integrace obsahu o AI**: Lepší začlenění obsahu zaměřeného na AI do celé výukové cesty
- **Obsah pro produkční prostředí**: Pokročilé vzory byly sjednoceny v kapitole 8 pro pokročilé uživatele z podnikové sféry

#### Vylepšeno
- **Uživatelská zkušenost**: Přehledné navigační drobečky a indikátory postupu kapitolami
- **Přístupnost**: Jednotné navigační vzory pro snazší procházení kurzem
- **Profesionální prezentace**: Struktura kurzu ve stylu univerzitní výuky, vhodná pro akademická i firemní školení
- **Efektivita výuky**: Díky lepší organizaci lze rychleji najít relevantní obsah

#### Technická implementace
- **Navigační záhlaví**: Jednotná navigace po kapitolách ve více než 40 souborech dokumentace
- **Navigace v zápatí**: Jednotné pokyny k postupu a indikátory dokončení kapitol
- **Propojování odkazů**: Komplexní systém interních odkazů propojující související pojmy
- **Mapování kapitol**: Šablony a příklady jsou jasně přiřazeny k výukovým cílům

#### Vylepšení studijní příručky
- **📚 Komplexní výukové cíle**: Studijní příručka byla přepracována tak, aby odpovídala systému 8 kapitol
- **🎯 Hodnocení podle kapitol**: Každá kapitola obsahuje konkrétní výukové cíle a praktická cvičení
- **📋 Sledování pokroku**: Týdenní výukový plán s měřitelnými výsledky a kontrolními seznamy dokončení
- **❓ Hodnoticí otázky**: Otázky k ověření znalostí pro každou kapitolu s profesionálními výstupy
- **🛠️ Praktická cvičení**: Praktické aktivity se skutečnými scénáři nasazení a řešení problémů
- **📊 Rozvoj dovedností**: Jasný postup od základních konceptů k podnikovým vzorům se zaměřením na kariérní rozvoj
- **🎓 Certifikační rámec**: Výsledky profesního rozvoje a systém uznání v komunitě
- **⏱️ Plánování časového harmonogramu**: Strukturovaný desetítýdenní výukový plán s ověřováním milníků

### [v3.1.0] - 2025-09-17

#### Vylepšení řešení s více agenty AI
**Tato verze vylepšuje maloobchodní řešení s více agenty díky lepšímu pojmenování agentů a rozšířené dokumentaci.**

#### Změněno
- **Terminologie pro více agentů**: V celém maloobchodním řešení s více agenty bylo označení „Cora agent“ nahrazeno označením „Customer agent“, které je srozumitelnější
- **Architektura agentů**: Veškerá dokumentace, šablony ARM a ukázky kódu byly aktualizovány tak, aby používaly jednotné označení „Customer agent“
- **Příklady konfigurace**: Modernizované vzory konfigurace agentů s aktualizovanými konvencemi pojmenování
- **Jednotnost dokumentace**: Zajištěno používání profesionálních a výstižných názvů agentů ve všech odkazech

#### Vylepšeno
- **Balíček šablon ARM**: Šablona retail-multiagent-arm-template byla aktualizována a nyní obsahuje odkazy na Customer agent
- **Architektonické diagramy**: Diagramy Mermaid byly aktualizovány s novými názvy agentů
- **Ukázky kódu**: Třídy Pythonu a příklady implementace nyní používají označení CustomerAgent
- **Proměnné prostředí**: Všechny skripty nasazení byly aktualizovány tak, aby používaly CUSTOMER_AGENT_NAME konvence

#### Vylepšeno
- **Zkušenost vývojářů**: Jasnější role a odpovědnosti agentů v dokumentaci
- **Připravenost pro produkční prostředí**: Lepší soulad s podnikovými konvencemi pojmenování
- **Výukové materiály**: Intuitivnější pojmenování agentů pro vzdělávací účely
- **Použitelnost šablon**: Snazší pochopení funkcí agentů a vzorů nasazení

#### Technické podrobnosti
- Architektonické diagramy Mermaid byly aktualizovány a obsahují odkazy na CustomerAgent
- V příkladech Pythonu byly názvy tříd CoraAgent nahrazeny názvem CustomerAgent
- Konfigurace JSON šablon ARM byla upravena tak, aby používala typ agenta „customer“
- Proměnné prostředí byly aktualizovány z CORA_AGENT_* na CUSTOMER_AGENT_* vzory
- Aktualizovány všechny příkazy nasazení a konfigurace kontejnerů

### [v3.0.0] - 2025-09-12

#### Zásadní změny – zaměření na vývojáře AI a integrace Microsoft Foundry
**Tato verze mění repozitář na komplexní výukový zdroj zaměřený na AI s integrací Microsoft Foundry.**

#### Přidáno
- **🤖 Výuková cesta zaměřená na AI**: Kompletní přepracování s prioritním zaměřením na vývojáře a inženýry AI
- **Průvodce integrací Microsoft Foundry**: Komplexní dokumentace pro připojení AZD ke službám Microsoft Foundry
- **Vzory nasazení modelů AI**: Podrobný průvodce výběrem modelu, konfigurací a strategiemi nasazení do produkčního prostředí
- **Praktický workshop o AI**: Dvou až tříhodinový praktický workshop zaměřený na převod aplikací AI na řešení nasaditelná pomocí AZD
- **Osvědčené postupy pro produkční AI**: Vzory připravené pro podnikové prostředí pro škálování, monitorování a zabezpečení úloh AI
- **Průvodce řešením problémů specifických pro AI**: Komplexní řešení problémů s modely Microsoft Foundry, Cognitive Services a nasazováním AI
- **Galerie šablon AI**: Výběr doporučených šablon Microsoft Foundry s hodnocením složitosti
- **Materiály workshopu**: Kompletní struktura workshopu s praktickými cvičeními a referenčními materiály

#### Vylepšeno
- **Struktura souboru README**: Zaměřeno na vývojáře AI; obsahuje údaje o 45% zájmu komunity na Discordu Microsoft Foundry
- **Výukové cesty**: Samostatná cesta pro vývojáře AI vedle tradičních cest pro studenty a inženýry DevOps
- **Doporučené šablony**: Doporučené šablony AI včetně azure-search-openai-demo, contoso-chat a openai-chat-app-quickstart
- **Integrace komunity**: Rozšířená podpora komunity na Discordu s kanály a diskusemi zaměřenými na AI

#### Zaměření na zabezpečení a produkční prostředí
- **Vzory spravované identity**: Konfigurace ověřování identity a zabezpečení specifické pro AI
- **Optimalizace nákladů**: Sledování využití tokenů a řízení rozpočtu pro úlohy AI
- **Nasazení ve více oblastech**: Strategie globálního nasazování aplikací AI
- **Monitorování výkonu**: Metriky specifické pro AI a integrace Application Insights

#### Kvalita dokumentace
- **Lineární struktura kurzu**: Logický postup od začátečnických až po pokročilé vzory nasazení AI
- **Ověřené adresy URL**: Všechny odkazy na externí repozitáře byly ověřeny a jsou dostupné
- **Kompletní reference**: Všechny odkazy na interní dokumentaci byly ověřeny a fungují
- **Připraveno pro produkční prostředí**: Vzory podnikového nasazení s příklady z reálného světa

### [v2.0.0] - 2025-09-09

#### Zásadní změny – restrukturalizace repozitáře a profesionální vylepšení
**Tato verze představuje zásadní přepracování struktury repozitáře a prezentace obsahu.**

#### Přidáno
- **Strukturovaný výukový rámec**: Všechny stránky dokumentace nyní obsahují části Úvod, Výukové cíle a Výsledky výuky
- **Navigační systém**: Přidány odkazy na předchozí/a následující lekce v celé dokumentaci pro usnadnění výukového postupu
- **Studijní příručka**: Komplexní soubor study-guide.md s výukovými cíli, praktickými cvičeními a hodnoticími materiály
- **Profesionální prezentace**: Odstraněny všechny ikony emoji pro lepší přístupnost a profesionálnější vzhled
- **Vylepšená struktura obsahu**: Lepší organizace a návaznost výukových materiálů

#### Změněno
- **Formát dokumentace**: Veškerá dokumentace byla sjednocena v konzistentní struktuře zaměřené na výuku
- **Průběh navigace**: Zaveden logický postup napříč všemi výukovými materiály
- **Prezentace obsahu**: Ozdobné prvky byly nahrazeny přehledným a profesionálním formátováním
- **Struktura odkazů**: Všechny interní odkazy byly aktualizovány tak, aby podporovaly nový navigační systém

#### Vylepšeno
- **Přístupnost**: Odstraněny závislosti na emoji pro lepší kompatibilitu se čtečkami obrazovky
- **Profesionální vzhled**: Čistá prezentace v akademickém stylu vhodná pro podnikovou výuku
- **Výuková zkušenost**: Strukturovaný přístup s jasnými cíli a výsledky každé lekce
- **Organizace obsahu**: Lepší logická návaznost a propojení souvisejících témat

### [v1.0.0] - 2025-09-09

#### První vydání – komplexní výukový repozitář AZD

#### Přidáno
- **Základní struktura dokumentace**
  - Kompletní série průvodců pro začátečníky
  - Komplexní dokumentace nasazování a zřizování prostředků
  - Podrobné zdroje pro řešení problémů a průvodci laděním
  - Nástroje a postupy pro ověřování před nasazením

- **Modul Začínáme**
  - Základy AZD: základní pojmy a terminologie
  - Průvodce instalací: pokyny k nastavení pro jednotlivé platformy
  - Průvodce konfigurací: nastavení prostředí a ověřování identity
  - Výukový materiál k prvnímu projektu: praktické učení krok za krokem

- **Modul Nasazování a zřizování prostředků**
  - Průvodce nasazením: kompletní dokumentace pracovního postupu
  - Průvodce zřizováním prostředků: infrastruktura jako kód pomocí Bicep
  - Osvědčené postupy pro nasazení do produkčního prostředí
  - Vzory architektury s více službami

- **Modul Ověřování před nasazením**
  - Plánování kapacity: ověřování dostupnosti prostředků Azure
  - Výběr SKU: komplexní pokyny k úrovním služeb
  - Předběžné kontroly: automatizované ověřovací skripty (PowerShell a Bash)
  - Nástroje pro odhad nákladů a plánování rozpočtu

- **Modul Řešení problémů**
  - Časté problémy: běžné potíže a jejich řešení
  - Průvodce laděním: systematické metody řešení problémů
  - Pokročilé diagnostické techniky a nástroje
  - Monitorování a optimalizace výkonu

- **Zdroje a reference**
  - Tahák příkazů: rychlý přehled základních příkazů
  - Slovník: komplexní přehled pojmů a zkratek
  - Časté dotazy: podrobné odpovědi na běžné otázky
  - Odkazy na externí zdroje a kontakty na komunitu

- **Příklady a šablony**
  - Příklad jednoduché webové aplikace
  - Šablona pro nasazení statického webu
  - Konfigurace kontejnerové aplikace
  - Vzory integrace databáze
  - Příklady architektury mikroslužeb
  - Implementace bezserverových funkcí

#### Funkce
- **Podpora více platforem**: Průvodci instalací a konfigurací pro Windows, macOS a Linux
- **Více úrovní dovedností**: Obsah určený studentům i profesionálním vývojářům
- **Praktické zaměření**: Praktické příklady a scénáře z reálného světa
- **Komplexní pokrytí**: Od základních konceptů po pokročilé podnikové vzory
- **Přístup se zaměřením na zabezpečení**: Osvědčené postupy zabezpečení jsou začleněny do celého obsahu
- **Optimalizace nákladů**: Pokyny pro nákladově efektivní nasazování a správu prostředků

#### Kvalita dokumentace
- **Podrobné ukázky kódu**: Praktické a otestované ukázky kódu
- **Pokyny krok za krokem**: Jasné a prakticky využitelné pokyny
- **Komplexní zpracování chyb**: Řešení běžných problémů
- **Začlenění osvědčených postupů**: Průmyslové standardy a doporučení
- **Kompatibilita verzí**: Aktualizováno podle nejnovějších služeb Azure a funkcí azd

## Plánovaná budoucí vylepšení

### Verze 3.1.0 (Plánováno)
#### Rozšíření platformy AI
- **Podpora více modelů**: Vzory integrace pro Hugging Face, Azure Machine Learning a vlastní modely
- **Rámce agentů AI**: Šablony pro nasazení LangChain, Semantic Kernel a AutoGen
- **Pokročilé vzory RAG**: Možnosti vektorových databází nad rámec Azure AI Search (Pinecone, Weaviate atd.)
- **Pozorovatelnost AI**: Vylepšené monitorování výkonu modelů, využití tokenů a kvality odpovědí

#### Zkušenost vývojářů
- **Rozšíření pro VS Code**: Integrované vývojové prostředí AZD + Microsoft Foundry
- **Integrace GitHub Copilot**: Generování šablon AZD s podporou AI
- **Interaktivní výukové materiály**: Praktická programátorská cvičení s automatizovaným ověřováním scénářů AI
- **Videoobsah**: Doplňující video výukové materiály pro vizuální typy studentů se zaměřením na nasazování AI

### Verze 4.0.0 (Plánováno)
#### Vzory podnikových řešení AI
- **Rámec zásad řízení**: Správa modelů AI, dodržování předpisů a auditní záznamy
- **AI pro více tenantů**: Vzory pro obsluhu více zákazníků pomocí izolovaných služeb AI
- **Nasazení AI na okraji sítě**: Integrace s Azure IoT Edge a instancemi kontejnerů
- **Hybridní cloudová AI**: Vzory nasazení úloh AI ve více cloudech a v hybridním prostředí

#### Pokročilé funkce
- **Automatizace procesů AI**: Integrace MLOps s kanály Azure Machine Learning
- **Pokročilé zabezpečení**: Vzory nulové důvěry, privátní koncové body a pokročilá ochrana před hrozbami
- **Optimalizace výkonu**: Pokročilé strategie ladění a škálování pro aplikace AI s vysokou propustností
- **Globální distribuce**: Vzory doručování obsahu a ukládání do mezipaměti na okraji sítě pro aplikace AI

### Verze 3.0.0 (Plánováno) – Nahrazeno aktuálním vydáním
#### Navrhovaná rozšíření – nyní implementována ve verzi v3.0.0
- ✅ **Obsah zaměřený na AI**: Komplexní integrace Microsoft Foundry (Dokončeno)
- ✅ **Interaktivní výukové materiály**: Praktický workshop o AI (Dokončeno)
- ✅ **Modul pokročilého zabezpečení**: Vzory zabezpečení specifické pro AI (Dokončeno)
- ✅ **Optimalizace výkonu**: Strategie ladění úloh AI (Dokončeno)

### Verze 2.1.0 (Plánováno) - Částečně implementováno ve verzi v3.0.0
#### Drobné vylepšení – některá dokončena v aktuální verzi
- ✅ **Další příklady**: Scénáře nasazení zaměřené na AI (Dokončeno)
- ✅ **Rozšířené časté dotazy**: Otázky a řešení problémů specifické pro AI (Dokončeno)
- **Integrace nástrojů**: Vylepšené příručky k integraci s IDE a editory
- ✅ **Rozšíření monitorování**: Vzory monitorování a upozorňování specifické pro AI (Dokončeno)

#### Plánováno pro některou z budoucích verzí
- **Dokumentace optimalizovaná pro mobilní zařízení**: Responzivní design pro studium na mobilních zařízeních
- **Přístup offline**: Balíčky dokumentace ke stažení
- **Vylepšená integrace s IDE**: Rozšíření VS Code pro pracovní postupy AZD + AI
- **Komunitní řídicí panel**: Metriky komunity v reálném čase a sledování příspěvků

## Přispívání do protokolu změn

### Hlášení změn
Při přispívání do tohoto úložiště zajistěte, aby položky protokolu změn obsahovaly:

1. **Číslo verze**: Podle sémantického verzování (major.minor.patch)
2. **Datum**: Datum vydání nebo aktualizace ve formátu YYYY-MM-DD
3. **Kategorie**: Přidáno, Změněno, Zastaralé, Odebráno, Opraveno, Zabezpečení
4. **Jasný popis**: Stručný popis změny
5. **Posouzení dopadu**: Jak změny ovlivní stávající uživatele

### Kategorie změn

#### Přidáno
- Nové funkce, části dokumentace nebo možnosti
- Nové příklady, šablony nebo studijní materiály
- Další nástroje, skripty nebo pomůcky

#### Změněno
- Úpravy stávajících funkcí nebo dokumentace
- Aktualizace zlepšující srozumitelnost nebo přesnost
- Restrukturalizace obsahu nebo jeho uspořádání

#### Zastaralé
- Funkce nebo postupy, které se postupně vyřazují
- Části dokumentace naplánované k odebrání
- Metody, pro které existují lepší alternativy

#### Odebráno
- Funkce, dokumentace nebo příklady, které již nejsou relevantní
- Zastaralé informace nebo vyřazené postupy
- Nadbytečný nebo sloučený obsah

#### Opraveno
- Opravy chyb v dokumentaci nebo kódu
- Řešení nahlášených problémů
- Vylepšení přesnosti nebo funkčnosti

#### Zabezpečení
- Vylepšení nebo opravy související se zabezpečením
- Aktualizace osvědčených postupů zabezpečení
- Oprava chyb zabezpečení

### Pokyny pro sémantické verzování

#### Hlavní verze (X.0.0)
- Zpětně nekompatibilní změny vyžadující akci uživatele
- Významná restrukturalizace obsahu nebo jeho uspořádání
- Změny, které mění základní přístup nebo metodiku

#### Vedlejší verze (X.Y.0)
- Nové funkce nebo doplnění obsahu
- Vylepšení zachovávající zpětnou kompatibilitu
- Další příklady, nástroje nebo materiály

#### Opravná verze (X.Y.Z)
- Opravy chyb a korekce
- Drobné vylepšení stávajícího obsahu
- Vysvětlení a drobná vylepšení

## Zpětná vazba a návrhy komunity

Aktivně podporujeme zpětnou vazbu komunity, která pomáhá vylepšovat tento studijní materiál:

### Jak poskytnout zpětnou vazbu
- **Problémy na GitHubu**: Nahlaste problémy nebo navrhněte vylepšení (Uvítáme i problémy specifické pro AI)
- **Diskuze na Discordu**: Sdílejte nápady a zapojte se do komunity Microsoft Foundry
- **Žádosti o přijetí změn**: Přispějte přímo ke zlepšení obsahu, zejména šablon a příruček pro AI
- **Discord Microsoft Foundry**: Zapojte se do #kanálu Azure pro diskuze o AZD + AI
- **Komunitní fóra**: Zapojte se do širších diskuzí pro vývojáře Azure

### Kategorie zpětné vazby
- **Přesnost obsahu o AI**: Opravy informací o integraci a nasazení služeb AI
- **Studijní zkušenost**: Návrhy na vylepšení studijního postupu pro vývojáře AI
- **Chybějící obsah o AI**: Požadavky na další šablony, vzory nebo příklady pro AI
- **Přístupnost**: Vylepšení pro různorodé studijní potřeby
- **Integrace nástrojů AI**: Návrhy na lepší integraci do pracovních postupů vývoje AI
- **Vzory pro produkční AI**: Požadavky na vzory nasazení AI v podnicích

### Závazek reagovat
- **Reakce na nahlášené problémy**: Do 48 hodin
- **Požadavky na funkce**: Vyhodnocení do jednoho týdne
- **Příspěvky komunity**: Kontrola do jednoho týdne
- **Problémy se zabezpečením**: Okamžitá priorita se zrychlenou reakcí

## Harmonogram údržby

### Pravidelné aktualizace
- **Měsíční kontroly**: Přesnost obsahu a ověření odkazů
- **Čtvrtletní aktualizace**: Významné doplnění a vylepšení obsahu
- **Pololetní kontroly**: Komplexní restrukturalizace a vylepšení
- **Roční vydání**: Aktualizace hlavní verze s významnými vylepšeními

### Monitorování a zajištění kvality
- **Automatizované testování**: Pravidelné ověřování příkladů kódu a odkazů
- **Zapracování zpětné vazby komunity**: Pravidelné zapracovávání návrhů uživatelů
- **Aktualizace technologií**: Soulad s nejnovějšími službami Azure a vydáními azd
- **Audity přístupnosti**: Pravidelné kontroly zásad inkluzivního designu

## Zásady podpory verzí

### Podpora aktuální verze
- **Nejnovější hlavní verze**: Plná podpora s pravidelnými aktualizacemi
- **Předchozí hlavní verze**: Aktualizace zabezpečení a kritické opravy po dobu 12 měsíců
- **Starší verze**: Pouze podpora komunity, bez oficiálních aktualizací

### Pokyny k migraci
Při vydání hlavních verzí poskytujeme:
- **Příručky k migraci**: Pokyny k přechodu krok za krokem
- **Poznámky ke kompatibilitě**: Podrobnosti o zpětně nekompatibilních změnách
- **Podpora nástrojů**: Skripty nebo pomůcky usnadňující migraci
- **Podpora komunity**: Vyhrazená fóra pro dotazy k migraci

---

**Navigace**
- **Předchozí lekce**: [Studijní příručka](resources/study-guide.md)
- **Následující lekce**: Vraťte se na [Hlavní soubor README](README.md)

**Zůstaňte v obraze**: Sledujte toto úložiště, abyste dostávali upozornění na nová vydání a důležité aktualizace studijních materiálů.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->