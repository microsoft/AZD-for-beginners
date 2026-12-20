# Zapisnik promjena – AZD For Beginners

## Uvod

Ovaj zapisnik promjena dokumentira sve značajne promjene, ažuriranja i poboljšanja repozitorija AZD For Beginners. Pridržavamo se načela semantičkog verzioniranja i vodimo ovaj zapis kako bismo korisnicima pomogli razumjeti što se promijenilo između verzija.

## Ciljevi učenja

Pregledom ovog zapisnika promjena moći ćete:
- biti informirani o novim značajkama i dodanom sadržaju
- razumjeti poboljšanja postojeće dokumentacije
- pratiti ispravke pogrešaka kako biste bili sigurni u točnost sadržaja
- pratiti razvoj materijala za učenje tijekom vremena

## Ishodi učenja

Nakon pregleda unosa u zapisniku promjena moći ćete:
- prepoznati novi sadržaj i resurse dostupne za učenje
- razumjeti koji su odjeljci ažurirani ili poboljšani
- planirati svoj put učenja prema najnovijim materijalima
- dati povratne informacije i prijedloge za buduća poboljšanja

## Povijest verzija

### [Unreleased] - 2026-12-10

#### Modernizacija i provjera uzorka
- Zabilježen je azd **1.40.2**, trenutne ovisnosti lokalnih aplikacija i razlika između trenutačnog osnovnog izdanja i minimalne verzije paketa Foundry.
- Modernizirane su četiri lokalne aplikacije i provjereno je njihovo dokumentirano ponašanje uz Azure: Flask CRUD, zahtjevi za gateway/proizvoda i korelirana telemetrija, trajnost SQL podataka uz ispravan upravljani identitet te razgovor bez lozinke s poviješću razgovora.
- Ispravljeni su maloprodajni modeli/verzija/zadane vrijednosti SKU-a te dodan sintetički provjerivač zaključivanja na temelju Entra uz zaštitne mjere za dovršene odgovore, točne odgovore, oblik ugradnji, preusmjeravanja i privatne pogreške. Jedanaest regresijskih testova za maloprodaju pokreće se bez vjerodajnica za Azure u CI-ju dokumentacije.
- Izrađena je cjelovita slika značajki dev-containera Bookworm te su ispravljeni problemi sa značajkama Dockera, neobaveznom instalacijom paketa Node i pakiranjem Azure CLI-ja.
- Fiksirano je deset vanjskih repozitorija i dokumentirani su svi ishodi za 20 komponenti: četiri slike, dvije kompilacije C# API-ja i pet provjera izgradnje Java modula/uspješno je dovršeno; devet jedinica i dalje je blokirano.

#### Dokumentacija i put učenja
- Povezan je [zapis provjere uzorka](examples/VALIDATION.md) s početnih stranica tečaja i poglavlja, pri čemu su povijesni pregledi poglavlja odvojeni od novoprovjerenih uzoraka.
- Ažurirani su [vodič za učenje](resources/study-guide.md) i kratki vodiči za početnike kako bi koristili održavani uzorak Flask umjesto arhiviranih predložaka popisa zadataka.
- Razlikuju se pokrenjive lokalne aplikacije, rezervirana mjesta za maloprodaju, izgradnje vanjskog izvornog koda, zaključivanje modela i rad na spremnosti za produkciju.
- Dokumentirano je pet zasebnih planova vanjske implementacije, isključivo sintetički ulazni podaci, provjera autentičnosti bez lozinke i jasno određena odgovornost za čišćenje.

#### Ograničenja i privatnost
- Potpuno dodjeljivanje maloprodajnih resursa u više regija i dalje je blokirano zbog ograničenja kapaciteta usluge i ograničenja na strani usluge tijekom dodjele resursa. Uspješno zaključivanje ugrađivanja za inventar/ne potvrđuje ispravnost cjelovite maloprodajne aplikacije.
- Zadana radnja post-create dev-containera naišla je na TLS pogreške javnog PyPI-ja; izričito navedeni put zrcala s provjerenim certifikatom bio je uspješan. Nisu testirani privilegirano Docker-in-Docker okruženje ni interaktivno pokretanje u Codespacesu.
- Vanjske provjere izgradnje koristile su čisti javno dostupan izvorni kod, a alternativni javni načini prijenosa paketa izričito su označeni; nisu korištene vanjske implementacije u oblaku, privatni podaci, pohranjeni API ključevi ni lozinke.
- U javnim zapisima izostavljeni su privatni identifikatori računa i resursa/vrijednosti krajnjih točaka, ispisi okruženja, tokeni, izlazni podaci modela i vektori. Arhivirane reference i stariji unosi u zapisniku promjena ostaju povijesni i nisu aktualne preporuke za implementaciju.
- Zasebno odobreno čišćenje maloprodajnih resursa dovršeno je, uz izričitu provjeru da grupa resursa ne postoji. Namjenska grupa Foundry za razgovor i dalje postoji i zadržana je; izvorne privremene grupe i neiskorištena zamjenska grupa ne postoje. Brisanje nije ponovno zatraženo i nije obrisan nijedan nepovezani resurs niti su trajno uklonjeni izbrisani resursi.

### [v3.25.0] - 2026-11-09

#### Proširenje Microsoft Foundry 1.0 sada je općenito dostupno

Paket `microsoft.foundry` 1.0 je **dostupan i općenito dostupan**, prema najavi od [5. studenoga 2026.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Tečaj sada podučava objavljeni GA tijek rada, a ne buduće izdanje. Započnite s AZD-om **1.37.0 ili novijim** i `azd ext install microsoft.foundry`.

#### Dostupno u ovom ažuriranju tečaja
- Upute na engleskom jeziku koriste paket GA kao zadani način instalacije i objašnjavaju njegovih sedam neovisno verzioniranih osnovnih proširenja.
- U [vodiču za hostirane agente](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) obrađuje se uzorak upstream Responses API-ja okvira Python Agent Framework, aktualni uv i Python 3.13+, odabir novog ili/postojećeg projekta, ponovna upotreba modela i pregled `azure.yaml`.
- Tijek rada od lokalnog okruženja do oblaka obuhvaća testiranje pomoću Agent Inspectora, troškove poziva modela koji koriste Azure, izgradnje udaljenog koda, pozivanje implementiranih rješenja, praćenje u oblaku, pregled implementacije, zapisnike i dijagnostiku.
- Odvojene upute za evaluaciju obuhvaćaju generiranje i pregled skupova podataka/rubrika, konfiguriranje imenovane evaluacije, registriranje resursa i pregled rezultata. Starije upute za optimizaciju evaluacije/ostaju povijest migracije, a ne temelj trenutačnog izdanja.
- Upute za Foundry CI/CD obuhvaćaju instalaciju proširenja na izvođaču, implementaciju uz autentifikaciju, pristup resursima za evaluaciju/i izričit prag kvalitete.
- Upute za čišćenje razlikuju novostvorene i ponovno upotrijebljene projekte Foundry. Radionica povezuje na zasebnu vježbu GA, a da pritom ne zamjenjuje testove specifične za uzorak.
- Navigacija tečaja, ciljevi učenja, preduvjeti za postavljanje, kratki podsjetnik, česta pitanja i vodič za učenje odražavaju tijek rada GA. Generirani prijevodi ne uređuju se ručno.

#### Opseg pregleda
- Temelji se na najavi GA, povezanim uputama Microsoft Learn i konfiguraciji uzorka upstream. Nije provedeno dodjeljivanje resursa u Azureu uživo, implementacija, pozivanje modela ni evaluacija.
- Opća dostupnost paketa ne znači da su općenito dostupne sve neobavezne značajke, neovisna proširenja ili SDK-ovi, niti potvrđuje da su primjeri spremni za produkciju.

### [v3.24.0]- 2026-11-04

#### Ispravljeno
- Popravljeni su navigacija tečaja na engleskom jeziku, putovi do premještenih stranica, sidra koja nedostaju i zastarjele vanjske reference, uključujući poveznicu iz 2. poglavlja na vodič za produkcijski AI.
- Upute su provjerene prema objavljenim verzijama AZD 1.37.2, agents 1.0.0-beta.23 i evaluations 1.0.0-beta.2. Dokumentirana je zasebna migracija tijeka rada `azd ai eval` i konfiguracije optimizacije.
- Ispravljene su nepodržane oznake CLI-ja, granice provjere autentičnosti, upute za tajne u tekstu bez enkripcije u okruženju/ažuriranja infrastrukture, konfiguracija modela i primjeri destruktivnog oporavka.
- Radionica je ažurirana prema aktualnom uzorku AI Agents, uključujući stvarne hookove, ulazne podatke konfiguracije, testove evaluacije, ulazne točke za red teaming i mogućnost opažanja.
- Ispravljene su tvrdnje o implementaciji primjera i povezani problemi s konfiguracijom aplikacije/i infrastrukture/. Sadržaj o arhitekturi maloprodaje izričito je odvojen od cjelovite funkcionalne aplikacije.
- Vraćena je jezična matrica CodeQL-a, za dev-container odabran je podržani Node.js 24, a u validatorima postavljanja sada se prijavljuju neuspješne naredbe za provjeru verzije.

#### Dodani su
- izvanmrežni provjerivač poveznica na engleskom jeziku/, regresijski testovi i tijek rada dokumentacije koji radionicu izrađuje i u strogom načinu rada. Generirani prijevodi i prevedene slike izuzeti su.

#### Opseg provjere
- Provjere izvornog koda, sintakse, konfiguracije, lokalnog ponašanja i mrežnih poveznica ne potvrđuju mogućnost implementacije u Azure uživo, kvotu, RBAC, regionalnu dostupnost modela, naplatu, sigurnosnu sukladnost ni spremnost za produkciju.
- Stariji unosi u nastavku povijesni su zapisi, a ne aktualne upute za naredbe ili izdanja.

### [v3.23.0] - 2026-07-13

#### Osvježavanje AZD 1.27.1: ažuriranje aktualnosti verzija
**Ovom se verzijom ponovno provjerava usklađenost tečaja s `azd` `1.27.1` (najnovijim stabilnim izdanjem iz srpnja 2026.) i aktualnim proširenjem za AI agente u pretpregledu `azure.ai.agents` `1.0.0-beta.5`, čime se ažuriraju sve oznake „provjereno prema” nakon izdanja 1.26.0, 1.27.0 i 1.27.1.**

#### Promjene
- **✅ Ažurirana je osnova provjere** s `azd 1.25.6` (lipnja 2026.) na `azd 1.27.1` (srpanj 2026.) u korijenskom README-u, svim README-ovima poglavlja, lekciji o dev-containeru u 1. poglavlju (uključujući primjere s fiksnim verzijama), lekciji o prilagođenim predlošcima u 4. poglavlju, lekciji o više agenata u 5. poglavlju i dokumentaciji radionice
- **🤖 Ažurirana je osnova za 2. poglavlje** s `azd 1.23.12` (ožujka 2026.) na `azd 1.27.1` u `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`te su `microsoft-foundry-integration.md`datumi bilježaka o provjeri ažurirani na 2026-07-13
- **🧩 Ažurirano je proširenje za AI agente** s `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` na aktualnu `1.0.0-beta.5` verziju u README-u 2. poglavlja, a `agents.md`
- **🧪 primjer provjere radionice** (`azd version` izlaz) ažuriran je na `1.27.1`

#### Napomene o relevantnim izdanjima azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Podrška za Go za Azure Functions na Flex Consumption, `azd config sub-filter` filtri pretplata po klijentu i samostalni paketi proširenja (`azd x pack --bundle`), i `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modeliranje projekata Azure AI Foundry/agenata izravno u `azure.yaml` (inicijalizaciji bez Bicepa/inicijalizaciji bez Terraforma), podrška za implementaciju kontejnera u App Serviceu (`host: appservice` + `language: docker`), izravno `-s/--source` za `azd extension` naredbe i `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` oznaka za `azd extension install`, zastarjeli modeli izuzeti su iz kataloga/upiti za kvote prema zadanim postavkama te više ispravaka pogrešaka

#### Ažurirane datoteke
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

#### Popunjavanje praznina za početnike #2: izrada predložaka, dev-containera, Pulumi, Azure DevOps, glavni entiteti usluge i drugo
**Ova verzija popunjava preostale praznine na srednjoj razini utvrđene analizom pokrivenosti azd: kako izraditi i objaviti vlastiti predložak, ponovljiva okruženja dev-containera/i Codespacesa, pružatelj infrastrukture Pulumi, vodič za CI/CD u Azure DevOpsu, provjera autentičnosti glavnim entitetom usluge, upute za odabir hosta (AKS-a/i Spring Appsa), `azd restore`/`azd package` objašnjenja, rukovanje pogreškama u hookovima te prakse timskih/zajedničkih okruženja.**

#### Dodano
- **🧱 Nova lekcija u 4. poglavlju** `docs/chapter-04-infrastructure/custom-templates.md` — izrada vlastitog predloška azd: potrebna struktura (`azure.yaml`, `infra/`, `src/`), `metadata.template` polje, parametriziranje infrastrukture pomoću `uniqueString()` tokena resursa i oznake `azd-env-name` , lokalno testiranje pomoću `azd init --template <local-path>`, objavljivanje na GitHubu i slanje u galeriju Awesome AZD
- **📦 Nova lekcija u 1. poglavlju** `docs/chapter-01-foundation/dev-containers.md` — ponovljiva okruženja azd uz Dev Containers i GitHub Codespaces: minimalni `.devcontainer/devcontainer.json` uz službenu značajku `ghcr.io/azure/azure-dev/azd` , značajke specifične za jezik, `docker-in-docker` za hostove kontejnera i `azd auth login --use-device-code` za udaljenu prijavu
- **🧩 Pulumi uz azd** odjeljak u `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, struktura mapa Pulumi, stogovi povezani s okruženjima azd, obavezni izlazi/označavanje i identičan tijek rada `azd up` / `azd down` radni tijek
- **🎯 Upute za odabir hosta** u `docs/chapter-04-infrastructure/provisioning.md` — usporedba prilagođena početnicima između `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`i `springapp`, s uputama o tome kada odabrati AKS ili Azure Spring Apps
- **🛠️ Vodič za CI u Azure DevOpsu/i CD** u `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, veza usluge s federacijom identiteta radnog opterećenja (OIDC), generirani `azure-dev.yml`i postavljanje grupa varijabli
- **🔑 Glavni entiteti usluge (Obrazac 4)** dodan je u `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, neinteraktivni način rada `azd auth login` s klijentskom tajnom ili federiranim/vjerodajnicama OIDC, kada ih koristiti i kako sigurno pohraniti vjerodajnice
- **🪝 Rukovanje pogreškama u hookovima** pododjeljak u `docs/chapter-04-infrastructure/deployment-guide.md` — izlazni kodovi i `set -e`, `continueOnError`, zasebno testiranje hookova pomoću `azd hooks run`, ljuske specifične za operacijski sustav i `--debug`
- **👥 Timska / zajednička okruženja** odjeljak u `docs/chapter-03-configuration/configuration.md` — što se nalazi u `.azure/`, što dodati u gitignore, okruženja po razvojnom inženjeru, `azd env list`/`select`, i postavljanje vrijednosti okruženja u CI-ju/i CD-u
- **🧰 `azd restore` i proširena `azd package`** objašnjenja u `resources/cheat-sheet.md` — obnavljanje ovisnosti i izrada artefakta spremnog za implementaciju bez same implementacije

#### Izmijenjeno
- **🧭 tablica lekcija u 4. poglavlju** ažurirana je kako bi uključivala novu lekciju „Izrada vlastitog predloška” (Lekcija 3)
- **🧭 tablica lekcija u 1. poglavlju** ažurirana je kako bi uključivala novu lekciju „Razvojni spremnici i Codespaces” (Lekcija 5); navigacijska podnožja povezana su između `bring-your-own-app.md` i `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Popunjavanje praznina za početnike: praktična lekcija o radu s više agenata, „Upotrijebite vlastitu aplikaciju”, Terraform i vodič za CI/CD
**Ova verzija zatvara najveće praznine u cjelovitom vodiču za početnike dodavanjem dviju novih praktičnih lekcija (detaljnim vodičem za implementaciju s više agenata i dodavanjem azd-a u postojeću aplikaciju), uvodom u hooks prilagođenim početnicima, odjeljkom o Terraformu s azd-om, detaljnim vodičem za GitHub Actions, objašnjenjem novih pretpreglednih proširenja i izričitim popisom za provjeru implementacije.**

#### Dodano
- **🤝 Nova lekcija u 5. poglavlju** `docs/chapter-05-multi-agent/multi-agent-basics.md` — potpuno praktičan vodič za implementaciju s dva agenta (orkestrator + specijalizirani agenti) uz upotrebu stvarnog predloška (`contoso-creative-writer`), objašnjava kada koristiti više agenata, `azd up` tijek rada, razumijevanje implementiranih resursa, praćenje između agenata, prilagodbu i čišćenje
- **📦 Nova lekcija u 1. poglavlju** `docs/chapter-01-foundation/bring-your-own-app.md` — kako dodati azd postojećem projektu pomoću opcije `azd init` („upotrijebi kod u trenutačnom direktoriju”), razumijevanje `azure.yaml` i `infra/`, `azd infra generate`, otkrivanje domaćina te implementaciju pomoću `azd up`
- **🌐 Terraform s azd-om** odjeljak dodan u `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguraciju, `.tf` raspored mapa, obavezne `AZURE_*` izlaze i `azd-env-name` označavanje te isti `azd up` / `azd down` tijek rada (zatvara prazninu između tvrdnje o podršci za Terraform i prikazanih primjera koji su koristili samo Bicep)
- **⚙️ detaljni vodič za GitHub Actions** u `docs/chapter-08-production/production-ai-practices.md` — od GitHub repozitorija do automatiziranih implementacija: `azd pipeline config`, federirane vjerodajnice OIDC-a (bez pohranjenih tajni), generirani `azure-dev.yml`, smjernice za tajne i varijable
- **🪝 Uvod za početnike „Novi ste u svijetu hooks?”** u `docs/chapter-04-infrastructure/deployment-guide.md` — što je hook, tablica faza hookova, minimalni prvi hook i ručno pokretanje hookova pomoću `azd hooks run`
- **✅ "„Provjerite implementaciju** dodano u 5. korak odjeljka `docs/chapter-01-foundation/first-project.md` — testna provjera, provjera krajnje točke stanja i izričiti kriteriji uspjeha
- **🧩 Objašnjenje novih pretpreglednih proširenja** `azure.ai.skills` i `azure.ai.connections` (što su i kada ih koristiti) u `docs/chapter-08-production/production-ai-practices.md`

#### Izmijenjeno
- **🧭 tablica lekcija u 5. poglavlju** ispravljena: `multi-agent-basics.md` sada je 1. lekcija (jedina potpuno praktična lekcija), uz jasno navođenje da je 2. lekcija u 6. poglavlju, a scenarij za maloprodaju arhitektonski nacrt, a ne predložak koji se pokreće jednom naredbom
- **🧭 tablica lekcija u 1. poglavlju** sada uključuje novu lekciju „Upotrijebite vlastitu aplikaciju” (4. lekcija)
- **🔗 Navigacijska podnožja** ažurirana: `first-project.md` sada vode dalje na `bring-your-own-app.md`

#### Ispravljeno
- **🧱 Zatvorena je praznina u vezi s podrškom za Terraform koja je bila navedena, ali nije prikazana** — tečaj je prije spominjao podršku za Terraform, a da je nije prikazao
- **🔀 Ispravljene su zavaravajuće unakrsne poveznice u 5. poglavlju** koje su upućivale na postojanje potpune implementacije s više agenata, iako je postojao samo arhitektonski nacrt

#### Ažurirane datoteke
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(novo)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(novo)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Osvježavanje AZD-a 1.25.6, potpune naredbe životnog ciklusa agenata i promjena naziva Aspire
**Ova verzija ponovno provjerava tečaj u odnosu na izdanje `azd` `1.25.6` (iz lipnja 2026.) i `azure.ai.agents` `0.1.40-preview` proširenje, a smjernice za AI proširuje s „izrade kostura agenta” na cjelovit životni ciklus agenta (testiranje → procjena → optimizacija → pregled → brisanje), ističe nova `azure.ai.skills` i `azure.ai.connections` pretpregledna proširenja te navodi promjenu naziva proizvoda iz „.NET Aspire” u „Aspire”.**

#### Dodano
- **🔁 Obuhvat cjelovitog životnog ciklusa agenta** za početnike i AI inženjere u cijeloj dokumentaciji:
  - `docs/chapter-01-foundation/azd-basics.md` — tablica životnog ciklusa (izrada kostura → testiranje → mjerenje → poboljšavanje → pregled → čišćenje) dodana u odjeljak Proširenja i AI naredbe
  - `docs/chapter-08-production/production-ai-practices.md` — novi odjeljak „Upravljanje životnim ciklusom agenta” koji obuhvaća `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, i `delete --force`
  - `resources/cheat-sheet.md` — proširene AI naredbe za agente s `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, i `delete --force`
- **🧩 Nova pretpregledna proširenja** dokumentirana: `azure.ai.skills` (ponovno upotrebljive vještine agenata) i `azure.ai.connections` (veze s Foundryjem) dodana su u tablicu proširenja i podsjetnik
- **⏱️ Smjernice o vremenu odziva** — `azd ai agent invoke` u primjerima se sada navodi da se ispisuju ukupno kašnjenje i vrijeme do prvog bajta
- **📌 Natpis verzije** u korijenskom README-u koji usmjerava polaznike na `azd version` i `azd upgrade`

#### Izmijenjeno
- **✅ Ažurirana je osnovna verzija za provjeru** s `azd 1.23.12` (ožujka 2026.) na `azd 1.25.6` (lipnja 2026.) u svim README-ovima poglavlja i dokumentima radionice
- **🤖 Napomena o proširenju u 2. poglavlju** ažurirana s `azure.ai.agents` `0.1.18-preview` na `0.1.40-preview`
- **🧪 Primjer provjere radionice** (`azd version` izlaz) ažuriran na `1.25.6`
- **🧭 README „Što je novo u azd-u danas”"** osvježen je kako bi istaknuo cjelovit životni ciklus agenta, nova AI proširenja i nedavna poboljšanja jednostavnosti korištenja (`azd init` idempotentnost, `azd auth login` uklanjanje zastarjelih tokena, `azd tool` upit pri prvom pokretanju)
- **📖 agents.md u 2. poglavlju (Opcija 4)** sada polaznike upućuje na naredbe za životni ciklus nakon implementacije umjesto da se zaustavi na `azd up`

#### Ispravljeno
- **🏷️ Naziv proizvoda** — dodana je napomena o promjeni naziva Aspire („.NET Aspire” sada se jednostavno zove „Aspire”); podrška za Aspire u azd-u ostaje nepromijenjena
- **🔎 Provjera aktivnog izdanja** potvrđena u odnosu na sažetak izdanja Azure Developer CLI-ja: stabilni CLI `1.25.6` (2026-06-12) i `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Ažurirane datoteke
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

#### Pojašnjenje uvođenja za početnike, provjera postavljanja i završno čišćenje AZD naredbi
**Ova verzija nadovezuje se na provjeru AZD-a 1.23 usmjerenu na početnike: pojašnjava smjernice za autentifikaciju koje daju prednost AZD-u, dodaje skripte za provjeru lokalnog postavljanja, provjerava ključne naredbe prema aktivnom AZD CLI-ju i uklanja posljednje zastarjele reference na naredbe iz izvora na engleskom jeziku izvan dnevnika promjena.**

#### Dodano
- **🧪 Skripte za provjeru početnog postavljanja** s `validate-setup.ps1` i `validate-setup.sh` kako bi polaznici mogli provjeriti potrebne alate prije početka 1. poglavlja
- **✅ Koraci za provjeru početnog postavljanja** u korijenskom README-u i README-u 1. poglavlja kako bi se nedostajući preduvjeti otkrili prije `azd up`

#### Izmijenjeno
- **🔐 Smjernice za autentifikaciju početnika** sada dosljedno predstavljaju `azd auth login` kao primarni način za tijekove rada s AZD-om, dok se `az login` navodi kao neobavezno, osim ako se naredbe Azure CLI-ja ne koriste izravno
- **📚 Tijek uvođenja u 1. poglavlju** sada upućuje polaznike da provjere lokalno postavljanje prije instalacije, autentifikacije i prvih koraka implementacije
- **🛠️ Poruke validatora** sada jasno razlikuju obavezne preduvjete od neobaveznih upozorenja Azure CLI-ja za početnički tijek rada koji koristi samo AZD
- **📖 Dokumentacija o konfiguraciji, otklanjanju poteškoća i primjerima** sada razlikuje obaveznu autentifikaciju AZD-a od neobavezne prijave u Azure CLI kada su se prije prikazivale bez konteksta

#### Ispravljeno
- **📋 Preostale reference na naredbe iz izvora na engleskom jeziku** ažurirane su na trenutačne oblike AZD naredbi, uključujući `azd config show` u podsjetniku i `azd monitor --overview` ondje gdje su bile namijenjene smjernice za pregled u Azure Portalu
- **🧭 Tvrdnje za početnike u 1. poglavlju** ublažene su kako se ne bi obećavali rezultati bez pogrešaka ili mogućnost vraćanja promjena u svim predlošcima i resursima Azurea
- **🔎 Provjera aktivnog CLI-ja** potvrdila je trenutačnu podršku za `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, i `azd down --force --purge`

#### Ažurirane datoteke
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

#### Provjera AZD-a 1.23.12, proširenje okruženja radionice i osvježavanje AI modela
**Ova verzija provodi provjeru dokumentacije prema verziji `azd` `1.23.12`, ažurira zastarjele primjere AZD naredbi, osvježava smjernice za AI modele prema trenutačnim zadanim postavkama i proširuje upute za radionicu izvan GitHub Codespacesa kako bi podržavale i razvojne spremnike i lokalne klonove.**

#### Dodano
- **✅ Napomene o provjeri u temeljnim poglavljima i dokumentima radionice** kako bi se polaznicima koji koriste novije ili starije verzije CLI-ja jasno navela testirana osnovna verzija AZD-a
- **⏱️ Smjernice o vremenskom ograničenju implementacije** za dugotrajne implementacije AI aplikacija koje koriste `azd deploy --timeout 1800`
- **🔎 Koraci za pregled proširenja** s `azd extension show azure.ai.agents` u dokumentaciji tijekova rada s AI-jem
- **🌐 Šire smjernice za okruženje radionice** koje obuhvaćaju GitHub Codespaces, razvojne spremnike i lokalne klonove s MkDocsom

#### Izmijenjeno
- **📚 Uvodni README-ovi poglavlja** sada dosljedno navode da je provjera provedena prema verziji `azd 1.23.12` u odjeljcima o temeljima, konfiguraciji, infrastrukturi, radu s više agenata, pripremi prije implementacije, otklanjanju poteškoća i produkciji
- **🛠️ Reference na AZD naredbe** ažurirane su na trenutačne oblike u cijeloj dokumentaciji:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` ili `azd env get-value(s)` ovisno o kontekstu
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` ondje gdje se misli na pregled u Application Insightsu
- **🧪 Primjeri za pretpregled dodjele** pojednostavljeni su i prilagođeni trenutačno podržanoj upotrebi, primjerice `azd provision --preview` i `azd provision --preview -e production`
- **🧭 Tijek radionice** ažuriran je kako bi polaznici mogli dovršiti vježbe u Codespacesu, razvojnom spremniku ili lokalnom klonu, umjesto da se pretpostavlja da se mogu izvoditi samo u Codespacesu
- **🔐 Smjernice za autentifikaciju** sada daju prednost opciji `azd auth login` za tijekove rada s AZD-om, a `az login` navode kao neobaveznu kada se izravno koriste naredbe Azure CLI-ja

#### Ispravljeno
- **🪟 Naredbe za instalaciju u sustavu Windows** ujednačene su s trenutačnim pisanjem naziva paketa `winget` u vodiču za instalaciju
- **🐧 Smjernice za instalaciju u sustavu Linux** ispravljene su kako bi se izbjegle nepodržane upute za upravitelje paketa specifične za distribuciju, a umjesto njih upućuje se na artefakte izdanja gdje je to prikladno `azd` upute za upravitelje paketa
- **📦 Primjeri modela umjetne inteligencije** osvježeni sa starijih zadanih vrijednosti kao što su `gpt-35-turbo` i `text-embedding-ada-002` na aktualne primjere kao što su `gpt-4.1-mini`, `gpt-4.1`, i `text-embedding-3-large`
- **📋 Isječci za implementaciju i dijagnostiku** ispravljeni kako bi upotrebljavali aktualne naredbe za okruženje i status u zapisnicima, skriptama i koracima za otklanjanje poteškoća
- **⚙Smjernice za GitHub Actions** ažurirane s `Azure/setup-azd@v1.0.0` na `Azure/setup-azd@v2`
- **🤖 MCP/Smjernice za pristanak za Copilot** ažurirane s `azd mcp consent` na `azd copilot consent list`

#### Poboljšano
- **🧠 Smjernice za poglavlje o umjetnoj inteligenciji** sada bolje objašnjavaju ponašanje osjetljivo na pretpregled `azd ai` ponašanje, prijavu specifičnu za klijenta, aktualnu upotrebu proširenja i ažurirane preporuke za implementaciju modela
- **🧪 Upute za radionicu** sada upotrebljavaju realističnije primjere verzija i jasniji opis postavljanja okruženja za praktične laboratorijske vježbe
- **📈 Dokumentacija za produkciju i otklanjanje poteškoća** sada su bolje usklađene s aktualnim primjerima nadzora, zamjenskih modela i razina troškova

#### Ažurirane datoteke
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

#### Naredbe AZD AI CLI-ja, provjera valjanosti sadržaja i proširenje predložaka
**Ova verzija dodaje `azd ai`, `azd extension`, i `azd mcp` obuhvat naredbi u svim poglavljima o umjetnoj inteligenciji, popravlja neispravne poveznice i zastarjeli kod u agents.md, ažurira šalabahter i preuređuje odjeljak Example Templates uz provjerene opise i nove predloške Azure AI AZD.**

#### Dodano
- **🤖 Obuhvat AZD AI CLI-ja** u 7 datoteka (prethodno samo u 8. poglavlju):
  - `docs/chapter-01-foundation/azd-basics.md` — Novi odjeljak „Proširenja i naredbe za umjetnu inteligenciju” koji predstavlja `azd extension`, `azd ai agent init`, i `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opcija 4: `azd ai agent init` s usporednom tablicom (pristupa s predloškom u odnosu na manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Pododjeljci „Proširenja AZD-a za Foundry” i „Implementacija s agentom na prvom mjestu”
  - `docs/chapter-05-multi-agent/README.md` — Brzi početak sada prikazuje i putove implementacije temeljene na predlošku i manifestu
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Odjeljak Implementacija sada uključuje `azd ai agent init` opciju
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Pododjeljak „Naredbe proširenja AZD AI-ja za dijagnostiku”
  - `resources/cheat-sheet.md` — Novi odjeljak „Naredbe AI-ja i proširenja” s naredbama `azd extension`, `azd ai agent init`, `azd mcp`, i `azd infra generate`
- **📦 Novi ogledni predlošci AZD AI-ja** u `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG razgovor s Blazor WebAssemblyjem, Semantic Kernelom i podrškom za glasovni razgovor
  - **azure-search-openai-demo-java** — Java RAG razgovor uz Langchain4J s ACA-om/mogućnosti implementacije AKS-a
  - **contoso-creative-writer** — Aplikacija za kreativno pisanje s više agenata koja upotrebljava Azure AI Agent Service, Bing Grounding i Prompty
  - **serverless-chat-langchainjs** — RAG bez poslužitelja uz Azure Functions + LangChain.js + Cosmos DB te podršku za lokalni razvoj uz Ollama
  - **chat-with-your-data-solution-accelerator** — Ubrzivač za poslovni RAG s administratorskim portalom, integracijom s Teamsom i PostgreSQL-om/mogućnosti za Cosmos DB
  - **azure-ai-travel-agents** — Referentna aplikacija za orkestraciju MCP-a s više agenata i poslužiteljima u .NET-u, Pythonu, Javi i TypeScriptu
  - **azd-ai-starter** — Minimalni početni predložak za infrastrukturu Azure AI-ja u Bicepu
  - **🔗 Poveznica na galeriju Awesome AZD AI** — Referenca na [galeriju awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (više od 80 predložaka)

#### Ispravljeno
- **🔗 Navigacija u agents.md**: Prethodna/i Sljedeća poveznica sada su usklađene s redoslijedom lekcija u README-u 2. poglavlja (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 neispravne poveznice u agents.md**: `production-ai-practices.md` ispravljene su na `../chapter-08-production/production-ai-practices.md` (3 pojavljivanja)
- **📦 zastarjeli kod u agents.md**: Zamijenjeno `opencensus` s `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 nevažeći API u agents.md**: Premješteno `max_tokens` iz `create_agent()` u `create_run()` kao `max_completion_tokens`
- **🔢 brojanje tokena u agents.md**: Zamijenjena gruba `len//4` procjena s `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Ispravljene usluge s „Cognitive Search + App Service” na „Azure AI Search + Azure Container Apps” (zadani host promijenjen u listopadu 2024.)
- **contoso-chat**: Ažuriran opis tako da upućuje na Azure AI Foundry + Prompty, u skladu sa stvarnim nazivom i tehnološkim skupom repozitorija

#### Uklonjeno
- **ai-document-processing**: Uklonjena je referenca na predložak koji nije funkcionirao (repozitorij nije javno dostupan kao AZD predložak)

#### Poboljšano
- **📝 vježbe u agents.md**: Vježba 1 sada prikazuje očekivani izlaz i `azd monitor` korak; Vježba 2 uključuje potpuni `FunctionTool` registracijski kod; Vježba 3 zamjenjuje neodređene smjernice konkretnim `prepdocs.py` naredbama
- **📚 resursi u agents.md**: Ažurirane su poveznice na dokumentaciju s aktualnom dokumentacijom i vodičem za brzi početak usluge Azure AI Agent Service
- **📋 tablica Sljedeći koraci u agents.md**: Dodana je poveznica na AI Workshop Lab za obuhvat cijelog poglavlja

#### Ažurirane datoteke
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Poboljšanje navigacije tečajem
**Ova verzija poboljšava navigaciju po poglavljima u README.md-u s pomoću poboljšanog formata tablice.**

#### Promijenjeno
- **Tablica karte tečaja**: Poboljšana izravnim poveznicama na lekcije, procjenama trajanja i ocjenama složenosti
- **Čišćenje mapa**: Uklonjene su suvišne stare mape (implementacija/, početak rada/, prije implementacije/, otklanjanje poteškoća/)
- **Provjera valjanosti poveznica**: Provjerene su sve 21+ interne poveznice u tablici karte tečaja

### [v3.16.0] - 2026-02-05

#### Ažuriranja naziva proizvoda
**Ova verzija ažurira reference na proizvode tako da upotrebljavaju aktualno brendiranje Microsofta.**

#### Promijenjeno
- **Microsoft Foundry → Microsoft Foundry**: Ažurirane su sve reference u datotekama koje nisu prijevodi
- **Azure AI Agent Service → Foundry Agents**: Naziv usluge ažuriran je kako bi odražavao aktualno brendiranje

#### Ažurirane datoteke
- `README.md` - Glavna odredišna stranica tečaja
- `changelog.md` - Povijest verzija
- `course-outline.md` - Struktura tečaja
- `docs/chapter-02-ai-development/agents.md` - Vodič za AI agente
- `examples/README.md` - Dokumentacija primjera
- `workshop/README.md` - Odredišna stranica radionice
- `workshop/docs/index.md` - Kazalo radionice
- `workshop/docs/instructions/*.md` - Sve datoteke s uputama za radionicu

---

### [v3.15.0] - 2026-02-05

#### Veliko restrukturiranje repozitorija: nazivi mapa prema poglavljima
**Ova verzija restrukturira dokumentaciju u namjenske mape poglavlja radi jednostavnije navigacije.**

#### Preimenovanja mapa
Stare mape zamijenjene su mapama s brojevima poglavlja:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Dodano novo: `docs/chapter-05-multi-agent/`

#### Premještanje datoteka
| Datoteka | Iz | U |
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
| Sve datoteke prije implementacije | pre-deployment/ | chapter-06-pre-deployment/ |
| Sve datoteke za otklanjanje poteškoća | troubleshooting/ | chapter-07-troubleshooting/ |

#### Dodano
- **📚 Datoteke README poglavlja**: Stvoren README.md u svakoj mapi poglavlja sa sljedećim sadržajem:
  - Ciljevi učenja i trajanje
  - Tablica lekcija s opisima
  - Naredbe za brzi početak
  - Navigacija do drugih poglavlja

#### Promijenjeno
- **🔗 Ažurirane su sve interne poveznice**: Ažurirano je više od 78 putanja u svim datotekama dokumentacije
- **🗺Glavni README.md**: Ažurirana je karta tečaja s novom strukturom poglavlja
- **📝 primjeri/README.md**: Ažurirane su unakrsne reference na mape poglavlja

#### Uklonjeno
- Stara struktura mapa (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Restrukturiranje repozitorija: navigacija po poglavljima
**Ova verzija dodala je README datoteke za navigaciju po poglavljima (zamijenjeno verzijom v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Novi vodič za AI agente
**Ova verzija dodaje sveobuhvatan vodič za implementaciju AI agenata pomoću Azure Developer CLI-ja.**

#### Dodano
- **🤖 docs/microsoft-foundry/agents.md**: Potpuni vodič koji obuhvaća:
  - Što su AI agenti i po čemu se razlikuju od chatbotova
  - Tri predloška agenata za brzi početak (Foundry Agents, Prompty, RAG)
  - Obrasci arhitekture agenata (jedan agent, RAG, više agenata)
  - Konfiguracija i prilagodba alata
  - Praćenje nadzora i metrike
  - Razmatranja troškova i optimizacija
  - Uobičajeni scenariji otklanjanja poteškoća
  - Tri praktične vježbe s kriterijima uspješnosti

#### Struktura sadržaja
- **Uvod**: Osnove agenata za početnike
- **Brzi početak**: Implementacija agenata pomoću `azd init --template get-started-with-ai-agents`
- **Obrasci arhitekture**: Vizualni dijagrami obrazaca agenata
- **Konfiguracija**: Postavljanje alata i varijabli okruženja
- **Nadzor**: Integracija s Application Insightsom
- **Vježbe**: Postupno praktično učenje (20–45 minuta za svaku)

---

### [v3.12.0] - 2026-02-05

#### Ažuriranje okruženja DevContainer
**Ova verzija ažurira konfiguraciju razvojnog spremnika suvremenim alatima i boljim zadanim postavkama za učenje AZD-a.**

#### Promijenjeno
- **🐳 Osnovna slika**: Ažurirana s `python:3.12-bullseye` na `python:3.12-bookworm` (najnoviju stabilnu verziju Debiana)
- **📛 Naziv spremnika**: Preimenovan iz „Python 3” u „AZD for Beginners” radi jasnoće

#### Dodano
- **🔧 Nove značajke razvojnog spremnika**:
  - `azure-cli` s omogućenom podrškom za Bicep
  - `node:20` (LTS verzija za AZD predloške)
  - `github-cli` za upravljanje predlošcima
  - `docker-in-docker` za implementacije aplikacija spremnika

- **🔌 Prosljeđivanje portova**: Unaprijed konfigurirani portovi za uobičajeni razvoj:
  - 8000 (Pretpregled MkDocsa)
  - 3000 (Web-aplikacije)
  - 5000 (Python Flask)
  - 8080 (API-ji)

- **🧩 Nova proširenja za VS Code**:
  - `ms-python.vscode-pylance` - Poboljšani Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Podrška za Azure Functions
  - `ms-azuretools.vscode-docker` - Podrška za Docker
  - `ms-azuretools.vscode-bicep` - Podrška za jezik Bicep
  - `ms-azure-devtools.azure-resource-groups` - Upravljanje resursima Azurea
  - `yzhang.markdown-all-in-one` - Uređivanje Markdowna
  - `DavidAnson.vscode-markdownlint` - Lintanje Markdowna
  - `bierner.markdown-mermaid` - Podrška za dijagrame Mermaid
  - `redhat.vscode-yaml` - Podrška za YAML (za azure.yaml)
  - `eamodio.gitlens` - Vizualizacija Gita
  - `mhutchie.git-graph` - Povijest Gita

- **⚙️ Postavke VS Codea**: Dodane su zadane postavke za interpreter Pythona, formatiranje pri spremanju i uklanjanje suvišnih razmaka

- **📦 Ažuriran je requirements-dev.txt**:
  - Dodan je dodatak MkDocs minify
  - Dodan je pre-commit za kvalitetu koda
  - Dodani su paketi Azure SDK-a (azure-identity, azure-mgmt-resource)

#### Ispravljeno
- **Naredba nakon stvaranja**: Sada provjerava jesu li AZD i Azure CLI instalirani pri pokretanju spremnika

---

### [v3.11.0] - 2026-02-05

#### Temeljita prerada README-a za početnike
**Ova verzija znatno poboljšava datoteku README.md kako bi bila pristupačnija početnicima te dodaje ključne resurse za razvojne programere umjetne inteligencije.**

#### Dodano
- **🆚 Usporedba Azure CLI-ja i AZD-a**: Jasno objašnjenje kada upotrijebiti svaki alat, uz praktične primjere
- **🌟 Korisne poveznice za AZD**: Izravne poveznice na galeriju predložaka zajednice i resurse za doprinos projektu:
  - [Galerija Awesome AZD](https://azure.github.io/awesome-azd/) - Više od 200 predložaka spremnih za implementaciju
  - [Pošaljite predložak](https://github.com/Azure/awesome-azd/issues) - Doprinos zajednice
- **🎯 Vodič za brzi početak**: Pojednostavljeni odjeljak za početak u 3 koraka (Instalirajte → prijavite se → implementirajte)
- **📊 Tablica navigacije prema iskustvu**: Jasne upute o tome odakle početi, ovisno o iskustvu razvojnog programera

#### Izmijenjeno
- **Struktura README-a**: Preustrojeno radi postupnog otkrivanja informacija — ključne informacije sada su prve
- **Uvodni odjeljak**: Preoblikovan kako bi početnicima objasnio „Čaroliju `azd up`”
- **Uklonjen duplicirani sadržaj**: Uklonjen duplicirani odjeljak za otklanjanje poteškoća
- **Naredbe za otklanjanje poteškoća**: Ispravljene su `azd logs` reference kako bi se koristilo valjano `azd monitor --logs`

#### Ispravljeno
- **🔐 Naredbe za provjeru autentičnosti**: Dodani su `azd auth login` i `azd auth logout` u cheat-sheet.md
- **Nevažeće reference na naredbe**: Uklonjen je preostali `azd logs` iz odjeljka za otklanjanje poteškoća u README-u

#### Napomene
- **Opseg**: Promjene su primijenjene na glavni README.md i resurs/cheat-sheet.md
- **Ciljana publika**: Poboljšanja su namijenjena posebno razvojnim programerima koji tek počinju koristiti AZD

---

### [v3.10.0] - 2026-02-05

#### Ažuriranje točnosti naredbi Azure Developer CLI-ja
**Ova verzija ispravlja nepostojeće naredbe AZD-a u cijeloj dokumentaciji i osigurava da se u svim primjerima koda koristi valjana sintaksa Azure Developer CLI-ja.**

#### Ispravljeno
- **🔧 Uklonjene nepostojeće naredbe AZD-a**: Sveobuhvatna provjera i ispravak nevažećih naredbi:
  - `azd logs` (ne postoji) → zamijenjeno s `azd monitor --logs` ili alternativama za Azure CLI
  - `azd service` podnaredbe (ne postoje) → zamijenjene s `azd show` i Azure CLI-jem
  - `azd infra import/export/validate` (ne postoje) → uklonjene ili zamijenjene valjanim alternativama
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` zastavice (ne postoje) → uklonjene
  - `azd provision --what-if/--rollback` zastavice (ne postoje) → ažurirane tako da koriste `--preview`
  - `azd config validate` (ne postoji) → zamijenjeno s `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ne postoje) → uklonjene

- **📚 Datoteke ažurirane ispravcima naredbi**:
  - `resources/cheat-sheet.md`: Temeljito prerađen pregled naredbi
  - `docs/deployment/deployment-guide.md`: Ispravljene strategije povrata i implementacije
  - `docs/troubleshooting/debugging.md`: Ispravljeni odjeljci za analizu zapisnika
  - `docs/troubleshooting/common-issues.md`: Ažurirane naredbe za otklanjanje poteškoća
  - `docs/troubleshooting/ai-troubleshooting.md`: Ispravljen odjeljak za otklanjanje pogrešaka u AZD-u
  - `docs/getting-started/azd-basics.md`: Ispravljene naredbe za nadzor
  - `docs/getting-started/first-project.md`: Ažurirani primjeri nadzora i otklanjanja pogrešaka
  - `docs/getting-started/installation.md`: Ispravljeni primjeri pomoći i verzije
  - `docs/pre-deployment/application-insights.md`: Ispravljene naredbe za pregled zapisnika
  - `docs/pre-deployment/coordination-patterns.md`: Ispravljene naredbe za otklanjanje pogrešaka agenta

- **📝 Ažurirana referenca na verziju**: 
  - `docs/getting-started/installation.md`: Tvrdo kodirana verzija `1.5.0` promijenjena je u generičku verziju `1.x.x` s poveznicom na izdanja

#### Izmijenjeno
- **Strategije povrata**: Dokumentacija je ažurirana tako da koristi povrat temeljen na Gitu (AZD nema izvornu funkciju povrata)
- **Pregled zapisnika**: Reference za `azd logs` zamijenjene su s `azd monitor --logs`, `azd monitor --live`, kao i naredbama Azure CLI-ja
- **Odjeljak o performansama**: Uklonjene su nepostojeće zastavice za paralelnu/i inkrementalnu implementaciju, a navedene su valjane alternative

#### Tehničke pojedinosti
- **Valjane naredbe AZD-a**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Valjane zastavice azd monitor**: `--live`, `--logs`, `--overview`
- **Uklonjene značajke**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Napomene
- **Provjera**: Naredbe su provjerene u odnosu na Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Završetak radionice i poboljšanje kvalitete dokumentacije
**Ova verzija dovršava interaktivne module radionice, popravlja sve neispravne poveznice u dokumentaciji i poboljšava ukupnu kvalitetu sadržaja za razvojne programere umjetne inteligencije koji koriste Microsoft AZD.**

#### Dodano
- **📝 CONTRIBUTING.md**: Novi dokument sa smjernicama za doprinos projektu koji sadrži:
  - Jasne upute za prijavu problema i predlaganje izmjena
  - Standardi dokumentacije za novi sadržaj
  - Smjernice za primjere koda i konvencije za poruke commita
  - Informacije o uključivanju u zajednicu

#### Dovršeno
- **🎯 Modul radionice 7 (Zaključak)**: Potpuno dovršen završni modul koji obuhvaća:
  - Sveobuhvatan sažetak postignuća na radionici
  - Odjeljak o usvojenim ključnim konceptima: AZD, predlošci i Microsoft Foundry
  - Preporuke za nastavak puta učenja
  - Vježbe izazova na radionici s ocjenama težine
  - Poveznice za povratne informacije zajednice i podršku

- **📚 Modul radionice 3 (Raščlanjivanje)**: Ažurirani ciljevi učenja obuhvaćaju:
  - Upute za aktivaciju GitHub Copilota s MCP poslužiteljima
  - Razumijevanje strukture mapa predložaka AZD-a
  - Infrastruktura kao kod (Bicep) obrasci organizacije
  - Upute za praktične vježbe

- **🔧 Modul radionice 6 (Uklanjanje resursa)**: Dovršeno, uz sljedeće:
  - Ciljevi čišćenja resursa i upravljanja troškovima
  - `azd down` korištenje za sigurno uklanjanje infrastrukture
  - Upute za oporavak izbrisanih kognitivnih servisa
  - Dodatne ideje za istraživanje GitHub Copilota i portala Azure

#### Ispravljeno
- **🔗 Popravci neispravnih poveznica**: Popravljeno je više od 15 neispravnih internih poveznica u dokumentaciji:
  - `docs/ai-foundry/ai-model-deployment.md`: Ispravljene putanje do microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Ispravljene putanje do ai-model-deployment.md i production-ai-practices.md
  - `docs/getting-started/first-project.md`: Nepostojeća datoteka cicd-integration.md zamijenjena je datotekom deployment-guide.md
  - `examples/retail-scenario.md`: Ispravljene putanje do vodiča za česta pitanja i otklanjanje poteškoća
  - `examples/container-app/microservices/README.md`: Ispravljene putanje do početne stranice tečaja i vodiča za implementaciju
  - `resources/faq.md` i `resources/glossary.md`: Ažurirane reference na poglavlja o umjetnoj inteligenciji
  - `course-outline.md`: Ispravljene reference na vodič za predavače i laboratorij radionice o umjetnoj inteligenciji

- **📅 Natpis o statusu radionice**: Status je promijenjen iz „U izradi” u aktivan, s datumom iz veljače 2026.

- **🔗 Navigacija radionicom**: Popravljene su neispravne navigacijske poveznice u README.md-u radionice koje su upućivale na nepostojeću mapu lab-1-azd-basics

#### Izmijenjeno
- **Prezentacija radionice**: Uklonjeno je upozorenje „u izradi”; radionica je sada dovršena i spremna za korištenje
- **Dosljednost navigacije**: Osigurano je da svi moduli radionice imaju ispravnu međusobnu navigaciju
- **Reference na put učenja**: Reference među poglavljima ažurirane su tako da koriste ispravne putanje microsoft-foundry

#### Provjereno
- ✅ Sve engleske Markdown datoteke sadrže valjane interne poveznice
- ✅ Moduli radionice od 0 do 7 dovršeni su i imaju ciljeve učenja
- ✅ Navigacija između poglavlja i modula ispravno funkcionira
- ✅ Sadržaj je prikladan za razvojne programere umjetne inteligencije koji koriste Microsoft AZD
- ✅ Jezik i struktura prilagođeni početnicima dosljedno su zadržani u cijelom sadržaju
- ✅ CONTRIBUTING.md pruža jasne smjernice za suradnike iz zajednice

#### Tehnička implementacija
- **Provjera poveznica**: Automatizirana skripta PowerShell provjerila je sve interne poveznice na datoteke .md
- **Provjera sadržaja**: Ručno pregledani su dovršenost radionice i prikladnost za početnike
- **Navigacijski sustav**: Primijenjeni su dosljedni obrasci navigacije kroz poglavlja i module

#### Napomene
- **Opseg**: Promjene su primijenjene samo na dokumentaciju na engleskom jeziku
- **Prijevodi**: Mape s prijevodima nisu ažurirane u ovoj verziji (automatski prijevod bit će naknadno sinkroniziran)
- **Trajanje radionice**: Dovršena radionica sada nudi 3–4 sata praktičnog učenja

---

### [v3.8.0] - 2025-11-19

#### Napredna dokumentacija: nadzor, sigurnost i obrasci za više agenata
**Ova verzija dodaje sveobuhvatne lekcije najviše ocjene o integraciji servisa Application Insights, obrascima provjere autentičnosti i koordinaciji više agenata za implementacije u produkciji.**

#### Dodano
- **📊 Lekcija o integraciji servisa Application Insights**: u `docs/pre-deployment/application-insights.md`:
  - Implementacija usmjerena na AZD s automatskim dodjeljivanjem resursa
  - Potpuni predlošci Bicep za Application Insights i Log Analytics
  - Funkcionalne aplikacije Python s prilagođenom telemetrijom (Više od 1200 redaka)
  - Umjetna inteligencija/obrasci nadzora LLM-ova (tokeni modela Microsoft Foundry/praćenje troškova)
  - 6 dijagrama Mermaid (arhitektura, distribuirano praćenje, tijek telemetrije)
  - 3 praktične vježbe (upozorenja, nadzorne ploče, nadzor umjetne inteligencije)
  - Primjeri Kusto upita i strategije optimizacije troškova
  - Prijenos metrike uživo i otklanjanje pogrešaka u stvarnom vremenu
  - Vrijeme učenja od 40–50 minuta uz obrasce spremne za produkciju

- **🔐 Lekcija o obrascima provjere autentičnosti i sigurnosti**: u `docs/getting-started/authsecurity.md`:
  - 3 obrasca provjere autentičnosti (nizovi za povezivanje, Key Vault, upravljani identitet)
  - Potpuni predlošci infrastrukture Bicep za sigurne implementacije
  - Kod aplikacije Node.js s integracijom Azure SDK-a
  - 3 potpune vježbe (omogućivanje upravljanog identiteta, identitet koji dodjeljuje korisnik, rotacija ključeva u Key Vaultu)
  - Najbolje sigurnosne prakse i konfiguracije RBAC-a
  - Vodič za otklanjanje poteškoća i analiza troškova
  - Obrasci provjere autentičnosti bez lozinke spremni za produkciju

- **🤖 Lekcija o obrascima koordinacije više agenata**: u `docs/pre-deployment/coordination-patterns.md`:
  - 5 obrazaca koordinacije (sekvencijalni, paralelni, hijerarhijski, vođeni događajima, konsenzusni)
  - Potpuna implementacija usluge orkestratora (Python/Flask, više od 1500 redaka)
  - 3 specijalizirane implementacije agenata (Istraživač, autor, urednik)
  - Integracija servisa Service Bus za stavljanje poruka u red čekanja
  - Upravljanje stanjem sustava s distribuiranom arhitekturom putem servisa Cosmos DB
  - 6 dijagrama Mermaid koji prikazuju interakcije agenata
  - 3 napredne vježbe (rukovanje istekom vremena, logika ponovnih pokušaja, automatski prekidač)
  - Raščlamba troškova ($240-565/mjesec) uz strategije optimizacije
  - Integracija servisa Application Insights za nadzor

#### Poboljšano
- **Poglavlje o pripremi za implementaciju**: Sada obuhvaća sveobuhvatne obrasce nadzora i koordinacije
- **Poglavlje za početak rada**: Prošireno profesionalnim obrascima provjere autentičnosti
- **Spremnost za produkciju**: Potpuna pokrivenost, od sigurnosti do vidljivosti
- **Sadržaj tečaja**: Ažurirano kako bi upućivalo na nove lekcije u 3. i 6. poglavlju

#### Izmijenjeno
- **Napredovanje u učenju**: Bolja integracija sigurnosti i nadzora kroz cijeli tečaj
- **Kvaliteta dokumentacije**: Dosljedni standardi najviše ocjene (95-97%) u novim lekcijama
- **Produkcijski obrasci**: Potpuna pokrivenost od početka do kraja za implementacije u poduzećima

#### Poboljšano
- **Iskustvo razvojnog programera**: Jasan put od razvoja do nadzora produkcije
- **Sigurnosni standardi**: Profesionalni obrasci za upravljanje provjerom autentičnosti i tajnama
- **Vidljivost**: Potpuna integracija servisa Application Insights s AZD-om
- **Radna opterećenja umjetne inteligencije**: Specijalizirani nadzor za modele Microsoft Foundry i sustave s više agenata

#### Provjereno
- ✅ Sve lekcije uključuju cjelovit funkcionalni kod (ne samo isječke)
- ✅ Dijagrami Mermaid za vizualno učenje (ukupno 19 u 3 lekcije)
- ✅ Praktične vježbe s koracima za provjeru (ukupno 9)
- ✅ Predlošci Bicep spremni za produkciju, koji se mogu implementirati putem `azd up`
- ✅ Analiza troškova i strategije optimizacije
- ✅ Vodiči za otklanjanje poteškoća i najbolje prakse
- ✅ Provjere znanja s naredbama za provjeru

#### Rezultati ocjenjivanja dokumentacije
- **docs/pre-deployment/application-insights.md**: - Sveobuhvatan vodič za nadzor
- **docs/getting-started/authsecurity.md**: - Profesionalni sigurnosni obrasci
- **docs/pre-deployment/coordination-patterns.md**: - Napredne arhitekture s više agenata
- **Ukupno novog sadržaja**: - Dosljedni standardi visoke kvalitete

#### Tehnička implementacija
- **Application Insights**: Log Analytics + prilagođena telemetrija + distribuirano praćenje
- **Autentifikacija**: Upravljani identitet + Key Vault + obrasci RBAC-a
- **Više agenata**: Service Bus + Cosmos DB + Container Apps + orkestracija
- **Nadzor**: Metrike uživo + upiti Kusto + upozorenja + nadzorne ploče
- **Upravljanje troškovima**: Strategije uzorkovanja, pravila zadržavanja, kontrola proračuna

### [v3.7.0] - 2025-11-19

#### Poboljšanja kvalitete dokumentacije i novi primjer za modele Microsoft Foundry
**Ova verzija poboljšava kvalitetu dokumentacije u cijelom repozitoriju i dodaje cjelovit primjer implementacije modela Microsoft Foundry sa sučeljem za razgovor putem modela gpt-4.1.**

#### Dodano
- **🤖 Primjer razgovora s modelima Microsoft Foundry**: Cjelovita implementacija modela gpt-4.1 s funkcionalnom implementacijom u `examples/azure-openai-chat/`:
  - Cjelovita infrastruktura za modele Microsoft Foundry (Implementacija modela gpt-4.1)
  - Sučelje za razgovor u Pythonu naredbenog retka s poviješću razgovora
  - Integracija s Key Vaultom za sigurno pohranjivanje API ključa
  - Praćenje upotrebe tokena i procjena troškova
  - Ograničavanje brzine i obrada pogrešaka
  - Opsežan README s vodičem za implementaciju u trajanju od 35–45 minuta
  - 11 datoteka spremnih za produkciju (Bicep predlošci, aplikacija Python, konfiguracija)
- **📚 Praktične vježbe u dokumentaciji**: Dodane su praktične vježbe u vodič za konfiguraciju:
  - Vježba 1: Konfiguracija za više okruženja (15 minuta)
  - Vježba 2: Vježba upravljanja tajnama (10 minuta)
  - Jasni kriteriji uspjeha i koraci provjere
- **✅ Provjera implementacije**: U vodič za implementaciju dodan je odjeljak za provjeru:
  - Postupci provjere ispravnosti
  - Kontrolni popis kriterija uspjeha
  - Očekivani rezultati svih naredbi za implementaciju
  - Brzi referentni vodič za otklanjanje poteškoća

#### Poboljšano
- **primjeri/README.md**: Ažurirano na kvalitetu ocjene A (93%):
  - Dodana je azure-openai-chat u sve relevantne odjeljke
  - Broj lokalnih primjera ažuriran je s 3 na 4
  - Dodana je u tablicu primjera AI aplikacija
  - Integrirana je u brzi početak za korisnike srednje razine
  - Dodana je u odjeljak s predlošcima Microsoft Foundry
  - Ažurirane su matrica usporedbe i odjeljci za pronalaženje tehnologija
- **Kvaliteta dokumentacije**: Poboljšana s B+ (87%) → A- (92%) u cijeloj mapi docs:
  - Dodani su očekivani rezultati uz primjere ključnih naredbi
  - Uključeni su koraci provjere za promjene konfiguracije
  - Praktičnim vježbama unaprijeđeno je iskustvo učenja kroz rad

#### Promijenjeno
- **Napredak u učenju**: Bolja integracija primjera umjetne inteligencije za učenike srednje razine
- **Struktura dokumentacije**: Praktičnije vježbe s jasnim ishodima
- **Postupak provjere**: Ključnim tijekovima rada dodani su izričiti kriteriji uspjeha

#### Poboljšano
- **Iskustvo razvojnih inženjera**: Implementacija modela Microsoft Foundry sada traje 35–45 minuta (u usporedbi sa 60–90 minuta za složene alternative)
- **Transparentnost troškova**: Jasne procjene troškova ($50-200/mjesec) za primjer s modelima Microsoft Foundry
- **Put učenja**: Razvojni inženjeri umjetne inteligencije imaju jasnu početnu točku uz azure-openai-chat
- **Standardi dokumentacije**: Dosljedni očekivani rezultati i koraci provjere

#### Provjereno
- ✅ Primjer za modele Microsoft Foundry potpuno je funkcionalan uz `azd up`
- ✅ Svih 11 implementacijskih datoteka sintaktički je ispravno
- ✅ Upute u README-u odgovaraju stvarnom iskustvu implementacije
- ✅ Veze u dokumentaciji ažurirane su na više od 8 mjesta
- ✅ Indeks primjera točno prikazuje 4 lokalna primjera
- ✅ U tablicama nema dupliciranih vanjskih veza
- ✅ Sve navigacijske reference su ispravne

#### Tehnička implementacija
- **Arhitektura modela Microsoft Foundry**: Obrazac gpt-4.1 + Key Vault + Container Apps
- **Sigurnost**: Spremno za upravljani identitet, tajne u Key Vaultu
- **Nadzor**: Integracija s Application Insightsom
- **Upravljanje troškovima**: Praćenje tokena i optimizacija upotrebe
- **Implementacija**: Jedna `azd up` naredba za potpuno postavljanje

### [v3.6.0] - 2025-11-19

#### Veliko ažuriranje: primjeri implementacije aplikacije u spremniku
**Ova verzija uvodi sveobuhvatne primjere implementacije aplikacija u spremnicima spremne za produkciju, uz Azure Developer CLI (AZD), uz cjelovitu dokumentaciju i integraciju u put učenja.**

#### Dodano
- **🚀 Primjeri aplikacija u spremnicima**: Novi lokalni primjeri u `examples/container-app/`:
  - [Glavni vodič](examples/container-app/README.md): Cjelovit pregled implementacija u spremnicima, brzi početak, produkcija i napredni obrasci
  - [Jednostavno Flask API sučelje](../../examples/container-app/simple-flask-api): REST API prilagođen početnicima, s automatskim skaliranjem na nulu, sondama ispravnosti, nadzorom i otklanjanjem poteškoća
  - [Arhitektura mikrousluga](../../examples/container-app/microservices): Implementacija više usluga spremna za produkciju (API Gateway, Product, Order, User, Notification), asinkrono slanje poruka, Service Bus, Cosmos DB, Azure SQL, distribuirano praćenje, plavo-zelene implementacije/kanarska implementacija
- **Najbolje prakse**: Sigurnost, nadzor, optimizacija troškova i CI/CD za radna opterećenja u spremnicima
- **Primjeri koda**: Cjeloviti `azure.yaml`, Bicep predlošci i implementacije usluga na više jezika (Python, Node.js, C#, Go)
- **Testiranje i otklanjanje poteškoća**: Scenariji testiranja od početka do kraja, naredbe za nadzor, smjernice za otklanjanje poteškoća

#### Promijenjeno
- **README.md**: Ažurirano kako bi istaknulo i povezalo nove primjere aplikacija u spremnicima u odjeljku „Lokalni primjeri – aplikacije u spremnicima”
- **primjeri/README.md**: Ažurirano kako bi istaknulo primjere aplikacija u spremnicima, dodalo unose u matricu usporedbe i ažuriralo tehnološke/reference na arhitekturu
- **Nastavni plan i vodič za učenje**: Ažurirano kako bi se u relevantnim poglavljima naveli novi primjeri aplikacija u spremnicima i obrasci implementacije

#### Provjereno
- ✅ Sve nove primjere moguće je implementirati pomoću `azd up` i slijede najbolje prakse
- ✅ Unakrsne veze i navigacija u dokumentaciji ažurirane su
- ✅ Primjeri obuhvaćaju scenarije od početničkih do naprednih, uključujući produkcijske mikrousluge

#### Napomene
- **Opseg**: Samo dokumentacija i primjeri na engleskom jeziku
- **Sljedeći koraci**: Proširenje dodatnim naprednim obrascima spremnika i automatizacijom/CI/CD-a u budućim izdanjima

### [v3.5.0] - 2025-11-19

#### Promjena robne marke proizvoda: Microsoft Foundry
**Ova verzija provodi sveobuhvatnu promjenu naziva proizvoda iz „Microsoft Foundry” u „Microsoft Foundry” u cijeloj dokumentaciji na engleskom jeziku, odražavajući službenu promjenu robne marke Microsofta.**

#### Promijenjeno
- **🔄 Promjena naziva proizvoda**: Potpuna promjena robne marke iz „Microsoft Foundry” u „Microsoft Foundry”
  - Ažurirane su sve reference u dokumentaciji na engleskom jeziku u mapi `docs/` mapa
  - Preimenovana mapa: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Preimenovana datoteka: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Ukupno su ažurirane 23 reference sadržaja u 7 datoteka dokumentacije

- **📁 Promjene strukture mapa**:
  - `docs/ai-foundry/` preimenovana u `docs/microsoft-foundry/`
  - Sve unakrsne reference ažurirane su kako bi odražavale novu strukturu mapa
  - Navigacijske veze provjerene su u cijeloj dokumentaciji

- **📄 Preimenovanja datoteka**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Sve interne veze ažurirane su kako bi upućivale na novi naziv datoteke

#### Ažurirane datoteke
- **Dokumentacija poglavlja** (7 datoteka):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Ažurirane su 3 navigacijske veze
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Ažurirane su 4 reference na naziv proizvoda
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Već koristi Microsoft Foundry (iz prethodnih ažuriranja)
  - `docs/microsoft-foundry/production-ai-practices.md` - Ažurirane su 3 reference (pregled, povratne informacije zajednice, dokumentacija)
  - `docs/getting-started/azd-basics.md` - Ažurirane su 4 unakrsne referentne veze
  - `docs/getting-started/first-project.md` - Ažurirane su 2 navigacijske veze poglavlja
  - `docs/getting-started/installation.md` - Ažurirane su 2 veze na sljedeće poglavlje
  - `docs/troubleshooting/ai-troubleshooting.md` - Ažurirane su 3 reference (navigacija, zajednica na Discordu)
  - `docs/troubleshooting/common-issues.md` - Ažurirana je 1 navigacijska veza
  - `docs/troubleshooting/debugging.md` - Ažurirana je 1 navigacijska veza

- **Datoteke strukture tečaja** (2 datoteke):
  - `README.md` - Ažurirano je 17 referenci (pregled tečaja, naslovi poglavlja, odjeljak predložaka, uvidi zajednice)
  - `course-outline.md` - Ažurirano je 14 referenci (pregled, ciljevi učenja, resursi poglavlja)

#### Provjereno
- ✅ U dokumentaciji na engleskom jeziku više nema referenci na put mape „ai-foundry”
- ✅ U dokumentaciji na engleskom jeziku više nema referenci na naziv proizvoda „Microsoft Foundry”
- ✅ Sve navigacijske veze rade u novoj strukturi mapa
- ✅ Datoteke i mape uspješno su preimenovane
- ✅ Unakrsne reference između poglavlja provjerene su

#### Napomene
- **Opseg**: Promjene su primijenjene samo na dokumentaciju na engleskom jeziku u mapi `docs/` mapa
- **Prijevodi**: Mape prijevoda (`translations/`) nisu ažurirane u ovoj verziji
- **Radionica**: Materijali radionice (`workshop/`) nisu ažurirani u ovoj verziji
- **Primjeri**: Datoteke primjera možda još upućuju na zastarjele nazive (što će se obraditi u budućem ažuriranju)
- **Vanjske veze**: Vanjski URL-ovi i reference na GitHub repozitorij ostaju nepromijenjeni

#### Vodič za migraciju za suradnike
Ako imate lokalne grane ili dokumentaciju koja upućuje na staru strukturu:
1. Ažurirajte reference na mape: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Ažurirajte reference na datoteke: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Zamijenite naziv proizvoda: „Microsoft Foundry” → „Microsoft Foundry”
4. Provjerite funkcioniraju li sve interne veze dokumentacije

---

### [v3.4.0] - 2025-10-24

#### Poboljšanja pregleda i provjere infrastrukture
**Ova verzija uvodi sveobuhvatnu podršku za novu značajku pretpregleda u Azure Developer CLI-ju i poboljšava korisničko iskustvo radionice.**

#### Dodano
- **🧪 Dokumentacija značajke azd provision --preview**: Sveobuhvatna obrada nove mogućnosti pretpregleda infrastrukture
  - Referenca naredbe i primjeri upotrebe u sažetom vodiču
  - Detaljna integracija u vodiču za dodjelu resursa s primjerima upotrebe i prednostima
  - Integracija provjere prije implementacije radi sigurnije validacije
  - Ažuriranja vodiča za početak rada s praksama implementacije usmjerenima na sigurnost
- **🚧 Traka statusa radionice**: Profesionalna HTML traka s naznakom statusa razvoja radionice
  - Gradijentni dizajn s oznakama radova u tijeku za jasnu komunikaciju s korisnicima
  - Vremenska oznaka zadnjeg ažuriranja radi transparentnosti
  - Prilagodljiv dizajn za mobilne uređaje i sve ostale vrste uređaja

#### Poboljšano
- **Sigurnost infrastrukture**: Funkcionalnost pretpregleda integrirana je u cijelu dokumentaciju za implementaciju
- **Provjera prije implementacije**: Automatizirane skripte sada uključuju testiranje pretpregleda infrastrukture
- **Tijek rada razvojnog inženjera**: Ažurirani su nizovi naredbi kako bi uključivali pretpregled kao najbolju praksu
- **Iskustvo radionice**: Korisnicima su jasno postavljena očekivanja u pogledu statusa razvoja sadržaja

#### Promijenjeno
- **Najbolje prakse implementacije**: Tijek rada s pretpregledom kao prvim korakom sada je preporučeni pristup
- **Tijek dokumentacije**: Provjera infrastrukture premještena je ranije u proces učenja
- **Predstavljanje radionice**: Profesionalna komunikacija statusa s jasnim vremenskim okvirom razvoja

#### Poboljšano
- **Pristup usmjeren na sigurnost**: Promjene infrastrukture sada se mogu provjeriti prije implementacije
- **Timska suradnja**: Rezultati pretpregleda mogu se dijeliti radi pregleda i odobrenja
- **Svijest o troškovima**: Bolje razumijevanje troškova resursa prije dodjele resursa
- **Ublažavanje rizika**: Manje neuspjelih implementacija zahvaljujući prethodnoj provjeri

#### Tehnička implementacija
- **Integracija u više dokumenata**: Značajka pretpregleda dokumentirana je u 4 ključne datoteke
- **Obrasci naredbi**: Dosljedna sintaksa i primjeri u cijeloj dokumentaciji
- **Integracija najboljih praksi**: Pretpregled je uključen u tijekove rada i skripte za provjeru
- **Vizualne oznake**: Jasne oznake nove značajke radi lakšeg pronalaženja

#### Infrastruktura radionice
- **Komunikacija statusa**: Profesionalna HTML traka s gradijentnim stilom
- **Korisničko iskustvo**: Jasan status razvoja sprječava zabunu
- **Profesionalna prezentacija**: Održava vjerodostojnost repozitorija uz jasno postavljena očekivanja
- **Transparentnost vremenskog okvira**: Vremenska oznaka zadnjeg ažuriranja u listopadu 2025. radi odgovornosti

### [v3.3.0] - 2025-09-24

#### Poboljšani materijali radionice i interaktivno iskustvo učenja
**Ova verzija uvodi sveobuhvatne materijale radionice s interaktivnim vodičima u pregledniku i strukturiranim putovima učenja.**

#### Dodano
- **🎥 Interaktivni vodič za radionicu**: Iskustvo radionice u pregledniku s mogućnošću pretpregleda MkDocsa
- **📝 Strukturirane upute za radionicu**: Vođeni put učenja u 7 koraka, od otkrivanja do prilagodbe
  - 0-Uvod: Pregled radionice i postavljanje
  - 1-Odabir-AI-predloška: Otkrivanje i odabir predloška
  - 2-Provjera-AI-predloška: Postupci implementacije i provjere
  - 3-Razlaganje-AI-predloška: Razumijevanje arhitekture predloška
  - 4-Konfiguriranje-AI-predloška: Konfiguracija i prilagodba
  - 5-Prilagodba-AI-predloška: Napredne izmjene i iteracije
  - 6-Uklanjanje-infrastrukture: Čišćenje i upravljanje resursima
  - 7-Završetak: Sažetak i sljedeći koraci
- **🛠️ Alati radionice**: Konfiguracija MkDocsa s temom Material za poboljšano iskustvo učenja
- **🎯 Put praktičnog učenja**: Metodologija u 3 koraka (Otkrivanje → Implementacija → Prilagodba)
- **📱 Integracija s GitHub Codespacesom**: Jednostavno postavljanje razvojnog okruženja

#### Poboljšano
- **Laboratorij radionice o umjetnoj inteligenciji**: Prošireno sveobuhvatnim strukturiranim iskustvom učenja u trajanju od 2–3 sata
- **Dokumentacija radionice**: Profesionalna prezentacija s navigacijom i vizualnim pomagalima
- **Napredak u učenju**: Jasne upute korak po korak, od odabira predloška do implementacije u produkciju
- **Iskustvo razvojnog inženjera**: Integrirani alati za pojednostavljene tijekove rada razvoja

#### Poboljšano
- **Pristupačnost**: Sučelje u pregledniku s pretraživanjem, funkcijom kopiranja i promjenom teme
- **Učenje vlastitim tempom**: Fleksibilna struktura radionice prilagođena različitim brzinama učenja
- **Praktična primjena**: Scenariji implementacije AI predložaka iz stvarnog svijeta
- **Integracija zajednice**: Integracija s Discordom za podršku i suradnju tijekom radionice

#### Značajke radionice
- **Ugrađeno pretraživanje**: Brzo pronalaženje ključnih riječi i lekcija
- **Kopiranje blokova koda**: Mogućnost kopiranja svih primjera koda pokazivačem miša
- **Promjena teme**: Tamni/i svijetli način rada za različite preference
- **Vizualni sadržaji**: Snimke zaslona i dijagrami za bolje razumijevanje
- **Integracija pomoći**: Izravan pristup Discordu za podršku zajednice

### [v3.2.0] - 2025-09-17

#### Velika reorganizacija navigacije i sustav učenja po poglavljima
**Ova verzija uvodi sveobuhvatnu strukturu učenja po poglavljima, uz poboljšanu navigaciju kroz cijelo spremište.**

#### Dodano
- **📚 Sustav učenja po poglavljima**: Cijeli je tečaj reorganiziran u 8 progresivnih poglavlja za učenje
  - Poglavlje 1: Temelji i brzi početak (⭐ - 30–45 min)
  - Poglavlje 2: Razvoj s pristupom AI-first (⭐⭐ - 1–2 sata)
  - Poglavlje 3: Konfiguracija i autentifikacija (⭐⭐ - 45–60 min)
  - Poglavlje 4: Infrastruktura kao kod i implementacija (⭐⭐⭐ - 1–1,5 sati)
  - Poglavlje 5: Rješenja s više AI agenata (⭐⭐⭐⭐ - 2–3 sata)
  - Poglavlje 6: Provjera valjanosti i planiranje prije implementacije (⭐⭐ - 1 sat)
  - Poglavlje 7: Otklanjanje poteškoća i ispravljanje pogrešaka (⭐⭐ - 1–1,5 sati)
  - Poglavlje 8: Obrasci za produkciju i poduzeća (⭐⭐⭐⭐ - 2–3 sata)
- **📚 Sveobuhvatan navigacijski sustav**: Dosljedna navigacijska zaglavlja i podnožja u cijeloj dokumentaciji
- **🎯 Praćenje napretka**: Kontrolni popis za dovršetak tečaja i sustav provjere naučenog
- **🗺️ Smjernice za put učenja**: Jasne početne točke za različite razine iskustva i ciljeve
- **🔗 Navigacija s unakrsnim referencama**: Povezana poglavlja i preduvjeti jasno su povezani

#### Poboljšano
- **Struktura datoteke README**: Pretvorena je u strukturiranu platformu za učenje s organizacijom po poglavljima
- **Navigacija dokumentacijom**: Svaka stranica sada sadrži kontekst poglavlja i smjernice za napredovanje
- **Organizacija predložaka**: Primjeri i predlošci povezani su s odgovarajućim poglavljima za učenje
- **Integracija resursa**: Sažeci, česta pitanja i vodiči za učenje povezani su s relevantnim poglavljima
- **Integracija radionica**: Praktične vježbe povezane su s ciljevima učenja iz više poglavlja

#### Promijenjeno
- **Napredovanje u učenju**: Prijelaz s linearne dokumentacije na fleksibilno učenje po poglavljima
- **Mjesto konfiguracije**: Vodič za konfiguraciju premješten je u 3. poglavlje radi boljeg tijeka učenja
- **Integracija AI sadržaja**: Bolja integracija sadržaja specifičnog za AI kroz cijeli tijek učenja
- **Sadržaj za produkciju**: Napredni obrasci objedinjeni su u 8. poglavlju za polaznike iz poduzeća

#### Poboljšano
- **Korisničko iskustvo**: Jasne navigacijske mrvice i pokazatelji napretka kroz poglavlja
- **Pristupačnost**: Dosljedni navigacijski obrasci za lakše kretanje kroz tečaj
- **Profesionalno predstavljanje**: Struktura tečaja u stilu sveučilišnog programa, prikladna za akademsko i korporativno osposobljavanje
- **Učinkovitost učenja**: Poboljšana organizacija skraćuje vrijeme potrebno za pronalaženje relevantnog sadržaja

#### Tehnička implementacija
- **Navigacijska zaglavlja**: Ujednačena navigacija po poglavljima u više od 40 datoteka dokumentacije
- **Navigacija u podnožju**: Dosljedne smjernice za napredovanje i pokazatelji dovršetka poglavlja
- **Povezivanje poveznicama**: Sveobuhvatan sustav internih poveznica koji povezuje povezane koncepte
- **Mapiranje poglavlja**: Predlošci i primjeri jasno su povezani s ciljevima učenja

#### Poboljšanje vodiča za učenje
- **📚 Sveobuhvatni ciljevi učenja**: Vodič za učenje reorganiziran je kako bi bio usklađen sa sustavom od 8 poglavlja
- **🎯 Provjera znanja po poglavljima**: Svako poglavlje sadrži konkretne ciljeve učenja i praktične vježbe
- **📋 Praćenje napretka**: Tjedni raspored učenja s mjerljivim rezultatima i kontrolnim popisima za dovršetak
- **❓ Pitanja za provjeru znanja**: Pitanja za provjeru znanja za svako poglavlje, s profesionalnim ishodima
- **🛠️ Praktične vježbe**: Praktične aktivnosti sa stvarnim scenarijima implementacije i otklanjanja poteškoća
- **📊 Napredovanje vještina**: Jasan napredak od osnovnih koncepata do obrazaca za poduzeća, uz usmjerenost na razvoj karijere
- **🎓 Okvir za certifikaciju**: Ishodi profesionalnog razvoja i sustav priznanja zajednice
- **⏱️ Upravljanje vremenskim okvirom**: Strukturirani plan učenja od 10 tjedana s provjerom ključnih etapa

### [v3.1.0] - 2025-09-17

#### Poboljšana AI rješenja s više agenata
**Ova verzija poboljšava maloprodajno rješenje s više agenata jasnijim imenovanjem agenata i unaprijeđenom dokumentacijom.**

#### Promijenjeno
- **Terminologija za više agenata**: „Cora agent” zamijenjen je izrazom „Customer agent” u cijelom maloprodajnom rješenju s više agenata radi jasnijeg razumijevanja
- **Arhitektura agenata**: Sva dokumentacija, ARM predlošci i primjeri koda ažurirani su tako da dosljedno upotrebljavaju naziv „Customer agent”
- **Primjeri konfiguracije**: Modernizirani obrasci konfiguracije agenata s ažuriranim pravilima imenovanja
- **Dosljednost dokumentacije**: Osigurano je da se u svim referencama upotrebljavaju profesionalni, opisni nazivi agenata

#### Poboljšano
- **Paket ARM predložaka**: Ažuriran je retail-multiagent-arm-template s referencama na Customer agent
- **Arhitektonski dijagrami**: Osvježeni su Mermaid dijagrami s ažuriranim nazivima agenata
- **Primjeri koda**: Klase Python i primjeri implementacije sada upotrebljavaju naziv CustomerAgent
- **Varijable okruženja**: Ažurirane su sve skripte za implementaciju tako da upotrebljavaju CUSTOMER_AGENT_NAME pravila imenovanja

#### Poboljšano
- **Iskustvo razvojnih inženjera**: Jasnije uloge i odgovornosti agenata u dokumentaciji
- **Spremnost za produkciju**: Bolja usklađenost s pravilima imenovanja u poduzećima
- **Materijali za učenje**: Intuitivnije imenovanje agenata u obrazovne svrhe
- **Upotrebljivost predložaka**: Pojednostavljeno razumijevanje funkcija agenata i obrazaca implementacije

#### Tehničke pojedinosti
- Ažurirani Mermaid arhitektonski dijagrami s referencama na CustomerAgent
- Nazivi klasa CoraAgent u primjerima Python zamijenjeni su nazivom CustomerAgent
- Konfiguracije JSON ARM predloška izmijenjene su tako da upotrebljavaju vrstu agenta „customer”
- Varijable okruženja ažurirane su iz CORA_AGENT_* u CUSTOMER_AGENT_* obrasce
- Osvježene su sve naredbe za implementaciju i konfiguracije spremnika

### [v3.0.0] - 2025-09-12

#### Velike promjene – usmjerenost na AI razvojne inženjere i integracija s Microsoft Foundryjem
**Ova verzija pretvara spremište u sveobuhvatan obrazovni resurs usmjeren na AI, s integracijom Microsoft Foundryja.**

#### Dodano
- **🤖 Put učenja s pristupom AI-first**: Potpuna reorganizacija s prioritetom na AI razvojnim inženjerima
- **Vodič za integraciju s Microsoft Foundryjem**: Sveobuhvatna dokumentacija za povezivanje AZD-a s uslugama Microsoft Foundry
- **Obrasci implementacije AI modela**: Detaljan vodič za odabir modela, konfiguraciju i strategije implementacije u produkciju
- **Praktična radionica o AI-ju**: Praktična radionica u trajanju od 2–3 sata za pretvaranje AI aplikacija u rješenja koja se mogu implementirati s AZD-om
- **Najbolje prakse za AI u produkciji**: Obrasci spremni za poduzeća za skaliranje, praćenje i zaštitu AI radnih opterećenja
- **Vodič za otklanjanje poteškoća specifičnih za AI**: Sveobuhvatno otklanjanje poteškoća s modelima Microsoft Foundry, Cognitive Services i problemima implementacije AI-ja
- **Galerija AI predložaka**: Odabrana zbirka predložaka Microsoft Foundry s ocjenama složenosti
- **Materijali za radionicu**: Cjelovita struktura radionice s praktičnim vježbama i referentnim materijalima

#### Poboljšano
- **Struktura datoteke README**: Usmjerenost na AI razvojne inženjere uz podatke o interesu zajednice od 45 % s Discorda Microsoft Foundry
- **Putevi učenja**: Poseban put za AI razvojne inženjere, uz tradicionalne putove za studente i DevOps inženjere
- **Preporuke predložaka**: Istaknuti AI predlošci, uključujući azure-search-openai-demo, contoso-chat i openai-chat-app-quickstart
- **Integracija zajednice**: Poboljšana podrška zajednice na Discordu s kanalima i raspravama specifičnima za AI

#### Usmjerenost na sigurnost i produkciju
- **Obrasci upravljanih identiteta**: Konfiguracije autentifikacije i sigurnosti specifične za AI
- **Optimizacija troškova**: Praćenje upotrebe tokena i kontrola proračuna za AI radna opterećenja
- **Implementacija u više regija**: Strategije za globalnu implementaciju AI aplikacija
- **Praćenje performansi**: Metrike specifične za AI i integracija s Application Insightsom

#### Kvaliteta dokumentacije
- **Linearna struktura tečaja**: Logičan napredak od početničkih do naprednih obrazaca implementacije AI-ja
- **Provjerene URL adrese**: Sve poveznice na vanjska spremišta provjerene su i dostupne
- **Cjelovita referenca**: Sve poveznice na internu dokumentaciju provjerene su i funkcionalne
- **Spremno za produkciju**: Obrasci implementacije za poduzeća sa stvarnim primjerima

### [v2.0.0] - 2025-09-09

#### Velike promjene – reorganizacija spremišta i profesionalno unaprjeđenje
**Ova verzija donosi znatnu preinaku strukture spremišta i načina predstavljanja sadržaja.**

#### Dodano
- **Strukturirani okvir za učenje**: Sve stranice dokumentacije sada sadrže odjeljke Uvod, Ciljevi učenja i Ishodi učenja
- **Navigacijski sustav**: Dodane su poveznice na prethodnu/i sljedeću lekciju u cijeloj dokumentaciji radi usmjerenog napredovanja kroz učenje
- **Vodič za učenje**: Sveobuhvatan study-guide.md s ciljevima učenja, praktičnim vježbama i materijalima za provjeru znanja
- **Profesionalno predstavljanje**: Uklonjene su sve ikone emojija radi bolje pristupačnosti i profesionalnijeg izgleda
- **Poboljšana struktura sadržaja**: Poboljšana organizacija i tijek nastavnih materijala

#### Promijenjeno
- **Format dokumentacije**: Sva je dokumentacija ujednačena dosljednom strukturom usmjerenom na učenje
- **Tijek navigacije**: Uveden je logičan slijed kroz sve nastavne materijale
- **Predstavljanje sadržaja**: Dekorativni elementi uklonjeni su i zamijenjeni jasnim, profesionalnim oblikovanjem
- **Struktura poveznica**: Sve interne poveznice ažurirane su kako bi podržale novi navigacijski sustav

#### Poboljšano
- **Pristupačnost**: Uklonjene su ovisnosti o emojijima radi bolje kompatibilnosti s čitačima zaslona
- **Profesionalni izgled**: Čisto oblikovanje u akademskom stilu, prikladno za učenje u poduzećima
- **Iskustvo učenja**: Strukturirani pristup s jasnim ciljevima i ishodima za svaku lekciju
- **Organizacija sadržaja**: Bolji logički tijek i povezanost srodnih tema

### [v1.0.0] - 2025-09-09

#### Početno izdanje – sveobuhvatno spremište za učenje AZD-a

#### Dodano
- **Osnovna struktura dokumentacije**
  - Cjelovit niz vodiča za početak rada
  - Sveobuhvatna dokumentacija o implementaciji i dodjeli resursa
  - Detaljni resursi za otklanjanje poteškoća i vodiči za ispravljanje pogrešaka
  - Alati i postupci za provjeru valjanosti prije implementacije

- **Modul za početak rada**
  - Osnove AZD-a: ključni koncepti i terminologija
  - Vodič za instalaciju: upute za postavljanje specifične za platformu
  - Vodič za konfiguraciju: postavljanje okruženja i autentifikacija
  - Vodič za prvi projekt: praktično učenje korak po korak

- **Modul za implementaciju i dodjelu resursa**
  - Vodič za implementaciju: cjelovita dokumentacija tijeka rada
  - Vodič za dodjelu resursa: infrastruktura kao kod uz Bicep
  - Najbolje prakse za implementacije u produkciju
  - Obrasci arhitekture s više usluga

- **Modul za provjeru valjanosti prije implementacije**
  - Planiranje kapaciteta: provjera dostupnosti resursa Azurea
  - Odabir SKU-a: sveobuhvatne smjernice za razine usluga
  - Provjere prije implementacije: automatizirane skripte za provjeru valjanosti (PowerShell i Bash)
  - Alati za procjenu troškova i planiranje proračuna

- **Modul za otklanjanje poteškoća**
  - Česti problemi: često nailaženi problemi i rješenja
  - Vodič za ispravljanje pogrešaka: sustavne metode otklanjanja poteškoća
  - Napredne dijagnostičke tehnike i alati
  - Praćenje i optimizacija performansi

- **Resursi i reference**
  - Sažetak naredbi: brzi pregled osnovnih naredbi
  - Pojmovnik: sveobuhvatne definicije terminologije i akronima
  - Česta pitanja: detaljni odgovori na uobičajena pitanja
  - Poveznice na vanjske resurse i veze sa zajednicom

- **Primjeri i predlošci**
  - Primjer jednostavne web-aplikacije
  - Predložak za implementaciju statičke web-stranice
  - Konfiguracija aplikacije u spremniku
  - Obrasci integracije baza podataka
  - Primjeri arhitekture mikrousluga
  - Implementacije funkcija bez poslužitelja

#### Značajke
- **Podrška za više platformi**: Vodiči za instalaciju i konfiguraciju za Windows, macOS i Linux
- **Više razina znanja**: Sadržaj namijenjen svima, od studenata do profesionalnih razvojnih inženjera
- **Praktična usmjerenost**: Praktični primjeri i scenariji iz stvarnog svijeta
- **Sveobuhvatna pokrivenost**: Od osnovnih koncepata do naprednih obrazaca za poduzeća
- **Pristup koji sigurnost stavlja na prvo mjesto**: Najbolje sigurnosne prakse integrirane su u cijeli sadržaj
- **Optimizacija troškova**: Smjernice za isplative implementacije i upravljanje resursima

#### Kvaliteta dokumentacije
- **Detaljni primjeri koda**: Praktični, testirani primjeri koda
- **Upute korak po korak**: Jasne, primjenjive smjernice
- **Sveobuhvatno rukovanje pogreškama**: Otklanjanje poteškoća s uobičajenim problemima
- **Integracija najboljih praksi**: Industrijski standardi i preporuke
- **Kompatibilnost verzija**: Ažurirano najnovijim uslugama Azurea i značajkama azd-a

## Planirana buduća poboljšanja

### Verzija 3.1.0 (Planirano)
#### Proširenje AI platforme
- **Podrška za više modela**: Obrasci integracije za Hugging Face, Azure Machine Learning i prilagođene modele
- **Okviri AI agenata**: Predlošci za implementacije LangChain, Semantic Kernel i AutoGen
- **Napredni obrasci RAG-a**: Mogućnosti vektorskih baza podataka osim Azure AI Searcha (Pinecone, Weaviate itd.)
- **Promatranje AI sustava**: Poboljšano praćenje performansi modela, upotrebe tokena i kvalitete odgovora

#### Iskustvo razvojnih inženjera
- **Proširenje za VS Code**: Integrirano razvojno okruženje AZD + Microsoft Foundry
- **Integracija s GitHub Copilotom**: Generiranje predložaka AZD-a uz pomoć AI-ja
- **Interaktivni vodiči**: Praktične vježbe kodiranja s automatiziranom provjerom valjanosti za AI scenarije
- **Video sadržaj**: Dopunski video vodiči za vizualne polaznike, usmjereni na implementacije AI-ja

### Verzija 4.0.0 (Planirano)
#### Obrasci AI-ja za poduzeća
- **Okvir upravljanja**: Upravljanje AI modelima, usklađenost i revizijski tragovi
- **AI s više korisnika**: Obrasci za posluživanje više korisnika uz izolirane AI usluge
- **Implementacija rubnog AI-ja**: Integracija s Azure IoT Edgeom i instancama spremnika
- **AI u hibridnom oblaku**: Obrasci implementacije AI radnih opterećenja u više oblaka i hibridnom oblaku

#### Napredne značajke
- **Automatizacija AI cjevovoda**: Integracija MLOps-a s cjevovodima Azure Machine Learninga
- **Napredna sigurnost**: Obrasci nultog povjerenja, privatne krajnje točke i napredna zaštita od prijetnji
- **Optimizacija performansi**: Napredne strategije ugađanja i skaliranja za AI aplikacije s velikom propusnošću
- **Globalna distribucija**: Obrasci isporuke sadržaja i rubnog predmemoriranja za AI aplikacije

### Verzija 3.0.0 (Planirano) - Zamijenjeno trenutačnim izdanjem
#### Predloženi dodaci – sada implementirani u v3.0.0
- ✅ **Sadržaj usmjeren na AI**: Sveobuhvatna integracija Microsoft Foundryja (Dovršeno)
- ✅ **Interaktivni vodiči**: Praktična radionica o AI-ju (Dovršeno)
- ✅ **Modul napredne sigurnosti**: Sigurnosni obrasci specifični za AI (Dovršeno)
- ✅ **Optimizacija performansi**: Strategije podešavanja AI radnih opterećenja (Dovršeno)

### Verzija 2.1.0 (Planirano) - Djelomično implementirano u v3.0.0
#### Manja poboljšanja – neka su dovršena u aktualnom izdanju
- ✅ **Dodatni primjeri**: Scenariji implementacije usmjereni na AI (Dovršeno)
- ✅ **Proširena često postavljana pitanja**: Pitanja i rješavanje problema specifični za AI (Dovršeno)
- **Integracija alata**: Poboljšani vodiči za integraciju s IDE-ovima i uređivačima
- ✅ **Proširenje nadzora**: Obrasci nadzora i upozoravanja specifični za AI (Dovršeno)

#### Još planirano za buduće izdanje
- **Dokumentacija prilagođena mobilnim uređajima**: Responzivni dizajn za učenje na mobilnim uređajima
- **Izvanmrežni pristup**: Paketi dokumentacije za preuzimanje
- **Poboljšana integracija s IDE-ovima**: Proširenje za VS Code za tijekove rada AZD-a i AI-ja
- **Nadzorna ploča zajednice**: Metrike zajednice i praćenje doprinosa u stvarnom vremenu

## Doprinos zapisniku promjena

### Prijavljivanje promjena
Kada dajete doprinos ovom repozitoriju, provjerite sadrže li unosi u zapisniku promjena:

1. **Broj verzije**: U skladu sa semantičkim verzioniranjem (major.minor.patch)
2. **Datum**: Datum izdanja ili ažuriranja u formatu YYYY-MM-DD
3. **Kategorija**: Dodano, Promijenjeno, Zastarjelo, Uklonjeno, Ispravljeno, Sigurnost
4. **Jasan opis**: Sažet opis promjene
5. **Procjena utjecaja**: Kako promjene utječu na postojeće korisnike

### Kategorije promjena

#### Dodano
- Nove značajke, odjeljci dokumentacije ili mogućnosti
- Novi primjeri, predlošci ili obrazovni resursi
- Dodatni alati, skripte ili uslužni programi

#### Promijenjeno
- Izmjene postojeće funkcionalnosti ili dokumentacije
- Ažuriranja za poboljšanje jasnoće ili točnosti
- Restrukturiranje sadržaja ili organizacije

#### Zastarjelo
- Značajke ili pristupi koji se postupno ukidaju
- Odjeljci dokumentacije predviđeni za uklanjanje
- Metode za koje postoje bolje alternative

#### Uklonjeno
- Značajke, dokumentacija ili primjeri koji više nisu relevantni
- Zastarjele informacije ili zastarjeli pristupi
- Suvišan ili objedinjeni sadržaj

#### Ispravljeno
- Ispravci pogrešaka u dokumentaciji ili kodu
- Rješavanje prijavljenih poteškoća ili problema
- Poboljšanja točnosti ili funkcionalnosti

#### Sigurnost
- Sigurnosna poboljšanja ili ispravci
- Ažuriranja najboljih sigurnosnih praksi
- Rješavanje sigurnosnih ranjivosti

### Smjernice za semantičko verzioniranje

#### Glavna verzija (X.0.0)
- Promjene koje prekidaju kompatibilnost i zahtijevaju djelovanje korisnika
- Značajno restrukturiranje sadržaja ili organizacije
- Promjene koje mijenjaju temeljni pristup ili metodologiju

#### Manja verzija (X.Y.0)
- Nove značajke ili dodani sadržaj
- Poboljšanja koja zadržavaju kompatibilnost sa starijim verzijama
- Dodatni primjeri, alati ili resursi

#### Verzija zakrpe (X.Y.Z)
- Ispravci pogrešaka i korekcije
- Manja poboljšanja postojećeg sadržaja
- Pojašnjenja i manja poboljšanja

## Povratne informacije i prijedlozi zajednice

Aktivno potičemo povratne informacije zajednice kako bismo poboljšali ovaj obrazovni resurs:

### Kako poslati povratne informacije
- **GitHub Issues**: Prijavite probleme ili predložite poboljšanja (Dobrodošle su prijave problema specifičnih za AI)
- **Rasprave na Discordu**: Podijelite ideje i sudjelujte u zajednici Microsoft Foundry
- **Zahtjevi za povlačenje**: Izravno doprinesite poboljšanju sadržaja, posebice AI predložaka i vodiča
- **Discord Microsoft Foundryja**: Sudjelujte na kanalu #Azure za rasprave o AZD-u i AI-ju
- **Forumi zajednice**: Sudjelujte u širim raspravama Azureovih razvojnih programera

### Kategorije povratnih informacija
- **Točnost AI sadržaja**: Ispravci informacija o integraciji i implementaciji AI usluga
- **Iskustvo učenja**: Prijedlozi za poboljšanje tijeka učenja za razvojne programere AI-ja
- **Nedostajući AI sadržaj**: Zahtjevi za dodatne AI predloške, obrasce ili primjere
- **Pristupačnost**: Poboljšanja za različite potrebe učenja
- **Integracija AI alata**: Prijedlozi za bolju integraciju s tijekovima rada za razvoj AI-ja
- **Obrasci za AI u produkciji**: Zahtjevi za obrasce implementacije AI-ja u poduzećima

### Obveza odgovaranja
- **Odgovor na prijave problema**: U roku od 48 sati za prijavljene probleme
- **Zahtjevi za značajke**: Procjena u roku od jednog tjedna
- **Doprinosi zajednice**: Pregled u roku od jednog tjedna
- **Sigurnosni problemi**: Najviši prioritet uz ubrzani odgovor

## Raspored održavanja

### Redovita ažuriranja
- **Mjesečni pregledi**: Provjera točnosti sadržaja i valjanosti poveznica
- **Tromjesečna ažuriranja**: Glavna dodavanja i poboljšanja sadržaja
- **Polugodišnji pregledi**: Sveobuhvatno restrukturiranje i poboljšanja
- **Godišnja izdanja**: Ažuriranja glavne verzije sa značajnim poboljšanjima

### Nadzor i osiguranje kvalitete
- **Automatizirano testiranje**: Redovita provjera primjera koda i poveznica
- **Uključivanje povratnih informacija zajednice**: Redovito uvrštavanje prijedloga korisnika
- **Ažuriranja tehnologije**: Usklađenost s najnovijim Azureovim uslugama i izdanjima azd-a
- **Revizije pristupačnosti**: Redovita provjera načela uključivog dizajna

## Pravila podrške za verzije

### Podrška za aktualnu verziju
- **Najnovija glavna verzija**: Potpuna podrška uz redovita ažuriranja
- **Prethodna glavna verzija**: Sigurnosna ažuriranja i ključni ispravci tijekom 12 mjeseci
- **Naslijeđene verzije**: Samo podrška zajednice, bez službenih ažuriranja

### Smjernice za migraciju
Prilikom izdanja glavnih verzija pružamo:
- **Vodiči za migraciju**: Detaljne upute za prijelaz
- **Napomene o kompatibilnosti**: Pojedinosti o promjenama koje prekidaju kompatibilnost
- **Podrška za alate**: Skripte ili uslužni programi za pomoć pri migraciji
- **Podrška zajednice**: Namjenski forumi za pitanja o migraciji

---

**Navigacija**
- **Prethodna lekcija**: [Vodič za učenje](resources/study-guide.md)
- **Sljedeća lekcija**: Povratak na [Glavni README](README.md)

**Budite u tijeku**: Pratite ovaj repozitorij da biste primali obavijesti o novim izdanjima i važnim ažuriranjima obrazovnih materijala.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->