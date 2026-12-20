# Dnevnik sprememb – AZD za začetnike

## Uvod

V tem dnevniku sprememb so zabeležene vse pomembne spremembe, posodobitve in izboljšave repozitorija AZD za začetnike. Upoštevamo načela semantičnega različičenja in vodimo ta dnevnik, da uporabniki lažje razumejo, kaj se je spremenilo med različicami.

## Cilji učenja

S pregledom tega dnevnika sprememb boste lahko:
- spremljali nove funkcije in dodano vsebino
- razumeli izboljšave obstoječe dokumentacije
- spremljali popravke napak in popravke za zagotavljanje točnosti
- skozi čas spremljali razvoj učnih gradiv

## Učni izidi

Po pregledu zapisov v dnevniku sprememb boste lahko:
- prepoznali novo vsebino in vire za učenje
- razumeli, kateri razdelki so bili posodobljeni ali izboljšani
- načrtovali svojo učno pot na podlagi najnovejših gradiv
- prispevali povratne informacije in predloge za prihodnje izboljšave

## Zgodovina različic

### [Unreleased] - 2026-12-10

#### Posodobitev vzorcev in preverjanje
- Zabeležili smo azd **1.40.2**, trenutne lokalne odvisnosti aplikacij ter razliko med trenutno osnovno izdajo in minimalno različico svežnja Foundry.
- Posodobili smo štiri lokalne aplikacije in preverili njihovo dokumentirano delovanje, podprto z Azure: CRUD v Flasku, zahteve izdelkov prek prehoda/in korelirano telemetrijo, obstojnost v SQL s pravilno upravljano identiteto ter klepet brez gesel z zgodovino pogovorov.
- Popravili smo različico maloprodajnega modela/in privzete vrednosti SKU ter dodali sintetični preverjevalnik sklepanja na podlagi Entra z zaščitami za dokončan odgovor, točen odgovor, obliko vdelav, preusmeritve in zasebne napake. Enajst regresijskih preizkusov za maloprodajo se v CI dokumentacije izvaja brez poverilnic Azure./Izdelali smo celotno sliko funkcij razvojnega vsebnika Bookworm ter odpravili težave s funkcijo Docker, neobvezno namestitvijo paketov Node in pakiranjem Azure CLI.
- Pripeli smo deset zunanjih repozitorijev in dokumentirali rezultate vseh 20 komponent: štiri slike, dve prevedbi C
- API in pet preverjanj gradnje modulov Java# preizkusov je bilo uspešno opravljenih; devet enot je še vedno blokiranih./Dokumentacija in učna pot

#### Povezali smo
- zapis preverjanja vzorca [z vstopnih točk tečaja in poglavij ter ločili preglede zgodovinskih poglavij od na novo izvedenih preverjanj vzorcev.](examples/VALIDATION.md) Posodobili smo
- študijski vodnik [in hitre uvode za začetnike, ki zdaj uporabljajo vzdrževani vzorec Flask namesto arhiviranih predlog opravil.](resources/study-guide.md) Razlikovali smo med lokalnimi aplikacijami, ki jih je mogoče zagnati, maloprodajnimi nadomestnimi rešitvami, gradnjami zunanjih virov, sklepanjem modelov in delom za pripravljenost na produkcijo.
- Dokumentirali smo pet ločenih načrtov zunanje uvedbe, izključno sintetične vhodne podatke, preverjanje pristnosti brez gesel in izrecno odgovornost za čiščenje.
- Omejitve in zasebnost

#### Popolna uvedba maloprodajne rešitve v več regijah je še vedno blokirana zaradi zmogljivosti storitve in omejitve pri zagotavljanju virov na strani storitve. Uspešno sklepanje vdelav inventarja
- ne potrjuje, da celotna maloprodajna aplikacija deluje./Privzeto dejanje po ustvarjanju razvojnega vsebnika je naletelo na napake TLS pri javnem PyPI; izrecna pot prek zrcalnega strežnika s preverjenim potrdilom je delovala. Izvajalno okolje Docker-in-Docker z razširjenimi pravicami in interaktivni zagon v Codespaces nista bila preizkušena.
- Preverjanja zunanjih gradenj so uporabila čisto javno izvorno kodo, nadomestni javni načini prenosa paketov pa so bili izrecno označeni; niso bile uporabljene uvedbe v zunanje oblake, zasebni podatki, shranjeni ključi API ali gesla.
- Javni zapisi ne vsebujejo zasebnih identifikatorjev računov
- in virov, vrednosti končnih točk, izpisov okolja, žetonov, izhodov modelov ali vektorjev. Arhivirana sklicevanja in starejši zapisi v dnevniku sprememb so zgodovinski, ne pa trenutna priporočila za uvedbo./Ločeno odobreno čiščenje maloprodajnih virov je zaključeno, njihova odsotnost iz skupine virov pa je bila izrecno preverjena. Namenska skupina Foundry za klepet je še vedno prisotna in ohranjena; prvotne začasne skupine in neuporabljena nadomestna skupina ne obstajajo več. Brisanje ni bilo znova poslano, prav tako ni bilo izvedeno brisanje nepovezanih virov ali trajno brisanje mehko izbrisanih virov.
- Razširitev Microsoft Foundry 1.0 je zdaj splošno razpoložljiva

### [v3.25.0] - 2026-11-09

#### Sveženj

1.0 je `microsoft.foundry` na voljo in splošno razpoložljiv **kot je bilo napovedano**, 5. novembra 2026 [. Tečaj zdaj obravnava izdani potek dela GA, ne prihajajoče izdaje. Začnite z AZD](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)1.37.0 ali novejšo različico **in** Na voljo v tej posodobitvi tečaja `azd ext install microsoft.foundry`.

#### Angleška navodila uporabljajo sveženj GA kot privzeto pot namestitve in pojasnjujejo njegovih sedem neodvisno različičenih osnovnih razširitev.
- Vodič za gostovane agente
- obravnava vzorec API Responses iz ogrodja Python Agent Framework, trenutno različico uv, Python 3.13 ali novejši, izbiro novega ali obstoječega projekta, ponovno uporabo modela in pregled [Potek dela od lokalnega okolja do oblaka zajema preizkušanje z orodjem Agent Inspector, stroške klicev modela, podprtih z Azure, gradnje oddaljene kode, klicanje uvedene rešitve, sledenje v oblaku, predogled uvedbe, dnevnike in diagnostiko.](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Ločena navodila za vrednotenje zajemajo ustvarjanje in pregled naborov podatkov/rubrik, konfiguriranje poimenovanega vrednotenja, registracijo sredstev in pregled rezultatov. Starejša navodila za optimizacijo vrednotenja `azure.yaml`.
- ostajajo zgodovina selitve, ne pa izhodišče za trenutno izdajo.
- Navodila za Foundry CI/CD vključujejo namestitev razširitve v izvajalniku, uvedbo s preverjeno pristnostjo, dostop do sredstev vrednotenja in izrecno merilo kakovosti./Navodila za čiščenje razlikujejo med novo ustvarjenimi in ponovno uporabljenimi projekti Foundry. Delavnica vsebuje povezavo do ločene vaje GA, ne da bi nadomestila preizkuse, specifične za vzorec.
- Krmarjenje po tečaju, učni cilji, predpogoji za nastavitev, plonk listek, pogosta vprašanja in študijski vodnik odražajo potek dela GA. Ustvarjeni prevodi niso ročno urejeni./Obseg pregleda/Na podlagi napovedi GA, povezane dokumentacije Microsoft Learn in konfiguracije vzorca iz izvornega projekta. Živo zagotavljanje virov v Azure, uvedba, klicanje modela ali vrednotenje niso bili izvedeni.
- Splošna razpoložljivost svežnja ne pomeni splošne razpoložljivosti vseh neobveznih funkcij, neodvisnih razširitev ali SDK-jev, prav tako ne potrjuje, da so primeri primerni za produkcijo.
- Popravljeno

#### Popravili smo krmarjenje po angleškem tečaju, poti do premaknjenih strani, manjkajoča sidra in zastarele zunanje sklice, vključno s povezavo iz 2. poglavja do vodnika za produkcijsko umetno inteligenco.
- Pregledali smo aktualna navodila glede na objavljene različice AZD 1.37.2, agents 1.0.0-beta.23 in evaluations 1.0.0-beta.2. Dokumentirali smo ločeno
- selitev poteka dela in konfiguracije optimizacije.

### [v3.24.0]- 2026-11-04

#### Popravili smo nepodprte zastavice CLI, meje preverjanja pristnosti, navodila glede skrivnosti v okolju v nešifriranem besedilu
- posodobitve infrastrukture, konfiguracijo modelov in primere destruktivnega obnavljanja.
- Delavnico smo osvežili glede na trenutni vzorec AI Agents, vključno z dejanskimi kavlji, konfiguracijskimi vhodi, preizkusi vrednotenja, vstopnimi točkami za red-team preverjanje in opazljivostjo. `azd ai eval` Popravili smo trditve o izvedbi primerov ter odpravili povezane težave s konfiguracijo aplikacij
- infrastrukture. Gradivo o maloprodajni arhitekturi je izrecno ločeno od popolne delujoče aplikacije./Obnovili smo jezikovno matriko CodeQL, za razvojni vsebnik izbrali podprti Node.js 24 in poskrbeli, da preverjevalniki nastavitev poročajo o neuspešnih ukazih za preverjanje različice.
- Dodali smo
- preverjevalnik povezav brez povezave, ki deluje samo v angleščini, regresijske preizkuse in potek dela dokumentacije, ki delavnico zgradi tudi v strogem načinu. Ustvarjeni prevodi in prevedene slike so izključeni./Obseg preverjanja/Preverjanja izvorne kode, sintakse, konfiguracije, lokalnega delovanja in omrežnih povezav ne potrjujejo, da je mogoče rešitev dejansko uvesti v Azure, niti ne preverjajo kvot, RBAC, razpoložljivosti modelov v regijah, obračunavanja, skladnosti z varnostnimi predpisi ali pripravljenosti za produkcijo.
- Spodnji starejši zapisi so zgodovinski, ne pa trenutna navodila za ukaze ali izdaje.

#### Osvežitev AZD 1.27.1: posodobitev veljavnosti različic
- V tej različici je tečaj znova preverjen glede na/najnovejšo stabilno izdajo iz julija 2026

#### in trenutno predogledno razširitev za agente UI
- , tako da so vse oznake »preverjeno glede na« posodobljene po izdajah 1.26.0, 1.27.0 in 1.27.1
- Spremembe

### [v3.23.0] - 2026-07-13

#### Posodobljeno izhodišče preverjanja
**iz `azd` `1.27.1` (junija 2026) na `azure.ai.agents` `1.0.0-beta.5`julij 2026.**

#### v korenskem README, README-jih vseh poglavij, lekciji o razvojnem vsebniku v 1. poglavju
- **✅ vključno s primeri pripetih različic** , lekciji o predlogah po meri v 4. poglavju, lekciji o več agentih v 5. poglavju in dokumentaciji delavnice `azd 1.25.6` (Posodobljeno izhodišče za 2. poglavje) iz `azd 1.27.1` (marca 2026) na (v), datumi opomb o preverjanju pa so posodobljeni na 2026-07-13
- **🤖 Razširitev AI agent je posodobljena** z `azd 1.23.12` (na trenutno) različico v README-ju 2. poglavja in `azd 1.27.1` Izhodni primer preverjanja delavnice `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`je posodobljen na `microsoft-foundry-integration.md`Posodobljeni zapisi o pomembnih izdajah azd
- **🧩 Podpora za Go za Azure Functions v načinu Flex Consumption,** filtri naročnin za posamezne najemnike, samostojni svežnji razširitev `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` in `1.0.0-beta.5` Modeliranje projektov Azure AI Foundry `agents.md`
- **🧪 ter agentov neposredno v** (`azd version` inicializaciji brez Bicepa) in brez Terraforma `1.27.1`

#### , podpora za uvedbo vsebnikov v App Service (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** , neposredno `azd config sub-filter` za ukaze (`azd x pack --bundle`)in `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** zastavica za/, zastareli modeli so privzeto izključeni iz pozivov za kvote, dodanih pa je tudi več popravkov napak `azure.yaml` (Posodobljene datoteke/Dopolnitev vrzeli za začetnike)2: Ustvarjanje predlog, razvojni vsebniki, Pulumi, Azure DevOps, glavni računi storitve in drugo (`host: appservice` + `language: docker`)Ta različica odpravlja preostale vrzeli na srednji ravni, ki jih je razkrila analiza azd-coverage: kako ustvariti in objaviti lastno predlogo, ponovljiva okolja razvojnih vsebnikov `-s/--source` in okolja Codespaces, ponudnik infrastrukture Pulumi, vodič za CI `azd extension` CD v Azure DevOps, preverjanje pristnosti z glavnim računom storitve, navodila za izbiro gostitelja `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` AKS `azd extension install`in Spring Apps/pojasnila, obravnavanje napak v kavljih ter prakse za okolja ekip

#### in skupna okolja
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

#### Dodano #Nova lekcija v 4. poglavju
**— ustvarjanje lastne predloge azd: zahtevana struktura/, polje/, parametriziranje infrastrukture z žetonom vira (in oznako/, lokalno preizkušanje z), `azd restore`/`azd package` , objava v GitHubu in pošiljanje v galerijo Awesome AZD/Nova lekcija v 1. poglavju.**

#### — ponovljiva okolja azd z razvojnimi vsebniki in GitHub Codespaces: minimalni
- **🧱 z uradno funkcijo** `docs/chapter-04-infrastructure/custom-templates.md` , jezikovno specifične funkcije, (`azure.yaml`, `infra/`, `src/`)za gostitelje vsebnikov in `metadata.template` za oddaljeno prijavo `uniqueString()` Razdelek Pulumi z azd `azd-env-name` v `azd init --template <local-path>`, postavitev map Pulumi, preslikava skladov v okolja azd, zahtevani izhodi
- **📦 , označevanje in enak** `docs/chapter-01-foundation/dev-containers.md` potek dela `.devcontainer/devcontainer.json` Navodila za izbiro gostitelja `ghcr.io/azure/azure-dev/azd` v `docker-in-docker` — primerjava, primerna za začetnike, med `azd auth login --use-device-code` in
- **🧩 ter** , z navodili, kdaj izbrati AKS ali Azure Spring Apps `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`️ Vodič za CI/CD v Azure DevOps `azd up` / `azd down` v
- **🎯 , povezava storitve z združevanjem identitet delovne obremenitve** OIDC `docs/chapter-04-infrastructure/provisioning.md` , ustvarjeni `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`in nastavitev skupine spremenljivk `springapp`Glavni računi storitve
- **🛠Vzorec 4/je dodan v** , neinteraktivni `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`s skrivnostjo odjemalca ali združenimi (poverilnicami OIDC, kdaj jih uporabiti in kako varno shranjevati poverilnice)Podrazdelek o obravnavanju napak v kavlju `azure-dev.yml`v
- **🔑 — izhodne kode in (, ločeno preizkušanje kavljev z)** , lupine, specifične za operacijski sistem, in `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`Okolja ekip `azd auth login` in skupna okolja/razdelek v
- **🪝 — kaj je shranjeno v** , kaj dodati v gitignore, okolja za posamezne razvijalce, `docs/chapter-04-infrastructure/deployment-guide.md` in zagotavljanje vrednosti okolja v CI `set -e`, `continueOnError`CD `azd hooks run`. `--debug`
- **👥 Navodila za izbiro gostitelja / v** — primerjava, primerna za začetnike, med `docs/chapter-03-configuration/configuration.md` in `.azure/`ter `azd env list`/`select`, z navodili, kdaj izbrati AKS ali Azure Spring Apps/.
- **🧰 `azd restore` in razširjena `azd package`** pojasnila v `resources/cheat-sheet.md` — obnovitev odvisnosti in izdelava artefakta, primernega za uvedbo, brez uvedbe

#### Spremenjeno
- **🧭 Tabela lekcij 4. poglavja** posodobljena tako, da vključuje novo lekcijo »Izdelava lastne predloge« (Lekcija 3)
- **🧭 Tabela lekcij 1. poglavja** posodobljena tako, da vključuje novo lekcijo »Razvojni vsebniki in Codespaces« (Lekcija 5); navigacijske noge so povezane med `bring-your-own-app.md` in `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Dopolnitev vrzeli za začetnike: praktična lekcija o večagentnih sistemih, »Uporabite svojo aplikacijo«, Terraform in vodič po CI/CD
**Ta različica odpravlja največje vrzeli v celovitem vodniku za začetnike z dodajanjem dveh novih praktičnih lekcij (praktičen vodič za uvedbo večagentnega sistema in dodajanje azd obstoječi aplikaciji), uvod v hooks za začetnike, razdelek o Terraformu z azd, podroben vodič po cevovodu GitHub Actions, razlago novih razširitev v predogledu in izrecni kontrolni seznam za preverjanje uvedbe.**

#### Dodano
- **🤝 Nova lekcija v 5. poglavju** `docs/chapter-05-multi-agent/multi-agent-basics.md` — povsem praktičen vodič za uvedbo sistema z dvema agentoma (orkestrator + specializirani agenti) z uporabo prave predloge (`contoso-creative-writer`), ki obravnava, kdaj uporabiti več agentov, `azd up` potek dela, razumevanje uvedenih virov, sledenje med agenti, prilagajanje in čiščenje
- **📦 Nova lekcija v 1. poglavju** `docs/chapter-01-foundation/bring-your-own-app.md` — kako obstoječemu projektu dodati azd z možnostjo `azd init` (»uporabi kodo v trenutnem imeniku«), razumevanje `azure.yaml` in `infra/`, `azd infra generate`, zaznavanje gostitelja ter uvedbo z `azd up`
- **🌐 Terraform z azd** je dodan v `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguracijo, `.tf` razporeditev map, obvezne `AZURE_*` izhode in `azd-env-name` označevanje ter enak `azd up` / `azd down` potek dela (odpravlja vrzel, pri kateri je bila podpora za Terraform navedena, vendar je bil prikazan samo Bicep)
- **⚙️ Vodič po GitHub Actions po korakih** v `docs/chapter-08-production/production-ai-practices.md` — od repozitorija GitHub do samodejnih uvedb: `azd pipeline config`, združene poverilnice OIDC (brez shranjenih skrivnosti), ustvarjeni `azure-dev.yml`ter navodila za skrivnosti in spremenljivke
- **🪝 Uvod za začetnike »Ste novi pri hooks?«** v `docs/chapter-04-infrastructure/deployment-guide.md` — kaj je hook, tabela stopenj hooks, prvi preprost hook in ročno izvajanje hooks z `azd hooks run`
- **✅ "Kontrolni seznam »Preverite uvedbo«** dodan v 5. korak v `docs/chapter-01-foundation/first-project.md` — preizkus delovanja, preverjanje končne točke za zdravje in izrecna merila uspeha
- **🧩 Razlaga novih razširitev v predogledu** `azure.ai.skills` in `azure.ai.connections` (kaj so ter kdaj jih uporabiti) v `docs/chapter-08-production/production-ai-practices.md`

#### Spremenjeno
- **🧭 Tabela lekcij 5. poglavja** popravljeno: `multi-agent-basics.md` je zdaj lekcija 1 (edina povsem praktična lekcija), pri čemer je pošteno označeno, da je lekcija 2 v 6. poglavju, scenarij Retail pa je načrt arhitekture in ne predloga z enim ukazom
- **🧭 Tabela lekcij 1. poglavja** zdaj vključuje novo lekcijo »Uporabite svojo aplikacijo« (Lekcija 4)
- **🔗 Navigacijske noge** posodobljene: `first-project.md` zdaj vodi naprej do `bring-your-own-app.md`

#### Popravljeno
- **🧱 Odpravljena je bila vrzel pri Terraformu, ki je bil »naveden, vendar manjkajoč«** — tečaj se je prej skliceval na podporo za Terraform, ne da bi jo prikazal
- **🔀 Popravljene so zavajajoče navzkrižne povezave v 5. poglavju** ki so nakazovale, da obstaja celovita večagentna izvedba, čeprav je bil na voljo samo načrt arhitekture

#### Posodobljene datoteke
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

#### Osvežitev AZD 1.25.6, ukazi za celoten življenjski cikel agenta in preimenovanje Aspire
**Ta različica znova preverja skladnost tečaja z različico `azd` `1.25.6` (junij 2026) in `azure.ai.agents` `0.1.40-preview` razširja navodila za umetno inteligenco od »pripravi ogrodje agenta« do celotnega življenjskega cikla agenta (preizkus → vrednotenje → optimizacija → pregled → brisanje), izpostavlja nova `azure.ai.skills` in `azure.ai.connections` razširitve v predogledu ter omenja preimenovanje izdelka iz ».NET Aspire« v »Aspire«.**

#### Dodano
- **🔁 Podpora za celoten življenjski cikel agenta** za začetnike in inženirje umetne inteligence v celotni dokumentaciji:
  - `docs/chapter-01-foundation/azd-basics.md` — tabela življenjskega cikla (priprava ogrodja → preizkus → merjenje → izboljšanje → pregled → čiščenje) dodana v razdelek Razširitve in ukazi za umetno inteligenco
  - `docs/chapter-08-production/production-ai-practices.md` — nov razdelek »Upravljanje življenjskega cikla agenta«, ki obravnava `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, in `delete --force`
  - `resources/cheat-sheet.md` — razširjeni ukazi za agente umetne inteligence z `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, in `delete --force`
- **🧩 Nove razširitve v predogledu** so dokumentirane: `azure.ai.skills` (veščine za agente za večkratno uporabo) in `azure.ai.connections` (povezave Foundry) dodane v tabelo razširitev in priročni seznam
- **⏱️ Navodila za časovne meritve odziva** — `azd ai agent invoke` v primerih je zdaj navedeno, da se izpišeta skupna zakasnitev in čas do prvega bajta
- **📌 Pasica z različico** v korenskem README-ju, ki usmerja udeležence na `azd version` in `azd upgrade`

#### Spremenjeno
- **✅ Osnova preverjanja je posodobljena** z `azd 1.23.12` (marca 2026) na `azd 1.25.6` (junij 2026) v vseh README-jih poglavij in dokumentih delavnice
- **🤖 Opomba o razširitvi v 2. poglavju** posodobljena z `azure.ai.agents` `0.1.18-preview` na `0.1.40-preview`
- **🧪 Primer preverjanja delavnice** (`azd version` izhod) posodobljen na `1.25.6`
- **🧭 README »Kaj je novega v azd danes"** osvežen z izpostavitvijo celovitega življenjskega cikla agenta, novih razširitev za umetno inteligenco in nedavnih izboljšav uporabniške izkušnje (`azd init` idempotentnost, `azd auth login` čiščenje zastarelih žetonov, `azd tool` poziv ob prvem zagonu)
- **📖 agents.md za 2. poglavje (Možnost 4)** zdaj udeležence usmerja k ukazom za upravljanje življenjskega cikla po uvedbi, namesto da bi se ustavil pri `azd up`

#### Popravljeno
- **🏷️ Poimenovanje izdelka** — dodana je opomba o preimenovanju Aspire (».NET Aspire« se zdaj imenuje preprosto »Aspire«); podpora za Aspire v azd ostaja nespremenjena
- **🔎 Preverjanje aktualne izdaje** potrjeno glede na vir izdaj Azure Developer CLI: stabilni CLI `1.25.6` (2026-06-12) in `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Posodobljene datoteke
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

#### Pojasnila za uvajanje začetnikov, preverjanje namestitve in dokončno čiščenje ukazov AZD
**Ta različica nadaljuje preverjanje AZD 1.23 s pregledom dokumentacije, osredotočenim na začetnike: pojasnjuje navodila za preverjanje pristnosti, pri katerih ima prednost AZD, dodaja skripte za preverjanje lokalne namestitve, preverja ključne ukaze glede na aktualni AZD CLI ter odstranjuje zadnje zastarele reference na ukaze v angleškem izvorniku zunaj dnevnika sprememb.**

#### Dodano
- **🧪 Skripte za preverjanje namestitve za začetnike** z `validate-setup.ps1` in `validate-setup.sh` da lahko udeleženci pred začetkom 1. poglavja preverijo, ali so zahtevana orodja na voljo
- **✅ Koraki za preverjanje namestitve na začetku** v korenskem README-ju in README-ju 1. poglavja, da se manjkajoče predpogoje odkrije še pred `azd up`

#### Spremenjeno
- **🔐 Navodila za preverjanje pristnosti za začetnike** zdaj dosledno predstavljajo `azd auth login` kot glavno pot za poteke dela AZD, pri čemer je `az login` označen kot neobvezen, razen če se ukazi Azure CLI uporabljajo neposredno
- **📚 Pot uvajanja v 1. poglavju** zdaj udeležence usmerja k preverjanju lokalne namestitve pred namestitvijo, preverjanjem pristnosti in prvimi koraki uvedbe
- **🛠️ Sporočila validatorja** zdaj jasno ločujejo med obveznimi zahtevami in neobveznimi opozorili za Azure CLI pri poti za začetnike, ki uporabljajo samo AZD
- **📖 Dokumenti o konfiguraciji, odpravljanju težav in primerih** zdaj razlikujejo med obveznim preverjanjem pristnosti AZD in neobvezno prijavo v Azure CLI, kadar sta bila prej predstavljena brez pojasnila

#### Popravljeno
- **📋 Preostale reference na ukaze v angleškem izvorniku** posodobljene na aktualne oblike AZD, vključno z `azd config show` v priročnem seznamu in `azd monitor --overview` kjer so bila mišljena navodila za pregled v portalu Azure
- **🧭 Trditve za začetnike v 1. poglavju** omiljene, da ne obljubljajo zagotovljenega delovanja brez napak ali povrnitve sprememb v vseh predlogah in virih Azure
- **🔎 Preverjanje aktualnega CLI** je potrdilo trenutno podporo za `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, in `azd down --force --purge`

#### Posodobljene datoteke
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

#### Preverjanje AZD 1.23.12, razširitev okolja delavnice in posodobitev modelov umetne inteligence
**Ta različica izvede pregled dokumentacije glede na `azd` `1.23.12`, posodobi zastarele primere ukazov AZD, osveži navodila za modele umetne inteligence z aktualnimi privzetimi nastavitvami in razširi navodila za delavnico, ki zdaj poleg GitHub Codespaces podpirajo tudi razvojne vsebnike in lokalne klone.**

#### Dodano
- **✅ Opombe o preverjanju v osrednjih poglavjih in dokumentih delavnice** da je udeležencem, ki uporabljajo novejše ali starejše različice CLI, jasno navedena preizkušena osnova AZD
- **⏱️ Navodila za časovno omejitev uvedbe** za dolgotrajne uvedbe aplikacij z umetno inteligenco, ki uporabljajo `azd deploy --timeout 1800`
- **🔎 Koraki za pregled razširitev** z `azd extension show azure.ai.agents` v dokumentih o potekih dela z umetno inteligenco
- **🌐 Širša navodila za okolje delavnice** za GitHub Codespaces, razvojne vsebnike in lokalne klone z MkDocs

#### Spremenjeno
- **📚 Uvodni README-ji poglavij** zdaj dosledno navajajo preverjanje glede na `azd 1.23.12` v razdelkih o osnovah, konfiguraciji, infrastrukturi, večagentnih sistemih, pripravi na uvedbo, odpravljanju težav in produkciji
- **🛠️ Reference na ukaze AZD** posodobljene na aktualne oblike v celotni dokumentaciji:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` ali `azd env get-value(s)` glede na kontekst
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` kjer je mišljen pregled Application Insights
- **🧪 Primeri za zagotavljanje predoglednih različic** poenostavljeni na trenutno podprto uporabo, kot sta `azd provision --preview` in `azd provision --preview -e production`
- **🧭 Potek delavnice** posodobljen tako, da lahko udeleženci laboratorijske vaje opravijo v Codespaces, razvojnem vsebniku ali lokalnem klonu, namesto da bi se predpostavljalo, da uporabljajo samo Codespaces
- **🔐 Navodila za preverjanje pristnosti** zdaj dajejo prednost `azd auth login` za poteke dela AZD, pri čemer je `az login` označen kot neobvezen, kadar se neposredno uporabljajo ukazi Azure CLI

#### Popravljeno
- **🪟 Ukazi za namestitev v sistemu Windows** poenoteni z aktualnim zapisom `winget` imena paketa v navodilih za namestitev
- **🐧 Navodila za namestitev v sistemu Linux** popravljena, da se izognejo nepodprtim navodilom za `azd` upravljalnike paketov, specifične za distribucije, in po potrebi namesto tega usmerjajo na datoteke izdaj
- **📦 primeri modelov UI** osveženi iz starejših privzetih vrednosti, kot sta `gpt-35-turbo` in `text-embedding-ada-002` na aktualne primere, kot so `gpt-4.1-mini`, `gpt-4.1`, in `text-embedding-3-large`
- **📋 izrezki za uvajanje in diagnostiko** popravljeni tako, da v dnevnikih, skriptih in korakih za odpravljanje težav uporabljajo aktualne ukaze za okolje in stanje
- **⚙smernice za GitHub Actions** posodobljene iz `Azure/setup-azd@v1.0.0` v `Azure/setup-azd@v2`
- **🤖 MCP/smernice za soglasje Copilota** posodobljene iz `azd mcp consent` v `azd copilot consent list`

#### Izboljšano
- **🧠 smernice za poglavje o UI** zdaj bolje pojasnjujejo vedenje, občutljivo na predogled `azd ai` vedenje, prijavo, specifično za najemnika, trenutno uporabo razširitev in posodobljena priporočila za uvajanje modelov
- **🧪 Navodila za delavnico** zdaj uporabljajo realističnejše primere različic in jasnejša navodila za nastavitev okolja za praktične laboratorijske vaje
- **📈 Dokumentacija za produkcijo in odpravljanje težav** je zdaj bolje usklajena s trenutnimi primeri spremljanja, nadomestnega modela in stroškovnih ravni

#### Posodobljene datoteke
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

#### Ukazi AZD AI CLI, preverjanje vsebine in razširitev predlog
**Ta različica dodaja `azd ai`, `azd extension`, in `azd mcp` pokritost ukazov v vseh poglavjih, povezanih z UI, odpravlja nedelujoče povezave in zastarelo kodo v agents.md, posodablja preglednico ter prenavlja razdelek Primeri predlog z preverjenimi opisi in novimi predlogami Azure AI AZD.**

#### Dodano
- **🤖 pokritje AZD AI CLI** v 7 datotekah (prej samo v 8. poglavju):
  - `docs/chapter-01-foundation/azd-basics.md` — Nov razdelek »Razširitve in ukazi UI«, ki predstavlja `azd extension`, `azd ai agent init`, in `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Možnost 4: `azd ai agent init` s primerjalno tabelo (pristop predloga v primerjavi s pristopom manifesta)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Podrazdelka »Razširitve AZD za Foundry« in »Uvajanje, osredotočeno na agente«
  - `docs/chapter-05-multi-agent/README.md` — Hiter začetek zdaj prikazuje poti uvajanja na podlagi predlog in manifestov
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Razdelek Uvajanje zdaj vključuje `azd ai agent init` možnost
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Podrazdelek »Ukazi razširitve UI AZD za diagnostiko«
  - `resources/cheat-sheet.md` — Nov razdelek »Ukazi UI in razširitev« z `azd extension`, `azd ai agent init`, `azd mcp`, in `azd infra generate`
- **📦 Nove vzorčne predloge AZD za UI** v `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Klepet RAG za .NET z Blazor WebAssembly, Semantic Kernel in podporo za glasovni klepet
  - **azure-search-openai-demo-java** — Klepet RAG za Javo z uporabo Langchain4J in ACA/možnosti uvajanja AKS
  - **contoso-creative-writer** — Aplikacija za ustvarjalno pisanje z več agenti, ki uporablja Azure AI Agent Service, Bing Grounding in Prompty
  - **serverless-chat-langchainjs** — Strežniško neopazen RAG z Azure Functions, LangChain.js in Cosmos DB ter podporo za lokalni razvoj z Ollama
  - **chat-with-your-data-solution-accelerator** — Pospeševalnik RAG za podjetja z administratorskim portalom, integracijo Teams in PostgreSQL/možnosti Cosmos DB
  - **azure-ai-travel-agents** — Referenčna aplikacija za orkestracijo MCP z več agenti in strežniki v .NET, Python, Java in TypeScript
  - **azd-ai-starter** — Minimalna začetna predloga infrastrukture Azure AI Bicep
  - **🔗 Povezava do galerije Awesome AZD AI** — Sklic na [galerijo awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (več kot 80 predlog)

#### Odpravljeno
- **🔗 krmarjenje po agents.md**: Povezavi Prejšnja in Naslednja se zdaj ujemata z vrstnim redom lekcij v README 2. poglavja/Microsoft Foundry Integration → Agents → AI Model Deployment (nedelujoče povezave v agents.md)
- **🔗 popravljene v**: `production-ai-practices.md` 3 primerih `../chapter-08-production/production-ai-practices.md` (zastarela koda v agents.md)
- **📦 Zamenjano**: z `opencensus` + OpenTelemetry SDK `azure-monitor-opentelemetry` neveljaven API v agents.md
- **🐛 Prestavljeno**: iz `max_tokens` v `create_agent()` kot `create_run()` štetje žetonov v agents.md `max_completion_tokens`
- **🔢 Zamenjana groba**: ocena z `len//4` azure-search-openai-demo `tiktoken.encoding_for_model()`
- **Storitve so bile popravljene iz »Cognitive Search + App Service« v »Azure AI Search + Azure Container Apps«**: privzeti gostitelj je bil spremenjen oktobra 2024 (contoso-chat)
- **Opis je bil posodobljen tako, da omenja Azure AI Foundry + Prompty, kar ustreza dejanskemu naslovu in tehnološkemu naboru repozitorija**: Odstranjeno

#### ai-document-processing
- **Odstranjen sklic na nedelujočo predlogo**: repozitorij ni javno dostopen kot predloga AZD (Izboljšano)

#### vaje v agents.md
- **📝 Vaja 1 zdaj prikazuje pričakovani izhod in**: korak; vaja 2 vključuje celotno `azd monitor` registracijsko kodo; vaja 3 nadomešča nejasna navodila s konkretnimi `FunctionTool` ukazi `prepdocs.py` viri v agents.md
- **📚 Povezave do dokumentacije so bile posodobljene na trenutno dokumentacijo Azure AI Agent Service in hitri začetek**: tabela Naslednji koraki v agents.md
- **📋 Dodana je povezava do laboratorijske vaje AI Workshop Lab za celovito pokritost poglavja**: Posodobljene datoteke

#### Izboljšano krmarjenje po tečaju
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Ta različica izboljšuje krmarjenje po poglavjih README.md z izboljšano obliko tabele
**Spremenjeno.**

#### Tabela zemljevida tečaja
- **Izboljšana z neposrednimi povezavami do lekcij, ocenami trajanja in ocenami zahtevnosti**: Čiščenje map
- **Odstranjene odvečne stare mape**: uvajanje (, začetek/, pred uvajanjem/, odpravljanje težav/Preverjanje povezav/)
- **Preverjene so bile vse 21+ notranje povezave v tabeli zemljevida tečaja**: Posodobitve imen izdelkov

### [v3.16.0] - 2026-02-05

#### Ta različica posodablja omembe izdelkov na trenutno blagovno znamko Microsoft
**Spremenjeno.**

#### Microsoft Foundry → Microsoft Foundry
- **Vse omembe so posodobljene v datotekah, ki niso prevodi**: Azure AI Agent Service → Foundry Agents
- **Ime storitve je posodobljeno, da odraža trenutno blagovno znamko**: Posodobljene datoteke

#### - Glavna vstopna stran tečaja
- `README.md` - Zgodovina različic
- `changelog.md` - Struktura tečaja
- `course-outline.md` - Vodnik za agente UI
- `docs/chapter-02-ai-development/agents.md` - Dokumentacija primerov
- `examples/README.md` - Vstopna stran delavnice
- `workshop/README.md` - Kazalo delavnice
- `workshop/docs/index.md` - Vse datoteke z navodili za delavnico
- `workshop/docs/instructions/*.md` Obsežno prestrukturiranje repozitorija: imena map na podlagi poglavij

---

### [v3.15.0] - 2026-02-05

#### Ta različica preureja dokumentacijo v namenske mape poglavij za jasnejše krmarjenje
**Preimenovanja map.**

#### Stare mape so nadomestile mape, oštevilčene po poglavjih:
Dodano novo:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Selitve datotek `docs/chapter-05-multi-agent/`

#### Datoteka
| Iz | V | azd-basics.md |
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
| deployment | chapter-04-infrastructure/ | Vse datoteke za obdobje pred uvajanjem/ |
| pre-deployment | chapter-06-pre-deployment/ | Vse datoteke za odpravljanje težav/ |
| troubleshooting | chapter-07-troubleshooting/ | Dodano/ |

#### Datoteke README poglavij
- **📚 V vsaki mapi poglavja je bila ustvarjena datoteka README.md z:**: učnimi cilji in trajanjem
  - tabelo lekcij z opisi
  - ukazi za hiter začetek
  - krmarjenjem do drugih poglavij
  - Spremenjeno

#### Posodobljene so bile vse notranje povezave
- **🔗 Posodobljenih je bilo več kot 78 poti v vseh datotekah dokumentacije**: ️ Glavni README.md
- **🗺Posodobljen zemljevid tečaja z novo strukturo poglavij**: primeri
- **📝 README.md/Posodobljeni so bili navzkrižni sklici na mape poglavij**: Odstranjeno

#### Stara struktura map
- getting-started (, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/Prestrukturiranje repozitorija: krmarjenje po poglavjih/)

---

### [v3.14.0] - 2026-02-05

#### Ta različica je dodala datoteke README za krmarjenje po poglavjih
**nadomeščeno z v3.15.0 (Nov vodnik za agente UI).**

---

### [v3.13.0] - 2026-02-05

#### Ta različica dodaja celovit vodnik za uvajanje agentov UI z Azure Developer CLI
**Dodano.**

#### docs
- **🤖 microsoft-foundry/agents.md/Celovit vodnik, ki zajema:**: Kaj so agenti UI in kako se razlikujejo od klepetalnih robotov
  - Tri predloge agentov za hiter začetek
  - Foundry Agents, Prompty, RAG (Vzorci arhitekture agentov)
  - en sam agent, RAG, več agentov (Konfiguracija in prilagajanje orodij)
  - Spremljanje in beleženje meritev
  - Premisleki glede stroškov in optimizacija
  - Pogosti primeri odpravljanja težav
  - Tri praktične vaje z merili uspeha
  - Struktura vsebine

#### Uvod
- **Koncepti agentov za začetnike**: Hiter začetek
- **Uvajanje agentov z**: Vzorci arhitekture `azd init --template get-started-with-ai-agents`
- **Vizualni diagrami vzorcev agentov**: Konfiguracija
- **Nastavitev orodij in spremenljivke okolja**: Spremljanje
- **Integracija Application Insights**: Vaje
- **Postopno praktično učenje**: 20–45 minut na vajo (Posodobitev okolja DevContainer)

---

### [v3.12.0] - 2026-02-05

#### Ta različica posodablja konfiguracijo razvojnega vsebnika s sodobnimi orodji in boljšimi privzetimi nastavitvami za učno izkušnjo AZD
**Spremenjeno.**

#### Osnovna slika
- **🐳 Posodobljeno iz**: v `python:3.12-bullseye` najnovejšo stabilno različico Debiana `python:3.12-bookworm` (Ime vsebnika)
- **📛 Za jasnost preimenovano iz »Python 3« v »AZD for Beginners«**: Dodane

#### nove funkcije Dev Container
- **🔧 z omogočeno podporo za Bicep**:
  - `azure-cli` različica LTS za predloge AZD
  - `node:20` (za upravljanje predlog)
  - `github-cli` za uvajanje aplikacij vsebnikov
  - `docker-in-docker` Posredovanje vrat

- **🔌 Vnaprej konfigurirana vrata za običajni razvoj:**: predogled MkDocs
  - 8000 (spletne aplikacije)
  - 3000 (Python Flask)
  - 5000 (API-ji)
  - 8080 (Nove razširitve za VS Code)

- **🧩 - Izboljšano dopolnjevanje kode za Python**:
  - `ms-python.vscode-pylance` - Podpora za Azure Functions
  - `ms-azuretools.vscode-azurefunctions` - Podpora za Azure Functions
  - `ms-azuretools.vscode-docker` - Podpora za Docker
  - `ms-azuretools.vscode-bicep` - Podpora za jezik Bicep
  - `ms-azure-devtools.azure-resource-groups` - Upravljanje virov Azure
  - `yzhang.markdown-all-in-one` - Urejanje Markdowna
  - `DavidAnson.vscode-markdownlint` - Preverjanje Markdowna
  - `bierner.markdown-mermaid` - Podpora za diagrame Mermaid
  - `redhat.vscode-yaml` - Podpora za YAML (za azure.yaml)
  - `eamodio.gitlens` - Vizualizacija Gita
  - `mhutchie.git-graph` - Zgodovina Gita

- **⚙️ Nastavitve VS Code**: Dodane so bile privzete nastavitve za tolmač Python, oblikovanje ob shranjevanju in odstranjevanje odvečnih presledkov

- **📦 Posodobljena datoteka requirements-dev.txt**:
  - Dodana je bila vtičnica za pomanjševanje MkDocs
  - Dodana je bila funkcija pre-commit za kakovost kode
  - Dodani paketi Azure SDK (azure-identity, azure-mgmt-resource)

#### Popravljeno
- **Ukaz po ustvarjanju**: Ob zagonu vsebnika zdaj preveri namestitev AZD in Azure CLI

---

### [v3.11.0] - 2026-02-05

#### Prenova berljivosti README za začetnike
**Ta različica znatno izboljša datoteko README.md, da je dostopnejša začetnikom, ter doda ključne vire za razvijalce umetne inteligence.**

#### Dodano
- **🆚 Primerjava Azure CLI in AZD**: Jasna razlaga, kdaj uporabiti posamezno orodje, s praktičnimi primeri
- **🌟 Uporabne povezave AZD**: Neposredne povezave do galerije predlog skupnosti in virov za prispevanje:
  - [Galerija uporabnih povezav AZD](https://azure.github.io/awesome-azd/) - Več kot 200 predlog, pripravljenih za uvedbo
  - [Predlagajte predlogo](https://github.com/Azure/awesome-azd/issues) - Prispevek skupnosti
- **🎯 Vodnik za hiter začetek**: Poenostavljen razdelek za začetek v treh korakih (Namestitev → Prijava → Uvedba)
- **📊 Tabela za navigacijo glede na izkušnje**: Jasne smernice za izbiro izhodišča glede na izkušnje razvijalca

#### Spremenjeno
- **Struktura README**: Preurejeno po načelu postopnega razkrivanja – najprej ključne informacije
- **Uvodni razdelek**: Preoblikovan tako, da začetnikom pojasni »Čarobnost `azd up`«
- **Odstranjena podvojena vsebina**: Odstranjen podvojeni razdelek za odpravljanje težav
- **Ukazi za odpravljanje težav**: Popravljen `azd logs` sklic, ki uporablja veljaven `azd monitor --logs`

#### Popravljeno
- **🔐 Ukazi za preverjanje pristnosti**: Dodana `azd auth login` in `azd auth logout` v cheat-sheet.md
- **Neveljavni sklici na ukaze**: Odstranjeni preostali sklici na `azd logs` iz razdelka za odpravljanje težav v README

#### Opombe
- **Obseg**: Spremembe so bile uveljavljene v glavnem README.md in datoteki virov/cheat-sheet.md
- **Ciljno občinstvo**: Izboljšave so posebej namenjene razvijalcem, ki šele spoznavajo AZD

---

### [v3.10.0] - 2026-02-05

#### Posodobitev pravilnosti ukazov Azure Developer CLI
**Ta različica popravlja neobstoječe ukaze AZD v celotni dokumentaciji in zagotavlja, da vsi primeri kode uporabljajo veljavno sintakso Azure Developer CLI.**

#### Popravljeno
- **🔧 Odstranjeni neobstoječi ukazi AZD**: Celovit pregled in popravek neveljavnih ukazov:
  - `azd logs` (ne obstaja) → nadomeščeno z `azd monitor --logs` ali alternativami Azure CLI
  - `azd service` podukazi (ne obstajajo) → nadomeščeno z `azd show` in Azure CLI
  - `azd infra import/export/validate` (ne obstajajo) → odstranjeno ali nadomeščeno z veljavnimi alternativami
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` zastavice (ne obstajajo) → odstranjeno
  - `azd provision --what-if/--rollback` zastavice (ne obstajajo) → posodobljeno za uporabo `--preview`
  - `azd config validate` (ne obstaja) → nadomeščeno z `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ne obstajajo) → odstranjeno

- **📚 Datoteke, posodobljene s popravki ukazov**:
  - `resources/cheat-sheet.md`: Obsežna prenova referenčnega gradiva za ukaze
  - `docs/deployment/deployment-guide.md`: Popravljeni strategiji povrnitve in uvajanja
  - `docs/troubleshooting/debugging.md`: Popravljeni razdelki za analizo dnevnikov
  - `docs/troubleshooting/common-issues.md`: Posodobljeni ukazi za odpravljanje težav
  - `docs/troubleshooting/ai-troubleshooting.md`: Popravljen razdelek za odpravljanje napak AZD
  - `docs/getting-started/azd-basics.md`: Popravljeni ukazi za spremljanje
  - `docs/getting-started/first-project.md`: Posodobljeni primeri spremljanja in odpravljanja napak
  - `docs/getting-started/installation.md`: Popravljeni primeri pomoči in različic
  - `docs/pre-deployment/application-insights.md`: Popravljeni ukazi za ogled dnevnikov
  - `docs/pre-deployment/coordination-patterns.md`: Popravljeni ukazi za odpravljanje napak agenta

- **📝 Posodobljeni sklici na različice**: 
  - `docs/getting-started/installation.md`: Trdo kodirana različica `1.5.0` spremenjena v splošno različico `1.x.x` s povezavo do izdaj

#### Spremenjeno
- **Strategije povrnitve**: Dokumentacija posodobljena tako, da za povrnitev uporablja Git (AZD nima vgrajene funkcije za povrnitev)
- **Ogled dnevnikov**: Sklici na `azd logs` so bili nadomeščeni z `azd monitor --logs`, `azd monitor --live`, pa tudi z ukazi Azure CLI
- **Razdelek o zmogljivosti**: Odstranjene neobstoječe zastavice za vzporedno/in postopno uvajanje, navedene so bile veljavne alternative

#### Tehnične podrobnosti
- **Veljavni ukazi AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Veljavne zastavice azd monitor**: `--live`, `--logs`, `--overview`
- **Odstranjene funkcije**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Opombe
- **Preverjanje**: Ukazi so bili preverjeni glede na Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Dokončanje delavnice in posodobitev kakovosti dokumentacije
**Ta različica dopolnjuje interaktivne module delavnice, popravlja vse nedelujoče povezave v dokumentaciji in izboljšuje splošno kakovost vsebine za razvijalce umetne inteligence, ki uporabljajo Microsoft AZD.**

#### Dodano
- **📝 CONTRIBUTING.md**: Nov dokument s smernicami za prispevanje, ki vsebuje:
  - Jasna navodila za prijavo težav in predlaganje sprememb
  - Standardi dokumentacije za novo vsebino
  - Smernice za primere kode in dogovori za sporočila objav
  - Informacije o sodelovanju s skupnostjo

#### Dokončano
- **🎯 Modul delavnice 7 (Zaključek)**: Popolnoma dokončan zaključni modul, ki vključuje:
  - Celovit povzetek dosežkov delavnice
  - Razdelek o osvojenih ključnih konceptih: AZD, predloge in Microsoft Foundry
  - Priporočila za nadaljevanje učne poti
  - Vaje z izzivi za delavnico in ocenami težavnosti
  - Povezave za povratne informacije skupnosti in podporo

- **📚 Modul delavnice 3 (Razčlenitev)**: Posodobljeni učni cilji, ki vključujejo:
  - Navodila za aktivacijo GitHub Copilot s strežniki MCP
  - Razumevanje strukture map predlog AZD
  - Infrastruktura kot koda (Bicep) vzorci organizacije
  - Navodila za praktične vaje

- **🔧 Modul delavnice 6 (Razgradnja)**: Dokončano z naslednjim:
  - Cilji za čiščenje virov in upravljanje stroškov
  - `azd down` uporaba za varno odstranitev infrastrukture
  - Navodila za obnovitev kognitivnih storitev z mehkim brisanjem
  - Dodatni predlogi za raziskovanje GitHub Copilot in portala Azure

#### Popravljeno
- **🔗 Popravki nedelujočih povezav**: Odpravljenih je bilo več kot 15 nedelujočih notranjih povezav v dokumentaciji:
  - `docs/ai-foundry/ai-model-deployment.md`: Popravljene poti do microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Popravljeni poti do ai-model-deployment.md in production-ai-practices.md
  - `docs/getting-started/first-project.md`: Neobstoječa datoteka cicd-integration.md zamenjana z deployment-guide.md
  - `examples/retail-scenario.md`: Popravljene poti do pogostih vprašanj in vodnika za odpravljanje težav
  - `examples/container-app/microservices/README.md`: Popravljeni poti do domače strani tečaja in vodnika za uvajanje
  - `resources/faq.md` in `resources/glossary.md`: Posodobljeni sklici na poglavja o umetni inteligenci
  - `course-outline.md`: Popravljena sklica na vodnik za inštruktorje in laboratorijske vaje delavnice AI

- **📅 Pasica stanja delavnice**: Stanje je bilo spremenjeno iz »V izdelavi« v aktivno stanje delavnice z datumom februar 2026

- **🔗 Navigacija po delavnici**: Popravljene nedelujoče navigacijske povezave v datoteki README.md delavnice, ki so kazale na neobstoječo mapo lab-1-azd-basics

#### Spremenjeno
- **Predstavitev delavnice**: Odstranjeno opozorilo »v izdelavi«; delavnica je zdaj dokončana in pripravljena za uporabo
- **Doslednost navigacije**: Zagotovljena je bila ustrezna navigacija med vsemi moduli delavnice
- **Sklici na učno pot**: Sklici med poglavji so bili posodobljeni za uporabo pravilnih poti microsoft-foundry

#### Preverjeno
- ✅ Vse angleške datoteke Markdown imajo veljavne notranje povezave
- ✅ Moduli delavnice od 0 do 7 so dokončani in vsebujejo učne cilje
- ✅ Navigacija med poglavji in moduli deluje pravilno
- ✅ Vsebina je primerna za razvijalce umetne inteligence, ki uporabljajo Microsoft AZD
- ✅ V celoti sta ohranjena jezik in struktura, prijazna do začetnikov
- ✅ CONTRIBUTING.md vsebuje jasne smernice za sodelavce iz skupnosti

#### Tehnična izvedba
- **Preverjanje povezav**: Samodejni skript PowerShell je preveril vse notranje povezave do datotek .md
- **Pregled vsebine**: Ročni pregled dokončanosti delavnice in primernosti za začetnike
- **Navigacijski sistem**: Uveljavljeni so bili dosledni vzorci navigacije po poglavjih in modulih

#### Opombe
- **Obseg**: Spremembe so bile uveljavljene samo v angleški dokumentaciji
- **Prevodi**: Mape s prevodi v tej različici niso bile posodobljene (samodejni prevod bo sinhroniziran pozneje)
- **Trajanje delavnice**: Dokončana delavnica zdaj ponuja 3–4 ure praktičnega učenja

---

### [v3.8.0] - 2025-11-19

#### Napredna dokumentacija: spremljanje, varnost in vzorci večagentnih sistemov
**Ta različica dodaja celovite lekcije najvišje kakovosti o integraciji Application Insights, vzorcih preverjanja pristnosti in usklajevanju več agentov za uvedbe v produkcijo.**

#### Dodano
- **📊 Lekcija o integraciji Application Insights**: v `docs/pre-deployment/application-insights.md`:
  - uvedbo, osredotočeno na AZD, s samodejnim zagotavljanjem virov
  - Popolne predloge Bicep za Application Insights in Log Analytics
  - Delujoče aplikacije Python s telemetrijo po meri (Več kot 1.200 vrstic)
  - AI/vzorci spremljanja LLM (žetoni modelov Microsoft Foundry/spremljanje stroškov)
  - 6 diagramov Mermaid (arhitektura, porazdeljeno sledenje, tok telemetrije)
  - 3 praktične vaje (opozorila, nadzorne plošče, spremljanje AI)
  - Primeri poizvedb Kusto in strategije za optimizacijo stroškov
  - Pretakanje meritev v živo in odpravljanje napak v realnem času
  - 40–50 minut učenja z vzorci, pripravljenimi za produkcijo

- **🔐 Lekcija o vzorcih preverjanja pristnosti in varnosti**: v `docs/getting-started/authsecurity.md`:
  - 3 vzorci preverjanja pristnosti (povezovalni nizi, Key Vault, upravljana identiteta)
  - Popolne infrastrukturne predloge Bicep za varne uvedbe
  - Koda aplikacije Node.js z integracijo Azure SDK
  - 3 popolne vaje (omogočanje upravljane identitete, identiteta, dodeljena uporabniku, rotacija Key Vault)
  - Varnostne najboljše prakse in konfiguracije RBAC
  - Vodnik za odpravljanje težav in analiza stroškov
  - Vzorci preverjanja pristnosti brez gesla, pripravljeni za produkcijo

- **🤖 Lekcija o vzorcih usklajevanja več agentov**: v `docs/pre-deployment/coordination-patterns.md`:
  - 5 vzorcev usklajevanja (zaporedno, vzporedno, hierarhično, na podlagi dogodkov, soglasno)
  - Popolna izvedba storitve za orkestracijo (Python/Flask, več kot 1.500 vrstic)
  - 3 izvedbe specializiranih agentov (Raziskovalec, Pisec, Urednik)
  - Integracija Service Bus za čakalne vrste sporočil
  - Upravljanje stanja v Cosmos DB za porazdeljene sisteme
  - 6 diagramov Mermaid, ki prikazujejo interakcije agentov
  - 3 napredne vaje (obravnava časovnih omejitev, logika ponovnih poskusov, odklopnik)
  - Razčlenitev stroškov ($240-565/mesec) s strategijami optimizacije
  - Integracija Application Insights za spremljanje

#### Izboljšano
- **Poglavje pred uvedbo**: Zdaj vključuje celovite vzorce spremljanja in usklajevanja
- **Poglavje za začetek**: Izboljšano s profesionalnimi vzorci preverjanja pristnosti
- **Pripravljenost za produkcijo**: Celovita obravnava od varnosti do opazljivosti
- **Oris tečaja**: Posodobljen tako, da se sklicuje na nove lekcije v 3. in 6. poglavju

#### Spremenjeno
- **Napredovanje pri učenju**: Boljša vključitev varnosti in spremljanja v celoten tečaj
- **Kakovost dokumentacije**: Dosledni standardi najvišje kakovosti (95-97%) v novih lekcijah
- **Produkcijski vzorci**: Celovita obravnava uvedb v podjetjih od začetka do konca

#### Izboljšano
- **Izkušnja razvijalca**: Jasna pot od razvoja do spremljanja produkcije
- **Varnostni standardi**: Profesionalni vzorci za upravljanje preverjanja pristnosti in skrivnosti
- **Opazljivost**: Popolna integracija Application Insights z AZD
- **Delovne obremenitve AI**: Specializirano spremljanje modelov Microsoft Foundry in večagentnih sistemov

#### Preverjeno
- ✅ Vse lekcije vključujejo popolno delujočo kodo (ne le izsekov)
- ✅ Diagrami Mermaid za vizualno učenje (skupaj 19 v 3 lekcijah)
- ✅ Praktične vaje s koraki za preverjanje (skupaj 9)
- ✅ Produkcijsko pripravljene predloge Bicep, ki jih je mogoče uvesti prek `azd up`
- ✅ Analiza stroškov in strategije optimizacije
- ✅ Vodniki za odpravljanje težav in najboljše prakse
- ✅ Preverjanja znanja z ukazi za preverjanje

#### Rezultati ocenjevanja dokumentacije
- **docs/pre-deployment/application-insights.md**: - Celovit vodnik za spremljanje
- **docs/getting-started/authsecurity.md**: - Profesionalni varnostni vzorci
- **docs/pre-deployment/coordination-patterns.md**: - Napredne arhitekture z več agenti
- **Vse nove vsebine**: - Dosledni standardi visoke kakovosti

#### Tehnična izvedba
- **Application Insights**: Analitika dnevnikov + telemetrija po meri + porazdeljeno sledenje
- **Preverjanje pristnosti**: Upravljana identiteta + Key Vault + vzorci RBAC
- **Več agentov**: Service Bus + Cosmos DB + Container Apps + orkestracija
- **Spremljanje**: Meritve v živo + poizvedbe Kusto + opozorila + nadzorne plošče
- **Upravljanje stroškov**: Strategije vzorčenja, pravilniki hrambe, nadzor proračuna

### [v3.7.0] - 2025-11-19

#### Izboljšave kakovosti dokumentacije in nov primer modelov Microsoft Foundry
**Ta različica izboljšuje kakovost dokumentacije v celotnem repozitoriju in dodaja popoln primer uvedbe modelov Microsoft Foundry z vmesnikom za klepet gpt-4.1.**

#### Dodano
- **🤖 Primer klepeta z modeli Microsoft Foundry**: Popolna uvedba gpt-4.1 z delujočo implementacijo v `examples/azure-openai-chat/`:
  - Popolna infrastruktura Microsoft Foundry Models (uvedba modela gpt-4.1)
  - Vmesnik za klepet v ukazni vrstici Python z zgodovino pogovorov
  - Integracija s Key Vault za varno shranjevanje ključev API
  - Spremljanje uporabe žetonov in ocena stroškov
  - Omejevanje hitrosti in obravnavanje napak
  - Izčrpen README z vodnikom za uvedbo, ki traja 35–45 minut
  - 11 datotek, pripravljenih za produkcijo (Predloge Bicep, aplikacija Python, konfiguracija)
- **📚 Vaje iz dokumentacije**: V konfiguracijski vodnik so dodane praktične vaje:
  - Vaja 1: Konfiguracija za več okolij (15 minut)
  - Vaja 2: Upravljanje skrivnosti v praksi (10 minut)
  - Jasna merila uspeha in koraki preverjanja
- **✅ Preverjanje uvedbe**: V vodnik za uvedbo je dodan razdelek za preverjanje:
  - Postopki preverjanja stanja
  - Kontrolni seznam meril uspeha
  - Pričakovani izpisi za vse ukaze uvedbe
  - Kratek pregled odpravljanja težav

#### Izboljšano
- **primeri/README.md**: Posodobljeno na kakovostno oceno A (93%):
  - azure-openai-chat je dodan v vse ustrezne razdelke
  - Število lokalnih primerov je posodobljeno s 3 na 4
  - Dodano v tabelo primerov aplikacij UI
  - Vključeno v hitri začetek za uporabnike z vmesnim znanjem
  - Dodano v razdelek s predlogami Microsoft Foundry
  - Posodobljena primerjalna matrika in razdelki o iskanju tehnologij
- **Kakovost dokumentacije**: Izboljšana ocena B+ (87%) → A- (92%) v mapi docs:
  - Primerom kritičnih ukazov so dodani pričakovani izpisi
  - Vključeni so koraki za preverjanje sprememb konfiguracije
  - Praktične vaje izboljšujejo učenje z delom

#### Spremenjeno
- **Učna pot**: Boljša vključitev primerov UI za uporabnike z vmesnim znanjem
- **Struktura dokumentacije**: Bolj izvedljive vaje z jasnimi rezultati
- **Postopek preverjanja**: Ključnim potekom dela so dodana izrecna merila uspeha

#### Izboljšano
- **Izkušnja razvijalcev**: Uvedba modelov Microsoft Foundry zdaj traja 35–45 minut (v primerjavi s 60–90 minutami pri zahtevnejših alternativah)
- **Preglednost stroškov**: Jasne ocene stroškov ($50-200/mesec) za primer Microsoft Foundry Models
- **Učna pot**: Razvijalci UI imajo jasno izhodišče z azure-openai-chat
- **Standardi dokumentacije**: Dosledno navajanje pričakovanih izpisov in korakov preverjanja

#### Preverjeno
- ✅ Primer Microsoft Foundry Models deluje v celoti z `azd up`
- ✅ Vseh 11 implementacijskih datotek je sintaktično pravilnih
- ✅ Navodila v README ustrezajo dejanski izkušnji uvajanja
- ✅ Povezave v dokumentaciji so posodobljene na več kot 8 mestih
- ✅ Kazalo primerov pravilno navaja 4 lokalne primere
- ✅ V tabelah ni podvojenih zunanjih povezav
- ✅ Vsi sklici za krmarjenje so pravilni

#### Tehnična izvedba
- **Arhitektura Microsoft Foundry Models**: Vzorec gpt-4.1 + Key Vault + Container Apps
- **Varnost**: Pripravljenost na upravljano identiteto, skrivnosti v Key Vault
- **Spremljanje**: Integracija z Application Insights
- **Upravljanje stroškov**: Sledenje žetonom in optimizacija uporabe
- **Uvedba**: En sam `azd up` ukaz za popolno nastavitev

### [v3.6.0] - 2025-11-19

#### Večja posodobitev: primeri uvedbe aplikacij Container Apps
**Ta različica predstavlja izčrpne primere uvedbe vsebnikov v aplikaciji, pripravljene za produkcijo, z uporabo Azure Developer CLI (AZD), skupaj s popolno dokumentacijo in vključitvijo v učno pot.**

#### Dodano
- **🚀 Primeri aplikacij Container Apps**: Novi lokalni primeri v `examples/container-app/`:
  - [Glavni vodnik](examples/container-app/README.md): Popoln pregled uvedb z vsebniki, hitri začetek, produkcija in napredni vzorci
  - [Preprost API Flask](../../examples/container-app/simple-flask-api): REST API za začetnike z možnostjo zmanjšanja obsega na nič, preverjanjem stanja, spremljanjem in odpravljanjem težav
  - [Arhitektura mikrostoritev](../../examples/container-app/microservices): Uvedba več storitev, pripravljena za produkcijo (API Gateway, Product, Order, User, Notification), asinhrono pošiljanje sporočil, Service Bus, Cosmos DB, Azure SQL, porazdeljeno sledenje, modro-zelene uvedbe/kanarčkova uvedba
- **Najboljše prakse**: Varnost, spremljanje, optimizacija stroškov in CI/Smernice CD za delovne obremenitve z vsebniki
- **Vzorci kode**: Popolna implementacija `azure.yaml`, predloge Bicep in implementacije storitev v več jezikih (Python, Node.js, C#, Go)
- **Preizkušanje in odpravljanje težav**: Scenariji preskusov od začetka do konca, ukazi za spremljanje, smernice za odpravljanje težav

#### Spremenjeno
- **README.md**: Posodobljen tako, da predstavlja in povezuje nove primere aplikacij Container Apps v razdelku »Lokalni primeri – aplikacije z vsebniki«
- **primeri/README.md**: Posodobljen za poudarjanje primerov aplikacij Container Apps, dodajanje vnosov v primerjalno matriko in posodobitev sklicev na tehnologije/arhitekturni sklici
- **Oris tečaja in učni vodnik**: Posodobljen tako, da v ustreznih poglavjih navaja nove primere aplikacij Container Apps in vzorce uvedbe

#### Preverjeno
- ✅ Vse nove primere je mogoče uvesti z `azd up` in sledijo najboljšim praksam
- ✅ Navzkrižne povezave in krmarjenje po dokumentaciji so posodobljeni
- ✅ Primeri zajemajo scenarije od začetniških do naprednih, vključno s produkcijskimi mikrostoritvami

#### Opombe
- **Obseg**: Samo dokumentacija in primeri v angleščini
- **Naslednji koraki**: V prihodnjih izdajah razširite nabor z dodatnimi naprednimi vzorci vsebnikov in avtomatizacijo CI/CD

### [v3.5.0] - 2025-11-19

#### Preimenovanje izdelka: Microsoft Foundry
**Ta različica uveljavlja celovito spremembo imena izdelka iz »Microsoft Foundry« v »Microsoft Foundry« v vsej angleški dokumentaciji, kar odraža uradno preimenovanje pri Microsoftu.**

#### Spremenjeno
- **🔄 Posodobitev imena izdelka**: Celovito preimenovanje iz »Microsoft Foundry« v »Microsoft Foundry«
  - Posodobljeni so vsi sklici v angleški dokumentaciji v mapi `docs/` mapa
  - Mapa je preimenovana: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Datoteka je preimenovana: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Skupaj: posodobljenih je 23 sklicev na vsebino v 7 dokumentacijskih datotekah

- **📁 Spremembe strukture map**:
  - `docs/ai-foundry/` preimenovana v `docs/microsoft-foundry/`
  - Vsi navzkrižni sklici so posodobljeni, da odražajo novo strukturo map
  - Povezave za krmarjenje so preverjene v vsej dokumentaciji

- **📄 Preimenovanja datotek**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Vse notranje povezave so posodobljene, da kažejo na novo ime datoteke

#### Posodobljene datoteke
- **Dokumentacija poglavij** (7 datotek):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Posodobljene 3 povezave za krmarjenje
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Posodobljeni 4 sklici na ime izdelka
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Že uporablja Microsoft Foundry (iz prejšnjih posodobitev)
  - `docs/microsoft-foundry/production-ai-practices.md` - Posodobljeni 3 sklici (pregled, povratne informacije skupnosti, dokumentacija)
  - `docs/getting-started/azd-basics.md` - Posodobljene 4 povezave za navzkrižne sklice
  - `docs/getting-started/first-project.md` - Posodobljeni 2 povezavi za krmarjenje po poglavjih
  - `docs/getting-started/installation.md` - Posodobljeni 2 povezavi do naslednjega poglavja
  - `docs/troubleshooting/ai-troubleshooting.md` - Posodobljeni 3 sklici (krmarjenje, skupnost Discord)
  - `docs/troubleshooting/common-issues.md` - Posodobljena 1 povezava za krmarjenje
  - `docs/troubleshooting/debugging.md` - Posodobljena 1 povezava za krmarjenje

- **Datoteke strukture tečaja** (2 datoteki):
  - `README.md` - Posodobljenih 17 sklicev (pregled tečaja, naslovi poglavij, razdelek s predlogami, vpogledi skupnosti)
  - `course-outline.md` - Posodobljenih 14 sklicev (pregled, učni cilji, viri poglavij)

#### Preverjeno
- ✅ V angleški dokumentaciji ni več sklicev na pot mape »ai-foundry«
- ✅ V angleški dokumentaciji ni več sklicev na ime izdelka »Microsoft Foundry«
- ✅ Vse povezave za krmarjenje delujejo z novo strukturo map
- ✅ Preimenovanja datotek in map so uspešno dokončana
- ✅ Navzkrižni sklici med poglavji so preverjeni

#### Opombe
- **Obseg**: Spremembe so uveljavljene samo v angleški dokumentaciji v mapi `docs/` mapa
- **Prevodi**: Mape s prevodi (`translations/`) v tej različici niso posodobljene
- **Delavnica**: Gradiva za delavnico (`workshop/`) v tej različici niso posodobljena
- **Primeri**: Datoteke s primeri morda še vedno uporabljajo starejša poimenovanja (kar bo obravnavano v prihodnji posodobitvi)
- **Zunanje povezave**: Zunanji URL-ji in sklici na repozitorij GitHub ostajajo nespremenjeni

#### Vodnik za migracijo za sodelavce
Če imate lokalne veje ali dokumentacijo, ki se sklicuje na staro strukturo:
1. Posodobite sklice na mape: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Posodobite sklice na datoteke: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Zamenjajte ime izdelka: »Microsoft Foundry« → »Microsoft Foundry«
4. Preverite, ali vse notranje povezave v dokumentaciji še vedno delujejo

---

### [v3.4.0] - 2025-10-24

#### Predogled infrastrukture in izboljšave preverjanja
**Ta različica uvaja celovito podporo za novo funkcijo predogleda v Azure Developer CLI in izboljšuje uporabniško izkušnjo delavnice.**

#### Dodano
- **🧪 Dokumentacija funkcije azd provision --preview**: Izčrpna obravnava nove možnosti predogleda infrastrukture
  - Referenca ukaza in primeri uporabe v hitrem priročniku
  - Podrobna vključitev v vodnik za omogočanje virov s primeri uporabe in prednostmi
  - Vključitev preverjanja pred uvedbo za varnejše preverjanje uvedbe
  - Posodobitve vodnika za začetek s praksami uvajanja, ki dajejo prednost varnosti
- **🚧 Pasica stanja delavnice**: Profesionalna pasica HTML, ki označuje stanje razvoja delavnice
  - Prelivni dizajn z vizualnimi znaki gradnje za jasno obveščanje uporabnikov
  - Časovni žig zadnje posodobitve za večjo preglednost
  - Odziven dizajn za mobilne naprave in vse druge vrste naprav

#### Izboljšano
- **Varnost infrastrukture**: Funkcija predogleda je vključena v celotno dokumentacijo o uvajanju
- **Preverjanje pred uvedbo**: Samodejni skripti zdaj vključujejo preizkušanje predogleda infrastrukture
- **Potek dela razvijalcev**: Zaporedja ukazov so posodobljena in vključujejo predogled kot najboljšo prakso
- **Izkušnja delavnice**: Uporabniki so jasno seznanjeni s stanjem razvoja vsebine

#### Spremenjeno
- **Najboljše prakse uvajanja**: Potek dela s prednostnim predogledom je zdaj priporočeni pristop
- **Potek dokumentacije**: Preverjanje infrastrukture je pomaknjeno na zgodnejši del učnega procesa
- **Predstavitev delavnice**: Profesionalno obveščanje o stanju z jasnim časovnim načrtom razvoja

#### Izboljšano
- **Pristop z varnostjo na prvem mestu**: Spremembe infrastrukture je zdaj mogoče preveriti pred uvedbo
- **Sodelovanje ekipe**: Rezultate predogleda je mogoče deliti v pregled in odobritev
- **Zavedanje stroškov**: Boljše razumevanje stroškov virov pred omogočanjem virov
- **Zmanjševanje tveganja**: Manj neuspelih uvedb zaradi predhodnega preverjanja

#### Tehnična izvedba
- **Vključitev v več dokumentov**: Funkcija predogleda je dokumentirana v 4 ključnih datotekah
- **Vzorci ukazov**: Dosledna sintaksa in primeri v celotni dokumentaciji
- **Vključitev najboljših praks**: Predogled je vključen v poteke dela in skripte za preverjanje
- **Vizualni označevalniki**: Jasne oznake NOVE funkcije za lažje odkrivanje

#### Infrastruktura delavnice
- **Obveščanje o stanju**: Profesionalna pasica HTML s prelivnim slogom
- **Uporabniška izkušnja**: Jasno stanje razvoja preprečuje zmedo
- **Profesionalna predstavitev**: Ohranja verodostojnost repozitorija in hkrati jasno določa pričakovanja
- **Preglednost časovnice**: Časovni žig zadnje posodobitve: oktober 2025, za večjo odgovornost

### [v3.3.0] - 2025-09-24

#### Izboljšana gradiva delavnice in interaktivna učna izkušnja
**Ta različica uvaja celovita gradiva za delavnico z interaktivnimi vodniki v brskalniku in strukturiranimi učnimi potmi.**

#### Dodano
- **🎥 Interaktivni vodnik po delavnici**: Delavnica v brskalniku z možnostjo predogleda MkDocs
- **📝 Strukturirana navodila za delavnico**: Učna pot z 7 vodenimi koraki, od odkrivanja do prilagajanja
  - 0-Uvod: Pregled delavnice in nastavitev
  - 1-Izberi-predlogo-UI: Iskanje in izbiranje predloge
  - 2-Preveri-predlogo-UI: Postopki uvajanja in preverjanja
  - 3-Razčleni-predlogo-UI: Razumevanje arhitekture predloge
  - 4-Konfiguriraj-predlogo-UI: Konfiguracija in prilagajanje
  - 5-Prilagodi-predlogo-UI: Napredne spremembe in ponovitve
  - 6-Odstrani-infrastrukturo: Čiščenje in upravljanje virov
  - 7-Zaključek: Povzetek in naslednji koraki
- **🛠Orodja delavnice**: Konfiguracija MkDocs s temo Material za izboljšano učno izkušnjo
- **🎯 Učna pot s praktičnim delom**: Metodologija v 3 korakih (Odkrivanje → Uvajanje → Prilagajanje)
- **📱 Integracija z GitHub Codespaces**: Enostavna nastavitev razvojnega okolja

#### Izboljšano
- **Učni laboratorij za UI**: Razširjen s celovito strukturirano učno izkušnjo, ki traja 2–3 ure
- **Dokumentacija delavnice**: Profesionalna predstavitev z navigacijo in vizualnimi pripomočki
- **Napredovanje pri učenju**: Jasna navodila po korakih, od izbire predloge do uvedbe v produkcijo
- **Izkušnja razvijalcev**: Integrirana orodja za poenostavljene razvojne poteke dela

#### Izboljšano
- **Dostopnost**: Vmesnik v brskalniku z iskanjem, funkcijo kopiranja in preklopom teme
- **Učenje v lastnem tempu**: Prilagodljiva struktura delavnice za različne hitrosti učenja
- **Praktična uporaba**: Scenariji uvajanja predlog UI iz resničnega sveta
- **Vključevanje skupnosti**: Integracija z Discordom za podporo in sodelovanje pri delavnici

#### Funkcije delavnice
- **Vgrajeno iskanje**: Hitro iskanje ključnih besed in lekcij
- **Kopiranje blokov kode**: Funkcija kopiranja s klikom za vse primere kode
- **Preklop teme**: Temni/podpora za svetli način za različne želje
- **Vizualna gradiva**: Posnetki zaslona in diagrami za boljše razumevanje
- **Integracija pomoči**: Neposreden dostop do Discorda za podporo skupnosti

### [v3.2.0] - 2025-09-17

#### Obsežna prenova navigacije in učni sistem po poglavjih
**Ta različica uvaja celovito učno strukturo po poglavjih z izboljšano navigacijo po celotnem repozitoriju.**

#### Dodano
- **📚 Učni sistem po poglavjih**: Celoten tečaj je preurejen v 8 postopnih učnih poglavij
  - 1&#46; poglavje&#58; Osnove in hitri začetek (⭐ – 30–45 min)
  - 2&#46; poglavje&#58; Razvoj z umetno inteligenco na prvem mestu (⭐⭐ – 1–2 uri)
  - 3&#46; poglavje&#58; Konfiguracija in avtentikacija (⭐⭐ – 45–60 min)
  - 4&#46; poglavje&#58; Infrastruktura kot koda in uvajanje (⭐⭐⭐ – 1–1,5 ure)
  - 5&#46; poglavje&#58; Rešitve z več agenti umetne inteligence (⭐⭐⭐⭐ – 2–3 ure)
  - 6&#46; poglavje&#58; Preverjanje in načrtovanje pred uvajanjem (⭐⭐ – 1 ura)
  - 7&#46; poglavje&#58; Odpravljanje težav in razhroščevanje (⭐⭐ – 1–1,5 ure)
  - 8&#46; poglavje&#58; Vzorci za produkcijo in podjetja (⭐⭐⭐⭐ – 2–3 ure)
- **📚 Celovit navigacijski sistem**: Dosledne navigacijske glave in noge v vsej dokumentaciji
- **🎯 Spremljanje napredka**: Kontrolni seznam za dokončanje tečaja in sistem za preverjanje znanja
- **🗺️ Usmerjanje po učni poti**: Jasna izhodišča za različne ravni izkušenj in cilje
- **🔗 Navigacija s sklici med vsebinami**: Povezana poglavja in predpogoji so jasno povezani

#### Izboljšano
- **Struktura datoteke README**: Preoblikovana v strukturirano učno platformo z organizacijo po poglavjih
- **Navigacija po dokumentaciji**: Vsaka stran zdaj vključuje kontekst poglavja in usmeritve za napredovanje
- **Organizacija predlog**: Primeri in predloge so razvrščeni po ustreznih učnih poglavjih
- **Povezovanje virov**: Plonk listi, pogosta vprašanja in učni vodniki so povezani z ustreznimi poglavji
- **Povezovanje delavnic**: Praktične vaje so povezane z učnimi cilji več poglavij

#### Spremenjeno
- **Učni napredek**: Prehod od linearne dokumentacije k prilagodljivemu učenju po poglavjih
- **Umestitev konfiguracije**: Vodnik za konfiguracijo je prestavljen v 3&#46; poglavje za boljši potek učenja
- **Vključitev vsebin o umetni inteligenci**: Boljša vključitev vsebin, specifičnih za umetno inteligenco, v celotno učno pot
- **Produkcijske vsebine**: Napredni vzorci so združeni v 8&#46; poglavju za udeležence iz podjetij

#### Izboljšano
- **Uporabniška izkušnja**: Jasne navigacijske drobtinice in kazalniki napredovanja po poglavjih
- **Dostopnost**: Dosledni navigacijski vzorci za lažje pomikanje po tečaju
- **Profesionalna predstavitev**: Univerzitetna struktura tečaja, primerna za akademsko in korporativno usposabljanje
- **Učna učinkovitost**: Zaradi boljše organizacije je iskanje ustreznih vsebin hitrejše

#### Tehnična izvedba
- **Navigacijske glave**: Poenotena navigacija po poglavjih v več kot 40 datotekah dokumentacije
- **Navigacija v nogi**: Dosledne usmeritve za napredovanje in kazalniki dokončanja poglavij
- **Povezovanje vsebin**: Celovit sistem notranjih povezav med sorodnimi koncepti
- **Preslikava poglavij**: Predloge in primeri so jasno povezani z učnimi cilji

#### Izboljšan učni vodnik
- **📚 Celoviti učni cilji**: Učni vodnik je preurejen tako, da ustreza sistemu z 8 poglavji
- **🎯 Preverjanje znanja po poglavjih**: Vsako poglavje vključuje posebne učne cilje in praktične vaje
- **📋 Spremljanje napredka**: Tedenski učni načrt z merljivimi rezultati in kontrolnimi seznami za dokončanje
- **❓ Vprašanja za preverjanje znanja**: Vprašanja za preverjanje znanja za vsako poglavje s profesionalnimi učnimi rezultati
- **🛠️ Praktične vaje**: Praktične dejavnosti z resničnimi scenariji uvajanja in odpravljanja težav
- **📊 Napredovanje veščin**: Jasen prehod od osnovnih konceptov do vzorcev za podjetja s poudarkom na poklicnem razvoju
- **🎓 Certifikacijski okvir**: Rezultati profesionalnega razvoja in sistem priznanj skupnosti
- **⏱️ Upravljanje časovnice**: Strukturiran 10&#45;tedenski učni načrt s preverjanjem mejnikov

### [v3.1.0] - 2025-09-17

#### Izboljšane rešitve z več agenti umetne inteligence
**Ta različica izboljšuje večagentsko maloprodajno rešitev z boljšim poimenovanjem agentov in izboljšano dokumentacijo.**

#### Spremenjeno
- **Terminologija za več agentov**: V celotni večagentski maloprodajni rešitvi je bil izraz »agent Cora« zamenjan z »agent Customer« za jasnejše razumevanje
- **Arhitektura agentov**: Vsa dokumentacija, predloge ARM in primeri kode so posodobljeni z doslednim poimenovanjem »agent Customer«
- **Primeri konfiguracije**: Vzorci konfiguracije agentov so posodobljeni z novejšimi pravili poimenovanja
- **Doslednost dokumentacije**: Zagotovljena je uporaba profesionalnih in opisnih imen agentov v vseh omembah

#### Izboljšano
- **Paket predlog ARM**: Predloga retail&#45;multiagent&#45;arm&#45;template je posodobljena z omembami agenta Customer
- **Arhitekturni diagrami**: Diagrami Mermaid so osveženi s posodobljenimi imeni agentov
- **Primeri kode**: Razredi Python in primeri izvedbe zdaj uporabljajo poimenovanje CustomerAgent
- **Spremenljivke okolja**: Vsi skripti za uvajanje so posodobljeni, da uporabljajo CUSTOMER_AGENT_NAME pravila poimenovanja

#### Izboljšano
- **Izkušnja razvijalcev**: Jasnejše vloge in odgovornosti agentov v dokumentaciji
- **Pripravljenost za produkcijo**: Boljša usklajenost s pravili poimenovanja v podjetjih
- **Učna gradiva**: Intuitivnejše poimenovanje agentov za izobraževalne namene
- **Uporabnost predlog**: Preprostejše razumevanje funkcij agentov in vzorcev uvajanja

#### Tehnične podrobnosti
- Arhitekturni diagrami Mermaid so posodobljeni z omembami CustomerAgent
- Imena razredov CoraAgent so v primerih Python zamenjana z CustomerAgent
- Konfiguracije JSON predloge ARM so spremenjene tako, da uporabljajo vrsto agenta »customer«
- Spremenljivke okolja so posodobljene iz CORA_AGENT_* v CUSTOMER_AGENT_* vzorcev
- Osveženi so vsi ukazi za uvajanje in konfiguracije vsebnikov

### [v3.0.0] - 2025-09-12

#### Večje spremembe – poudarek na razvijalcih umetne inteligence in integracija z Microsoft Foundry
**Ta različica preoblikuje repozitorij v celovit učni vir, osredotočen na umetno inteligenco, z integracijo Microsoft Foundry.**

#### Dodano
- **🤖 Učna pot z umetno inteligenco na prvem mestu**: Popolna prenova s prednostnim poudarkom na razvijalcih in inženirjih umetne inteligence
- **Vodnik za integracijo Microsoft Foundry**: Celovita dokumentacija za povezovanje AZD s storitvami Microsoft Foundry
- **Vzorci uvajanja modelov umetne inteligence**: Podroben vodnik za izbiro in konfiguracijo modelov ter strategije uvajanja v produkcijo
- **Praktična delavnica o umetni inteligenci**: 2–3&#45;urna praktična delavnica za pretvorbo aplikacij umetne inteligence v rešitve, ki jih je mogoče uvesti z AZD
- **Najboljše prakse za produkcijsko umetno inteligenco**: Vzorci, pripravljeni za podjetja, za prilagajanje, spremljanje in zaščito delovnih obremenitev umetne inteligence
- **Vodnik za odpravljanje težav z umetno inteligenco**: Celovito odpravljanje težav z modeli Microsoft Foundry, storitvami Cognitive Services in uvajanjem umetne inteligence
- **Galerija predlog za umetno inteligenco**: Izbrana zbirka predlog Microsoft Foundry z ocenami zahtevnosti
- **Gradiva za delavnico**: Celovita struktura delavnice s praktičnimi vajami in referenčnimi gradivi

#### Izboljšano
- **Struktura datoteke README**: Osredotočena na razvijalce umetne inteligence, s podatki o 45&#45;odstotnem zanimanju skupnosti na Discordu Microsoft Foundry
- **Učne poti**: Posebna učna pot za razvijalce umetne inteligence ob tradicionalnih poteh za študente in inženirje DevOps
- **Priporočila za predloge**: Izbrane predloge umetne inteligence, med njimi azure&#45;search&#45;openai&#45;demo, contoso&#45;chat in openai&#45;chat&#45;app&#45;quickstart
- **Vključevanje skupnosti**: Izboljšana podpora skupnosti Discord s kanali in razpravami, namenjenimi umetni inteligenci

#### Poudarek na varnosti in produkciji
- **Vzorci upravljane identitete**: Konfiguracije avtentikacije in varnosti, specifične za umetno inteligenco
- **Optimizacija stroškov**: Spremljanje porabe žetonov in nadzor proračuna za delovne obremenitve umetne inteligence
- **Uvajanje v več regijah**: Strategije za globalno uvajanje aplikacij umetne inteligence
- **Spremljanje učinkovitosti**: Meritve, specifične za umetno inteligenco, in integracija Application Insights

#### Kakovost dokumentacije
- **Linearna struktura tečaja**: Logično napredovanje od začetniških do naprednih vzorcev uvajanja umetne inteligence
- **Preverjeni URL&#45;ji**: Vse zunanje povezave do repozitorijev so preverjene in dosegljive
- **Popolna referenčna dokumentacija**: Vse notranje povezave do dokumentacije so preverjene in delujoče
- **Pripravljenost za produkcijo**: Vzorci uvajanja v podjetjih s primeri iz resničnega sveta

### [v2.0.0] - 2025-09-09

#### Večje spremembe – prenova repozitorija in profesionalna izboljšava
**Ta različica prinaša obsežno prenovo strukture repozitorija in predstavitve vsebine.**

#### Dodano
- **Strukturiran učni okvir**: Vse strani dokumentacije zdaj vključujejo razdelke Uvod, Učni cilji in Učni rezultati
- **Navigacijski sistem**: Dodane so povezave do prejšnje/in naslednje lekcije v vsej dokumentaciji za vodeno napredovanje pri učenju
- **Učni vodnik**: Celovit study&#45;guide&#46;md z učnimi cilji, praktičnimi vajami in gradivi za preverjanje znanja
- **Profesionalna predstavitev**: Vse ikone emodžijev so odstranjene za večjo dostopnost in profesionalen videz
- **Izboljšana struktura vsebine**: Boljša organizacija in potek učnih gradiv

#### Spremenjeno
- **Oblika dokumentacije**: Vsa dokumentacija je poenotena z dosledno strukturo, osredotočeno na učenje
- **Potek navigacije**: Uvedeno je logično napredovanje skozi vsa učna gradiva
- **Predstavitev vsebine**: Dekorativni elementi so odstranjeni in nadomeščeni z jasno, profesionalno obliko
- **Struktura povezav**: Vse notranje povezave so posodobljene, da podpirajo novi navigacijski sistem

#### Izboljšano
- **Dostopnost**: Odvisnosti od emodžijev so odstranjene za boljšo združljivost z bralniki zaslona
- **Profesionalen videz**: Čista predstavitev v akademskem slogu, primerna za učenje v podjetjih
- **Učna izkušnja**: Strukturiran pristop z jasnimi cilji in rezultati za vsako lekcijo
- **Organizacija vsebine**: Boljši logični potek in povezave med sorodnimi temami

### [v1.0.0] - 2025-09-09

#### Začetna izdaja – celovit učni repozitorij AZD

#### Dodano
- **Osnovna struktura dokumentacije**
  - Celotna zbirka vodnikov za začetek
  - Celovita dokumentacija za uvajanje in pripravo infrastrukture
  - Podrobni viri za odpravljanje težav in vodniki za razhroščevanje
  - Orodja in postopki za preverjanje pred uvajanjem

- **Modul za začetek**
  - Osnove AZD&#58; ključni koncepti in terminologija
  - Vodnik za namestitev&#58; navodila za namestitev glede na platformo
  - Vodnik za konfiguracijo&#58; nastavitev okolja in avtentikacija
  - Vadnica za prvi projekt&#58; praktično učenje po korakih

- **Modul za uvajanje in pripravo infrastrukture**
  - Vodnik za uvajanje&#58; dokumentacija celotnega poteka dela
  - Vodnik za pripravo infrastrukture&#58; infrastruktura kot koda z Bicep
  - Najboljše prakse za uvajanje v produkcijo
  - Vzorci večstoritvene arhitekture

- **Modul za preverjanje pred uvajanjem**
  - Načrtovanje zmogljivosti&#58; preverjanje razpoložljivosti virov Azure
  - Izbira SKU&#58; celovit vodnik po ravneh storitev
  - Preverjanja pred zagonom&#58; avtomatizirani skripti za preverjanje (PowerShell in Bash)
  - Orodja za ocenjevanje stroškov in načrtovanje proračuna

- **Modul za odpravljanje težav**
  - Pogoste težave&#58; pogosto pojavljajoče se težave in rešitve
  - Vodnik za razhroščevanje&#58; sistematične metodologije za odpravljanje težav
  - Napredne diagnostične tehnike in orodja
  - Spremljanje in optimizacija učinkovitosti

- **Viri in reference**
  - Plonk list ukazov&#58; hiter pregled osnovnih ukazov
  - Slovarček&#58; celovit pregled terminologije in kratic
  - Pogosta vprašanja&#58; podrobni odgovori na pogosta vprašanja
  - Povezave do zunanjih virov in stiki s skupnostjo

- **Primeri in predloge**
  - Primer preproste spletne aplikacije
  - Predloga za uvajanje statičnega spletnega mesta
  - Konfiguracija vsebniške aplikacije
  - Vzorci integracije podatkovnih zbirk
  - Primeri arhitekture mikrostoritev
  - Izvedbe brezstrežniških funkcij

#### Funkcije
- **Podpora za več platform**: Vodniki za namestitev in konfiguracijo za Windows, macOS in Linux
- **Različne ravni znanja**: Vsebine za vse, od študentov do profesionalnih razvijalcev
- **Praktična usmerjenost**: Praktični primeri in scenariji iz resničnega sveta
- **Celovita pokritost**: Od osnovnih konceptov do naprednih vzorcev za podjetja
- **Varnost na prvem mestu**: Najboljše varnostne prakse so vključene v vse vsebine
- **Optimizacija stroškov**: Smernice za stroškovno učinkovito uvajanje in upravljanje virov

#### Kakovost dokumentacije
- **Podrobni primeri kode**: Praktični in preizkušeni vzorci kode
- **Navodila po korakih**: Jasne in uporabne smernice
- **Celovito obravnavanje napak**: Odpravljanje pogostih težav
- **Vključevanje najboljših praks**: Industrijski standardi in priporočila
- **Združljivost različic**: Posodobljeno z najnovejšimi storitvami Azure in funkcijami azd

## Načrtovane prihodnje izboljšave

### Različica 3&#46;1&#46;0 (Načrtovano)
#### Razširitev platforme umetne inteligence
- **Podpora za več modelov**: Vzorci integracije za Hugging Face, Azure Machine Learning in modele po meri
- **Ogrodja agentov umetne inteligence**: Predloge za uvajanje LangChain, Semantic Kernel in AutoGen
- **Napredni vzorci RAG**: Možnosti vektorskih podatkovnih zbirk poleg Azure AI Search (Pinecone, Weaviate itd&#46;)
- **Opazljivost umetne inteligence**: Izboljšano spremljanje učinkovitosti modelov, porabe žetonov in kakovosti odgovorov

#### Izkušnja razvijalcev
- **Razširitev za VS Code**: Integrirano razvojno okolje AZD in Microsoft Foundry
- **Integracija GitHub Copilot**: Ustvarjanje predlog AZD s pomočjo umetne inteligence
- **Interaktivne vadnice**: Praktične vaje programiranja s samodejnim preverjanjem za scenarije umetne inteligence
- **Videovsebine**: Dodatne videovadnice za vizualne učence, osredotočene na uvajanje umetne inteligence

### Različica 4&#46;0&#46;0 (Načrtovano)
#### Vzorci umetne inteligence za podjetja
- **Okvir upravljanja**: Upravljanje modelov umetne inteligence, skladnost in revizijske sledi
- **Večnajemniška umetna inteligenca**: Vzorci za zagotavljanje storitev umetne inteligence več strankam v izoliranih okoljih
- **Uvajanje umetne inteligence na robu**: Integracija z Azure IoT Edge in primerki vsebnikov
- **Hibridna umetna inteligenca v oblaku**: Vzorci za večoblačno in hibridno uvajanje delovnih obremenitev umetne inteligence

#### Napredne funkcije
- **Avtomatizacija cevovodov umetne inteligence**: Integracija MLOps s cevovodi Azure Machine Learning
- **Napredna varnost**: Vzorci ničelnega zaupanja, zasebne končne točke in napredna zaščita pred grožnjami
- **Optimizacija učinkovitosti**: Napredne strategije prilagajanja in skaliranja za aplikacije umetne inteligence z visoko prepustnostjo
- **Globalna distribucija**: Vzorci dostave vsebine in robnega predpomnjenja za aplikacije umetne inteligence

### Različica 3&#46;0&#46;0 (Načrtovano) – Nadomeščeno s trenutno izdajo
#### Predlagane dopolnitve – zdaj vključene v v3&#46;0&#46;0
- ✅ **Vsebine s poudarkom na umetni inteligenci**: Celovita integracija Microsoft Foundry (Dokončano)
- ✅ **Interaktivne vadnice**: Praktična delavnica o umetni inteligenci (Dokončano)
- ✅ **Modul za napredno varnost**: Varnostni vzorci, specifični za umetno inteligenco (Dokončano)
- ✅ **Optimizacija zmogljivosti**: Strategije za prilagajanje delovnih obremenitev umetne inteligence (Dokončano)

### Različica 2.1.0 (Načrtovano) - Delno izvedeno v različici 3.0.0
#### Manjše izboljšave – nekatere dokončane v trenutni izdaji
- ✅ **Dodatni primeri**: Scenariji uvajanja, osredotočeni na umetno inteligenco (Dokončano)
- ✅ **Razširjena pogosta vprašanja**: Vprašanja in odpravljanje težav, povezana z umetno inteligenco (Dokončano)
- **Integracija orodij**: Izboljšani vodniki za integracijo z IDE-ji in urejevalniki
- ✅ **Razširjeno spremljanje**: Vzorci spremljanja in opozarjanja, specifični za umetno inteligenco (Dokončano)

#### Še načrtovano za prihodnjo izdajo
- **Dokumentacija, prilagojena mobilnim napravam**: Odzivna zasnova za učenje na mobilnih napravah
- **Dostop brez povezave**: Paketi dokumentacije za prenos
- **Izboljšana integracija z IDE-ji**: Razširitev za VS Code za poteke dela AZD + AI
- **Nadzorna plošča skupnosti**: Meritve skupnosti in spremljanje prispevkov v realnem času

## Prispevanje v dnevnik sprememb

### Poročanje o spremembah
Ko prispevate v to skladišče, poskrbite, da bodo vnosi v dnevnik sprememb vsebovali:

1. **Številko različice**: Po semantičnem določanju različic (major.minor.patch)
2. **Datum**: Datum izdaje ali posodobitve v obliki YYYY-MM-DD
3. **Kategorijo**: Dodano, Spremenjeno, Opusteno, Odstranjeno, Popravljeno, Varnost
4. **Jasen opis**: Kratek opis spremembe
5. **Oceno vpliva**: Kako spremembe vplivajo na obstoječe uporabnike

### Kategorije sprememb

#### Dodano
- Nove funkcije, razdelki dokumentacije ali zmožnosti
- Novi primeri, predloge ali učni viri
- Dodatna orodja, skripte ali pripomočki

#### Spremenjeno
- Spremembe obstoječe funkcionalnosti ali dokumentacije
- Posodobitve za večjo jasnost ali natančnost
- Prestrukturiranje vsebine ali organizacije

#### Opusteno
- Funkcije ali pristopi, ki se postopoma umikajo
- Razdelki dokumentacije, predvideni za odstranitev
- Metode, za katere obstajajo boljše alternative

#### Odstranjeno
- Funkcije, dokumentacija ali primeri, ki niso več ustrezni
- Zastarele informacije ali opuščeni pristopi
- Podvojena ali združena vsebina

#### Popravljeno
- Popravki napak v dokumentaciji ali kodi
- Odprava prijavljenih težav ali problemov
- Izboljšave natančnosti ali funkcionalnosti

#### Varnost
- Izboljšave ali popravki, povezani z varnostjo
- Posodobitve najboljših varnostnih praks
- Odprava varnostnih ranljivosti

### Smernice za semantično določanje različic

#### Glavna različica (X.0.0)
- Nezdružljive spremembe, ki zahtevajo ukrepanje uporabnika
- Obsežno prestrukturiranje vsebine ali organizacije
- Spremembe, ki spreminjajo temeljni pristop ali metodologijo

#### Manjša različica (X.Y.0)
- Nove funkcije ali dodana vsebina
- Izboljšave, ki ohranjajo združljivost za nazaj
- Dodatni primeri, orodja ali viri

#### Popravna različica (X.Y.Z)
- Popravki napak in popravki
- Manjše izboljšave obstoječe vsebine
- Pojasnila in manjše izboljšave

## Povratne informacije in predlogi skupnosti

Aktivno spodbujamo povratne informacije skupnosti za izboljšanje tega učnega gradiva:

### Kako posredovati povratne informacije
- **Težave na GitHubu**: Prijavite težave ali predlagajte izboljšave (Dobrodošle so tudi težave, povezane z umetno inteligenco)
- **Razprave na Discordu**: Delite zamisli in sodelujte s skupnostjo Microsoft Foundry
- **Zahtevki za vključitev sprememb**: Neposredno prispevajte izboljšave vsebine, zlasti predlog in vodnikov za umetno inteligenco
- **Discord Microsoft Foundry**: Sodelujte v #kanalu Azure za razprave o AZD + AI
- **Forumi skupnosti**: Sodelujte v širših razpravah za razvijalce Azure

### Kategorije povratnih informacij
- **Natančnost vsebine o umetni inteligenci**: Popravki informacij o integraciji in uvajanju storitev umetne inteligence
- **Učna izkušnja**: Predlogi za izboljšanje učnega poteka za razvijalce umetne inteligence
- **Manjkajoča vsebina o umetni inteligenci**: Zahteve za dodatne predloge, vzorce ali primere za umetno inteligenco
- **Dostopnost**: Izboljšave za različne učne potrebe
- **Integracija orodij za umetno inteligenco**: Predlogi za boljšo integracijo v razvojne poteke dela z umetno inteligenco
- **Vzorci za produkcijsko umetno inteligenco**: Zahteve za vzorce uvajanja umetne inteligence v podjetjih

### Zaveza glede odzivnega časa
- **Odziv na težave**: V 48 urah po prijavi težav
- **Zahteve za funkcije**: Ocena v enem tednu
- **Prispevki skupnosti**: Pregled v enem tednu
- **Varnostne težave**: Takojšnja prednostna obravnava s hitrim odzivom

## Urnik vzdrževanja

### Redne posodobitve
- **Mesečni pregledi**: Preverjanje natančnosti vsebine in veljavnosti povezav
- **Četrtletne posodobitve**: Večji dodatki k vsebini in izboljšave
- **Polletni pregledi**: Celovito prestrukturiranje in izboljšave
- **Letne izdaje**: Večje posodobitve različic z obsežnimi izboljšavami

### Spremljanje in zagotavljanje kakovosti
- **Samodejno testiranje**: Redno preverjanje primerov kode in povezav
- **Vključevanje povratnih informacij skupnosti**: Redno upoštevanje predlogov uporabnikov
- **Posodobitve tehnologije**: Usklajevanje z najnovejšimi storitvami Azure in izdajami azd
- **Pregledi dostopnosti**: Redni pregledi načel vključujočega oblikovanja

## Pravilnik o podpori različic

### Podpora za trenutno različico
- **Najnovejša glavna različica**: Polna podpora z rednimi posodobitvami
- **Prejšnja glavna različica**: Varnostne posodobitve in kritični popravki za 12 mesecev
- **Starejše različice**: Samo podpora skupnosti, brez uradnih posodobitev

### Navodila za selitev
Ob izdaji glavnih različic zagotovimo:
- **Vodnike za selitev**: Navodila za prehod po korakih
- **Opombe o združljivosti**: Podrobnosti o nezdružljivih spremembah
- **Podpora za orodja**: Skripte ali pripomočke za pomoč pri selitvi
- **Podpora skupnosti**: Namenske forume za vprašanja o selitvi

---

**Krmarjenje**
- **Prejšnja lekcija**: [Učni vodnik](resources/study-guide.md)
- **Naslednja lekcija**: Vrnite se na [Glavni README](README.md)

**Ostanite na tekočem**: Spremljajte to skladišče, da boste prejemali obvestila o novih izdajah in pomembnih posodobitvah učnih gradiv.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->