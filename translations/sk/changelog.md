# Záznam zmien – AZD pre začiatočníkov

## Úvod

Tento záznam zmien dokumentuje všetky významné zmeny, aktualizácie a vylepšenia v repozitári AZD pre začiatočníkov. Riadime sa princípmi sémantického verzovania a tento záznam udržiavame, aby používatelia vedeli, čo sa medzi jednotlivými verziami zmenilo.

## Ciele vzdelávania

Po preštudovaní tohto záznamu zmien budete:
- informovaní o nových funkciách a doplnenom obsahu
- rozumieť vylepšeniam existujúcej dokumentácie
- sledovať opravy chýb a korekcie, ktoré zabezpečujú presnosť
- sledovať vývoj vzdelávacích materiálov v priebehu času

## Výsledky vzdelávania

Po preštudovaní položiek záznamu zmien budete môcť:
- identifikovať nový obsah a zdroje dostupné na vzdelávanie
- zistiť, ktoré časti boli aktualizované alebo vylepšené
- naplánovať si vzdelávaciu cestu podľa najaktuálnejších materiálov
- poskytovať spätnú väzbu a návrhy na budúce vylepšenia

## História verzií

### [Unreleased] - 2026-12-10

#### Modernizácia ukážok a overenie
- Zaznamenaná verzia azd **1.40.2**, aktuálne závislosti lokálnych aplikácií a rozdiel medzi aktuálnym hlavným vydaním a minimálnou verziou balíka Foundry.
- Modernizovali sme štyri lokálne aplikácie a overili ich zdokumentované správanie využívajúce Azure: Flask CRUD, požiadavky na produkt cez bránu/a korelovanú telemetriu, ukladanie do SQL so správnou spravovanou identitou a bezheslový chat s históriou konverzácie.
- Opravili sme predvolené nastavenia modelu pre maloobchod/verziu/a SKU a pridali syntetický nástroj na kontrolu inferencie založený na Entra s kontrolami dokončenej odpovede, presnej odpovede, tvaru vektorov, presmerovania a súkromných chýb. Jedenásť regresných testov pre maloobchod prebehne v CI dokumentácie bez poverení Azure.
- Vytvorili sme kompletný obraz funkcií vývojového kontajnera Bookworm a opravili problémy s funkciami Dockeru, voliteľnou inštaláciou balíkov Node a balením Azure CLI.
- Pripli sme desať externých repozitárov a zdokumentovali výsledky všetkých 20 komponentov: štyri obrazy, dve kompilácie C# API a päť kontrol zostavenia modulov Java/testovacích kontrol bolo dokončených; deväť jednotiek zostáva zablokovaných.

#### Dokumentácia a vzdelávacia cesta
- Prepojili sme [záznam o overení ukážok](examples/VALIDATION.md) z kurzu a vstupných stránok kapitol; historické recenzie kapitol zostali oddelené od novo vykonaných kontrol ukážok.
- Aktualizovali sme [študijnú príručku](resources/study-guide.md) a stručné úvody pre začiatočníkov tak, aby používali udržiavanú ukážku Flask namiesto archivovaných šablón todo.
- Rozlíšili sme spustiteľné lokálne aplikácie, maloobchodné zástupné riešenia, zostavenia externých zdrojov, inferenciu modelov a prácu na pripravenosti na produkciu.
- Zdokumentovali sme päť samostatných plánov externého nasadenia, výhradne syntetické vstupy, bezheslové overovanie a výslovnú zodpovednosť za vyčistenie.

#### Obmedzenia a ochrana súkromia
- Úplné zriaďovanie maloobchodného riešenia vo viacerých oblastiach je naďalej blokované kapacitou služieb a obmedzením zriaďovania na strane služby. Úspešná inferencia vkladania do inventára/nepotvrdzuje správnosť celej maloobchodnej aplikácie.
- Predvolený krok po vytvorení vývojového kontajnera narazil na chyby TLS vo verejnom PyPI; výslovne zvolená cesta cez zrkadlo s overeným certifikátom prešla. Privilegovaný modul Docker-in-Docker a interaktívne spustenie v Codespaces neboli testované.
- Kontroly zostavenia externých projektov používali čistý verejný zdrojový kód a alternatívne verejné spôsoby získavania balíkov boli výslovne označené; nepoužilo sa žiadne nasadenie do externého cloudu, súkromné údaje, uložené kľúče API ani heslá.
- Verejné záznamy vynechávajú súkromné identifikátory účtov/a prostriedkov, hodnoty koncových bodov, výpisy prostredí, tokeny, výstupy modelov a vektory. Archivované odkazy a staršie položky záznamu zmien sú historické, nie aktuálne odporúčania na nasadenie.
- Samostatne schválené vyčistenie maloobchodných prostriedkov je dokončené a neprítomnosť skupiny prostriedkov bola výslovne overená. Vyhradená skupina Foundry pre chat zostáva zachovaná; pôvodné dočasné skupiny a nepoužitá záložná skupina už neexistujú. Odstránenie nebolo odoslané znova a neodstránili sa žiadne nesúvisiace prostriedky ani nevykonalo vymazanie soft-delete.

### [v3.25.0] - 2026-11-09

#### Rozšírenie Microsoft Foundry 1.0 je teraz všeobecne dostupné

Balík `microsoft.foundry` 1.0 je **vydaný a všeobecne dostupný**, ako bolo oznámené [5. novembra 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurz teraz učí pracovný postup vydania GA, nie pripravované vydanie. Začnite s AZD **1.37.0 alebo novším** a `azd ext install microsoft.foundry`.

#### Dostupné v tejto aktualizácii kurzu
- Anglické pokyny používajú balík GA ako predvolenú cestu inštalácie a vysvetľujú jeho sedem samostatne verzovaných základných rozšírení.
- Návod na [hosťovaných agentov](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) sa venuje ukážke Responses API z upstreamového Python Agent Framework, aktuálnemu uv, Pythonu 3.13+, výberu nového/alebo existujúceho projektu, opätovnému použitiu modelu a kontrole `azure.yaml`.
- Pracovný postup od lokálneho prostredia ku cloudu zahŕňa testovanie pomocou Agent Inspector, náklady na volania modelov podporovaných Azure, zostavovanie vzdialeného kódu, vyvolanie nasadenej aplikácie, sledovanie v cloude, náhľad nasadenia, protokoly a diagnostiku.
- Samostatné pokyny na vyhodnocovanie opisujú generovanie a kontrolu množín údajov/rubriky, konfiguráciu pomenovaného vyhodnotenia, registráciu aktív a kontrolu výsledkov. Staršie pokyny na vyhodnocovanie/a optimalizáciu sú súčasťou histórie migrácie, nie aktuálnym základom vydania.
- Pokyny Foundry pre CI/a CD zahŕňajú inštaláciu rozšírenia na spúšťači, overené nasadenie, prístup k aktívam vyhodnocovania/a výslovnú bránu kvality.
- Pokyny na vyčistenie rozlišujú novovytvorené a opätovne použité projekty Foundry. Workshop odkazuje na samostatné cvičenie GA bez nahradenia testov špecifických pre jeho ukážku.
- Navigácia kurzu, vzdelávacie ciele, predpoklady nastavenia, ťahák, časté otázky a študijná príručka zodpovedajú pracovnému postupu GA. Vygenerované preklady sa neupravujú ručne.

#### Rozsah kontroly
- Vychádza z oznámenia GA, odkazovaných pokynov Microsoft Learn a konfigurácie upstreamovej ukážky. Nevykonalo sa žiadne živé zriaďovanie v Azure, nasadenie, vyvolanie modelu ani vyhodnocovanie.
- Vydanie balíka GA neznamená, že sú všeobecne dostupné všetky voliteľné funkcie, samostatné rozšírenia či súpravy SDK, ani nepotvrdzuje pripravenosť ukážok na produkčné použitie.

### [v3.24.0]- 2026-11-04

#### Opravené
- Opravili sme navigáciu anglického kurzu, cesty k presunutým stránkam, chýbajúce kotvy a zastarané externé odkazy vrátane odkazu z kapitoly 2 na príručku produkčnej umelej inteligencie.
- Skontrolovali sme aktuálne pokyny podľa zverejnených verzií AZD 1.37.2, agents 1.0.0-beta.23 a evaluations 1.0.0-beta.2. Zdokumentovali sme samostatnú migráciu `azd ai eval` pracovného postupu a konfigurácie optimalizácie.
- Opravili sme nepodporované príznaky CLI, hranice overovania, pokyny k tajným údajom v prostredí v obyčajnom texte/a aktualizácie infraštruktúry, konfiguráciu modelov a príklady deštruktívnej obnovy.
- Aktualizovali sme workshop podľa aktuálnej ukážky AI Agents vrátane skutočných hookov, vstupov konfigurácie, testov vyhodnocovania, vstupných bodov red-teamingu a pozorovateľnosti.
- Opravili sme tvrdenia o implementácii ukážok a súvisiace problémy s konfiguráciou aplikácií/a infraštruktúry/. Materiál o maloobchodnej architektúre je výslovne odlíšený od kompletnej funkčnej aplikácie.
- Obnovili sme maticu jazykov CodeQL, vybrali podporovanú verziu Node.js 24 pre vývojový kontajner a upravili validátory nastavenia tak, aby hlásili zlyhanie príkazov na kontrolu verzie.

#### Pridali sme
- kontrolu odkazov v angličtine, ktorá funguje bez pripojenia/, regresné testy a pracovný postup dokumentácie, ktorý zostavuje aj workshop v prísnom režime. Vygenerované preklady a preložené obrázky sú vylúčené.

#### Rozsah overovania
- Kontroly zdrojového kódu, syntaxe, konfigurácie, lokálneho správania a sieťových odkazov nepotvrdzujú možnosť živého nasadenia v Azure, kvóty, RBAC, dostupnosť modelov v oblasti, fakturáciu, súlad s bezpečnostnými požiadavkami ani pripravenosť na produkciu.
- Staršie položky nižšie sú historické záznamy, nie aktuálne pokyny k príkazom alebo vydaniam.

### [v3.23.0] - 2026-07-13

#### Aktualizácia AZD 1.27.1: zosúladenie verzií
**Táto verzia opätovne overuje kurz podľa `azd` `1.27.1` (najnovšieho stabilného vydania z júla 2026) a aktuálneho rozšírenia AI agentov vo verzii preview `azure.ai.agents` `1.0.0-beta.5`, čím sa aktualizujú všetky označenia „overené podľa“ po vydaniach 1.26.0, 1.27.0 a 1.27.1.**

#### Zmeny
- **✅ Aktualizovali sme základné údaje o overení** z `azd 1.25.6` (júna 2026) na `azd 1.27.1` (júl 2026) v koreňovom README, vo všetkých README kapitol, v lekcii o vývojovom kontajneri kapitoly 1 (vrátane príkladov s pripnutými verziami), v lekcii o vlastných šablónach kapitoly 4, v lekcii o viacerých agentoch kapitoly 5 a v dokumentácii workshopu
- **🤖 Aktualizovali sme základné údaje kapitoly 2** z `azd 1.23.12` (marca 2026) na `azd 1.27.1` v `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`a `microsoft-foundry-integration.md`; dátumy poznámok o overení sme aktualizovali na 2026-07-13
- **🧩 Aktualizovali sme rozšírenie AI agentov** z `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` na aktuálne `1.0.0-beta.5` v README kapitoly 2 a `agents.md`
- **🧪 Príklad overenia workshopu** (`azd version` výstup) aktualizovaný na `1.27.1`

#### Poznámky k relevantným vydaniam azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Podpora Go pre Azure Functions vo Flex Consumption, `azd config sub-filter` filtre predplatných podľa nájomníka, samostatné balíky rozšírení (`azd x pack --bundle`)a `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modelovanie agentov projektov Azure AI Foundry/priamo v `azure.yaml` (inicializácii bez Bicepu/a bez Terraformu), podpora nasadenia kontajnerov pre App Service (`host: appservice` + `language: docker`), priame `-s/--source` pre `azd extension` príkazy a `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` príznak pre `azd extension install`, predvolené vylúčenie zastaraných modelov z katalógu/výziev na kvóty a niekoľko opráv chýb

#### Aktualizované súbory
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

#### Doplnenie medzier pre začiatočníkov #2: Tvorba šablón, vývojové kontajnery, Pulumi, Azure DevOps, hlavné názvy služby a ďalšie témy
**Táto verzia vypĺňa zostávajúce medzery na stredne pokročilej úrovni, ktoré odhalila analýza pokrytia azd: ako vytvárať a publikovať vlastnú šablónu, reprodukovateľné prostredia vývojových kontajnerov/a Codespaces, poskytovateľa infraštruktúry Pulumi, návod na CI/a CD v Azure DevOps, overovanie pomocou hlavného názvu služby, pokyny na výber hostiteľa (AKS/a Spring Apps), `azd restore`/`azd package` vysvetlenia, spracovanie chýb hookov a postupy pre tímové/zdieľané prostredia.**

#### Pridané
- **🧱 Nová lekcia kapitoly 4** `docs/chapter-04-infrastructure/custom-templates.md` — tvorba vlastnej šablóny azd: požadovaná štruktúra (`azure.yaml`, `infra/`, `src/`), pole `metadata.template` , parametrizácia infraštruktúry pomocou tokenu prostriedku `uniqueString()` a značky `azd-env-name` , lokálne testovanie pomocou `azd init --template <local-path>`, publikovanie na GitHub a odoslanie do galérie Awesome AZD
- **📦 Nová lekcia kapitoly 1** `docs/chapter-01-foundation/dev-containers.md` — reprodukovateľné prostredia azd pomocou vývojových kontajnerov a GitHub Codespaces: minimálna konfigurácia `.devcontainer/devcontainer.json` s použitím oficiálnej funkcie `ghcr.io/azure/azure-dev/azd` , funkcie špecifické pre jednotlivé jazyky, `docker-in-docker` pre hostiteľov kontajnerov a `azd auth login --use-device-code` na vzdialené prihlásenie
- **🧩 Pulumi s azd** v `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, rozloženie priečinkov Pulumi, zásobníky priradené k prostrediam azd, požadované výstupy/a označovanie, ako aj rovnaký pracovný postup `azd up` / `azd down` workflow
- **🎯 Pokyny na výber hostiteľa** v `docs/chapter-04-infrastructure/provisioning.md` — porovnanie vhodné pre začiatočníkov medzi `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`a `springapp`, s pokynmi, kedy zvoliť AKS alebo Azure Spring Apps
- **🛠️ Návod na CI/a CD v Azure DevOps** v `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, pripojenie služby s federáciou identít úloh (OIDC), vygenerovaný `azure-dev.yml`a nastavenie skupiny premenných
- **🔑 Hlavné názvy služby (Vzor 4)** pridaný do `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, neinteraktívne overovanie `azd auth login` pomocou tajného kľúča klienta alebo federovaného/poverenia OIDC, kedy ich použiť a ako bezpečne ukladať poverenia
- **🪝 Spracovanie chýb hookov** podsekcia v `docs/chapter-04-infrastructure/deployment-guide.md` — návratové kódy a `set -e`, `continueOnError`, samostatné testovanie hookov pomocou `azd hooks run`, prostredia shellu špecifické pre operačný systém a `--debug`
- **👥 Tímové / zdieľané prostredia** časť v `docs/chapter-03-configuration/configuration.md` — čo sa nachádza v `.azure/`, čo pridať do gitignore, prostredia jednotlivých vývojárov, `azd env list`/`select`a poskytovanie hodnôt prostredia v CI/a CD
- **🧰 `azd restore` a rozšírené `azd package`** vysvetlenia v `resources/cheat-sheet.md` — obnova závislostí a zostavenie artefaktu pripraveného na nasadenie bez jeho nasadenia

#### Zmenené
- **🧭 Tabuľka lekcií kapitoly 4** aktualizovaná o novú lekciu „Vytvorenie vlastnej šablóny“ (Lekcia 3)
- **🧭 Tabuľka lekcií kapitoly 1** aktualizovaná o novú lekciu „Dev Containers a Codespaces“ (Lekcia 5); pätičky navigácie sú prepojené medzi kapitolami `bring-your-own-app.md` a `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Doplnenie medzier v učive pre začiatočníkov: praktická lekcia o viacerých agentoch, „Použite vlastnú aplikáciu“, Terraform a návod CI/CD
**Táto verzia vypĺňa najväčšie medzery v úplnej príručke pre začiatočníkov pridaním dvoch nových praktických lekcií (praktický návod na nasadenie viacerých agentov a pridanie azd do existujúcej aplikácie), úvod do hooks pre začiatočníkov, časť o Terraforme s azd, podrobný návod na vytvorenie pipeline GitHub Actions, vysvetlenie nových rozšírení v režime preview a výslovný kontrolný zoznam na overenie nasadenia.**

#### Pridané
- **🤝 Nová lekcia kapitoly 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — praktický návod na nasadenie dvoch agentov (orchestrátor + špecialisti) s použitím skutočnej šablóny (`contoso-creative-writer`), ktorý vysvetľuje, kedy použiť viacerých agentov, `azd up` workflow, porozumenie nasadeným prostriedkom, sledovanie naprieč agentmi, prispôsobenie a vyčistenie
- **📦 Nová lekcia kapitoly 1** `docs/chapter-01-foundation/bring-your-own-app.md` — ako pridať azd do existujúceho projektu pomocou možnosti `azd init` („použiť kód v aktuálnom adresári“), porozumenie `azure.yaml` a `infra/`, `azd infra generate`, zisťovanie hostiteľa a nasadzovanie pomocou `azd up`
- **🌐 Terraform s azd** časť pridaná do `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfigurácie, `.tf` štruktúry priečinkov, požadovaných `AZURE_*` výstupov a `azd-env-name` označovania značkami, ako aj rovnaký `azd up` / `azd down` workflow (vypĺňa medzeru, keď sa uvádzala podpora Terraformu, no zobrazoval sa iba Bicep)
- **⚙️ Podrobný návod na GitHub Actions** v `docs/chapter-08-production/production-ai-practices.md` — od repozitára GitHub po automatizované nasadzovanie: `azd pipeline config`, federované poverenia OIDC (bez uložených tajomstiev), vygenerovaný `azure-dev.yml`a pokyny k tajomstvám a premenným
- **🪝 Úvod pre začiatočníkov „Začínate s hooks?“** v `docs/chapter-04-infrastructure/deployment-guide.md` — čo je hook, tabuľka fáz hookov, minimálny prvý hook a manuálne spúšťanie hookov pomocou `azd hooks run`
- **✅ "Kontrolný zoznam „Overenie nasadenia“** pridaný do kroku 5 v `docs/chapter-01-foundation/first-project.md` — test funkčnosti, kontrola koncového bodu stavu a výslovné kritériá úspechu
- **🧩 Vysvetlenie nových rozšírení v režime preview** `azure.ai.skills` a `azure.ai.connections` (čo sú a kedy ich použiť) v `docs/chapter-08-production/production-ai-practices.md`

#### Zmenené
- **🧭 Tabuľka lekcií kapitoly 5** opravená: `multi-agent-basics.md` teraz je lekciou 1 (jedinou plne praktickou lekciou), pričom sa jasne uvádza, že lekcia 2 je v kapitole 6 a scenár Retail je architektonický návrh, nie šablóna nasaditeľná jediným príkazom
- **🧭 Tabuľka lekcií kapitoly 1** teraz obsahuje novú lekciu „Použite vlastnú aplikáciu“ (Lekcia 4)
- **🔗 Pätičky navigácie** aktualizované: `first-project.md` teraz odkazuje ďalej na `bring-your-own-app.md`

#### Opravené
- **🧱 Vyriešená medzera v podpore Terraformu, ktorá sa uvádzala, ale chýbala** — kurz predtým spomínal podporu Terraformu bez toho, aby ju ukázal
- **🔀 Opravené zavádzajúce krížové odkazy v kapitole 5** ktoré naznačovali, že existuje úplná implementácia viacerých agentov, hoci bol k dispozícii iba architektonický návrh

#### Aktualizované súbory
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nové)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nové)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Aktualizácia AZD 1.25.6, úplný súbor príkazov životného cyklu agenta a premenovanie Aspire
**Táto verzia opätovne overuje kurz podľa `azd` `1.25.6` (júna 2026) a `azure.ai.agents` `0.1.40-preview` rozšírenia, pričom pokyny k AI rozširuje od „vytvorenia kostry agenta“ na celý životný cyklus agenta (testovanie → vyhodnocovanie → optimalizácia → kontrola → odstránenie), predstavuje nové `azure.ai.skills` a `azure.ai.connections` rozšírenia v režime preview a uvádza zmenu názvu produktu z „.NET Aspire“ na „Aspire“.**

#### Pridané
- **🔁 Pokrytie celého životného cyklu agenta** pre začiatočníkov a AI inžinierov v celej dokumentácii:
  - `docs/chapter-01-foundation/azd-basics.md` — tabuľka životného cyklu (vytvorenie kostry → testovanie → meranie → zlepšovanie → kontrola → vyčistenie) pridaná do časti Rozšírenia a príkazy AI
  - `docs/chapter-08-production/production-ai-practices.md` — nová časť „Správa životného cyklu agenta“, ktorá pokrýva `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, a `delete --force`
  - `resources/cheat-sheet.md` — rozšírené príkazy AI Agent o `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, a `delete --force`
- **🧩 Nové rozšírenia v režime preview** zdokumentované: `azure.ai.skills` (opätovne použiteľné zručnosti agentov) a `azure.ai.connections` (pripojenia Foundry) pridané do tabuľky rozšírení a stručného prehľadu
- **⏱️ Pokyny k času odozvy** — `azd ai agent invoke` v príkladoch sa teraz uvádza, že sa vypisuje celková latencia aj čas do prvého bajtu
- **📌 Banner verzie** v koreňovom súbore README, ktorý odkazuje študentov na `azd version` a `azd upgrade`

#### Zmenené
- **✅ Aktualizovaný základ overovania** z `azd 1.23.12` (marca 2026) na `azd 1.25.6` (jún 2026) vo všetkých súboroch README kapitol a v dokumentácii workshopu
- **🤖 Poznámka k rozšíreniu v kapitole 2** aktualizovaná z `azure.ai.agents` `0.1.18-preview` na `0.1.40-preview`
- **🧪 Príklad overenia workshopu** (`azd version` výstup) aktualizovaný tak, aby `1.25.6`
- **🧭 Súbor README „Čo je nové v azd dnes"** aktualizovaný tak, aby vyzdvihoval celý životný cyklus agenta, nové rozšírenia AI a nedávne vylepšenia používateľského prostredia (`azd init` idempotenciu, `azd auth login` vymazanie zastaraných tokenov, `azd tool` výzvu pri prvom spustení)
- **📖 agents.md kapitoly 2 (Možnosť 4)** teraz odkazuje študentov na príkazy životného cyklu po nasadení, namiesto toho, aby sa končilo pri `azd up`

#### Opravené
- **🏷️ Názvoslovie produktu** — pridaná poznámka o premenovaní Aspire („.NET Aspire“ sa teraz nazýva jednoducho „Aspire“); podpora Aspire v azd sa nemení
- **🔎 Overenie aktuálneho vydania** potvrdené podľa informačného kanála vydaní Azure Developer CLI: stabilné CLI `1.25.6` (2026-06-12) a `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Aktualizované súbory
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

#### Spresnenie úvodného obsahu pre začiatočníkov, overenie nastavenia a záverečné vyčistenie príkazov AZD
**Táto verzia nadväzuje na overovaciu kontrolu AZD 1.23 a aktualizuje dokumentáciu so zameraním na začiatočníkov: spresňuje pokyny na uprednostnenie overovania cez AZD, pridáva skripty na overenie miestneho nastavenia, kontroluje kľúčové príkazy podľa aktuálneho AZD CLI a odstraňuje posledné zastarané odkazy na príkazy v anglických zdrojových súboroch mimo denníka zmien.**

#### Pridané
- **🧪 Skripty na overenie nastavenia pre začiatočníkov** s `validate-setup.ps1` a `validate-setup.sh` aby si študenti mohli pred začiatkom kapitoly 1 overiť požadované nástroje
- **✅ Kroky na úvodné overenie nastavenia** v koreňovom súbore README a v súbore README kapitoly 1, aby sa chýbajúce predpoklady odhalili ešte pred `azd up`

#### Zmenené
- **🔐 Pokyny na overovanie pre začiatočníkov** teraz dôsledne uprednostňujú `azd auth login` ako hlavný spôsob pre pracovné postupy AZD, pričom `az login` sa uvádza ako voliteľná možnosť, pokiaľ sa príkazy Azure CLI nepoužívajú priamo
- **📚 Úvodný postup v kapitole 1** teraz študentom odporúča overiť si miestne nastavenie pred inštaláciou, overovaním a prvým nasadením
- **🛠️ Správy validátora** teraz jasne rozlišujú medzi povinnými požiadavkami a voliteľnými upozorneniami Azure CLI pre začiatočníkov, ktorí používajú iba AZD
- **📖 Dokumentácia ku konfigurácii, riešeniu problémov a príkladom** teraz rozlišuje medzi povinným overením AZD a voliteľným prihlásením do Azure CLI tam, kde sa predtým uvádzali bez kontextu

#### Opravené
- **📋 Zostávajúce odkazy na príkazy v anglických zdrojových súboroch** aktualizované na aktuálne podoby AZD vrátane `azd config show` v stručnom prehľade a `azd monitor --overview` tam, kde sa mali uvádzať pokyny k prehľadu v Azure Portal
- **🧭 Tvrdenia pre začiatočníkov v kapitole 1** zmiernené, aby sa predišlo prehnaným sľubom o zaručenom priebehu bez chýb alebo možnosti vrátenia zmien vo všetkých šablónach a prostriedkoch Azure
- **🔎 Overenie aktuálneho CLI** potvrdilo aktuálnu podporu pre `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, a `azd down --force --purge`

#### Aktualizované súbory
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

#### Overenie AZD 1.23.12, rozšírenie prostredí workshopu a aktualizácia modelov AI
**Táto verzia vykonáva kontrolu dokumentácie podľa `azd` `1.23.12`, aktualizuje zastarané príklady príkazov AZD, obnovuje pokyny k modelom AI podľa aktuálnych predvolených nastavení a rozširuje pokyny k workshopu tak, aby okrem GitHub Codespaces podporovali aj dev kontajnery a lokálne klony.**

#### Pridané
- **✅ Poznámky k overeniu v základných kapitolách a dokumentácii workshopu** aby bol pre študentov používajúcich novšie alebo staršie zostavy CLI jasne uvedený testovaný základ AZD
- **⏱️ Pokyny k časovému limitu nasadenia** pre dlho trvajúce nasadenia aplikácií AI pomocou `azd deploy --timeout 1800`
- **🔎 Kroky na kontrolu rozšírení** s `azd extension show azure.ai.agents` v dokumentácii pracovných postupov AI
- **🌐 Rozšírené pokyny k prostrediam workshopu** pre GitHub Codespaces, dev kontajnery a lokálne klony s MkDocs

#### Zmenené
- **📚 Súbory README s úvodom ku kapitolám** teraz dôsledne uvádzajú overenie podľa `azd 1.23.12` v častiach venovaných základom, konfigurácii, infraštruktúre, viacerým agentom, príprave pred nasadením, riešeniu problémov a produkcii
- **🛠️ Odkazy na príkazy AZD** aktualizované na aktuálne podoby v celej dokumentácii:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` alebo `azd env get-value(s)` podľa kontextu
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` tam, kde sa mal uvádzať prehľad Application Insights
- **🧪 Príklady poskytovania ukážok v režime preview** zjednodušené na aktuálne podporované používanie, napríklad `azd provision --preview` a `azd provision --preview -e production`
- **🧭 Postup workshopu** aktualizovaný tak, aby študenti mohli absolvovať cvičenia v Codespaces, dev kontajneri alebo lokálnom klone, namiesto predpokladu, že sa používajú iba Codespaces
- **🔐 Pokyny k overovaniu** teraz uprednostňujú `azd auth login` pre pracovné postupy AZD, pričom `az login` sa uvádza ako voliteľná možnosť pri priamom používaní príkazov Azure CLI

#### Opravené
- **🪟 Príkazy na inštaláciu vo Windows** zjednotené podľa aktuálneho `winget` zápisu názvov balíkov v inštalačnej príručke
- **🐧 Pokyny na inštaláciu v Linuxe** opravené tak, aby sa predišlo nepodporovaným pokynom pre správcov balíkov špecifickým pre jednotlivé distribúcie a aby sa podľa potreby odkazovalo na súbory vydaní `azd` správcu balíkov
- **📦 Príklady modelov AI** aktualizované zo starších predvolených hodnôt, ako sú `gpt-35-turbo` a `text-embedding-ada-002` na aktuálne príklady, ako sú `gpt-4.1-mini`, `gpt-4.1`a `text-embedding-3-large`
- **📋 Úryvky k nasadeniu a diagnostike** opravené tak, aby v protokoloch, skriptoch a krokoch na riešenie problémov používali aktuálne príkazy prostredia a stavu
- **⚙Pokyny pre GitHub Actions** aktualizované z `Azure/setup-azd@v1.0.0` na `Azure/setup-azd@v2`
- **🤖 MCP/Pokyny k súhlasu s Copilotom** aktualizované z `azd mcp consent` na `azd copilot consent list`

#### Vylepšené
- **🧠 Pokyny v kapitole o AI** teraz lepšie vysvetľujú správanie citlivé na ukážkovú verziu `azd ai` správanie, prihlasovanie špecifické pre nájomníka, aktuálne používanie rozšírení a aktualizované odporúčania na nasadzovanie modelov
- **🧪 Pokyny k workshopu** teraz používajú realistickejšie príklady verzií a zrozumiteľnejšie pokyny na nastavenie prostredia pre praktické laboratóriá
- **📈 Dokumentácia k produkčnému prostrediu a riešeniu problémov** teraz lepšie zodpovedá aktuálnym príkladom monitorovania, záložných modelov a nákladových úrovní

#### Aktualizované súbory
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

#### Príkazy AZD AI CLI, overovanie obsahu a rozšírenie šablón
**Táto verzia pridáva `azd ai`, `azd extension`a `azd mcp` pokrytie príkazov v kapitolách venovaných AI, opravuje nefunkčné odkazy a zastaraný kód v agents.md, aktualizuje stručnú referenčnú príručku a prepracúva sekciu Example Templates vrátane overených popisov a nových šablón Azure AI AZD.**

#### Pridané
- **🤖 Pokrytie AZD AI CLI** v 7 súboroch (predtým iba v kapitole 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nová sekcia „Rozšírenia a príkazy AI“, ktorá predstavuje `azd extension`, `azd ai agent init`a `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Možnosť 4: `azd ai agent init` s porovnávacou tabuľkou (prístup so šablónou a prístup s manifestom)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Podsekcie „Rozšírenia AZD pre Foundry“ a „Nasadenie s agentom na prvom mieste“
  - `docs/chapter-05-multi-agent/README.md` — Rýchly štart teraz uvádza cesty nasadenia pomocou šablóny aj manifestu
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Sekcia Nasadenie teraz zahŕňa `azd ai agent init` možnosť
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Podsekcia „Príkazy rozšírenia AZD AI na diagnostiku“
  - `resources/cheat-sheet.md` — Nová sekcia „Príkazy AI a rozšírení“ s príkazmi `azd extension`, `azd ai agent init`, `azd mcp`a `azd infra generate`
- **📦 Nové ukážkové šablóny AZD AI** v `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG v .NET s Blazor WebAssembly, Semantic Kernel a podporou hlasového chatu
  - **azure-search-openai-demo-java** — Chat RAG v Jave s využitím Langchain4J a ACA/možnosti nasadenia AKS
  - **contoso-creative-writer** — Aplikácia na kreatívne písanie s viacerými agentmi, využívajúca Azure AI Agent Service, Bing Grounding a Prompty
  - **serverless-chat-langchainjs** — Bezserverové RAG s využitím Azure Functions, LangChain.js a Cosmos DB s podporou lokálneho vývoja pomocou Ollama
  - **chat-with-your-data-solution-accelerator** — Podnikový akcelerátor RAG s portálom správcu, integráciou Teams a PostgreSQL/možnosti Cosmos DB
  - **azure-ai-travel-agents** — Referenčná aplikácia na orchestráciu MCP s viacerými agentmi a servermi v .NET, Pythone, Jave a TypeScripte
  - **azd-ai-starter** — Minimálna štartovacia šablóna infraštruktúry Azure AI v Bicepe
  - **🔗 Odkaz na galériu Awesome AZD AI** — Odkaz na [galériu awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (viac než 80 šablón)

#### Opravené
- **🔗 navigácia v agents.md**: Odkazy Predchádzajúca a Nasledujúca teraz zodpovedajú poradiu lekcií v súbore README kapitoly 2/Integrácia Microsoft Foundry → Agenti → Nasadenie modelov AI (nefunkčné odkazy v agents.md)
- **🔗 opravené na**: `production-ai-practices.md` 3 výskyty `../chapter-08-production/production-ai-practices.md` (zastaraný kód v agents.md)
- **📦 Nahradené**: za `opencensus` + súpravu SDK OpenTelemetry `azure-monitor-opentelemetry` neplatné API v agents.md
- **🐛 Presunuté**: z `max_tokens` na `create_agent()` ako `create_run()` počítanie tokenov v agents.md `max_completion_tokens`
- **🔢 Nahradený hrubý**: odhad za `len//4` azure-search-openai-demo `tiktoken.encoding_for_model()`
- **Opravené služby z „Cognitive Search + App Service“ na „Azure AI Search + Azure Container Apps“**: predvolený hostiteľ zmenený v októbri 2024 (contoso-chat)
- **Popis aktualizovaný tak, aby odkazoval na Azure AI Foundry + Prompty, v súlade so skutočným názvom a technologickým balíkom úložiska**: Odstránené

#### ai-document-processing
- **Odstránený odkaz na nefunkčnú šablónu**: úložisko nie je verejne dostupné ako šablóna AZD (Vylepšené)

#### cvičenia v agents.md
- **📝 Cvičenie 1 teraz zobrazuje očakávaný výstup a krok; Cvičenie 2 obsahuje celý registračný kód; Cvičenie 3 nahrádza vágne pokyny konkrétnymi príkazmi**: cvičenia `azd monitor` registračný kód `FunctionTool` príkazy `prepdocs.py` zdroje v agents.md
- **📚 Odkazy na dokumentáciu aktualizované na aktuálnu dokumentáciu a rýchly štart služby Azure AI Agent Service**: tabuľka Ďalšie kroky v agents.md
- **📋 Pridaný odkaz na laboratórium AI Workshop Lab pre pokrytie celej kapitoly**: Aktualizované súbory

#### Vylepšenie navigácie v kurze
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Táto verzia vylepšuje navigáciu medzi kapitolami v README.md pomocou rozšíreného formátu tabuľky
**Zmenené.**

#### Tabuľka prehľadu kurzu
- **Rozšírená o priame odkazy na lekcie, odhady trvania a hodnotenia náročnosti**: Vyčistenie priečinkov
- **Odstránené nadbytočné staré priečinky**: nasadenie (začíname/pred nasadením/riešenie problémov/Overenie odkazov/)
- **Overených všetkých viac než 21 interných odkazov v tabuľke prehľadu kurzu**: Aktualizácie názvov produktov

### [v3.16.0] - 2026-02-05

#### Táto verzia aktualizuje odkazy na produkty podľa aktuálnej značky Microsoft
**Zmenené.**

#### Microsoft Foundry → Microsoft Foundry
- **Všetky odkazy aktualizované v súboroch, ktoré nie sú prekladmi**: Azure AI Agent Service → Foundry Agents
- **Názov služby aktualizovaný podľa aktuálnej značky**: Aktualizované súbory

#### - Hlavná vstupná stránka kurzu
- `README.md` - História verzií
- `changelog.md` - Štruktúra kurzu
- `course-outline.md` - Sprievodca agentmi AI
- `docs/chapter-02-ai-development/agents.md` - Dokumentácia k príkladom
- `examples/README.md` - Vstupná stránka workshopu
- `workshop/README.md` - Register workshopu
- `workshop/docs/index.md` - Všetky súbory s pokynmi k workshopu
- `workshop/docs/instructions/*.md` Výrazná reštrukturalizácia úložiska: názvy priečinkov podľa kapitol

---

### [v3.15.0] - 2026-02-05

#### Táto verzia reorganizuje dokumentáciu do vyhradených priečinkov kapitol, aby bola navigácia prehľadnejšia
**Premenované priečinky.**

#### Staré priečinky boli nahradené priečinkami s číslami kapitol:
Pridané nové:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Presuny súborov `docs/chapter-05-multi-agent/`

#### Súbor
| Z | Do | azd-basics.md |
|------|------|---|
| getting-started | chapter-01-foundation/ | installation.md/ |
| getting-started | chapter-01-foundation/ | first-project.md/ |
| getting-started | chapter-01-foundation/ | configuration.md/ |
| getting-started | chapter-03-configuration/ | authsecurity.md/ |
| getting-started | chapter-03-configuration/ | microsoft-foundry-integration.md/ |
| microsoft-foundry | chapter-02-ai-development/ | agents.md/ |
| microsoft-foundry | chapter-02-ai-development/ | ai-model-deployment.md/ |
| microsoft-foundry | chapter-02-ai-development/ | ai-workshop-lab.md/ |
| microsoft-foundry | chapter-02-ai-development/ | production-ai-practices.md/ |
| microsoft-foundry | chapter-08-production/ | deployment-guide.md/ |
| deployment | chapter-04-infrastructure/ | provisioning.md/ |
| deployment | chapter-04-infrastructure/ | Všetky súbory pred nasadením/ |
| pre-deployment | chapter-06-pre-deployment/ | Všetky súbory na riešenie problémov/ |
| troubleshooting | chapter-07-troubleshooting/ | Pridané/ |

#### Súbory README kapitol
- **📚 V každom priečinku kapitoly vytvorený súbor README.md s obsahom:**: Ciele vzdelávania a trvanie
  - Tabuľka lekcií s popismi
  - Príkazy na rýchly štart
  - Navigácia do ostatných kapitol
  - Zmenené

#### Aktualizované všetky interné odkazy
- **🔗 Aktualizovaných viac než 78 ciest vo všetkých súboroch dokumentácie**: ️ Hlavný súbor README.md
- **🗺Aktualizovaný prehľad kurzu podľa novej štruktúry kapitol**: príklady
- **📝 README.md/Aktualizované krížové odkazy na priečinky kapitol**: Odstránené

#### Stará štruktúra priečinkov
- getting-started (microsoft-foundry/deployment/pre-deployment/troubleshooting/ai-foundry/Reštrukturalizácia úložiska: navigácia medzi kapitolami/)

---

### [v3.14.0] - 2026-02-05

#### Táto verzia pridala súbory README na navigáciu medzi kapitolami
**nahradené verziou v3.15.0 (Nový sprievodca agentmi AI).**

---

### [v3.13.0] - 2026-02-05

#### Táto verzia pridáva komplexného sprievodcu nasadzovaním agentov AI pomocou Azure Developer CLI
**Pridané.**

#### docs
- **🤖 microsoft-foundry/agents.md/Komplexný sprievodca zahŕňajúci:**: Čo sú agenti AI a čím sa líšia od chatbotov
  - Tri šablóny agentov na rýchly štart
  - Foundry Agents, Prompty, RAG (Vzory architektúry agentov)
  - jeden agent, RAG, viacero agentov (Konfigurácia a prispôsobenie nástrojov)
  - Monitorovanie a sledovanie metrík
  - Náklady a optimalizácia
  - Bežné scenáre riešenia problémov
  - Tri praktické cvičenia s kritériami úspešnosti
  - Štruktúra obsahu

#### Úvod
- **Základy agentov pre začiatočníkov**: Rýchly štart
- **Nasadenie agentov pomocou**: Vzory architektúry `azd init --template get-started-with-ai-agents`
- **Vizuálne diagramy vzorov agentov**: Konfigurácia
- **Nastavenie nástrojov a premenných prostredia**: Monitorovanie
- **Integrácia s Application Insights**: Cvičenia
- **Postupné praktické učenie**: 20 – 45 minút na každé cvičenie (Aktualizácia prostredia DevContainer)

---

### [v3.12.0] - 2026-02-05

#### Táto verzia aktualizuje konfiguráciu vývojového kontajnera modernými nástrojmi a lepšími predvolenými nastaveniami na výučbu AZD
**Zmenené.**

#### Základný obraz
- **🐳 Aktualizovaný z**: na `python:3.12-bullseye` najnovšiu stabilnú verziu Debianu `python:3.12-bookworm` (Názov kontajnera)
- **📛 Premenovaný z „Python 3“ na „AZD pre začiatočníkov“ pre lepšiu zrozumiteľnosť**: Pridané

#### Nové funkcie Dev Container
- **🔧 so zapnutou podporou Bicep**:
  - `azure-cli` Verzia LTS pre šablóny AZD
  - `node:20` (na správu šablón)
  - `github-cli` na nasadzovanie aplikácií kontajnera
  - `docker-in-docker` Presmerovanie portov

- **🔌 Vopred nakonfigurované porty na bežný vývoj:**: Ukážka MkDocs
  - 8000 (Webové aplikácie)
  - 3000 (Python Flask)
  - 5000 (API)
  - 8080 (Nové rozšírenia VS Code)

- **🧩 - Vylepšené IntelliSense pre Python**:
  - `ms-python.vscode-pylance` - Podpora Azure Functions
  - `ms-azuretools.vscode-azurefunctions` - Podpora Azure Functions
  - `ms-azuretools.vscode-docker` - Podpora Dockeru
  - `ms-azuretools.vscode-bicep` - Podpora jazyka Bicep
  - `ms-azure-devtools.azure-resource-groups` - Správa prostriedkov Azure
  - `yzhang.markdown-all-in-one` - Úpravy Markdownu
  - `DavidAnson.vscode-markdownlint` - Kontrola syntaxe Markdownu
  - `bierner.markdown-mermaid` - Podpora diagramov Mermaid
  - `redhat.vscode-yaml` - Podpora YAML (pre azure.yaml)
  - `eamodio.gitlens` - Vizualizácia Gitu
  - `mhutchie.git-graph` - História Gitu

- **⚙️ Nastavenia VS Code**: Pridané predvolené nastavenia pre interpret Pythonu, formátovanie pri ukladaní a odstraňovanie koncových medzier

- **📦 Aktualizovaný súbor requirements-dev.txt**:
  - Pridaný doplnok MkDocs minify
  - Pridaný pre-commit na kontrolu kvality kódu
  - Pridané balíky Azure SDK (azure-identity, azure-mgmt-resource)

#### Opravené
- **Príkaz po vytvorení**: Teraz overuje inštaláciu AZD a Azure CLI pri spustení kontajnera

---

### [v3.11.0] - 2026-02-05

#### Výrazne prepracovaná príručka README pre začiatočníkov
**Táto verzia výrazne zlepšuje súbor README.md, aby bol prístupnejší pre začiatočníkov, a pridáva dôležité zdroje pre vývojárov AI.**

#### Pridané
- **🆚 Porovnanie Azure CLI a AZD**: Jasné vysvetlenie, kedy použiť jednotlivé nástroje, s praktickými príkladmi
- **🌟 Odkazy na Awesome AZD**: Priame odkazy na galériu komunitných šablón a zdroje pre prispievateľov:
  - [Galéria Awesome AZD](https://azure.github.io/awesome-azd/) - Viac ako 200 šablón pripravených na nasadenie
  - [Odoslať šablónu](https://github.com/Azure/awesome-azd/issues) - Príspevok komunity
- **🎯 Stručný sprievodca rýchlym začiatkom**: Zjednodušená trojkroková časť na začiatok (Inštalácia → Prihlásenie → Nasadenie)
- **📊 Tabuľka navigácie podľa skúseností**: Jasné pokyny, kde začať, podľa skúseností vývojára

#### Zmenené
- **Štruktúra súboru README**: Preusporiadaná pre postupné odhaľovanie informácií – najprv kľúčové informácie
- **Úvodná časť**: Prepísaná tak, aby vysvetľovala „Kúzlo `azd up`“ úplným začiatočníkom
- **Odstránený duplicitný obsah**: Odstránená duplicitná časť na riešenie problémov
- **Príkazy na riešenie problémov**: Opravená `azd logs` referencia na použitie platného `azd monitor --logs`

#### Opravené
- **🔐 Príkazy na overenie totožnosti**: Pridané `azd auth login` a `azd auth logout` do súboru cheat-sheet.md
- **Neplatné odkazy na príkazy**: Odstránené zostávajúce `azd logs` z časti na riešenie problémov v súbore README

#### Poznámky
- **Rozsah**: Zmeny sa týkajú hlavného súboru README.md a zdrojov/cheat-sheet.md
- **Cieľová skupina**: Vylepšenia sú určené najmä vývojárom, ktorí so systémom AZD začínajú

---

### [v3.10.0] - 2026-02-05

#### Aktualizácia správnosti príkazov Azure Developer CLI
**Táto verzia opravuje neexistujúce príkazy AZD v celej dokumentácii a zabezpečuje, aby všetky príklady kódu používali platnú syntax Azure Developer CLI.**

#### Opravené
- **🔧 Odstránené neexistujúce príkazy AZD**: Komplexná kontrola a oprava neplatných príkazov:
  - `azd logs` (neexistuje) → nahradené príkazom `azd monitor --logs` alebo alternatívami Azure CLI
  - `azd service` podpríkazy (neexistujú) → nahradené príkazmi `azd show` a Azure CLI
  - `azd infra import/export/validate` (neexistujú) → odstránené alebo nahradené platnými alternatívami
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` príznaky (neexistujú) → odstránené
  - `azd provision --what-if/--rollback` príznaky (neexistujú) → aktualizované na používanie `--preview`
  - `azd config validate` (neexistuje) → nahradené príkazom `azd config list`
  - `azd info`, `azd history`, `azd metrics` (neexistujú) → odstránené

- **📚 Súbory aktualizované opravami príkazov**:
  - `resources/cheat-sheet.md`: Výrazne prepracovaný prehľad príkazov
  - `docs/deployment/deployment-guide.md`: Opravené stratégie vrátenia zmien a nasadenia
  - `docs/troubleshooting/debugging.md`: Opravené časti týkajúce sa analýzy denníkov
  - `docs/troubleshooting/common-issues.md`: Aktualizované príkazy na riešenie problémov
  - `docs/troubleshooting/ai-troubleshooting.md`: Opravená časť ladenia AZD
  - `docs/getting-started/azd-basics.md`: Opravené príkazy na monitorovanie
  - `docs/getting-started/first-project.md`: Aktualizované príklady monitorovania a ladenia
  - `docs/getting-started/installation.md`: Opravené príklady pomocníka a verzie
  - `docs/pre-deployment/application-insights.md`: Opravené príkazy na zobrazovanie denníkov
  - `docs/pre-deployment/coordination-patterns.md`: Opravené príkazy na ladenie agenta

- **📝 Aktualizovaný odkaz na verziu**: 
  - `docs/getting-started/installation.md`: Zmenená natvrdo zadaná `1.5.0` verzia na všeobecnú `1.x.x` s odkazom na vydania

#### Zmenené
- **Stratégie vrátenia zmien**: Dokumentácia aktualizovaná tak, aby používala vrátenie zmien založené na Gite (AZD nemá natívnu funkciu vrátenia zmien)
- **Zobrazovanie denníkov**: Nahradené odkazy na `azd logs` príkazmi `azd monitor --logs`, `azd monitor --live`, ako aj príkazmi Azure CLI
- **Časť o výkone**: Odstránené neexistujúce príznaky paralelného/a prírastkového nasadenia a uvedené platné alternatívy

#### Technické podrobnosti
- **Platné príkazy AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Platné príznaky azd monitor**: `--live`, `--logs`, `--overview`
- **Odstránené funkcie**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Poznámky
- **Overenie**: Príkazy overené podľa Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Dokončenie workshopu a aktualizácia kvality dokumentácie
**Táto verzia dokončuje interaktívne moduly workshopu, opravuje všetky nefunkčné odkazy v dokumentácii a zlepšuje celkovú kvalitu obsahu pre vývojárov AI používajúcich Microsoft AZD.**

#### Pridané
- **📝 CONTRIBUTING.md**: Nový dokument s pokynmi na prispievanie obsahuje:
  - Jasné pokyny na nahlasovanie problémov a navrhovanie zmien
  - Štandardy dokumentácie pre nový obsah
  - Pokyny pre príklady kódu a konvencie správ pri odovzdávaní zmien
  - Informácie o zapojení komunity

#### Dokončené
- **🎯 Modul workshopu 7 (Zhrnutie)**: Plne dokončený záverečný modul obsahuje:
  - Komplexné zhrnutie výsledkov workshopu
  - Časť o zvládnutých kľúčových konceptoch AZD, šablón a Microsoft Foundry
  - Odporúčania na pokračovanie v učebnej ceste
  - Cvičenia na výzvy workshopu s hodnotením náročnosti
  - Odkazy na spätnú väzbu a podporu komunity

- **📚 Modul workshopu 3 (Rozbor)**: Aktualizované vzdelávacie ciele obsahujú:
  - Pokyny na aktiváciu GitHub Copilot so servermi MCP
  - Pochopenie štruktúry priečinkov šablón AZD
  - Infraštruktúra ako kód (Bicep) vzory organizácie
  - Pokyny k praktickému laboratóriu

- **🔧 Modul workshopu 6 (Odstránenie nasadených prostriedkov)**: Dokončené s týmito témami:
  - Ciele týkajúce sa čistenia prostriedkov a správy nákladov
  - `azd down` použitie na bezpečné odstraňovanie infraštruktúry
  - Pokyny na obnovenie odstránených kognitívnych služieb
  - Doplnkové podnety na preskúmanie GitHub Copilot a Azure Portal

#### Opravené
- **🔗 Opravy nefunkčných odkazov**: Opravených viac ako 15 nefunkčných interných odkazov v dokumentácii:
  - `docs/ai-foundry/ai-model-deployment.md`: Opravené cesty k microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Opravené cesty k ai-model-deployment.md a production-ai-practices.md
  - `docs/getting-started/first-project.md`: Neexistujúci súbor cicd-integration.md nahradený súborom deployment-guide.md
  - `examples/retail-scenario.md`: Opravené cesty k často kladeným otázkam a príručke na riešenie problémov
  - `examples/container-app/microservices/README.md`: Opravené cesty na domovskú stránku kurzu a príručku nasadenia
  - `resources/faq.md` a `resources/glossary.md`: Aktualizované odkazy na kapitoly o AI
  - `course-outline.md`: Opravené odkazy na príručku pre inštruktorov a laboratórium workshopu AI

- **📅 Banner so stavom workshopu**: Stav „Vo výstavbe“ aktualizovaný na aktívny workshop s dátumom vo februári 2026

- **🔗 Navigácia workshopu**: Opravené nefunkčné navigačné odkazy v súbore README.md workshopu, ktoré smerovali do neexistujúceho priečinka lab-1-azd-basics

#### Zmenené
- **Prezentácia workshopu**: Odstránené upozornenie „vo výstavbe“; workshop je teraz dokončený a pripravený na použitie
- **Konzistentnosť navigácie**: Zabezpečená správna navigácia medzi modulmi vo všetkých moduloch workshopu
- **Odkazy na učebnú cestu**: Aktualizované krížové odkazy medzi kapitolami tak, aby používali správne cesty microsoft-foundry

#### Overené
- ✅ Všetky anglické súbory Markdown obsahujú platné interné odkazy
- ✅ Moduly workshopu 0–7 sú dokončené a obsahujú vzdelávacie ciele
- ✅ Navigácia medzi kapitolami a modulmi funguje správne
- ✅ Obsah je vhodný pre vývojárov AI používajúcich Microsoft AZD
- ✅ V celom materiáli sa zachoval jazyk a štruktúra vhodné pre začiatočníkov
- ✅ Súbor CONTRIBUTING.md poskytuje jasné pokyny pre prispievateľov z komunity

#### Technická implementácia
- **Overenie odkazov**: Automatizovaný skript PowerShell overil všetky interné odkazy na súbory .md
- **Kontrola obsahu**: Manuálna kontrola úplnosti workshopu a vhodnosti pre začiatočníkov
- **Navigačný systém**: Použité konzistentné vzory navigácie medzi kapitolami a modulmi

#### Poznámky
- **Rozsah**: Zmeny sa týkajú iba anglickej dokumentácie
- **Preklady**: Priečinky s prekladmi sa v tejto verzii neaktualizovali (automatický preklad sa zosynchronizuje neskôr)
- **Trvanie workshopu**: Dokončený workshop teraz poskytuje 3–4 hodiny praktického učenia

---

### [v3.8.0] - 2025-11-19

#### Pokročilá dokumentácia: monitorovanie, zabezpečenie a vzory koordinácie viacerých agentov
**Táto verzia pridáva komplexné lekcie najvyššej kvality o integrácii Application Insights, vzoroch overovania totožnosti a koordinácii viacerých agentov pre produkčné nasadenia.**

#### Pridané
- **📊 Lekcia o integrácii Application Insights**: v `docs/pre-deployment/application-insights.md`:
  - Nasadenie zamerané na AZD s automatickým zriaďovaním
  - Kompletné šablóny Bicep pre Application Insights a Log Analytics
  - Funkčné aplikácie v Pythone s vlastnou telemetriou (Viac ako 1 200 riadkov)
  - AI/vzory monitorovania LLM (tokeny modelov Microsoft Foundry/sledovanie nákladov)
  - 6 diagramov Mermaid (architektúra, distribuované trasovanie, tok telemetrie)
  - 3 praktické cvičenia (výstrahy, tabule, monitorovanie AI)
  - Príklady dotazov Kusto a stratégie optimalizácie nákladov
  - Živé streamovanie metrík a ladenie v reálnom čase
  - 40–50 minút učenia so vzormi pripravenými na produkčné použitie

- **🔐 Lekcia o vzoroch overovania totožnosti a zabezpečenia**: v `docs/getting-started/authsecurity.md`:
  - 3 vzory overovania totožnosti (pripojovacie reťazce, Key Vault, spravovaná identita)
  - Kompletné šablóny infraštruktúry Bicep na bezpečné nasadenia
  - Kód aplikácie Node.js s integráciou Azure SDK
  - 3 kompletné cvičenia (povolenie spravovanej identity, identity priradenej používateľom, obmena v Key Vault)
  - Osvedčené postupy zabezpečenia a konfigurácie RBAC
  - Sprievodca riešením problémov a analýza nákladov
  - Vzory bezheslového overovania totožnosti pripravené na produkčné použitie

- **🤖 Lekcia o vzoroch koordinácie viacerých agentov**: v `docs/pre-deployment/coordination-patterns.md`:
  - 5 vzorov koordinácie (sekvenčný, paralelný, hierarchický, riadený udalosťami, konsenzuálny)
  - Kompletná implementácia koordinačnej služby (Python/Flask, viac ako 1 500 riadkov)
  - 3 špecializované implementácie agentov (Výskumník, autor, redaktor)
  - Integrácia Service Bus na radenie správ
  - Správa stavu Cosmos DB pre distribuované systémy
  - 6 diagramov Mermaid znázorňujúcich interakcie agentov
  - 3 pokročilé cvičenia (spracovanie časových limitov, logika opakovania, istič)
  - Rozpis nákladov ($240-565/mesiac) so stratégiami optimalizácie
  - Integrácia Application Insights na monitorovanie

#### Rozšírené
- **Kapitola pred nasadením**: Teraz obsahuje komplexné vzory monitorovania a koordinácie
- **Kapitola Začíname**: Rozšírená o profesionálne vzory overovania totožnosti
- **Pripravenosť na produkčné nasadenie**: Komplexné pokrytie od zabezpečenia až po pozorovateľnosť
- **Osnova kurzu**: Aktualizovaná tak, aby odkazovala na nové lekcie v kapitolách 3 a 6

#### Zmenené
- **Postupnosť učenia**: Lepšie začlenenie zabezpečenia a monitorovania v celom kurze
- **Kvalita dokumentácie**: Konzistentné štandardy najvyššej kvality (95-97%) v nových lekciách
- **Produkčné vzory**: Kompletné komplexné pokrytie pre podnikové nasadenia

#### Vylepšené
- **Skúsenosti vývojárov**: Jasná cesta od vývoja k monitorovaniu v produkcii
- **Bezpečnostné štandardy**: Profesionálne vzory overovania totožnosti a správy tajných údajov
- **Pozorovateľnosť**: Kompletná integrácia Application Insights s AZD
- **Úlohy AI**: Špecializované monitorovanie modelov Microsoft Foundry a systémov s viacerými agentmi

#### Overené
- ✅ Všetky lekcie obsahujú kompletný funkčný kód (nie iba úryvky)
- ✅ Diagramy Mermaid na vizuálne učenie (spolu 19 v 3 lekciách)
- ✅ Praktické cvičenia s krokmi overenia (spolu 9)
- ✅ Šablóny Bicep pripravené na produkčné použitie, nasaditeľné pomocou `azd up`
- ✅ Analýza nákladov a stratégie optimalizácie
- ✅ Príručky na riešenie problémov a osvedčené postupy
- ✅ Kontrolné body znalostí s overovacími príkazmi

#### Výsledky hodnotenia dokumentácie
- **docs/pre-deployment/application-insights.md**: - Komplexná príručka monitorovania
- **docs/getting-started/authsecurity.md**: - Profesionálne vzory zabezpečenia
- **docs/pre-deployment/coordination-patterns.md**: - Pokročilé architektúry s viacerými agentmi
- **Celkový nový obsah**: - Konzistentné štandardy vysokej kvality

#### Technická implementácia
- **Application Insights**: Log Analytics + vlastná telemetria + distribuované trasovanie
- **Autentifikácia**: Managed Identity + Key Vault + vzory RBAC
- **Viacerí agenti**: Service Bus + Cosmos DB + Container Apps + orchestrácia
- **Monitorovanie**: Živé metriky + dotazy Kusto + upozornenia + tabule
- **Správa nákladov**: Stratégie vzorkovania, pravidlá uchovávania, kontrola rozpočtu

### [v3.7.0] - 2025-11-19

#### Vylepšenia kvality dokumentácie a nový príklad modelov Microsoft Foundry
**Táto verzia zvyšuje kvalitu dokumentácie v celom úložisku a pridáva kompletný príklad nasadenia modelov Microsoft Foundry s chatovacím rozhraním gpt-4.1.**

#### Pridané
- **🤖 Príklad chatu s modelmi Microsoft Foundry**: Kompletné nasadenie gpt-4.1 s funkčnou implementáciou v `examples/azure-openai-chat/`:
  - Kompletná infraštruktúra modelov Microsoft Foundry (Nasadenie modelu gpt-4.1)
  - Chatovacie rozhranie príkazového riadka v Pythone s históriou konverzácií
  - Integrácia Key Vault na bezpečné ukladanie kľúčov API
  - Sledovanie využitia tokenov a odhad nákladov
  - Obmedzovanie frekvencie požiadaviek a spracovanie chýb
  - Komplexný súbor README s návodom na nasadenie v trvaní 35 – 45 minút
  - 11 súborov pripravených na produkčné použitie (Šablóny Bicep, aplikácia v Pythone, konfigurácia)
- **📚 Praktické cvičenia v dokumentácii**: Do sprievodcu konfiguráciou boli pridané praktické cvičenia:
  - Cvičenie 1: Konfigurácia viacerých prostredí (15 minút)
  - Cvičenie 2: Precvičenie správy tajomstiev (10 minút)
  - Jasné kritériá úspechu a kroky overenia
- **✅ Overenie nasadenia**: Do sprievodcu nasadením bola pridaná sekcia overenia:
  - Postupy kontroly stavu
  - Kontrolný zoznam kritérií úspechu
  - Očakávané výstupy všetkých príkazov nasadenia
  - Stručná príručka riešenia problémov

#### Vylepšené
- **príklady/README.md**: Aktualizované na kvalitu úrovne A (93%):
  - azure-openai-chat bolo pridané do všetkých relevantných sekcií
  - Počet lokálnych príkladov bol zmenený z 3 na 4
  - Pridané do tabuľky príkladov aplikácií AI
  - Integrované do rýchleho úvodu pre používateľov so stredne pokročilými znalosťami
  - Pridané do sekcie šablón Microsoft Foundry
  - Aktualizované matice porovnania a sekcie vyhľadávania technológií
- **Kvalita dokumentácie**: Vylepšená z B+ (87%) → A- (92%) v celom priečinku docs:
  - Do príkladov kritických príkazov boli pridané očakávané výstupy
  - Pri zmenách konfigurácie boli uvedené kroky overenia
  - Praktické cvičenia zlepšili učenie založené na vlastnom precvičovaní

#### Zmenené
- **Postup učenia**: Lepšie začlenenie príkladov AI pre používateľov so stredne pokročilými znalosťami
- **Štruktúra dokumentácie**: Praktickejšie cvičenia s jasnými výsledkami
- **Proces overovania**: Do kľúčových pracovných postupov boli pridané výslovné kritériá úspechu

#### Vylepšené
- **Skúsenosť vývojárov**: Nasadenie modelov Microsoft Foundry teraz trvá 35 – 45 minút (v porovnaní so 60 – 90 minútami pri zložitých alternatívach)
- **Transparentnosť nákladov**: Jasné odhady nákladov ($50-200/mesiac) pre príklad modelov Microsoft Foundry
- **Vzdelávacia cesta**: Vývojári AI majú jasný vstupný bod v podobe azure-openai-chat
- **Štandardy dokumentácie**: Konzistentné očakávané výstupy a kroky overenia

#### Overené
- ✅ Príklad modelov Microsoft Foundry plne funkčný s `azd up`
- ✅ Všetkých 11 implementačných súborov má správnu syntax
- ✅ Pokyny v súbore README zodpovedajú skutočnej skúsenosti s nasadením
- ✅ Odkazy v dokumentácii boli aktualizované na viac než 8 miestach
- ✅ Register príkladov správne uvádza 4 lokálne príklady
- ✅ V tabuľkách nie sú duplicitné externé odkazy
- ✅ Všetky navigačné odkazy sú správne

#### Technická implementácia
- **Architektúra modelov Microsoft Foundry**: Vzor gpt-4.1 + Key Vault + Container Apps
- **Zabezpečenie**: Pripravené na Managed Identity, tajomstvá v Key Vault
- **Monitorovanie**: Integrácia Application Insights
- **Správa nákladov**: Sledovanie tokenov a optimalizácia využitia
- **Nasadenie**: Jeden `azd up` príkaz na kompletné nastavenie

### [v3.6.0] - 2025-11-19

#### Veľká aktualizácia: Príklady nasadenia aplikácií v kontajneroch
**Táto verzia prináša komplexné príklady nasadenia kontajnerových aplikácií pripravené na produkčné použitie s využitím Azure Developer CLI (AZD), s kompletnou dokumentáciou a integráciou do vzdelávacej cesty.**

#### Pridané
- **🚀 Príklady aplikácií v kontajneroch**: Nové lokálne príklady v `examples/container-app/`:
  - [Hlavná príručka](examples/container-app/README.md): Kompletný prehľad nasadení v kontajneroch, rýchly úvod, produkčné a pokročilé vzory
  - [Jednoduché rozhranie Flask API](../../examples/container-app/simple-flask-api): REST API vhodné pre začiatočníkov s automatickým škálovaním na nulu, kontrolami stavu, monitorovaním a riešením problémov
  - [Architektúra mikroslužieb](../../examples/container-app/microservices): Nasadenie viacerých služieb pripravené na produkčné použitie (API Gateway, Product, Order, User, Notification), asynchrónne zasielanie správ, Service Bus, Cosmos DB, Azure SQL, distribuované trasovanie, blue-green/nasadenie canary
- **Osvedčené postupy**: Zabezpečenie, monitorovanie, optimalizácia nákladov a pokyny CI/CD pre kontajnerové úlohy
- **Ukážky kódu**: Kompletné `azure.yaml`, šablóny Bicep a implementácie služieb vo viacerých jazykoch (Python, Node.js, C#, Go)
- **Testovanie a riešenie problémov**: Scenáre testovania od začiatku do konca, príkazy monitorovania, pokyny na riešenie problémov

#### Zmenené
- **README.md**: Aktualizované tak, aby obsahovalo a odkazovalo na nové príklady aplikácií v kontajneroch v časti „Lokálne príklady – kontajnerové aplikácie“
- **príklady/README.md**: Aktualizované tak, aby zvýraznilo príklady aplikácií v kontajneroch, pridalo položky do porovnávacej matice a aktualizovalo technológiu/odkazy na architektúru
- **Osnova kurzu a študijná príručka**: Aktualizované odkazy na nové príklady aplikácií v kontajneroch a vzory nasadenia v príslušných kapitolách

#### Overené
- ✅ Všetky nové príklady možno nasadiť pomocou `azd up` a zodpovedajú osvedčeným postupom
- ✅ Krížové odkazy a navigácia v dokumentácii boli aktualizované
- ✅ Príklady pokrývajú scenáre od začiatočníckych po pokročilé vrátane produkčných mikroslužieb

#### Poznámky
- **Rozsah**: Iba anglická dokumentácia a príklady
- **Ďalšie kroky**: V budúcich vydaniach rozšíriť o ďalšie pokročilé vzory kontajnerov a automatizáciu CI/CD

### [v3.5.0] - 2025-11-19

#### Zmena značky produktu: Microsoft Foundry
**Táto verzia zavádza komplexnú zmenu názvu produktu z „Microsoft Foundry“ na „Microsoft Foundry“ v celej anglickej dokumentácii, čo odráža oficiálnu zmenu značky spoločnosti Microsoft.**

#### Zmenené
- **🔄 Aktualizácia názvu produktu**: Kompletná zmena značky z „Microsoft Foundry“ na „Microsoft Foundry“
  - Aktualizované všetky odkazy v anglickej dokumentácii v priečinku `docs/` priečinok
  - Premenovaný priečinok: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Premenovaný súbor: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Celkovo bolo aktualizovaných 23 odkazov na obsah v 7 súboroch dokumentácie

- **📁 Zmeny štruktúry priečinkov**:
  - `docs/ai-foundry/` premenované na `docs/microsoft-foundry/`
  - Všetky krížové odkazy boli aktualizované tak, aby zodpovedali novej štruktúre priečinkov
  - Navigačné odkazy boli overené v celej dokumentácii

- **📄 Premenovania súborov**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Všetky interné odkazy boli aktualizované tak, aby odkazovali na nový názov súboru

#### Aktualizované súbory
- **Dokumentácia kapitol** (7 súborov):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 aktualizácie navigačných odkazov
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Aktualizované 4 odkazy na názov produktu
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Už používa Microsoft Foundry (z predchádzajúcich aktualizácií)
  - `docs/microsoft-foundry/production-ai-practices.md` - Aktualizované 3 odkazy (prehľad, spätná väzba komunity, dokumentácia)
  - `docs/getting-started/azd-basics.md` - Aktualizované 4 krížové odkazy
  - `docs/getting-started/first-project.md` - Aktualizované 2 navigačné odkazy na kapitoly
  - `docs/getting-started/installation.md` - Aktualizované 2 odkazy na nasledujúcu kapitolu
  - `docs/troubleshooting/ai-troubleshooting.md` - Aktualizované 3 odkazy (navigácia, komunita Discord)
  - `docs/troubleshooting/common-issues.md` - Aktualizovaný 1 navigačný odkaz
  - `docs/troubleshooting/debugging.md` - Aktualizovaný 1 navigačný odkaz

- **Súbory štruktúry kurzu** (2 súbory):
  - `README.md` - Aktualizovaných 17 odkazov (prehľad kurzu, názvy kapitol, sekcia šablón, poznatky komunity)
  - `course-outline.md` - Aktualizovaných 14 odkazov (prehľad, vzdelávacie ciele, zdroje ku kurzu)

#### Overené
- ✅ V anglických dokumentoch nezostali žiadne odkazy na cestu k priečinku „ai-foundry“
- ✅ V anglických dokumentoch nezostali žiadne odkazy na názov produktu „Microsoft Foundry“
- ✅ Všetky navigačné odkazy fungujú s novou štruktúrou priečinkov
- ✅ Premenovanie súborov a priečinkov bolo úspešne dokončené
- ✅ Krížové odkazy medzi kapitolami boli overené

#### Poznámky
- **Rozsah**: Zmeny sa týkajú iba anglickej dokumentácie v priečinku `docs/` priečinok
- **Preklady**: Priečinky s prekladmi (`translations/`) sa v tejto verzii neaktualizovali
- **Workshop**: Materiály workshopu (`workshop/`) sa v tejto verzii neaktualizovali
- **Príklady**: Súbory príkladov môžu stále používať staré názvy (táto záležitosť sa vyrieši v budúcej aktualizácii)
- **Externé odkazy**: Externé adresy URL a odkazy na úložisko GitHub zostávajú nezmenené

#### Sprievodca migráciou pre prispievateľov
Ak máte lokálne vetvy alebo dokumentáciu odkazujúcu na starú štruktúru:
1. Aktualizujte odkazy na priečinky: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Aktualizujte odkazy na súbory: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Nahraďte názov produktu: „Microsoft Foundry“ → „Microsoft Foundry“
4. Overte, či všetky interné odkazy v dokumentácii stále fungujú

---

### [v3.4.0] - 2025-10-24

#### Vylepšenia ukážky a overovania infraštruktúry
**Táto verzia prináša komplexnú podporu novej funkcie ukážky v Azure Developer CLI a zlepšuje používateľskú skúsenosť s workshopom.**

#### Pridané
- **🧪 Dokumentácia funkcie azd provision --preview**: Komplexné informácie o novej možnosti ukážky infraštruktúry
  - Referencia príkazu a príklady použitia v ťaháku
  - Podrobná integrácia do sprievodcu poskytovaním infraštruktúry vrátane prípadov použitia a výhod
  - Integrácia predbežnej kontroly na bezpečnejšie overenie nasadenia
  - Aktualizácie úvodnej príručky s postupmi nasadenia kladúcimi dôraz na bezpečnosť
- **🚧 Stavový banner workshopu**: Profesionálny banner HTML označujúci stav vývoja workshopu
  - Prechodový dizajn s indikátormi prebiehajúcich prác na jasnú komunikáciu s používateľmi
  - Časová pečiatka poslednej aktualizácie pre transparentnosť
  - Responzívny dizajn pre mobilné zariadenia všetkých typov

#### Vylepšené
- **Bezpečnosť infraštruktúry**: Funkcia ukážky integrovaná do dokumentácie nasadenia
- **Overenie pred nasadením**: Automatizované skripty teraz zahŕňajú testovanie ukážky infraštruktúry
- **Pracovný postup vývojára**: Aktualizované postupnosti príkazov zahŕňajú ukážku ako osvedčený postup
- **Skúsenosť s workshopom**: Používatelia majú jasné očakávania týkajúce sa stavu vývoja obsahu

#### Zmenené
- **Osvedčené postupy nasadenia**: Postup založený najskôr na ukážke je teraz odporúčaným prístupom
- **Tok dokumentácie**: Overenie infraštruktúry bolo presunuté na skoršiu fázu učenia
- **Prezentácia workshopu**: Profesionálna komunikácia stavu s jasným harmonogramom vývoja

#### Vylepšené
- **Prístup kladúci dôraz na bezpečnosť**: Zmeny infraštruktúry možno teraz overiť pred nasadením
- **Tímová spolupráca**: Výsledky ukážky možno zdieľať na kontrolu a schválenie
- **Povedomie o nákladoch**: Lepšie pochopenie nákladov na zdroje pred ich zriadením
- **Zmierňovanie rizík**: Menej zlyhaní nasadenia vďaka predbežnému overeniu

#### Technická implementácia
- **Integrácia do viacerých dokumentov**: Funkcia ukážky je zdokumentovaná v 4 kľúčových súboroch
- **Vzory príkazov**: Konzistentná syntax a príklady v celej dokumentácii
- **Integrácia osvedčených postupov**: Ukážka je súčasťou pracovných postupov a skriptov na overovanie
- **Vizuálne indikátory**: Jasné označenia novej funkcie na jednoduchšie vyhľadanie

#### Infraštruktúra workshopu
- **Komunikácia stavu**: Profesionálny banner HTML s prechodovým štýlom
- **Používateľská skúsenosť**: Jasný stav vývoja predchádza nedorozumeniam
- **Profesionálna prezentácia**: Zachováva dôveryhodnosť úložiska a zároveň stanovuje očakávania
- **Transparentnosť časového plánu**: Časová pečiatka poslednej aktualizácie z októbra 2025 na zaistenie zodpovednosti

### [v3.3.0] - 2025-09-24

#### Vylepšené materiály workshopu a interaktívna vzdelávacia skúsenosť
**Táto verzia prináša komplexné materiály workshopu s interaktívnymi sprievodcami v prehliadači a štruktúrovanými vzdelávacími cestami.**

#### Pridané
- **🎥 Interaktívny sprievodca workshopom**: Workshop v prehliadači s možnosťou ukážky MkDocs
- **📝 Štruktúrované pokyny k workshopu**: Riadená vzdelávacia cesta v 7 krokoch od objavovania po prispôsobenie
  - 0-Introduction: Prehľad a nastavenie workshopu
  - 1-Select-AI-Template: Objavovanie a výber šablóny
  - 2-Validate-AI-Template: Postupy nasadenia a overenia
  - 3-Deconstruct-AI-Template: Pochopenie architektúry šablóny
  - 4-Configure-AI-Template: Konfigurácia a prispôsobenie
  - 5-Customize-AI-Template: Pokročilé úpravy a iterácie
  - 6-Teardown-Infrastructure: Vyčistenie a správa zdrojov
  - 7-Wrap-up: Zhrnutie a ďalšie kroky
- **🛠️ Nástroje workshopu**: Konfigurácia MkDocs s témou Material na zlepšenie vzdelávacej skúsenosti
- **🎯 Praktická vzdelávacia cesta**: Metodika v 3 krokoch (Objavovanie → Nasadenie → Prispôsobenie)
- **📱 Integrácia GitHub Codespaces**: Bezproblémové nastavenie vývojového prostredia

#### Vylepšené
- **Laboratórium workshopu AI**: Rozšírené o komplexnú štruktúrovanú vzdelávaciu skúsenosť v trvaní 2 – 3 hodín
- **Dokumentácia workshopu**: Profesionálna prezentácia s navigáciou a vizuálnymi pomôckami
- **Postup učenia**: Jasné podrobné pokyny od výberu šablóny až po produkčné nasadenie
- **Skúsenosť vývojárov**: Integrované nástroje na zjednodušenie vývojových pracovných postupov

#### Vylepšené
- **Prístupnosť**: Rozhranie v prehliadači s vyhľadávaním, funkciou kopírovania a prepínaním motívu
- **Učenie vlastným tempom**: Flexibilná štruktúra workshopu prispôsobiteľná rôznej rýchlosti učenia
- **Praktické uplatnenie**: Scenáre nasadenia šablón AI z reálneho sveta
- **Integrácia komunity**: Integrácia Discordu na podporu a spoluprácu počas workshopu

#### Funkcie workshopu
- **Integrované vyhľadávanie**: Rýchle vyhľadávanie kľúčových slov a lekcií
- **Kopírovanie blokov kódu**: Možnosť kopírovať všetky ukážky kódu po umiestnení kurzora
- **Prepínanie témy**: Tmavý/podpora svetlého režimu pre rôzne preferencie
- **Vizuálne materiály**: Snímky obrazovky a diagramy na lepšie pochopenie
- **Integrácia pomoci**: Priamy prístup na Discord na podporu komunity

### [v3.2.0] - 2025-09-17

#### Zásadná reorganizácia navigácie a systém učenia založený na kapitolách
**Táto verzia prináša komplexnú štruktúru učenia založenú na kapitolách a vylepšenú navigáciu v celom úložisku.**

#### Pridané
- **📚 Systém učenia založený na kapitolách**: Celý kurz bol prepracovaný do 8 postupne nadväzujúcich vzdelávacích kapitol
  - Kapitola 1: Základy a rýchly štart (⭐ – 30 – 45 minút)
  - Kapitola 2: Vývoj s prioritou AI (⭐⭐ – 1 – 2 hodiny)
  - Kapitola 3: Konfigurácia a autentifikácia (⭐⭐ – 45 – 60 minút)
  - Kapitola 4: Infraštruktúra ako kód a nasadenie (⭐⭐⭐ – 1 – 1,5 hodiny)
  - Kapitola 5: Riešenia s viacerými agentmi AI (⭐⭐⭐⭐ – 2 – 3 hodiny)
  - Kapitola 6: Validácia a plánovanie pred nasadením (⭐⭐ – 1 hodina)
  - Kapitola 7: Riešenie problémov a ladenie (⭐⭐ – 1 – 1,5 hodiny)
  - Kapitola 8: Produkčné a podnikové vzory (⭐⭐⭐⭐ – 2 – 3 hodiny)
- **📚 Komplexný navigačný systém**: Jednotné navigačné hlavičky a päty v celej dokumentácii
- **🎯 Sledovanie pokroku**: Kontrolný zoznam na dokončenie kurzu a systém overovania získaných vedomostí
- **🗺️ Usmernenie k vzdelávacej ceste**: Jasné východiskové body pre rôzne úrovne skúseností a ciele
- **🔗 Navigácia pomocou krížových odkazov**: Jasne prepojené súvisiace kapitoly a predpokladané znalosti

#### Vylepšené
- **Štruktúra súboru README**: Prepracované na štruktúrovanú vzdelávaciu platformu s organizáciou podľa kapitol
- **Navigácia v dokumentácii**: Každá stránka teraz obsahuje kontext kapitoly a usmernenie k ďalšiemu postupu
- **Organizácia šablón**: Príklady a šablóny sú priradené k príslušným vzdelávacím kapitolám
- **Integrácia zdrojov**: Ťaháky, časté otázky a študijné príručky sú prepojené s príslušnými kapitolami
- **Integrácia workshopov**: Praktické laboratórne cvičenia sú priradené k vzdelávacím cieľom viacerých kapitol

#### Zmenené
- **Postupnosť učenia**: Prechod od lineárnej dokumentácie k flexibilnému učeniu založenému na kapitolách
- **Umiestnenie konfigurácie**: Sprievodca konfiguráciou bol presunutý do 3. kapitoly, aby sa zlepšil priebeh učenia
- **Integrácia obsahu o AI**: Lepšie začlenenie obsahu špecifického pre AI do celého vzdelávacieho procesu
- **Produkčný obsah**: Pokročilé vzory boli zlúčené do 8. kapitoly pre študentov z podnikového prostredia

#### Vylepšené
- **Používateľská skúsenosť**: Prehľadné navigačné omrvinky a ukazovatele postupu kapitolami
- **Prístupnosť**: Jednotné navigačné vzory na jednoduchšie prechádzanie kurzom
- **Profesionálna prezentácia**: Štruktúra kurzu v univerzitnom štýle vhodná na akademické a firemné vzdelávanie
- **Efektivita učenia**: Vďaka lepšej organizácii sa skrátil čas potrebný na nájdenie relevantného obsahu

#### Technická implementácia
- **Navigačné hlavičky**: Zjednotenie navigácie medzi kapitolami vo viac než 40 dokumentačných súboroch
- **Navigácia v päte**: Jednotné usmernenia k postupu a ukazovatele dokončenia kapitol
- **Krížové prepojenia**: Komplexný systém interných odkazov prepájajúci súvisiace koncepty
- **Mapovanie kapitol**: Šablóny a príklady sú jasne priradené k vzdelávacím cieľom

#### Vylepšenie študijnej príručky
- **📚 Komplexné vzdelávacie ciele**: Študijná príručka bola prepracovaná tak, aby zodpovedala systému 8 kapitol
- **🎯 Hodnotenie založené na kapitolách**: Každá kapitola obsahuje konkrétne vzdelávacie ciele a praktické cvičenia
- **📋 Sledovanie pokroku**: Týždenný študijný plán s merateľnými výsledkami a kontrolnými zoznamami na dokončenie
- **❓ Otázky na hodnotenie**: Otázky na overenie znalostí pre každú kapitolu s profesionálnymi výsledkami
- **🛠️ Praktické cvičenia**: Praktické aktivity so skutočnými scenármi nasadenia a riešením problémov
- **📊 Rozvoj zručností**: Jasný postup od základných konceptov k podnikovým vzorom so zameraním na kariérny rozvoj
- **🎓 Rámec certifikácie**: Výsledky profesionálneho rozvoja a systém uznania v komunite
- **⏱️ Plánovanie časového harmonogramu**: Štruktúrovaný 10-týždňový študijný plán s overovaním míľnikov

### [v3.1.0] - 2025-09-17

#### Vylepšené riešenia s viacerými agentmi AI
**Táto verzia vylepšuje maloobchodné riešenie s viacerými agentmi lepším pomenovaním agentov a rozšírenou dokumentáciou.**

#### Zmenené
- **Terminológia viacerých agentov**: V celom maloobchodnom riešení s viacerými agentmi bolo označenie „Cora agent“ nahradené označením „Customer agent“, aby bolo zrozumiteľnejšie
- **Architektúra agentov**: Celá dokumentácia, šablóny ARM a ukážky kódu boli aktualizované tak, aby používali jednotné označenie „Customer agent“
- **Príklady konfigurácie**: Modernizované vzory konfigurácie agentov s aktualizovanými konvenciami pomenovania
- **Konzistentnosť dokumentácie**: Zabezpečenie používania profesionálnych a výstižných názvov agentov vo všetkých odkazoch

#### Vylepšené
- **Balík šablón ARM**: Aktualizácia retail-multiagent-arm-template s odkazmi na Customer agent
- **Architektonické diagramy**: Aktualizácia diagramov Mermaid s novými názvami agentov
- **Ukážky kódu**: Triedy Pythonu a ukážky implementácie teraz používajú označenie CustomerAgent
- **Premenné prostredia**: Všetky skripty nasadenia boli aktualizované tak, aby používali CUSTOMER_AGENT_NAME konvencie

#### Vylepšené
- **Skúsenosti vývojárov**: Jasnejšie úlohy a zodpovednosti agentov v dokumentácii
- **Pripravenosť na produkčné prostredie**: Lepšie zosúladenie s konvenciami pomenovania v podnikoch
- **Vzdelávacie materiály**: Intuitívnejšie pomenovanie agentov na vzdelávacie účely
- **Použiteľnosť šablón**: Jednoduchšie pochopenie funkcií agentov a vzorov nasadenia

#### Technické podrobnosti
- Aktualizované architektonické diagramy Mermaid s odkazmi na CustomerAgent
- Názvy tried CoraAgent boli v ukážkach Pythonu nahradené názvami CustomerAgent
- Konfigurácie JSON šablón ARM boli upravené tak, aby používali typ agenta „customer“
- Premenné prostredia boli aktualizované z CORA_AGENT_* na CUSTOMER_AGENT_* vzory
- Aktualizované všetky príkazy nasadenia a konfigurácie kontajnerov

### [v3.0.0] - 2025-09-12

#### Zásadné zmeny – zameranie na vývojárov AI a integrácia Microsoft Foundry
**Táto verzia mení úložisko na komplexný vzdelávací zdroj zameraný na AI s integráciou Microsoft Foundry.**

#### Pridané
- **🤖 Vzdelávacia cesta s prioritou AI**: Úplné prepracovanie so zameraním na vývojárov a inžinierov AI
- **Sprievodca integráciou Microsoft Foundry**: Komplexná dokumentácia na prepojenie AZD so službami Microsoft Foundry
- **Vzory nasadenia modelov AI**: Podrobný sprievodca výberom modelov, konfiguráciou a stratégiami nasadenia do produkčného prostredia
- **Laboratórne cvičenie workshopu o AI**: Praktický 2 – 3-hodinový workshop o premene aplikácií AI na riešenia nasaditeľné pomocou AZD
- **Osvedčené postupy pre produkčné AI**: Vzory pripravené pre podniky na škálovanie, monitorovanie a zabezpečenie úloh AI
- **Sprievodca riešením problémov špecifických pre AI**: Komplexné riešenie problémov s modelmi Microsoft Foundry, Cognitive Services a nasadzovaním AI
- **Galéria šablón AI**: Výber odporúčaných šablón Microsoft Foundry s hodnotením zložitosti
- **Materiály workshopu**: Kompletná štruktúra workshopu s praktickými laboratórnymi cvičeniami a referenčnými materiálmi

#### Vylepšené
- **Štruktúra súboru README**: Zameranie na vývojárov AI s údajmi o 45 % záujme komunity z Discordu Microsoft Foundry
- **Vzdelávacie cesty**: Osobitná cesta pre vývojárov AI popri tradičných cestách pre študentov a inžinierov DevOps
- **Odporúčania šablón**: Odporúčané šablóny AI vrátane azure-search-openai-demo, contoso-chat a openai-chat-app-quickstart
- **Integrácia komunity**: Vylepšená podpora komunity na Discorde s kanálmi a diskusiami zameranými na AI

#### Zameranie na zabezpečenie a produkčné prostredie
- **Vzory spravovaných identít**: Konfigurácie autentifikácie a zabezpečenia špecifické pre AI
- **Optimalizácia nákladov**: Sledovanie využitia tokenov a rozpočtové limity pre úlohy AI
- **Nasadenie vo viacerých oblastiach**: Stratégie globálneho nasadzovania aplikácií AI
- **Monitorovanie výkonu**: Metriky špecifické pre AI a integrácia Application Insights

#### Kvalita dokumentácie
- **Lineárna štruktúra kurzu**: Logický postup od začiatočníckych po pokročilé vzory nasadenia AI
- **Overené adresy URL**: Všetky odkazy na externé úložiská boli overené a sú dostupné
- **Kompletná referencia**: Všetky odkazy v internej dokumentácii boli overené a fungujú
- **Pripravené na produkčné prostredie**: Vzory nasadenia pre podniky so skutočnými príkladmi

### [v2.0.0] - 2025-09-09

#### Zásadné zmeny – reorganizácia úložiska a profesionálne vylepšenia
**Táto verzia prináša významnú revíziu štruktúry úložiska a prezentácie obsahu.**

#### Pridané
- **Štruktúrovaný vzdelávací rámec**: Všetky stránky dokumentácie teraz obsahujú časti Úvod, Vzdelávacie ciele a Výsledky vzdelávania
- **Navigačný systém**: Pridané odkazy na predchádzajúcu/a nasledujúcu lekciu v celej dokumentácii na usmernenie postupu učením
- **Študijná príručka**: Komplexný súbor study-guide.md s vzdelávacími cieľmi, praktickými cvičeniami a materiálmi na hodnotenie
- **Profesionálna prezentácia**: Odstránené všetky ikony emoji na zlepšenie prístupnosti a profesionálneho vzhľadu
- **Vylepšená štruktúra obsahu**: Vylepšená organizácia a plynulosť vzdelávacích materiálov

#### Zmenené
- **Formát dokumentácie**: Zjednotenie celej dokumentácie vďaka konzistentnej štruktúre zameranej na učenie
- **Priebeh navigácie**: Zavedený logický postup naprieč všetkými vzdelávacími materiálmi
- **Prezentácia obsahu**: Dekoratívne prvky nahradené prehľadným a profesionálnym formátovaním
- **Štruktúra odkazov**: Aktualizované všetky interné odkazy na podporu nového navigačného systému

#### Vylepšené
- **Prístupnosť**: Odstránené závislosti od emoji na zlepšenie kompatibility s čítačkami obrazovky
- **Profesionálny vzhľad**: Čistá prezentácia v akademickom štýle vhodná na vzdelávanie v podnikoch
- **Vzdelávacia skúsenosť**: Štruktúrovaný prístup s jasnými cieľmi a výsledkami každej lekcie
- **Organizácia obsahu**: Lepšia logická nadväznosť a prepojenie súvisiacich tém

### [v1.0.0] - 2025-09-09

#### Prvé vydanie – komplexné vzdelávacie úložisko AZD

#### Pridané
- **Základná štruktúra dokumentácie**
  - Kompletná séria sprievodcov na začiatok
  - Komplexná dokumentácia nasadzovania a zriaďovania zdrojov
  - Podrobné zdroje na riešenie problémov a príručky na ladenie
  - Nástroje a postupy na validáciu pred nasadením

- **Modul Začíname**
  - Základy AZD: základné koncepty a terminológia
  - Sprievodca inštaláciou: pokyny na nastavenie pre konkrétne platformy
  - Sprievodca konfiguráciou: nastavenie prostredia a autentifikácia
  - Prvý projekt: podrobný praktický návod na učenie

- **Modul Nasadenie a zriaďovanie zdrojov**
  - Sprievodca nasadením: kompletná dokumentácia pracovného postupu
  - Sprievodca zriaďovaním zdrojov: Infraštruktúra ako kód s Bicep
  - Osvedčené postupy pri nasadzovaní do produkčného prostredia
  - Vzory architektúry s viacerými službami

- **Modul Validácia pred nasadením**
  - Plánovanie kapacity: overenie dostupnosti prostriedkov Azure
  - Výber SKU: komplexné usmernenie k úrovniam služieb
  - Predbežné kontroly: automatizované validačné skripty (PowerShell a Bash)
  - Nástroje na odhad nákladov a plánovanie rozpočtu

- **Modul Riešenie problémov**
  - Bežné problémy: často sa vyskytujúce problémy a ich riešenia
  - Sprievodca ladením: systematické metodiky riešenia problémov
  - Pokročilé diagnostické techniky a nástroje
  - Monitorovanie a optimalizácia výkonu

- **Zdroje a referencie**
  - Ťahák príkazov: rýchla referencia k základným príkazom
  - Slovník: komplexné definície terminológie a skratiek
  - Časté otázky: podrobné odpovede na bežné otázky
  - Odkazy na externé zdroje a prepojenia na komunitu

- **Príklady a šablóny**
  - Príklad jednoduchej webovej aplikácie
  - Šablóna nasadenia statickej webovej lokality
  - Konfigurácia kontajnerovej aplikácie
  - Vzory integrácie databáz
  - Príklady architektúry mikroslužieb
  - Implementácie funkcií bez servera

#### Funkcie
- **Podpora viacerých platforiem**: Sprievodcovia inštaláciou a konfiguráciou pre Windows, macOS a Linux
- **Viacero úrovní zručností**: Obsah určený pre všetkých od študentov až po profesionálnych vývojárov
- **Praktické zameranie**: Praktické ukážky a scenáre z reálneho sveta
- **Komplexné pokrytie**: Od základných konceptov až po pokročilé podnikové vzory
- **Prístup so zameraním na bezpečnosť**: Osvedčené bezpečnostné postupy začlenené do celého obsahu
- **Optimalizácia nákladov**: Usmernenia na nákladovo efektívne nasadzovanie a správu zdrojov

#### Kvalita dokumentácie
- **Podrobné ukážky kódu**: Praktické, otestované ukážky kódu
- **Pokyny krok za krokom**: Jasné, prakticky využiteľné usmernenia
- **Komplexné spracovanie chýb**: Riešenie bežných problémov
- **Začlenenie osvedčených postupov**: Priemyselné štandardy a odporúčania
- **Kompatibilita verzií**: Aktualizované podľa najnovších služieb Azure a funkcií azd

## Plánované budúce vylepšenia

### Verzia 3.1.0 (Plánované)
#### Rozšírenie platformy AI
- **Podpora viacerých modelov**: Vzory integrácie pre Hugging Face, Azure Machine Learning a vlastné modely
- **Rámce agentov AI**: Šablóny nasadenia pre LangChain, Semantic Kernel a AutoGen
- **Pokročilé vzory RAG**: Možnosti vektorových databáz nad rámec Azure AI Search (Pinecone, Weaviate atď.)
- **Pozorovateľnosť AI**: Vylepšené monitorovanie výkonu modelov, využitia tokenov a kvality odpovedí

#### Skúsenosti vývojárov
- **Rozšírenie pre VS Code**: Integrované vývojové prostredie AZD + Microsoft Foundry
- **Integrácia GitHub Copilot**: Generovanie šablón AZD s pomocou AI
- **Interaktívne návody**: Praktické programovacie cvičenia s automatizovanou validáciou scenárov AI
- **Videoobsah**: Doplnkové videonávody pre vizuálne sa učiacich, zamerané na nasadzovanie AI

### Verzia 4.0.0 (Plánované)
#### Vzory podnikovej AI
- **Rámec správy a riadenia**: Správa modelov AI, súlad s predpismi a auditné záznamy
- **AI s podporou viacerých nájomníkov**: Vzory na poskytovanie služieb viacerým zákazníkom s izolovanými službami AI
- **Nasadenie AI na okraji siete**: Integrácia s Azure IoT Edge a inštanciami kontajnerov
- **AI v hybridnom cloude**: Vzory nasadenia AI úloh vo viacerých cloudoch a v hybridnom cloude

#### Pokročilé funkcie
- **Automatizácia kanálov AI**: Integrácia MLOps s kanálmi Azure Machine Learning
- **Pokročilé zabezpečenie**: Vzory nulovej dôvery, súkromné koncové body a pokročilá ochrana pred hrozbami
- **Optimalizácia výkonu**: Pokročilé stratégie ladenia a škálovania aplikácií AI s vysokou priepustnosťou
- **Globálna distribúcia**: Vzory doručovania obsahu a ukladania do vyrovnávacej pamäte na okraji siete pre aplikácie AI

### Verzia 3.0.0 (Plánované) – Nahradené aktuálnym vydaním
#### Navrhované doplnenia – už implementované vo verzii v3.0.0
- ✅ **Obsah zameraný na AI**: Komplexná integrácia Microsoft Foundry (Dokončené)
- ✅ **Interaktívne návody**: Praktické laboratórne cvičenie workshopu o AI (Dokončené)
- ✅ **Modul pokročilého zabezpečenia**: Vzory zabezpečenia špecifické pre AI (Dokončené)
- ✅ **Optimalizácia výkonu**: Stratégie ladenia pracovných zaťažení AI (Dokončené)

### Verzia 2.1.0 (Plánované) - Čiastočne implementované vo verzii 3.0.0
#### Menšie vylepšenia – niektoré dokončené v aktuálnom vydaní
- ✅ **Ďalšie príklady**: Scenáre nasadenia zamerané na AI (Dokončené)
- ✅ **Rozšírené časté otázky**: Otázky a riešenie problémov týkajúce sa AI (Dokončené)
- **Integrácia nástrojov**: Vylepšené príručky na integráciu s IDE a editormi
- ✅ **Rozšírenie monitorovania**: Vzory monitorovania a upozorňovania špecifické pre AI (Dokončené)

#### Stále sa plánuje na budúce vydanie
- **Dokumentácia prispôsobená mobilným zariadeniam**: Responzívny dizajn na štúdium na mobilných zariadeniach
- **Prístup offline**: Balíky dokumentácie na stiahnutie
- **Vylepšená integrácia s IDE**: Rozšírenie VS Code pre pracovné postupy AZD + AI
- **Komunitný informačný panel**: Komunitné metriky a sledovanie príspevkov v reálnom čase

## Prispievanie do denníka zmien

### Nahlasovanie zmien
Pri prispievaní do tohto úložiska sa uistite, že položky denníka zmien obsahujú:

1. **Číslo verzie**: Podľa sémantického verzovania (major.minor.patch)
2. **Dátum**: Dátum vydania alebo aktualizácie vo formáte YYYY-MM-DD
3. **Kategória**: Pridané, Zmenené, Zastarané, Odstránené, Opravené, Zabezpečenie
4. **Jasný opis**: Stručný opis vykonanej zmeny
5. **Posúdenie vplyvu**: Ako zmeny ovplyvňujú existujúcich používateľov

### Kategórie zmien

#### Pridané
- Nové funkcie, sekcie dokumentácie alebo možnosti
- Nové príklady, šablóny alebo vzdelávacie zdroje
- Ďalšie nástroje, skripty alebo pomôcky

#### Zmenené
- Úpravy existujúcich funkcií alebo dokumentácie
- Aktualizácie na zlepšenie zrozumiteľnosti alebo presnosti
- Reorganizácia obsahu alebo jeho štruktúry

#### Zastarané
- Funkcie alebo prístupy, ktorých používanie sa postupne ukončuje
- Sekcie dokumentácie naplánované na odstránenie
- Metódy, pre ktoré existujú lepšie alternatívy

#### Odstránené
- Funkcie, dokumentácia alebo príklady, ktoré už nie sú relevantné
- Zastarané informácie alebo prístupy
- Nadbytočný alebo zlúčený obsah

#### Opravené
- Opravy chýb v dokumentácii alebo kóde
- Vyriešenie nahlásených problémov alebo nedostatkov
- Zlepšenia presnosti alebo funkčnosti

#### Zabezpečenie
- Vylepšenia alebo opravy týkajúce sa zabezpečenia
- Aktualizácie osvedčených bezpečnostných postupov
- Vyriešenie bezpečnostných zraniteľností

### Pokyny na sémantické verzovanie

#### Hlavná verzia (X.0.0)
- Zmeny, ktoré nie sú spätne kompatibilné a vyžadujú zásah používateľa
- Výrazná reorganizácia obsahu alebo jeho štruktúry
- Zmeny, ktoré menia základný prístup alebo metodiku

#### Vedľajšia verzia (X.Y.0)
- Nové funkcie alebo pridaný obsah
- Vylepšenia zachovávajúce spätnú kompatibilitu
- Ďalšie príklady, nástroje alebo zdroje

#### Opravná verzia (X.Y.Z)
- Opravy chýb a nedostatkov
- Menšie vylepšenia existujúceho obsahu
- Objasnenia a drobné vylepšenia

## Spätná väzba a návrhy komunity

Aktívne vítame spätnú väzbu od komunity, ktorá nám pomáha zlepšovať tento vzdelávací zdroj:

### Ako poskytnúť spätnú väzbu
- **Problémy na GitHube**: Nahláste problémy alebo navrhnite vylepšenia (Uvítame aj problémy týkajúce sa AI)
- **Diskusie na Discorde**: Podeľte sa o nápady a zapojte sa do komunity Microsoft Foundry
- **Žiadosti o stiahnutie**: Prispejte priamo k vylepšeniu obsahu, najmä šablón a príručiek pre AI
- **Discord Microsoft Foundry**: Zapojte sa do #Kanál Azure na diskusie o AZD + AI
- **Komunitné fóra**: Zapojte sa do širších diskusií pre vývojárov Azure

### Kategórie spätnej väzby
- **Presnosť obsahu o AI**: Opravy informácií o integrácii a nasadzovaní služieb AI
- **Vzdelávacia skúsenosť**: Návrhy na zlepšenie vzdelávacieho procesu pre vývojárov AI
- **Chýbajúci obsah o AI**: Žiadosti o ďalšie šablóny, vzory alebo príklady pre AI
- **Prístupnosť**: Vylepšenia pre rozmanité vzdelávacie potreby
- **Integrácia nástrojov AI**: Návrhy na lepšiu integráciu do pracovných postupov pri vývoji AI
- **Vzory pre produkčné AI**: Žiadosti o vzory nasadenia AI v podnikoch

### Záväzok reagovať
- **Reakcia na problémy**: Do 48 hodín od nahlásenia problému
- **Žiadosti o funkcie**: Vyhodnotenie do jedného týždňa
- **Príspevky komunity**: Kontrola do jedného týždňa
- **Bezpečnostné problémy**: Okamžitá priorita so zrýchlenou reakciou

## Harmonogram údržby

### Pravidelné aktualizácie
- **Mesačné kontroly**: Kontrola presnosti obsahu a funkčnosti odkazov
- **Štvrťročné aktualizácie**: Významné doplnenia a vylepšenia obsahu
- **Polročné kontroly**: Komplexná reorganizácia a vylepšenie
- **Ročné vydania**: Aktualizácie hlavnej verzie s významnými vylepšeniami

### Monitorovanie a zabezpečenie kvality
- **Automatizované testovanie**: Pravidelná kontrola príkladov kódu a odkazov
- **Zapracovanie spätnej väzby od komunity**: Pravidelné zapracúvanie návrhov používateľov
- **Aktualizácie technológií**: Zosúladenie s najnovšími službami Azure a vydaniami azd
- **Audity prístupnosti**: Pravidelná kontrola zásad inkluzívneho dizajnu

## Zásady podpory verzií

### Podpora aktuálnej verzie
- **Najnovšia hlavná verzia**: Plná podpora s pravidelnými aktualizáciami
- **Predchádzajúca hlavná verzia**: Bezpečnostné aktualizácie a kritické opravy počas 12 mesiacov
- **Staršie verzie**: Iba podpora komunity, bez oficiálnych aktualizácií

### Pokyny na migráciu
Pri vydaní hlavných verzií poskytujeme:
- **Migračné príručky**: Podrobné pokyny na prechod
- **Poznámky ku kompatibilite**: Podrobnosti o zmenách, ktoré nie sú spätne kompatibilné
- **Podpora nástrojov**: Skripty alebo pomôcky na uľahčenie migrácie
- **Podpora komunity**: Vyhradené fóra pre otázky týkajúce sa migrácie

---

**Navigácia**
- **Predchádzajúca lekcia**: [Sprievodca štúdiom](resources/study-guide.md)
- **Nasledujúca lekcia**: Návrat na [Hlavný súbor README](README.md)

**Zostaňte informovaní**: Sledujte toto úložisko, aby ste dostávali upozornenia na nové vydania a dôležité aktualizácie vzdelávacích materiálov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->