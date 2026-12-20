# Pakeitimų žurnalas – AZD pradedantiesiems

## Įvadas

Šiame pakeitimų žurnale dokumentuojami visi reikšmingi AZD pradedantiesiems saugyklos pakeitimai, atnaujinimai ir patobulinimai. Laikomės semantinio versijavimo principų ir tvarkome šį žurnalą, kad naudotojai galėtų suprasti, kas pasikeitė tarp versijų.

## Mokymosi tikslai

Peržiūrėję šį pakeitimų žurnalą galėsite:
- Sužinoti apie naujas funkcijas ir pridėtą turinį
- Suprasti esamos dokumentacijos patobulinimus
- Stebėti klaidų pataisas ir taisymus, kad informacija būtų tiksli
- Stebėti, kaip laikui bėgant keičiasi mokymosi medžiaga

## Mokymosi rezultatai

Peržiūrėję pakeitimų žurnalo įrašus galėsite:
- Atpažinti naują mokymuisi skirtą turinį ir išteklius
- Suprasti, kurie skyriai atnaujinti ar patobulinti
- Planuoti mokymosi kelią pagal naujausią medžiagą
- Teikti grįžtamąjį ryšį ir pasiūlymus būsimiems patobulinimams

## Versijų istorija

### [Unreleased] - 2026-12-10

#### Pavyzdžių modernizavimas ir patikra
- Užfiksuota azd **1.40.2**, dabartinės vietinių programų priklausomybės ir dabartinės pagrindinės versijos bei minimalios Foundry paketo versijos skirtumas.
- Modernizuotos keturios vietinės programos ir patikrintas dokumentuose aprašytas jų veikimas su Azure: Flask CRUD, šliuzo/produktų užklausos ir susieta telemetrija, SQL patvarusis saugojimas naudojant tinkamą valdomąją tapatybę ir slaptažodžių nereikalaujantis pokalbis su pokalbių istorija.
- Pataisytos mažmeninės prekybos modelio/versijos/SKU numatytosios reikšmės ir pridėta sintetiniu Entra pagrįsta išvadų tikrinimo priemonė su užbaigto atsakymo, tikslaus atsakymo, įterpinių formos, peradresavimo ir privačių klaidų apsaugomis. Dokumentacijos CI vykdomi vienuolika mažmeninės prekybos regresijos testų be Azure kredencialų.
- Sukurtas visas Bookworm dev-container funkcijų atvaizdas ir ištaisytos Docker funkcijos, pasirenkamo Node paketo diegimo bei Azure CLI pakavimo problemos.
- Prisegtos dešimt išorinių saugyklų ir dokumentuoti visi 20 komponentų patikros rezultatai: keturi atvaizdai, du C# API kompiliavimai ir penkios Java modulių kūrimo/testų patikros baigtos; devyni vienetai liko užblokuoti.

#### Dokumentacija ir mokymosi kelias
- Susieta [pavyzdžio patikros ataskaita](examples/VALIDATION.md) iš kurso ir skyriaus įvesties taškų, o istorinių skyrių peržiūros atskirtos nuo naujai atliktų pavyzdžių patikrų.
- Atnaujinti [mokymosi vadovas](resources/study-guide.md) ir pradedantiesiems skirti trumpieji pradžios vadovai, kuriuose vietoj archyvuotų užduočių šablonų naudojamas prižiūrimas Flask pavyzdys.
- Atskirti vykdomi vietiniai taikomieji programiniai sprendimai, mažmeninės prekybos rezervuotos vietos, išorinių šaltinių kompiliavimas, modelio išvados ir pasirengimo gamybai darbai.
- Dokumentuoti penki atskiri išorinio diegimo planai, tik sintetiniai įvesties duomenys, autentifikavimas be slaptažodžio ir aiškiai priskirta išteklių valymo atsakomybė.

#### Apribojimai ir privatumas
- Visas kelių regionų mažmeninės prekybos išteklių parengimas tebėra blokuojamas dėl paslaugos pajėgumo ir apribojimo paslaugos pusėje. Sėkmingas atsargų/įterpinių išvadų atlikimas nepatvirtina visos mažmeninės prekybos programos veikimo.
- Numatytas dev-container kūrimas po sukūrimo susidūrė su viešo PyPI TLS klaidomis; aiškiai nurodytas ir sertifikatą patikrinantis veidrodinės saugyklos kelias veikė. Privilegijuota Docker-in-Docker vykdymo aplinka ir interaktyvus Codespaces paleidimas nebuvo išbandyti.
- Išorinio kūrimo patikroms naudotas švarus viešas šaltinio kodas, o alternatyvūs viešieji paketų perdavimo būdai buvo aiškiai pažymėti; nebuvo naudojami išoriniai debesijos diegimai, privatūs duomenys, saugomi API raktai ar slaptažodžiai.
- Viešuose įrašuose nenurodomi privačių paskyrų/išteklių identifikatoriai, galinių punktų reikšmės, aplinkos duomenų išklotinės, žetonai, modelio išvestys ir vektoriai. Archyvuotos nuorodos ir senesni pakeitimų žurnalo įrašai yra istoriniai, o ne dabartinės diegimo rekomendacijos.
- Atskirai patvirtintas mažmeninės prekybos išteklių valymas baigtas, aiškiai patikrinus, kad išteklių grupės nebėra. Speciali pokalbių Foundry grupė tebėra ir yra išsaugota; pradinių laikinųjų grupių ir nenaudojamos atsarginės grupės nebėra. Ištrynimas nebuvo pateiktas pakartotinai, taip pat nebuvo ištrinti nesusiję ištekliai ar išvalyti minkštojo ištrynimo duomenys.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry plėtinio 1.0 versija dabar yra visuotinai prieinama

Šis `microsoft.foundry` 1.0 paketas yra **išleistas ir visuotinai prieinamas**, kaip paskelbta [2026 m. lapkričio 5 d.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurse dabar mokoma išleistos GA darbo eigos, o ne būsimos versijos. Pradėkite naudoti AZD **1.37.0 arba naujesnę versiją** ir `azd ext install microsoft.foundry`.

#### Prieinama šiame kurso atnaujinime
- Angliškose gairėse GA paketas nurodomas kaip numatytasis diegimo būdas ir paaiškinama, kad jo pagrindiniai plėtiniai turi septynias nepriklausomai versijuojamas dalis.
- A [priglobtų agentų apžvalga](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) apima aukštesnio lygio Python Agent Framework Responses API pavyzdį, dabartinį uv, Python 3.13 ar naujesnę versiją, naujo/arba esamo projekto pasirinkimą, modelio pakartotinį naudojimą ir peržiūrą `azure.yaml`.
- Vietinės aplinkos perkėlimo į debesį darbo eiga apima Agent Inspector bandymus, Azure pagrįstų modelio iškvietimų sąnaudas, nuotolinį kodo kūrimą, iškviestą diegimą, debesijos sekimą, diegimo peržiūrą, žurnalus ir diagnostiką.
- Atskirose vertinimo gairėse aprašomas duomenų rinkinių generavimas ir peržiūra/vertinimo kriterijai, įvardyto vertinimo konfigūravimas, išteklių registravimas ir rezultatų tikrinimas. Senesnės vertinimo/optimizavimo instrukcijos yra migravimo istorija, o ne dabartinės versijos atskaitos taškas.
- Foundry CI/ir CD gairėse aprašomas vykdyklės plėtinio diegimas, autentifikuotas diegimas, vertinimo išteklių/prieiga ir aiškūs kokybės vartai.
- Išteklių valymo gairėse atskiriami naujai sukurti ir pakartotinai naudojami Foundry projektai. Dirbtuvių medžiagoje pateikiama nuoroda į atskirą GA užduotį, nepakeičiant konkretiems pavyzdžiams skirtų testų.
- Kurso naršymas, mokymosi tikslai, parengiamieji reikalavimai, atmintinė, DUK ir mokymosi vadovas atnaujinti pagal GA darbo eigą. Automatiškai sugeneruoti vertimai rankiniu būdu neredaguojami.

#### Peržiūros apimtis
- Paremta GA pranešimu, susietomis Microsoft Learn gairėmis ir aukštesnio lygio pavyzdžio konfigūracija. Nebuvo vykdomas tiesioginis Azure išteklių parengimas, diegimas, modelio iškvietimas ar vertinimas.
- Tai, kad paketas yra GA, nereiškia, kad GA statusą turi kiekviena pasirenkama funkcija, nepriklausomas plėtinys ar SDK, ir nepatvirtina, kad pavyzdžiai tinkami gamybai.

### [v3.24.0]- 2026-11-04

#### Pataisyta
- Sutaisyta anglų kalbos kurso naršymo struktūra, perkeltų puslapių keliai, trūkstamos žymės ir pasenusios išorinės nuorodos, įskaitant 2 skyriaus nuorodą į gamybinio DI vadovą.
- Dabartinės gairės peržiūrėtos pagal paskelbtas AZD 1.37.2, agents 1.0.0-beta.23 ir evaluations 1.0.0-beta.2 versijas. Dokumentuota atskira `azd ai eval` darbo eiga ir optimizavimo konfigūracijos perkėlimas.
- Pataisytos nepalaikomos CLI vėliavėlės, autentifikavimo ribos, paprastojo teksto aplinkos/slaptųjų duomenų gairės, infrastruktūros naujinimai, modelio konfigūracija ir destruktyvaus atkūrimo pavyzdžiai.
- Dirbtuvių medžiaga atnaujinta pagal dabartinį AI Agents pavyzdį, įskaitant realias kabliukų funkcijas, konfigūracijos įvestis, vertinimo testus, raudonosios komandos bandymų pradžios taškus ir stebimumą.
- Pataisyti teiginiai apie pavyzdžių įgyvendinimą ir sutvarkytos susijusios programos/infrastruktūros/konfigūracijos problemos. Mažmeninės prekybos architektūros medžiaga aiškiai atskirta nuo visos veikiančios programos.
- Atkurta CodeQL kalbų matrica, dev-container aplinkai parinkta palaikoma Node.js 24 versija, o sąrankos tikrintuvai pakeisti taip, kad praneštų apie nesėkmingas versijų komandas.

#### Pridėtas
- tik anglų kalba veikiantis nuorodų/žymių tikrintuvas be interneto, regresijos testai ir dokumentacijos darbo eiga, kuri taip pat griežtuoju režimu sukuria dirbtuvių medžiagą. Automatiškai sugeneruoti vertimai ir išversti vaizdai neįtraukiami.

#### Patikros apimtis
- Šaltinio kodo, sintaksės, konfigūracijos, vietinio veikimo ir tinklo nuorodų patikros nepatvirtina, kad Azure galima tiesiogiai įdiegti, taip pat nepatvirtina kvotų, RBAC, regioninio modelių prieinamumo, atsiskaitymo, saugos reikalavimų laikymosi ar pasirengimo gamybai.
- Toliau pateikti senesni įrašai yra istoriniai, o ne dabartinės komandų ar versijų instrukcijos.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 atnaujinimas: versijų aktualumo patikra
**Šioje versijoje kursas dar kartą patikrintas pagal `azd` `1.27.1` (2026 m. liepos mėn. naujausią stabilią versiją) ir dabartinį peržiūros etapo AI agentų plėtinį `azure.ai.agents` `1.0.0-beta.5`, atnaujinant visas antraštes „patikrinta pagal“ po 1.26.0, 1.27.0 ir 1.27.1 versijų išleidimo.**

#### Pakeitimai
- **✅ Atnaujintas patikros atskaitos taškas** iš `azd 1.25.6` (2026 m. birželio) į `azd 1.27.1` (2026 m. liepos) pagrindiniame README, visų skyrių README failuose, 1 skyriaus dev-container pamokoje (įskaitant prisegtų versijų pavyzdžius), 4 skyriaus pasirinktinių šablonų pamokoje, 5 skyriaus kelių agentų pamokoje ir dirbtuvių dokumentuose
- **🤖 Atnaujintas 2 skyriaus atskaitos taškas** iš `azd 1.23.12` (2026 m. kovo) į `azd 1.27.1` visuose `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, taip pat atnaujintos patikros pastabų datos į 2026-07-13 `microsoft-foundry-integration.md`; patikros pastabų datos atnaujintos į 2026-07-13
- **🧩 Atnaujintas AI agentų plėtinys** iš `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` į dabartinę `1.0.0-beta.5` versiją 2 skyriaus README ir `agents.md`
- **🧪 Dirbtuvių patikros pavyzdžio** (`azd version` išvestis) atnaujinta į `1.27.1`

#### Pastabos apie susijusius azd leidimus (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Go palaikymas Azure Functions Flex Consumption, `azd config sub-filter` kiekvieno nuomotojo prenumeratų filtrai, savarankiški plėtinių paketai (`azd x pack --bundle`), ir `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry projektų modeliavimas/agentai tiesiogiai `azure.yaml` (be Bicep/be Terraform vykdomoje init komandoje), konteinerių diegimo palaikymas App Service (`host: appservice` + `language: docker`), tiesioginės `-s/--source` komandos `azd extension` komandoms ir `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` vėliavėlė, skirta `azd extension install`, pasenę modeliai pagal numatytuosius nustatymus neįtraukiami į kvotų raginimus, taip pat ištaisytos kelios klaidos/pagal numatytuosius nustatymus neįtraukiami į kvotų raginimus, taip pat ištaisytos kelios klaidos

#### Atnaujinti failai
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

#### Spragų pradedantiesiems užpildymas #2: šablonų kūrimas, dev-container aplinkos, Pulumi, Azure DevOps, paslaugų subjektai ir kita
**Šioje versijoje užpildomos likusios vidutinio lygio spragos, nustatytos atliekant azd aprėpties analizę: kaip kurti ir publikuoti savo šabloną, atkartojamos dev-container aplinkos ir/Codespaces aplinkos, Pulumi infrastruktūros teikėjas, Azure DevOps CI/ir CD apžvalga, autentifikavimas naudojant paslaugos subjektą, prieglobos aplinkos pasirinkimo gairės (AKS/ir Spring Apps), `azd restore`/`azd package` paaiškinimai, kabliukų klaidų apdorojimas ir komandos/bendros aplinkos praktika.**

#### Pridėta
- **🧱 Nauja 4 skyriaus pamoka** `docs/chapter-04-infrastructure/custom-templates.md` — kaip kurti savo azd šabloną: privaloma struktūra (`azure.yaml`, `infra/`, `src/`), `metadata.template` laukas, infrastruktūros parametrizavimas naudojant `uniqueString()` ištekliaus žetoną ir `azd-env-name` žymą, vietinis testavimas su `azd init --template <local-path>`, publikavimas GitHub ir pateikimas į Awesome AZD galeriją
- **📦 Nauja 1 skyriaus pamoka** `docs/chapter-01-foundation/dev-containers.md` — atkuriamos azd aplinkos naudojant Dev Containers ir GitHub Codespaces: minimalus `.devcontainer/devcontainer.json` naudojant oficialią `ghcr.io/azure/azure-dev/azd` funkciją, konkrečiai kalbai skirtas funkcijas, `docker-in-docker` konteinerių prieglobos aplinkoms skirtą funkciją ir `azd auth login --use-device-code` nuotolinio prisijungimo funkciją
- **🧩 Pulumi naudojant azd** skyriuje `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi aplankų struktūra, stekai, susieti su azd aplinkomis, privalomos išvestys/žymėjimas ir identiška `azd up` / `azd down` darbo eiga
- **🎯 Prieglobos aplinkos pasirinkimo gairės** skyriuje `docs/chapter-04-infrastructure/provisioning.md` — pradedantiesiems skirtas palyginimas `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ir `springapp`, su gairėmis, kada rinktis AKS arba Azure Spring Apps
- **🛠️ Azure DevOps CI/ir CD apžvalga** skyriuje `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, paslaugos ryšys naudojant darbo krūvio tapatybės federaciją (OIDC), sugeneruoti `azure-dev.yml`ir kintamųjų grupės sąranka
- **🔑 Paslaugų subjektai (4 šablonas)** pridėtas prie `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, neinteraktyvus autentifikavimas `azd auth login` naudojant kliento slaptąjį raktą arba federuotus/OIDC kredencialus, jų naudojimo atvejus ir saugų kredencialų saugojimą
- **🪝 Kabliukų klaidų apdorojimas** poskyryje `docs/chapter-04-infrastructure/deployment-guide.md` — išėjimo kodai ir `set -e`, `continueOnError`, kabliukų bandymas atskirai naudojant `azd hooks run`, konkrečiai OS skirtus apvalkalus ir `--debug`
- **👥 Komandos / bendros aplinkos** skyriuje `docs/chapter-03-configuration/configuration.md` — kas saugoma `.azure/`, ką įtraukti į gitignore, kūrėjų aplinkos `azd env list`/`select`, ir aplinkos reikšmių pateikimas CI/ir CD
- **🧰 `azd restore` ir išplėsti `azd package`** paaiškinimai `resources/cheat-sheet.md` — atkuriamos priklausomybės ir sukuriamas diegti paruoštas artefaktas jo nediegiant

#### Pakeista
- **🧭 4 skyriaus pamokų lentelė** atnaujinta įtraukiant naują pamoką „Savo šablono kūrimas“ (3 pamoka)
- **🧭 1 skyriaus pamokų lentelė** atnaujinta įtraukiant naują pamoką „Dev Containers ir Codespaces“ (5 pamoka); naršymo poraštės susietos tarp `bring-your-own-app.md` ir `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Pradedančiųjų spragų užpildymas: praktinė pamoka apie kelių agentų naudojimą, „Naudokite savo programą“, Terraform ir CI/CD peržiūra
**Ši versija užpildo didžiausias išsamios pradedančiųjų mokymo medžiagos spragas: pridedamos dvi naujos praktinės pamokos (diegti paruošta kelių agentų apžvalga ir azd įtraukimas į esamą programą), pradedantiesiems skirtas įvadas į kabliukus, Terraform su azd skyrius, nuosekli „GitHub Actions“ konvejerio apžvalga, naujųjų peržiūros plėtinių paaiškinimas ir aiškus diegimo patikros kontrolinis sąrašas.**

#### Pridėta
- **🤝 Nauja 5 skyriaus pamoka** `docs/chapter-05-multi-agent/multi-agent-basics.md` — visiškai praktinė, diegti paruošta dviejų agentų apžvalga (koordinatorius + specialistai) naudojant tikrą šabloną (`contoso-creative-writer`), aptariama, kada naudoti kelis agentus, `azd up` darbo eiga, įdiegtų išteklių supratimas, kelių agentų sekimas, pritaikymas ir išvalymas
- **📦 Nauja 1 skyriaus pamoka** `docs/chapter-01-foundation/bring-your-own-app.md` — kaip pridėti azd prie esamo projekto naudojant parinktį `azd init` („naudoti kodą dabartiniame kataloge“), suprasti `azure.yaml` ir `infra/`, `azd infra generate`, aptikti prieglobos aplinką ir diegti naudojant `azd up`
- **🌐 Terraform su azd** skyrius pridėtas prie `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfigūracijos, `.tf` aplankų struktūros, būtinų `AZURE_*` išvesties duomenų ir `azd-env-name` žymėjimo, taip pat tokia pati `azd up` / `azd down` darbo eiga (užpildo spragą: buvo teigiama, kad Terraform palaikomas, bet parodytas tik Bicep)
- **⚙️ Nuosekli „GitHub Actions“ apžvalga** apie `docs/chapter-08-production/production-ai-practices.md` — nuo „GitHub“ saugyklos iki automatizuotų diegimų: `azd pipeline config`, OIDC federaciniai kredencialai (jokių saugomų slaptųjų duomenų), sugeneruota `azure-dev.yml`, taip pat pateiktos rekomendacijos dėl slaptųjų duomenų ir kintamųjų
- **🪝 Pradedantiesiems skirtas įvadas „Dar tik susipažįstate su kabliukais?“** apie `docs/chapter-04-infrastructure/deployment-guide.md` — kas yra kabliukas, kabliukų etapų lentelė, pirmasis paprastas kabliukas ir rankinis kabliukų paleidimas naudojant `azd hooks run`
- **✅ "Kontrolinis sąrašas „Patikrinkite diegimą** pridėtas prie 5 veiksmo, esančio `docs/chapter-01-foundation/first-project.md` — greitasis testas, sveikatos būsenos galinio punkto patikra ir aiškūs sėkmės kriterijai
- **🧩 Naujų peržiūros plėtinių paaiškinimas** `azure.ai.skills` ir `azure.ai.connections` (kas tai yra ir kada juos verta naudoti) skyriuje `docs/chapter-08-production/production-ai-practices.md`

#### Pakeista
- **🧭 5 skyriaus pamokų lentelė** patikslinta: `multi-agent-basics.md` dabar yra 1 pamoka (vienintelė visiškai praktinė pamoka), aiškiai nurodant, kad 2 pamoka pateikta 6 skyriuje, o „Retail“ scenarijus yra architektūros planas, o ne vienos komandos šablonas
- **🧭 1 skyriaus pamokų lentelė** dabar įtraukta nauja pamoka „Naudokite savo programą“ (4 pamoka)
- **🔗 Naršymo poraštės** atnaujintos: `first-project.md` dabar pateikiama nuoroda į `bring-your-own-app.md`

#### Pataisyta
- **🧱 Užpildyta Terraform spraga: buvo teigiama, kad ši priemonė palaikoma, bet tai nebuvo parodyta** — anksčiau kurse buvo minima Terraform palaikymo galimybė, bet ji nebuvo pademonstruota
- **🔀 Pataisytos klaidinančios nuorodos į 5 skyriaus turinį** kurios sudarė įspūdį, kad įgyvendintas visas kelių agentų sprendimas, nors pateiktas tik architektūros planas

#### Atnaujinti failai
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(naujas)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(naujas)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 atnaujinimas, visos agento gyvavimo ciklo komandos ir „Aspire“ pavadinimo pakeitimas
**Šioje versijoje mokymo medžiaga dar kartą patikrinta pagal `azd` `1.25.6` (2026 m. birželio mėn. leidimą) ir `azure.ai.agents` `0.1.40-preview` plėtinį; AI rekomendacijos išplėstos nuo „sukurkite agento struktūrą“ iki viso agento gyvavimo ciklo (testavimas → vertinimas → optimizavimas → tikrinimas → šalinimas), įtraukta nauja `azure.ai.skills` ir `azure.ai.connections` peržiūros plėtiniai, taip pat paminėtas produkto pavadinimo pakeitimas iš „.NET Aspire“ į „Aspire“.**

#### Pridėta
- **🔁 Išsamiai aprašytas visas agento gyvavimo ciklas** pradedantiesiems ir AI inžinieriams skirtuose dokumentuose:
  - `docs/chapter-01-foundation/azd-basics.md` — gyvavimo ciklo lentelė (struktūros sukūrimas → testavimas → matavimas → tobulinimas → tikrinimas → išvalymas) pridėta prie plėtinių ir AI komandų skyriaus
  - `docs/chapter-08-production/production-ai-practices.md` — naujas skyrius „Agentų gyvavimo ciklo valdymas“, kuriame aptariama `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ir `delete --force`
  - `resources/cheat-sheet.md` — AI agentų komandų aprašymas papildytas informacija apie `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ir `delete --force`
- **🧩 Nauji peržiūros plėtiniai** aprašyti: `azure.ai.skills` (pakartotinai naudojami agento įgūdžiai) ir `azure.ai.connections` („Foundry“ ryšiai) įtraukti į plėtinių lentelę ir trumpąją atmintinę
- **⏱️ Atsako laiko rekomendacijos** — `azd ai agent invoke` pavyzdžiuose dabar nurodoma, kad išvedama bendra delsa ir laikas iki pirmojo baito
- **📌 Versijos juosta** pagrindiniame README faile nurodo besimokantiesiems `azd version` ir `azd upgrade`

#### Pakeista
- **✅ Atnaujintas patikros atskaitos taškas** iš `azd 1.23.12` (2026 m. kovo mėn.) į `azd 1.25.6` (2026 m. birželio mėn.) visuose skyrių README failuose ir praktinių užsiėmimų dokumentuose
- **🤖 2 skyriaus pastaba apie plėtinius** atnaujinta iš `azure.ai.agents` `0.1.18-preview` į `0.1.40-preview`
- **🧪 Praktinio užsiėmimo patikros pavyzdžio** (`azd version` išvestis) atnaujinta, kad būtų `1.25.6`
- **🧭 README skyrius „Kas naujo azd šiandien“"** atnaujintas: pabrėžiamas visas agento gyvavimo ciklas, nauji AI plėtiniai ir naujausi patogumo patobulinimai (`azd init` idempotentiškumas, `azd auth login` pasenusių žetonų išvalymas, `azd tool` pirmojo paleidimo raginimas)
- **📖 2 skyriaus agents.md failas (4 parinktis)** dabar besimokantieji nukreipiami į po diegimo naudojamas gyvavimo ciklo komandas, o ne apsiribojama `azd up`

#### Pataisyta
- **🏷️ Produktų pavadinimai** — pridėta pastaba apie „Aspire“ pavadinimo pakeitimą („.NET Aspire“ dabar vadinamas tiesiog „Aspire“); azd palaikymas „Aspire“ nepasikeitė
- **🔎 Tiesioginė leidimo patikra** patvirtinta pagal „Azure Developer CLI“ leidimų sklaidos kanalą: stabili CLI versija `1.25.6` (2026-06-12) ir `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Atnaujinti failai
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

#### Pradedančiųjų įvedimo į darbą paaiškinimai, sąrankos patikra ir galutinis AZD komandų sutvarkymas
**Šioje versijoje tęsiamas AZD 1.23 patikros ciklas ir atnaujinama pradedantiesiems skirta dokumentacija: paaiškinamos AZD autentifikavimo rekomendacijos, pridedami vietinės sąrankos patikros scenarijai, svarbios komandos tikrinamos pagal veikiančią AZD CLI, o už žurnalo ribų pašalinamos paskutinės pasenusios anglų kalbos šaltinio komandų nuorodos.**

#### Pridėta
- **🧪 Pradedančiųjų sąrankos patikros scenarijai** su `validate-setup.ps1` ir `validate-setup.sh` kad besimokantieji galėtų patikrinti, ar turi reikiamus įrankius, prieš pradėdami 1 skyrių
- **✅ Išankstiniai sąrankos patikros veiksmai** pagrindiniame README faile ir 1 skyriaus README faile, kad trūkstamos būtinosios sąlygos būtų aptiktos prieš `azd up`

#### Pakeista
- **🔐 Pradedančiųjų autentifikavimo rekomendacijos** nuosekliai nurodo, kad `azd auth login` yra pagrindinis AZD darbo eigų būdas, o `az login` laikomas pasirenkamu, nebent tiesiogiai naudojamos „Azure CLI“ komandos
- **📚 Įvadinis 1 skyriaus procesas** dabar nurodo besimokantiesiems prieš diegiant, autentifikuojantis ir pirmą kartą diegiant patikrinti vietinę sąranką
- **🛠️ Tikrintuvo pranešimai** dabar aiškiai atskiria privalomus reikalavimus nuo pasirenkamų „Azure CLI“ įspėjimų AZD naudojantiems pradedantiesiems
- **📖 Konfigūracijos, trikčių šalinimo ir pavyzdžių dokumentuose** dabar atskiriama būtina AZD autentifikacija nuo pasirenkamo prisijungimo prie „Azure CLI“, kai anksčiau abu būdai buvo pateikiami be konteksto

#### Pataisyta
- **📋 Likusių angliško šaltinio komandų nuorodos** atnaujintos pagal dabartines AZD formas, įskaitant `azd config show` trumpojoje atmintinėje ir `azd monitor --overview` kai turėta omenyje „Azure Portal“ apžvalgos instrukcija
- **🧭 Teiginiai pradedantiesiems 1 skyriuje** sušvelninti, kad nebūtų žadama, jog visuose šablonuose ir „Azure“ ištekliuose tikrai nebus klaidų arba visada bus galima atkurti ankstesnę būseną
- **🔎 Tiesioginė CLI patikra** patvirtino, kad šiuo metu palaikomos `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, ir `azd down --force --purge`

#### Atnaujinti failai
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

#### AZD 1.23.12 patikra, išplėsta praktinių užsiėmimų aplinka ir atnaujinti AI modeliai
**Šioje versijoje dokumentacija patikrinama pagal `azd` `1.23.12`, atnaujinami pasenę AZD komandų pavyzdžiai, AI modelių rekomendacijos pritaikomos prie dabartinių numatytųjų nuostatų, o praktinių užsiėmimų instrukcijos išplečiamos: be „GitHub Codespaces“, palaikomi ir kūrimo konteineriai bei vietinės kopijos.**

#### Pridėta
- **✅ Patikros pastabos pagrindiniuose skyriuose ir praktinių užsiėmimų dokumentuose** kad besimokantieji žinotų, pagal kurią AZD versiją atlikta patikra, jei naudoja naujesnę ar senesnę CLI versiją
- **⏱️ Diegimo skirtojo laiko rekomendacijos** ilgai diegiamoms AI programoms, naudojančioms `azd deploy --timeout 1800`
- **🔎 Plėtinių tikrinimo veiksmai** su `azd extension show azure.ai.agents` AI darbo eigų dokumentuose
- **🌐 Išplėstos rekomendacijos dėl praktinių užsiėmimų aplinkos** apimančios „GitHub Codespaces“, kūrimo konteinerius ir vietines kopijas su „MkDocs“

#### Pakeista
- **📚 Skyrių įvadų README failuose** dabar nuosekliai nurodoma, kad patikra atlikta pagal `azd 1.23.12` visuose pagrindų, konfigūracijos, infrastruktūros, kelių agentų, parengimo prieš diegimą, trikčių šalinimo ir gamybinės aplinkos skyriuose
- **🛠️ AZD komandų nuorodos** visuose dokumentuose atnaujintos pagal dabartines formas:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` arba `azd env get-value(s)` atsižvelgiant į kontekstą
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` kai turima omenyje „Application Insights“ apžvalga
- **🧪 Peržiūros parengimo pavyzdžiai** supaprastinti, kad atitiktų šiuo metu palaikomą naudojimą, pvz., `azd provision --preview` ir `azd provision --preview -e production`
- **🧭 Praktinių užsiėmimų eiga** atnaujinta, kad besimokantieji galėtų atlikti užduotis „Codespaces“, kūrimo konteineryje arba vietinėje kopijoje, o ne būtų daroma prielaida, kad galima naudoti tik „Codespaces“
- **🔐 Autentifikavimo rekomendacijos** dabar teikia pirmenybę `azd auth login` AZD darbo eigoms, o `az login` laikoma pasirenkama, kai tiesiogiai naudojamos „Azure CLI“ komandos

#### Pataisyta
- **🪟 „Windows“ diegimo komandos** suvienodintos pagal dabartinį `winget` paketo pavadinimo rašymą diegimo vadove
- **🐧 „Linux“ diegimo instrukcijos** pataisytos, kad nebūtų nurodomos nepalaikomos konkrečių distribucijų `azd` paketų tvarkyklių komandos; vietoj jų, kai tinkama, pateikiamos nuorodos į leidimų failus
- **📦 DI modelių pavyzdžiai** atnaujinti iš senesnių numatytųjų reikšmių, pvz., `gpt-35-turbo` ir `text-embedding-ada-002` į dabartinius pavyzdžius, pvz., `gpt-4.1-mini`, `gpt-4.1`, ir `text-embedding-3-large`
- **📋 Diegimo ir diagnostikos fragmentai** pataisyti, kad žurnaluose, scenarijuose ir trikčių šalinimo veiksmuose būtų naudojamos dabartinės aplinkos ir būsenos komandos
- **⚙️ „GitHub Actions“ gairės** atnaujintos iš `Azure/setup-azd@v1.0.0` į `Azure/setup-azd@v2`
- **🤖 MCP/„Copilot“ sutikimo gairės** atnaujintos iš `azd mcp consent` į `azd copilot consent list`

#### Patobulinta
- **🧠 DI skyriaus medžiaga** dabar geriau paaiškina peržiūros režimui jautrų `azd ai` veikimą, prisijungimą konkrečiam nuomininkui, dabartinį plėtinių naudojimą ir atnaujintas modelių diegimo rekomendacijas
- **🧪 Praktinių dirbtuvių instrukcijos** dabar pateikia realesnius versijų pavyzdžius ir aiškesnes aplinkos parengimo instrukcijas praktinėms laboratorijoms
- **📈 Gamybos ir trikčių šalinimo dokumentai** dabar geriau atitinka dabartinius stebėsenos, atsarginio modelio ir išlaidų lygio pavyzdžius

#### Atnaujinti failai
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

#### AZD AI CLI komandos, turinio tikrinimas ir šablonų išplėtimas
**Šioje versijoje pateikiama `azd ai`, `azd extension`, taip pat `azd mcp` komandų aprašymas visuose su DI susijusiuose skyriuose, pataisomos neveikiančios nuorodos ir pasenęs agents.md kodas, atnaujinamas trumpasis žinynas ir iš esmės pertvarkomas „Example Templates“ skyrius – pateikiami patikrinti aprašymai ir nauji Azure AI AZD šablonai.**

#### Pridėta
- **🤖 AZD AI CLI apžvalga** 7 failuose (anksčiau buvo tik 8 skyriuje):
  - `docs/chapter-01-foundation/azd-basics.md` — Naujas skyrius „Plėtiniai ir DI komandos“, kuriame pristatoma `azd extension`, `azd ai agent init`ir `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 4 parinktis: `azd ai agent init` su palyginimo lentele (šablono ir manifesto metodai)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Poskyriai „AZD plėtiniai, skirti Foundry“ ir „Pirmiausia agentas – diegimas“
  - `docs/chapter-05-multi-agent/README.md` — Greitosios pradžios vadove dabar pateikiami ir šablonais, ir manifestais pagrįsti diegimo būdai
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Diegimo skyriuje dabar yra `azd ai agent init` parinktis
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Poskyris „AZD AI plėtinio diagnostikos komandos“
  - `resources/cheat-sheet.md` — Naujas skyrius „DI ir plėtinių komandos“ su `azd extension`, `azd ai agent init`, `azd mcp`ir `azd infra generate`
- **📦 Nauji AZD DI pavyzdžių šablonai** aplanke `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG pokalbių programa su „Blazor WebAssembly“, „Semantic Kernel“ ir balso pokalbių palaikymu
  - **azure-search-openai-demo-java** — „Java“ RAG pokalbių programa, naudojanti „Langchain4J“ ir ACA/AKS diegimo parinktys
  - **contoso-creative-writer** — Kelių agentų kūrybinio rašymo programa, naudojanti „Azure AI Agent Service“, „Bing Grounding“ ir „Prompty“
  - **serverless-chat-langchainjs** — Serverless RAG, naudojantis „Azure Functions“, „LangChain.js“ ir „Cosmos DB“, su „Ollama“ vietinės kūrimo aplinkos palaikymu
  - **chat-with-your-data-solution-accelerator** — Įmonėms skirtas RAG spartintuvas su administravimo portalu, „Teams“ integracija ir „PostgreSQL“/„Cosmos DB“ parinktys
  - **azure-ai-travel-agents** — Kelių agentų MCP orkestravimo pavyzdinė programa su serveriais, sukurtais naudojant .NET, Python, Java ir TypeScript
  - **azd-ai-starter** — Minimalus „Azure AI“ infrastruktūros „Bicep“ pradinis šablonas
  - **🔗 Nuoroda į „Awesome AZD AI Gallery“** — Nuoroda į [„awesome-azd“ DI galerija](https://azure.github.io/awesome-azd/?tags=ai) (daugiau nei 80 šablonų)

#### Pataisyta
- **🔗 agents.md naršymo struktūra**: Ankstesnės ir/kitos nuorodos dabar atitinka 2 skyriaus README pamokų tvarką („Microsoft Foundry“ integravimas → Agentai → DI modelio diegimas)
- **🔗 neveikiančios agents.md nuorodos**: `production-ai-practices.md` pataisytos `../chapter-08-production/production-ai-practices.md` (3 vietos)
- **📦 pasenęs agents.md kodas**: Pakeista `opencensus` į `azure-monitor-opentelemetry` + „OpenTelemetry“ SDK
- **🐛 netinkama agents.md API**: Perkelta `max_tokens` iš `create_agent()` į `create_run()` kaip `max_completion_tokens`
- **🔢 agents.md žetonų skaičiavimas**: Apytikris `len//4` įvertis pakeistas į `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Paslaugos pakeistos iš „Cognitive Search + App Service“ į „Azure AI Search + Azure Container Apps“ (numatytasis prieglobos serveris pakeistas 2024 m. spalį)
- **contoso-chat**: Aprašas atnaujintas, kad nurodytų „Azure AI Foundry“ ir „Prompty“ – tai atitinka tikrąjį saugyklos pavadinimą ir technologijų rinkinį

#### Pašalinta
- **ai-document-processing**: Pašalinta neveikiančio šablono nuoroda (saugykla nėra viešai pasiekiama kaip AZD šablonas)

#### Patobulinti
- **📝 agents.md pratimai**: 1 pratime dabar pateikiama laukiama išvestis ir `azd monitor` veiksmas; 2 pratime pateikiamas visas `FunctionTool` registracijos kodas; 3 pratime neaiškios gairės pakeistos konkrečiomis `prepdocs.py` komandomis
- **📚 agents.md ištekliai**: Dokumentacijos nuorodos atnaujintos į dabartinius „Azure AI Agent Service“ dokumentus ir greitosios pradžios vadovą
- **📋 agents.md tolesnių veiksmų lentelė**: Pridėta nuoroda į „AI Workshop Lab“, kad būtų aprėptas visas skyrius

#### Atnaujinti failai
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Kurso naršymo patobulinimas
**Šioje versijoje patobulintas README.md skyrių naršymas, naudojant patobulinto formato lentelę.**

#### Pakeista
- **Kurso žemėlapio lentelė**: Patobulinta – pridėtos tiesioginės nuorodos į pamokas, trukmės įverčiai ir sudėtingumo įvertinimai
- **Aplankų tvarkymas**: Pašalinti nereikalingi seni aplankai (diegimas/, pradžia/, parengimas prieš diegimą/, trikčių šalinimas/)
- **Nuorodų tikrinimas**: Patikrintos visos 21 ir daugiau vidinių nuorodų kurso žemėlapio lentelėje

### [v3.16.0] - 2026-02-05

#### Produktų pavadinimų atnaujinimai
**Šioje versijoje produktų nuorodos atnaujinamos pagal dabartinį „Microsoft“ prekės ženklą.**

#### Pakeista
- **„Microsoft Foundry“ → „Microsoft Foundry“**: Visos nuorodos atnaujintos failuose, kuriuose nėra vertimų
- **„Azure AI Agent Service“ → „Foundry Agents“**: Paslaugos pavadinimas atnaujintas pagal dabartinį prekės ženklą

#### Atnaujinti failai
- `README.md` - Pagrindinis kurso pradžios puslapis
- `changelog.md` - Versijų istorija
- `course-outline.md` - Kurso struktūra
- `docs/chapter-02-ai-development/agents.md` - DI agentų vadovas
- `examples/README.md` - Pavyzdžių dokumentacija
- `workshop/README.md` - Praktinių dirbtuvių pradžios puslapis
- `workshop/docs/index.md` - Praktinių dirbtuvių rodyklė
- `workshop/docs/instructions/*.md` - Visi praktinių dirbtuvių instrukcijų failai

---

### [v3.15.0] - 2026-02-05

#### Esminis saugyklos pertvarkymas: skyrių pavadinimais paremti aplankai
**Šioje versijoje dokumentacija pertvarkyta į atskirus skyrių aplankus, kad būtų lengviau naršyti.**

#### Aplankų pervadinimas
Seni aplankai pakeisti aplankais, kurių pavadinimuose nurodyti skyrių numeriai:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Pridėta nauja: `docs/chapter-05-multi-agent/`

#### Failų perkėlimas
| Failas | Iš | Į |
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
| Visi failai, esantys aplanke pre-deployment | pre-deployment/ | chapter-06-pre-deployment/ |
| Visi trikčių šalinimo failai | troubleshooting/ | chapter-07-troubleshooting/ |

#### Pridėta
- **📚 Skyrių README failai**: Kiekviename skyrių aplanke sukurtas README.md su:
  - mokymosi tikslais ir trukme
  - pamokų lentele su aprašymais
  - greitosios pradžios komandomis
  - nuorodomis į kitus skyrius

#### Pakeista
- **🔗 Atnaujintos visos vidinės nuorodos**: Atnaujinta daugiau nei 78 kelių visuose dokumentacijos failuose
- **🗺️ Pagrindinis README.md**: Kurso žemėlapis atnaujintas pagal naują skyrių struktūrą
- **📝 pavyzdžių/README.md**: Atnaujintos nuorodos į skyrių aplankus

#### Pašalinta
- Sena aplankų struktūra (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Saugyklos pertvarkymas: naršymas pagal skyrius
**Šioje versijoje pridėti skyrių naršymo README failai (pakeista v3.15.0 versijoje).**

---

### [v3.13.0] - 2026-02-05

#### Naujas DI agentų vadovas
**Šioje versijoje pateikiamas išsamus vadovas, kaip diegti DI agentus naudojant „Azure Developer CLI“.**

#### Pridėta
- **🤖 dokumentacijoje/microsoft-foundry/agents.md**: Išsamus vadovas apie:
  - kas yra DI agentai ir kuo jie skiriasi nuo pokalbių robotų
  - tris greitosios pradžios agentų šablonus („Foundry Agents“, „Prompty“, RAG)
  - agentų architektūros šablonus (vieną agentą, RAG, kelis agentus)
  - įrankių konfigūravimą ir tinkinimą
  - stebėseną ir metrikų sekimą
  - išlaidų aspektus ir optimizavimą
  - dažnus trikčių šalinimo atvejus
  - tris praktinius pratimus su sėkmės kriterijais

#### Turinio struktūra
- **Įvadas**: pradedantiesiems skirti agentų pagrindai
- **Greitoji pradžia**: Diekite agentus naudodami `azd init --template get-started-with-ai-agents`
- **Architektūros šablonai**: vaizdinės agentų šablonų diagramos
- **Konfigūracija**: įrankių parengimas ir aplinkos kintamieji
- **Stebėsena**: „Application Insights“ integravimas
- **Pratimai**: nuoseklus praktinis mokymasis (po 20–45 minutes kiekvienam)

---

### [v3.12.0] - 2026-02-05

#### „DevContainer“ aplinkos atnaujinimas
**Šioje versijoje atnaujinama kūrimo konteinerio konfigūracija: pateikiami šiuolaikiniai įrankiai ir geresni numatytieji nustatymai mokymuisi naudotis AZD.**

#### Pakeista
- **🐳 Bazinis atvaizdas**: Atnaujinta iš `python:3.12-bullseye` į `python:3.12-bookworm` (naujausią stabilią „Debian“ versiją)
- **📛 Konteinerio pavadinimas**: Aiškumo dėlei pervadintas iš „Python 3“ į „AZD pradedantiesiems“

#### Pridėta
- **🔧 Naujos „Dev Container“ funkcijos**:
  - `azure-cli` su įjungtu „Bicep“ palaikymu
  - `node:20` (LTS versija AZD šablonams)
  - `github-cli` šablonų valdymui
  - `docker-in-docker` konteinerinių programų diegimui

- **🔌 Prievadų persiuntimas**: Iš anksto sukonfigūruoti prievadai įprastoms kūrimo užduotims:
  - 8000 („MkDocs“ peržiūra)
  - 3000 (žiniatinklio programos)
  - 5000 („Python Flask“)
  - 8080 (API)

- **🧩 Nauji „VS Code“ plėtiniai**:
  - `ms-python.vscode-pylance` - Patobulintas „Python IntelliSense“
  - `ms-azuretools.vscode-azurefunctions` - „Azure Functions“ palaikymas
  - `ms-azuretools.vscode-docker` - Docker palaikymas
  - `ms-azuretools.vscode-bicep` - Bicep kalbos palaikymas
  - `ms-azure-devtools.azure-resource-groups` - Azure išteklių valdymas
  - `yzhang.markdown-all-in-one` - Markdown redagavimas
  - `DavidAnson.vscode-markdownlint` - Markdown tikrinimas
  - `bierner.markdown-mermaid` - Mermaid diagramų palaikymas
  - `redhat.vscode-yaml` - YAML palaikymas (skirta azure.yaml)
  - `eamodio.gitlens` - Git vizualizavimas
  - `mhutchie.git-graph` - Git istorija

- **⚙️ VS Code parametrai**: Pridėti numatytieji Python interpretatoriaus, formatavimo įrašant ir tarpų šalinimo parametrai

- **📦 Atnaujintas requirements-dev.txt**:
  - Pridėtas MkDocs minify papildinys
  - Pridėtas pre-commit kodo kokybei užtikrinti
  - Pridėti Azure SDK paketai (azure-identity, azure-mgmt-resource)

#### Pataisyta
- **Komanda po sukūrimo**: Dabar patikrinama, ar paleidžiant konteinerį įdiegti AZD ir Azure CLI

---

### [v3.11.0] - 2026-02-05

#### Pradedantiesiems pritaikytas README kapitalinis atnaujinimas
**Šioje versijoje gerokai patobulintas README.md, kad jis būtų prieinamesnis pradedantiesiems, taip pat pridėta svarbių išteklių DI kūrėjams.**

#### Pridėta
- **🆚 Azure CLI ir AZD palyginimas**: Aiškiai paaiškinta, kada naudoti kiekvieną įrankį, pateikiant praktinių pavyzdžių
- **🌟 Naudingos AZD nuorodos**: Tiesioginės nuorodos į bendruomenės šablonų galeriją ir prisidėjimo išteklius:
  - [Naudingų AZD šablonų galerija](https://azure.github.io/awesome-azd/) - Daugiau nei 200 paruoštų diegti šablonų
  - [Pateikti šabloną](https://github.com/Azure/awesome-azd/issues) - Bendruomenės indėlis
- **🎯 Trumpasis pradžios vadovas**: Supaprastintas 3 žingsnių pradžios skyrius (Įdiegti → Prisijungti → Diegti)
- **📊 Patirties lygiais pagrįsta naršymo lentelė**: Aiškios rekomendacijos, nuo ko pradėti, atsižvelgiant į kūrėjo patirtį

#### Pakeista
- **README struktūra**: Pertvarkyta pagal laipsniško informacijos pateikimo principą – svarbiausia informacija pateikiama pirmiausia
- **Įžangos skyrius**: Perrašyta, kad būtų paaiškinta „The Magic of `azd up`“ visiškiems pradedantiesiems
- **Pašalintas pasikartojantis turinys**: Pašalintas pasikartojantis trikčių šalinimo skyrius
- **Trikčių šalinimo komandos**: Pataisyta `azd logs` nuoroda, kad būtų naudojama galiojanti `azd monitor --logs`

#### Pataisyta
- **🔐 Autentifikavimo komandos**: Pridėta `azd auth login` ir `azd auth logout` į cheat-sheet.md
- **Netinkamos komandų nuorodos**: Pašalinta likusi `azd logs` iš README trikčių šalinimo skyriaus

#### Pastabos
- **Aprėptis**: Pakeitimai pritaikyti pagrindiniam README.md ir išteklių/cheat-sheet.md
- **Tikslinė auditorija**: Patobulinimai skirti kūrėjams, kurie dar tik susipažįsta su AZD

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI komandų tikslumo atnaujinimas
**Šioje versijoje dokumentacijoje ištaisytos neegzistuojančios AZD komandos, užtikrinant, kad visuose kodo pavyzdžiuose būtų naudojama galiojanti Azure Developer CLI sintaksė.**

#### Pataisyta
- **🔧 Pašalintos neegzistuojančios AZD komandos**: Atliktas išsamus netinkamų komandų auditas ir jos ištaisytos:
  - `azd logs` (neegzistuoja) → pakeista į `azd monitor --logs` arba Azure CLI alternatyvas
  - `azd service` papildomos komandos (neegzistuoja) → pakeista į `azd show` ir Azure CLI
  - `azd infra import/export/validate` (neegzistuoja) → pašalinta arba pakeista tinkamomis alternatyvomis
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` vėliavėlės (neegzistuoja) → pašalinta
  - `azd provision --what-if/--rollback` vėliavėlės (neegzistuoja) → atnaujinta, kad būtų naudojama `--preview`
  - `azd config validate` (neegzistuoja) → pakeista į `azd config list`
  - `azd info`, `azd history`, `azd metrics` (neegzistuoja) → pašalinta

- **📚 Failai, atnaujinti ištaisius komandas**:
  - `resources/cheat-sheet.md`: Iš esmės atnaujinta komandų nuoroda
  - `docs/deployment/deployment-guide.md`: Ištaisytos atkūrimo ir diegimo strategijos
  - `docs/troubleshooting/debugging.md`: Pataisyti žurnalų analizės skyriai
  - `docs/troubleshooting/common-issues.md`: Atnaujintos trikčių šalinimo komandos
  - `docs/troubleshooting/ai-troubleshooting.md`: Pataisytas AZD derinimo skyrius
  - `docs/getting-started/azd-basics.md`: Pataisytos stebėjimo komandos
  - `docs/getting-started/first-project.md`: Atnaujinti stebėjimo ir derinimo pavyzdžiai
  - `docs/getting-started/installation.md`: Pataisyti pagalbos ir versijos pavyzdžiai
  - `docs/pre-deployment/application-insights.md`: Pataisytos žurnalų peržiūros komandos
  - `docs/pre-deployment/coordination-patterns.md`: Pataisytos agentų derinimo komandos

- **📝 Atnaujinta versijos nuoroda**: 
  - `docs/getting-started/installation.md`: Įrašyta vietoje nurodyto `1.5.0` versija pakeista bendrine `1.x.x` su nuoroda į leidimus

#### Pakeista
- **Atkūrimo strategijos**: Dokumentacija atnaujinta, kad atkūrimui būtų naudojamas Git (AZD neturi integruotos atkūrimo funkcijos)
- **Žurnalų peržiūra**: Nuorodos į `azd logs` pakeistos į `azd monitor --logs`, `azd monitor --live`, taip pat Azure CLI komandos
- **Našumo skyrius**: Pašalintos neegzistuojančios lygiagrečiojo/ir inkrementinio diegimo vėliavėlės, pateiktos tinkamos alternatyvos

#### Techninė informacija
- **Galiojančios AZD komandos**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Galiojančios azd monitor vėliavėlės**: `--live`, `--logs`, `--overview`
- **Pašalintos funkcijos**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Pastabos
- **Patikra**: Komandos patikrintos naudojant Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Praktinio kurso užbaigimas ir dokumentacijos kokybės atnaujinimas
**Šioje versijoje užbaigiami interaktyvūs praktinio kurso moduliai, pataisomos visos neveikiančios dokumentacijos nuorodos ir pagerinama bendra turinio kokybė DI kūrėjams, naudojantiems Microsoft AZD.**

#### Pridėta
- **📝 CONTRIBUTING.md**: Naujas prisidėjimo gairių dokumentas, kuriame pateikiama:
  - Aiškios instrukcijos, kaip pranešti apie problemas ir siūlyti pakeitimus
  - Naujo turinio dokumentavimo standartai
  - Kodo pavyzdžių gairės ir įsipareigojimų pranešimų konvencijos
  - Informacija apie bendruomenės įsitraukimą

#### Užbaigta
- **🎯 Praktinio kurso 7 modulis (Apibendrinimas)**: Visiškai užbaigtas apibendrinimo modulis, kuriame pateikiama:
  - Išsami praktinio kurso pasiekimų santrauka
  - Pagrindinių įsisavintų sąvokų skyrius apie AZD, šablonus ir Microsoft Foundry
  - Rekomendacijos, kaip tęsti mokymosi kelią
  - Praktinio kurso iššūkiai su sudėtingumo įvertinimais
  - Bendruomenės atsiliepimų ir pagalbos nuorodos

- **📚 Praktinio kurso 3 modulis (Išskaidymas)**: Atnaujinti mokymosi tikslai, įskaitant:
  - Gaires, kaip aktyvinti GitHub Copilot su MCP serveriais
  - AZD šablono aplankų struktūros supratimą
  - Infrastruktūra kaip kodas (Bicep) organizavimo šablonai
  - Praktinio laboratorinio darbo instrukcijas

- **🔧 Praktinio kurso 6 modulis (Išteklių pašalinimas)**: Užbaigta, įtraukiant:
  - Išteklių išvalymo ir išlaidų valdymo tikslus
  - `azd down` naudojimą, kad infrastruktūrą būtų galima saugiai pašalinti
  - Gaires, kaip atkurti programiškai pašalintas kognityvines paslaugas
  - Papildomas užduotis, skirtas tyrinėti GitHub Copilot ir Azure portalą

#### Pataisyta
- **🔗 Neveikiančių nuorodų taisymai**: Ištaisyta daugiau nei 15 neveikiančių vidinių dokumentacijos nuorodų:
  - `docs/ai-foundry/ai-model-deployment.md`: Pataisyti keliai į microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Pataisyti ai-model-deployment.md ir production-ai-practices.md keliai
  - `docs/getting-started/first-project.md`: Neegzistuojantis cicd-integration.md pakeistas į deployment-guide.md
  - `examples/retail-scenario.md`: Pataisyti DUK ir trikčių šalinimo vadovo keliai
  - `examples/container-app/microservices/README.md`: Pataisyti kurso pagrindinio puslapio ir diegimo vadovo keliai
  - `resources/faq.md` ir `resources/glossary.md`: Atnaujintos nuorodos į DI skyrius
  - `course-outline.md`: Pataisytos nuorodos į instruktoriaus vadovą ir DI praktinio kurso laboratorinius darbus

- **📅 Praktinio kurso būsenos juosta**: Būsena „Kuriama“ pakeista į aktyvaus praktinio kurso būseną su 2026 m. vasario data

- **🔗 Praktinio kurso naršymas**: Pataisytos neveikiančios naršymo nuorodos praktinio kurso README.md faile, kurios vedė į neegzistuojantį lab-1-azd-basics aplanką

#### Pakeista
- **Praktinio kurso pristatymas**: Pašalintas įspėjimas „kuriama“; praktinis kursas jau užbaigtas ir paruoštas naudoti
- **Naršymo nuoseklumas**: Užtikrinta, kad visi praktinio kurso moduliai turėtų tinkamą tarpusavio naršymą
- **Mokymosi kelio nuorodos**: Atnaujintos kryžminės nuorodos į skyrius, kad būtų naudojami teisingi microsoft-foundry keliai

#### Patikrinta
- ✅ Visose anglų kalba parašytose Markdown rinkmenose vidinės nuorodos galioja
- ✅ Praktinio kurso 0–7 moduliai užbaigti ir turi mokymosi tikslus
- ✅ Naršymas tarp skyrių ir modulių veikia tinkamai
- ✅ Turinys pritaikytas DI kūrėjams, naudojantiems Microsoft AZD
- ✅ Visur išlaikyta pradedantiesiems pritaikyta kalba ir struktūra
- ✅ CONTRIBUTING.md pateikia aiškias gaires bendruomenės dalyviams

#### Techninis įgyvendinimas
- **Nuorodų tikrinimas**: Automatizuotu PowerShell scenarijumi patikrintos visos vidinės .md nuorodos
- **Turinio auditas**: Rankiniu būdu peržiūrėtas praktinio kurso išsamumas ir tinkamumas pradedantiesiems
- **Naršymo sistema**: Taikyti nuoseklūs skyrių ir modulių naršymo šablonai

#### Pastabos
- **Aprėptis**: Pakeitimai pritaikyti tik dokumentacijai anglų kalba
- **Vertimai**: Šioje versijoje vertimų aplankai neatnaujinti (vėliau bus sinchronizuojami automatiniai vertimai)
- **Praktinio kurso trukmė**: Dabar visas praktinis kursas suteikia 3–4 valandas praktinio mokymosi

---

### [v3.8.0] - 2025-11-19

#### Pažangi dokumentacija: stebėjimas, sauga ir kelių agentų šablonai
**Šioje versijoje pateikiamos išsamios aukščiausio įvertinimo pamokos apie Application Insights integravimą, autentifikavimo šablonus ir kelių agentų koordinavimą produkcinio diegimo aplinkose.**

#### Pridėta
- **📊 Application Insights integravimo pamoka**: kurioje aptariamas `docs/pre-deployment/application-insights.md`:
  - AZD pagrįstas diegimas su automatiniu parengimu
  - Išsamūs Bicep šablonai, skirti Application Insights ir Log Analytics
  - Veikiančios Python programos su pasirinktiniais telemetrijos duomenimis (Daugiau nei 1 200 eilučių)
  - DI/LLM stebėjimo šablonai (Microsoft Foundry Models žetonų/išlaidų stebėjimas)
  - 6 Mermaid diagramos (architektūra, paskirstytasis sekimas, telemetrijos srautas)
  - 3 praktinės užduotys (įspėjimai, ataskaitų sritys, DI stebėjimas)
  - Kusto užklausų pavyzdžiai ir išlaidų optimizavimo strategijos
  - Tiesioginis metrikų srautinis perdavimas ir derinimas realiuoju laiku
  - 40–50 minučių mokymosi trukmė ir produkcijai paruošti šablonai

- **🔐 Autentifikavimo ir saugos šablonų pamoka**: kurioje aptariami `docs/getting-started/authsecurity.md`:
  - 3 autentifikavimo šablonai (ryšio eilutės, Key Vault, valdoma tapatybė)
  - Išsamūs Bicep infrastruktūros šablonai saugiam diegimui
  - Node.js programos kodas su Azure SDK integravimu
  - 3 išsamios užduotys (valdomos tapatybės įgalinimas, vartotojo priskirta tapatybė, Key Vault rotacija)
  - Geriausia saugos praktika ir RBAC konfigūracijos
  - Trikčių šalinimo vadovas ir išlaidų analizė
  - Produkcijai paruošti autentifikavimo be slaptažodžio šablonai

- **🤖 Kelių agentų koordinavimo šablonų pamoka**: kurioje aptariami `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinavimo šablonai (nuoseklus, lygiagretusis, hierarchinis, įvykiais pagrįstas, konsensuso)
  - Išsamus orkestravimo tarnybos įgyvendinimas (Python/Flask, daugiau nei 1 500 eilučių)
  - 3 specializuotų agentų įgyvendinimai (Tyrėjas, rašytojas, redaktorius)
  - Service Bus integravimas pranešimų eilėms
  - Cosmos DB būsenos valdymas paskirstytosioms sistemoms
  - 6 Mermaid diagramos, vaizduojančios agentų sąveiką
  - 3 pažangios užduotys (laiko limito apdorojimas, pakartojimo logika, grandinės pertraukiklis)
  - Išlaidų išskaidymas ($240-565/mėnesį) ir optimizavimo strategijos
  - Application Insights integravimas stebėjimui

#### Patobulinta
- **Diegimo parengimo skyrius**: Dabar jame pateikiami išsamūs stebėjimo ir koordinavimo šablonai
- **Darbo pradžios skyrius**: Patobulintas profesionaliais autentifikavimo šablonais
- **Parengtis produkcijai**: Išsamiai aptariama viskas nuo saugos iki stebimumo
- **Kurso planas**: Atnaujintas, kad būtų pateiktos nuorodos į naujas pamokas 3 ir 6 skyriuose

#### Pakeista
- **Mokymosi eiga**: Kurso metu geriau integruoti saugos ir stebėjimo klausimai
- **Dokumentacijos kokybė**: Nuosekliai laikomasi aukščiausio įvertinimo standartų (95-97%) naujose pamokose
- **Produkcijos šablonai**: Išsamiai aptariamas įmonių diegimas nuo pradžios iki pabaigos

#### Patobulinta
- **Kūrėjo patirtis**: Aiškus kelias nuo kūrimo iki produkcijos stebėjimo
- **Saugos standartai**: Profesionalūs autentifikavimo ir slaptųjų duomenų valdymo šablonai
- **Stebimumas**: Išsamus Application Insights integravimas su AZD
- **DI darbo krūviai**: Specializuotas Microsoft Foundry Models ir kelių agentų sistemų stebėjimas

#### Patikrinta
- ✅ Visose pamokose pateikiamas veikiantis kodas (ne vien kodo fragmentai)
- ✅ Mermaid diagramos, padedančios vaizdžiai mokytis (iš viso 19 diagramų 3 pamokose)
- ✅ Praktinės užduotys su patikros veiksmais (iš viso 9)
- ✅ Produkcijai paruošti Bicep šablonai, kuriuos galima diegti naudojant `azd up`
- ✅ Išlaidų analizė ir optimizavimo strategijos
- ✅ Trikčių šalinimo vadovai ir geriausia praktika
- ✅ Žinių patikros punktai su patikros komandomis

#### Dokumentacijos įvertinimo rezultatai
- **docs/pre-deployment/application-insights.md**: - Išsamus stebėjimo vadovas
- **docs/getting-started/authsecurity.md**: - Profesionalūs saugos šablonai
- **docs/pre-deployment/coordination-patterns.md**: - Pažangios kelių agentų architektūros
- **Bendras naujas turinys**: - Nuoseklūs aukšti kokybės standartai

#### Techninis įgyvendinimas
- **Application Insights**: Log Analytics + pasirinktinė telemetrija + paskirstytasis sekimas
- **Autentifikavimas**: Valdoma tapatybė + Key Vault + RBAC šablonai
- **Kelių agentų sistema**: Service Bus + Cosmos DB + Container Apps + orkestravimas
- **Stebėsena**: Tiesioginė metrika + Kusto užklausos + įspėjimai + ataskaitų sritys
- **Išlaidų valdymas**: Duomenų atrankos strategijos, saugojimo strategijos, biudžeto kontrolė

### [v3.7.0] - 2025-11-19

#### Dokumentacijos kokybės patobulinimai ir naujas Microsoft Foundry Models pavyzdys
**Šioje versijoje visame saugyklos turinyje gerinama dokumentacijos kokybė ir pateikiamas išsamus Microsoft Foundry Models diegimo pavyzdys su gpt-4.1 pokalbių sąsaja.**

#### Pridėta
- **🤖 Microsoft Foundry Models pokalbių pavyzdys**: Išsamus gpt-4.1 diegimas su veikiančiu įgyvendinimu faile `examples/azure-openai-chat/`:
  - Visa Microsoft Foundry Models infrastruktūra (gpt-4.1 modelio diegimas)
  - Python komandų eilutės pokalbių sąsaja su pokalbių istorija
  - Key Vault integracija, skirta saugiam API rakto saugojimui
  - Žetonų naudojimo sekimas ir išlaidų įvertinimas
  - Spartos ribojimas ir klaidų apdorojimas
  - Išsamus README su 35–45 minučių diegimo vadovu
  - 11 paruoštų naudoti failų (Bicep šablonai, Python programa, konfigūracija)
- **📚 Dokumentacijos pratimai**: Į konfigūravimo vadovą įtraukti praktiniai pratimai:
  - 1 pratimas: kelių aplinkų konfigūravimas (15 minučių)
  - 2 pratimas: darbo su paslaptimis praktika (10 minučių)
  - Aiškūs sėkmės kriterijai ir patikros veiksmai
- **✅ Diegimo patikra**: Diegimo vadove pridėtas patikros skyrius:
  - Sveikatos patikros procedūros
  - Sėkmės kriterijų kontrolinis sąrašas
  - Visų diegimo komandų tikėtini rezultatai
  - Trumpa trikčių šalinimo atmintinė

#### Patobulinta
- **pavyzdžiai/README.md**: Atnaujinta iki A lygio kokybės (93%):
  - azure-openai-chat įtrauktas į visus susijusius skyrius
  - Vietinių pavyzdžių skaičius atnaujintas iš 3 į 4
  - Pridėtas prie AI programų pavyzdžių lentelės
  - Integruotas į greitosios pradžios vadovą pažengusiems pradedantiesiems
  - Pridėtas į Microsoft Foundry šablonų skyrių
  - Atnaujinta palyginimo matrica ir technologijų paieškos skyriai
- **Dokumentacijos kokybė**: Patobulinta nuo B+ (87%) → A- (92%) visame docs aplanke:
  - Prie svarbių komandų pavyzdžių pridėti tikėtini rezultatai
  - Įtraukti konfigūracijos pakeitimų patikros veiksmai
  - Praktiniais pratimais sustiprintas mokymasis darant

#### Pakeista
- **Mokymosi eiga**: Geresnė AI pavyzdžių integracija vidutinio lygio besimokantiesiems
- **Dokumentacijos struktūra**: Praktiškesni pratimai su aiškiais rezultatais
- **Patikros procesas**: Pagrindinėse darbo eigose pridėti aiškūs sėkmės kriterijai

#### Patobulinta
- **Kūrėjo patirtis**: Microsoft Foundry Models diegimas dabar trunka 35–45 minutes (palyginti su 60–90 minučių sudėtingoms alternatyvoms)
- **Išlaidų skaidrumas**: Aiškūs išlaidų įverčiai ($50-200/mėnesį) Microsoft Foundry Models pavyzdžiui
- **Mokymosi kelias**: AI kūrėjai turi aiškų pradžios tašką – azure-openai-chat
- **Dokumentacijos standartai**: Nuosekliai pateikiami tikėtini rezultatai ir patikros veiksmai

#### Patikrinta
- ✅ Microsoft Foundry Models pavyzdys veikia tinkamai su `azd up`
- ✅ Visi 11 įgyvendinimo failų sintaksiškai teisingi
- ✅ README instrukcijos atitinka realią diegimo patirtį
- ✅ Dokumentacijos nuorodos atnaujintos daugiau nei 8 vietose
- ✅ Pavyzdžių rodyklėje tiksliai nurodyti 4 vietiniai pavyzdžiai
- ✅ Lentelėse nėra pasikartojančių išorinių nuorodų
- ✅ Visos navigacijos nuorodos teisingos

#### Techninis įgyvendinimas
- **Microsoft Foundry Models architektūra**: gpt-4.1 + Key Vault + Container Apps šablonas
- **Sauga**: Palaikoma valdoma tapatybė, paslaptys saugomos Key Vault
- **Stebėsena**: Application Insights integracija
- **Išlaidų valdymas**: Žetonų sekimas ir naudojimo optimizavimas
- **Diegimas**: Viena `azd up` komanda visai sąrankai atlikti

### [v3.6.0] - 2025-11-19

#### Didelis atnaujinimas: Container App diegimo pavyzdžiai
**Šioje versijoje pateikiami išsamūs, paruošti naudoti konteinerinių programų diegimo pavyzdžiai, sukurti naudojant Azure Developer CLI (AZD), pateikiama išsami dokumentacija ir integracija į mokymosi kelią.**

#### Pridėta
- **🚀 Container App pavyzdžiai**: Nauji vietiniai pavyzdžiai, esantys `examples/container-app/`:
  - [Pagrindinis vadovas](examples/container-app/README.md): išsami konteinerinių diegimų apžvalga, greitoji pradžia, gamybinės aplinkos ir pažangūs šablonai
  - [Paprasta Flask API](../../examples/container-app/simple-flask-api): pradedantiesiems pritaikyta REST API su mastelio mažinimu iki nulio, sveikatos zondais, stebėsena ir trikčių šalinimu
  - [Mikropaslaugų architektūra](../../examples/container-app/microservices): paruoštas naudoti kelių paslaugų diegimas (API Gateway, Product, Order, User, Notification), asinchroninis susirašinėjimas, Service Bus, Cosmos DB, Azure SQL, paskirstytasis sekimas, mėlynosios ir žaliosios aplinkos/laipsniškas diegimas
- **Geriausios praktikos**: Sauga, stebėsena, išlaidų optimizavimas ir CI/CD gairės, skirtos konteinerinėms apkrovoms
- **Kodo pavyzdžiai**: Visas kodas `azure.yaml`, Bicep šablonai ir keliomis kalbomis įgyvendintos paslaugos (Python, Node.js, C#, Go)
- **Testavimas ir trikčių šalinimas**: Išsamūs testavimo scenarijai, stebėsenos komandos, trikčių šalinimo gairės

#### Pakeista
- **README.md**: Atnaujintas, kad būtų pristatyti nauji Container App pavyzdžiai ir pateiktos jų nuorodos skiltyje „Vietiniai pavyzdžiai – konteinerinės programos“
- **pavyzdžiai/README.md**: Atnaujintas, kad išryškintų Container App pavyzdžius, papildytų palyginimo matricą ir atnaujintų technologijų/architektūros nuorodas
- **Kurso planas ir mokymosi vadovas**: Atnaujintas, kad atitinkamuose skyriuose būtų nurodyti nauji Container App pavyzdžiai ir diegimo šablonai

#### Patikrinta
- ✅ Visus naujus pavyzdžius galima įdiegti naudojant `azd up` ir jie atitinka geriausią praktiką
- ✅ Atnaujintos dokumentacijos kryžminės nuorodos ir navigacija
- ✅ Pavyzdžiai apima scenarijus nuo pradedančiųjų iki pažengusiųjų, įskaitant gamybines mikropaslaugas

#### Pastabos
- **Aprėptis**: Tik dokumentacija ir pavyzdžiai anglų kalba
- **Tolesni veiksmai**: Būsimose versijose plėsti pažangių konteinerių šablonų ir CI/CD automatizavimo galimybes

### [v3.5.0] - 2025-11-19

#### Produkto prekės ženklo keitimas: Microsoft Foundry
**Šioje versijoje visoje dokumentacijoje anglų kalba įgyvendintas išsamus produkto pavadinimo pakeitimas iš „Microsoft Foundry“ į „Microsoft Foundry“, atspindintis oficialų Microsoft prekės ženklo atnaujinimą.**

#### Pakeista
- **🔄 Produkto pavadinimo atnaujinimas**: Visapusiškas prekės ženklo keitimas iš „Microsoft Foundry“ į „Microsoft Foundry“
  - Atnaujintos visos nuorodos dokumentacijoje anglų kalba, esančioje `docs/` aplanke
  - Pervadintas aplankas: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Pervadintas failas: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Iš viso atnaujintos 23 nuorodos 7 dokumentacijos failuose

- **📁 Aplankų struktūros pakeitimai**:
  - `docs/ai-foundry/` pervadinta į `docs/microsoft-foundry/`
  - Atnaujintos visos kryžminės nuorodos, kad atitiktų naują aplankų struktūrą
  - Patikrintos navigacijos nuorodos visoje dokumentacijoje

- **📄 Failų pervadinimas**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Atnaujintos visos vidinės nuorodos, kad nurodytų naują failo pavadinimą

#### Atnaujinti failai
- **Skyriaus dokumentacija** (7 failai):
  - `docs/microsoft-foundry/ai-model-deployment.md` – atnaujintos 3 navigacijos nuorodos
  - `docs/microsoft-foundry/ai-workshop-lab.md` – atnaujintos 4 nuorodos į produkto pavadinimą
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` – jau naudotas Microsoft Foundry pavadinimas (po ankstesnių atnaujinimų)
  - `docs/microsoft-foundry/production-ai-practices.md` – atnaujintos 3 nuorodos (apžvalga, bendruomenės atsiliepimai, dokumentacija)
  - `docs/getting-started/azd-basics.md` – atnaujintos 4 kryžminės nuorodos
  - `docs/getting-started/first-project.md` – atnaujintos 2 skyriaus navigacijos nuorodos
  - `docs/getting-started/installation.md` – atnaujintos 2 nuorodos į kitą skyrių
  - `docs/troubleshooting/ai-troubleshooting.md` – atnaujintos 3 nuorodos (navigacija, Discord bendruomenė)
  - `docs/troubleshooting/common-issues.md` – atnaujinta 1 navigacijos nuoroda
  - `docs/troubleshooting/debugging.md` – atnaujinta 1 navigacijos nuoroda

- **Kurso struktūros failai** (2 failai):
  - `README.md` – atnaujinta 17 nuorodų (kurso apžvalga, skyrių pavadinimai, šablonų skyrius, bendruomenės įžvalgos)
  - `course-outline.md` – atnaujinta 14 nuorodų (apžvalga, mokymosi tikslai, skyriaus ištekliai)

#### Patikrinta
- ✅ Dokumentacijoje anglų kalba nebeliko „ai-foundry“ aplanko kelių nuorodų
- ✅ Dokumentacijoje anglų kalba nebeliko nuorodų į produkto pavadinimą „Microsoft Foundry“
- ✅ Visos navigacijos nuorodos veikia su nauja aplankų struktūra
- ✅ Failai ir aplankai sėkmingai pervadinti
- ✅ Patikrintos kryžminės nuorodos tarp skyrių

#### Pastabos
- **Aprėptis**: Pakeitimai atlikti tik dokumentacijoje anglų kalba, esančioje `docs/` aplanke
- **Vertimai**: Vertimų aplankai (`translations/`) šioje versijoje neatnaujinti
- **Seminaras**: Seminaro medžiaga (`workshop/`) šioje versijoje neatnaujinta
- **Pavyzdžiai**: Pavyzdžių failuose vis dar gali būti naudojami ankstesni pavadinimai (juos planuojama pakeisti būsimame atnaujinime)
- **Išorinės nuorodos**: Išoriniai URL adresai ir GitHub saugyklos nuorodos nepakeisti

#### Bendradarbių perkėlimo vadovas
Jei turite vietinių šakų arba dokumentacijos, kurioje minima ankstesnė struktūra:
1. Atnaujinkite aplankų nuorodas: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Atnaujinkite failų nuorodas: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Pakeiskite produkto pavadinimą: „Microsoft Foundry“ → „Microsoft Foundry“
4. Patikrinkite, ar visos vidinės dokumentacijos nuorodos vis dar veikia

---

### [v3.4.0] - 2025-10-24

#### Infrastruktūros peržiūros ir patvirtinimo patobulinimai
**Šioje versijoje užtikrinamas išsamus naujos Azure Developer CLI peržiūros funkcijos palaikymas ir gerinama seminaro dalyvių patirtis.**

#### Pridėta
- **🧪 azd provision --preview funkcijos dokumentacija**: Išsamiai aprašyta nauja infrastruktūros peržiūros galimybė
  - Komandų nuorodos ir naudojimo pavyzdžiai atmintinėje
  - Išsamiai aprašyta integracija į parengimo vadovą, įskaitant naudojimo atvejus ir privalumus
  - Prieš diegimą atliekamų patikrų integracija saugesniam diegimo patvirtinimui
  - Darbo pradžios vadovas atnaujintas, įtraukiant saugumą pirmiausia užtikrinančią diegimo praktiką
- **🚧 Seminaro būsenos juosta**: Profesionali HTML juosta, nurodanti seminaro rengimo būseną
  - Gradientinis dizainas su statybų ženklais, aiškiai informuojantis naudotojus
  - Skaidrumui užtikrinti pateikiama paskutinio atnaujinimo laiko žyma
  - Prisitaikantis prie mobiliųjų įrenginių ir visų tipų įrenginių ekranų dizainas

#### Patobulinta
- **Infrastruktūros sauga**: Peržiūros funkcija integruota į visą diegimo dokumentaciją
- **Patvirtinimas prieš diegimą**: Automatizuoti scenarijai dabar apima infrastruktūros peržiūros testavimą
- **Kūrėjo darbo eiga**: Komandų sekos atnaujintos, įtraukiant peržiūrą kaip geriausią praktiką
- **Seminaro patirtis**: Naudotojams aiškiai nurodyti lūkesčiai dėl turinio rengimo būsenos

#### Pakeista
- **Geriausia diegimo praktika**: Dabar rekomenduojama pirmiausia atlikti peržiūrą
- **Dokumentacijos eiga**: Infrastruktūros patvirtinimas perkeltas į ankstesnį mokymosi proceso etapą
- **Seminaro pristatymas**: Profesionaliai pranešama apie būseną ir aiškiai nurodomas rengimo tvarkaraštis

#### Patobulinta
- **Saugumas pirmiausia**: Dabar infrastruktūros pakeitimus galima patikrinti prieš diegimą
- **Komandinis bendradarbiavimas**: Peržiūros rezultatais galima dalytis, kad jie būtų įvertinti ir patvirtinti
- **Išlaidų suvokimas**: Geresnis išteklių išlaidų supratimas prieš juos parengiant
- **Rizikos mažinimas**: Išankstinis patvirtinimas sumažina nesėkmingų diegimų skaičių

#### Techninis įgyvendinimas
- **Integracija į kelis dokumentus**: Peržiūros funkcija aprašyta 4 svarbiuose failuose
- **Komandų šablonai**: Nuosekli sintaksė ir pavyzdžiai visoje dokumentacijoje
- **Geriausios praktikos integracija**: Peržiūra įtraukta į patvirtinimo darbo eigas ir scenarijus
- **Vaizdiniai žymekliai**: Aiškūs žymėjimai NAUJA, padedantys lengvai pastebėti funkciją

#### Seminaro infrastruktūra
- **Būsenos informavimas**: Profesionali HTML juosta su gradientiniu stiliumi
- **Naudotojo patirtis**: Aiški rengimo būsena padeda išvengti painiavos
- **Profesionalus pateikimas**: Išlaikomas saugyklos patikimumas ir kartu aiškiai nurodomi lūkesčiai
- **Laiko juostos skaidrumas**: Atskaitomybei užtikrinti nurodoma, kad paskutinį kartą atnaujinta 2025 m. spalį

### [v3.3.0] - 2025-09-24

#### Patobulinta seminaro medžiaga ir interaktyvus mokymasis
**Šioje versijoje pateikiama išsami seminaro medžiaga su naršyklėje naudojamais interaktyviais vadovais ir struktūruotais mokymosi keliais.**

#### Pridėta
- **🎥 Interaktyvus seminaro vadovas**: Seminaro patirtis naršyklėje su MkDocs peržiūros galimybe
- **📝 Struktūruotos seminaro instrukcijos**: 7 žingsnių mokymosi kelias – nuo susipažinimo iki tinkinimo
  - 0-Introduction: seminaro apžvalga ir sąranka
  - 1-Select-AI-Template: šablonų paieška ir pasirinkimas
  - 2-Validate-AI-Template: diegimo ir patvirtinimo procedūros
  - 3-Deconstruct-AI-Template: šablono architektūros supratimas
  - 4-Configure-AI-Template: konfigūravimas ir tinkinimas
  - 5-Customize-AI-Template: pažangūs pakeitimai ir iteracijos
  - 6-Teardown-Infrastructure: išteklių valymas ir tvarkymas
  - 7-Wrap-up: santrauka ir tolesni veiksmai
- **🛠️ Seminaro įrankiai**: MkDocs konfigūracija su Material tema, užtikrinanti geresnę mokymosi patirtį
- **🎯 Praktinio mokymosi kelias**: 3 žingsnių metodika (Paieška → Diegimas → Tinkinimas)
- **📱 GitHub Codespaces integracija**: Sklandi kūrimo aplinkos sąranka

#### Patobulinta
- **AI seminaro laboratorija**: Išplėsta – pateikiama išsami 2–3 valandų struktūruota mokymosi patirtis
- **Seminaro dokumentacija**: Profesionalus pateikimas su navigacija ir vaizdinėmis priemonėmis
- **Mokymosi eiga**: Aiškios nuoseklios gairės nuo šablono pasirinkimo iki diegimo gamybinėje aplinkoje
- **Kūrėjo patirtis**: Integruoti įrankiai, supaprastinantys kūrimo darbo eigas

#### Patobulinta
- **Prieinamumas**: Naršyklės sąsaja su paieška, kopijavimo funkcija ir temos perjungimu
- **Mokymasis savo tempu**: Lanksti seminaro struktūra, pritaikyta skirtingam mokymosi tempui
- **Praktinis taikymas**: Realūs AI šablonų diegimo scenarijai
- **Bendruomenės integracija**: Discord integracija seminaro palaikymui ir bendradarbiavimui

#### Seminaro funkcijos
- **Integruota paieška**: Greita raktinių žodžių ir pamokų paieška
- **Kodo blokų kopijavimas**: Užvedus žymeklį galima kopijuoti visus kodo pavyzdžius
- **Temos perjungimas**: Tamsiosios/ir šviesiosios temos palaikymas pagal skirtingus poreikius
- **Vaizdinė medžiaga**: Ekrano kopijos ir diagramos, padedančios geriau suprasti
- **Pagalbos integravimas**: Tiesioginė prieiga prie „Discord“ bendruomenės pagalbos

### [v3.2.0] - 2025-09-17

#### Esminis naršymo pertvarkymas ir mokymosi pagal skyrius sistema
**Šioje versijoje pristatoma išsami mokymosi pagal skyrius struktūra ir patobulinta naršymo sistema visoje saugykloje.**

#### Pridėta
- **📚 Mokymosi pagal skyrius sistema**: Visas kursas pertvarkytas į 8 nuoseklius mokymosi skyrius
  - 1 skyrius: pagrindai ir greita pradžia (⭐ – 30–45 min.)
  - 2 skyrius: kūrimas, pirmiausia pasitelkiant DI (⭐⭐ – 1–2 val.)
  - 3 skyrius: konfigūravimas ir autentifikavimas (⭐⭐ – 45–60 min.)
  - 4 skyrius: infrastruktūra kaip kodas ir diegimas (⭐⭐⭐ – 1–1,5 val.)
  - 5 skyrius: kelių agentų DI sprendimai (⭐⭐⭐⭐ – 2–3 val.)
  - 6 skyrius: patvirtinimas ir planavimas prieš diegimą (⭐⭐ – 1 val.)
  - 7 skyrius: trikčių šalinimas ir derinimas (⭐⭐ – 1–1,5 val.)
  - 8 skyrius: gamybinės aplinkos ir įmonių šablonai (⭐⭐⭐⭐ – 2–3 val.)
- **📚 Išsami naršymo sistema**: Nuoseklios naršymo antraštės ir poraštės visoje dokumentacijoje
- **🎯 Pažangos stebėjimas**: Kurso užbaigimo kontrolinis sąrašas ir mokymosi patikrinimo sistema
- **🗺Mokymosi kelio gairės**: Aiškūs pradžios taškai skirtingo pasirengimo žmonėms ir tikslams
- **🔗 Nuorodos į susijusį turinį**: Aiškios nuorodos į susijusius skyrius ir būtinas prielaidas

#### Patobulinta
- **README struktūra**: Paversta struktūruota mokymosi platforma, organizuota pagal skyrius
- **Dokumentacijos naršymas**: Kiekviename puslapyje pateikiamas skyriaus kontekstas ir mokymosi eigos gairės
- **Šablonų organizavimas**: Pavyzdžiai ir šablonai susieti su atitinkamais mokymosi skyriais
- **Išteklių integravimas**: Atmintinės, DUK ir mokymosi vadovai susieti su atitinkamais skyriais
- **Seminarų integravimas**: Praktinės laboratorinės užduotys susietos su kelių skyrių mokymosi tikslais

#### Pakeista
- **Mokymosi eiga**: Nuo linijinės dokumentacijos pereita prie lankstaus mokymosi pagal skyrius
- **Konfigūravimo vadovo vieta**: Konfigūravimo vadovas perkeltas į 3 skyrių, kad mokymosi eiga būtų sklandesnė
- **DI turinio integravimas**: DI skirtas turinys geriau integruotas visame mokymosi kelyje
- **Gamybinės aplinkos turinys**: Pažangūs šablonai sutelkti 8 skyriuje, skirtame įmonių specialistams

#### Patobulinta
- **Naudotojo patirtis**: Aiškūs naršymo kelio indikatoriai ir skyrių eigos žymekliai
- **Prieinamumas**: Nuoseklūs naršymo šablonai, padedantys lengviau pereiti visą kursą
- **Profesionalus pateikimas**: Universitetinio kurso struktūra, tinkama akademiniams ir įmonių mokymams
- **Mokymosi efektyvumas**: Dėl geresnės struktūros sumažėjo laikas, reikalingas reikiamam turiniui rasti

#### Techninis įgyvendinimas
- **Naršymo antraštės**: Standartizuota naršymo po skyrius sistema daugiau nei 40 dokumentacijos failų
- **Naršymas poraštėje**: Nuoseklios mokymosi eigos gairės ir skyriaus užbaigimo žymekliai
- **Kryžminės nuorodos**: Išsami vidinių nuorodų sistema, jungianti susijusias sąvokas
- **Skyrių susiejimas**: Šablonai ir pavyzdžiai aiškiai susieti su mokymosi tikslais

#### Mokymosi vadovo patobulinimai
- **📚 Išsamūs mokymosi tikslai**: Mokymosi vadovas pertvarkytas, kad atitiktų 8 skyrių sistemą
- **🎯 Vertinimas pagal skyrius**: Kiekviename skyriuje pateikiami konkretūs mokymosi tikslai ir praktinės užduotys
- **📋 Pažangos stebėjimas**: Savaitės mokymosi tvarkaraštis su išmatuojamais rezultatais ir užbaigimo kontroliniais sąrašais
- **❓ Vertinimo klausimai**: Kiekvieno skyriaus žinių patikrinimo klausimai su profesionaliais rezultatais
- **🛠Praktinės užduotys**: Praktinės veiklos su realiais diegimo scenarijais ir trikčių šalinimu
- **📊 Įgūdžių tobulėjimas**: Aiški pažanga nuo pagrindinių sąvokų iki įmonių šablonų, daugiausia dėmesio skiriant karjeros plėtrai
- **🎓 Sertifikavimo sistema**: Profesinio tobulėjimo rezultatai ir bendruomenės pripažinimo sistema
- **⏱Tvarkaraščio valdymas**: Struktūruotas 10 savaičių mokymosi planas su tarpinių etapų patvirtinimu

### [v3.1.0] - 2025-09-17

#### Patobulinti kelių agentų DI sprendimai
**Šioje versijoje patobulintas kelių agentų mažmeninės prekybos sprendimas: aiškesni agentų pavadinimai ir dokumentacija.**

#### Pakeista
- **Kelių agentų terminija**: Visame mažmeninės prekybos kelių agentų sprendime „Cora agent“ pakeistas į „Customer agent“, kad būtų aiškiau
- **Agentų architektūra**: Atnaujinta visa dokumentacija, ARM šablonai ir kodo pavyzdžiai, kad visur būtų nuosekliai vartojamas pavadinimas „Customer agent“
- **Konfigūravimo pavyzdžiai**: Modernizuoti agentų konfigūravimo šablonai ir atnaujintos pavadinimų taisyklės
- **Dokumentacijos nuoseklumas**: Užtikrinta, kad visur būtų vartojami profesionalūs ir aprašomieji agentų pavadinimai

#### Patobulinta
- **ARM šablonų paketas**: Atnaujintas retail-multiagent-arm-template, įtraukiant nuorodas į Customer agent
- **Architektūros diagramos**: Atnaujintos Mermaid diagramos su naujais agentų pavadinimais
- **Kodo pavyzdžiai**: Python klasėse ir įgyvendinimo pavyzdžiuose dabar vartojamas pavadinimas CustomerAgent
- **Aplinkos kintamieji**: Atnaujinti visi diegimo scenarijai, kad būtų naudojamos CUSTOMER_AGENT_NAME konvencijos

#### Patobulinta
- **Kūrėjo patirtis**: Dokumentacijoje aiškiau apibrėžti agentų vaidmenys ir atsakomybės
- **Parengtis gamybinei aplinkai**: Geriau suderinta su įmonių pavadinimų konvencijomis
- **Mokymosi medžiaga**: Intuityvesni agentų pavadinimai mokymosi reikmėms
- **Šablonų naudojimo patogumas**: Paprasčiau suprasti agentų funkcijas ir diegimo šablonus

#### Techninė informacija
- Atnaujintos Mermaid architektūros diagramos su CustomerAgent nuorodomis
- Python pavyzdžiuose CoraAgent klasių pavadinimai pakeisti į CustomerAgent
- ARM šablonų JSON konfigūracijos pakeistos, kad būtų naudojamas „customer“ agento tipas
- Aplinkos kintamieji atnaujinti iš CORA_AGENT_* į CUSTOMER_AGENT_* šablonai
- Atnaujintos visos diegimo komandos ir konteinerių konfigūracijos

### [v3.0.0] - 2025-09-12

#### Esminiai pakeitimai – dėmesys DI kūrėjams ir Microsoft Foundry integracija
**Šioje versijoje saugykla paverčiama išsamiu į DI orientuotu mokymosi ištekliumi, integruojant Microsoft Foundry.**

#### Pridėta
- **🤖 Mokymosi kelias, pirmiausia skirtas DI**: Visiškai pertvarkyta struktūra, pirmenybę teikiant DI kūrėjams ir inžinieriams
- **Microsoft Foundry integravimo vadovas**: Išsami dokumentacija apie AZD prijungimą prie Microsoft Foundry paslaugų
- **DI modelių diegimo šablonai**: Išsamus vadovas apie modelių pasirinkimą, konfigūravimą ir diegimo gamybinėje aplinkoje strategijas
- **DI praktinių užsiėmimų laboratorija**: 2–3 valandų praktinis seminaras, skirtas DI programoms pritaikyti diegti naudojant AZD
- **Geriausios DI praktikos gamybinėje aplinkoje**: Įmonėms paruošti DI apkrovų mastelio keitimo, stebėjimo ir apsaugos šablonai
- **DI skirtas trikčių šalinimo vadovas**: Išsamus Microsoft Foundry Models, Cognitive Services ir DI diegimo problemų trikčių šalinimas
- **DI šablonų galerija**: Atrinkti Microsoft Foundry šablonai, suskirstyti pagal sudėtingumo lygį
- **Seminaro medžiaga**: Išsami seminaro struktūra su praktinėmis laboratorinėmis užduotimis ir informacine medžiaga

#### Patobulinta
- **README struktūra**: Orientuota į DI kūrėjus, įtraukiant Microsoft Foundry Discord bendruomenės 45 % susidomėjimo duomenis
- **Mokymosi keliai**: Atskiras DI kūrėjų kelias greta tradicinių studentams ir „DevOps“ inžinieriams skirtų kelių
- **Šablonų rekomendacijos**: Atrinkti DI šablonai, įskaitant azure-search-openai-demo, contoso-chat ir openai-chat-app-quickstart
- **Bendruomenės integravimas**: Patobulinta „Discord“ bendruomenės pagalba, įtraukiant DI skirtus kanalus ir diskusijas

#### Dėmesys saugai ir gamybinei aplinkai
- **Valdomosios tapatybės šablonai**: DI skirtos autentifikavimo ir saugos konfigūracijos
- **Sąnaudų optimizavimas**: DI apkrovų žetonų naudojimo stebėjimas ir biudžeto kontrolė
- **Diegimas keliuose regionuose**: Visuotinio DI programų diegimo strategijos
- **Našumo stebėjimas**: DI būdingi metrikos duomenys ir Application Insights integravimas

#### Dokumentacijos kokybė
- **Nuosekli kurso struktūra**: Logiškas perėjimas nuo pradedantiesiems skirtos medžiagos prie pažangių DI diegimo šablonų
- **Patikrinti URL adresai**: Patikrintos visos išorinės saugyklų nuorodos – jos veikia ir yra pasiekiamos
- **Išsami informacija**: Patikrintos ir veikiančios visos vidinės dokumentacijos nuorodos
- **Parengta gamybinei aplinkai**: Įmonių diegimo šablonai su realaus pasaulio pavyzdžiais

### [v2.0.0] - 2025-09-09

#### Esminiai pakeitimai – saugyklos pertvarkymas ir profesionalus patobulinimas
**Šioje versijoje iš esmės pertvarkyta saugyklos struktūra ir turinio pateikimas.**

#### Pridėta
- **Struktūruota mokymosi sistema**: Visuose dokumentacijos puslapiuose dabar yra skyriai „Įvadas“, „Mokymosi tikslai“ ir „Mokymosi rezultatai“
- **Naršymo sistema**: Pridėtos ankstesnės/ir kitos pamokos nuorodos visoje dokumentacijoje, kad būtų užtikrinta kryptinga mokymosi eiga
- **Mokymosi vadovas**: Išsamus study-guide.md su mokymosi tikslais, praktinėmis užduotimis ir vertinimo medžiaga
- **Profesionalus pateikimas**: Pašalintos visos jaustukų piktogramos, kad būtų užtikrintas didesnis prieinamumas ir profesionali išvaizda
- **Patobulinta turinio struktūra**: Pagerintas mokymosi medžiagos išdėstymas ir nuoseklumas

#### Pakeista
- **Dokumentacijos formatas**: Visa dokumentacija standartizuota, naudojant nuoseklią, į mokymąsi orientuotą struktūrą
- **Naršymo eiga**: Įgyvendinta logiška mokymosi medžiagos seka
- **Turinio pateikimas**: Aiškus ir profesionalus formatavimas pakeitė dekoratyvinius elementus
- **Nuorodų struktūra**: Atnaujintos visos vidinės nuorodos, kad palaikytų naują naršymo sistemą

#### Patobulinta
- **Prieinamumas**: Pašalintos priklausomybės nuo jaustukų, kad ekrano skaitytuvai veiktų geriau
- **Profesionali išvaizda**: Tvarkingas akademinis pateikimas, tinkamas įmonių mokymuisi
- **Mokymosi patirtis**: Struktūruotas metodas su aiškiais kiekvienos pamokos tikslais ir rezultatais
- **Turinio organizavimas**: Geresnė logiška eiga ir susijusių temų sąsajos

### [v1.0.0] - 2025-09-09

#### Pradinis leidimas – išsami AZD mokymosi saugykla

#### Pridėta
- **Pagrindinė dokumentacijos struktūra**
  - Išsami pradžios vadovų serija
  - Išsami diegimo ir parengimo dokumentacija
  - Išsamūs trikčių šalinimo ištekliai ir derinimo vadovai
  - Patvirtinimo prieš diegimą įrankiai ir procedūros

- **Pradžios modulis**
  - AZD pagrindai: pagrindinės sąvokos ir terminija
  - Diegimo vadovas: konkrečiai platformai skirtos sąrankos instrukcijos
  - Konfigūravimo vadovas: aplinkos sąranka ir autentifikavimas
  - Pirmojo projekto mokomoji pamoka: nuoseklus praktinis mokymasis

- **Diegimo ir parengimo modulis**
  - Diegimo vadovas: išsami darbo eiga
  - Parengimo vadovas: infrastruktūra kaip kodas naudojant Bicep
  - Geriausia gamybinės aplinkos diegimo praktika
  - Kelių paslaugų architektūros šablonai

- **Patvirtinimo prieš diegimą modulis**
  - Pajėgumų planavimas: Azure išteklių pasiekiamumo patvirtinimas
  - SKU pasirinkimas: išsamios paslaugų pakopų rekomendacijos
  - Parengties patikros: automatiniai patvirtinimo scenarijai (PowerShell ir Bash)
  - Sąnaudų vertinimo ir biudžeto planavimo įrankiai

- **Trikčių šalinimo modulis**
  - Dažnos problemos: dažniausiai pasitaikančios problemos ir jų sprendimai
  - Derinimo vadovas: sistemingi trikčių šalinimo metodai
  - Pažangūs diagnostikos metodai ir įrankiai
  - Našumo stebėjimas ir optimizavimas

- **Ištekliai ir nuorodos**
  - Komandų atmintinė: greita svarbiausių komandų nuoroda
  - Žodynėlis: išsamūs terminų ir santrumpų apibrėžimai
  - DUK: išsamūs atsakymai į dažniausiai užduodamus klausimus
  - Nuorodos į išorinius išteklius ir bendruomenes

- **Pavyzdžiai ir šablonai**
  - Paprastos žiniatinklio programos pavyzdys
  - Statinės svetainės diegimo šablonas
  - Konteinerinės programos konfigūracija
  - Duomenų bazių integravimo šablonai
  - Mikropaslaugų architektūros pavyzdžiai
  - Serverless funkcijų įgyvendinimo pavyzdžiai

#### Funkcijos
- **Kelių platformų palaikymas**: Windows, macOS ir Linux diegimo bei konfigūravimo vadovai
- **Skirtingiems įgūdžių lygiams**: Turinys skirtas ir studentams, ir profesionaliems kūrėjams
- **Praktinis dėmesys**: Praktiniai pavyzdžiai ir realaus pasaulio scenarijai
- **Išsami aprėptis**: Nuo pagrindinių sąvokų iki pažangių įmonių šablonų
- **Saugumas – prioritetas**: Visur integruota geriausia saugos praktika
- **Sąnaudų optimizavimas**: Ekonomiškai efektyvaus diegimo ir išteklių valdymo gairės

#### Dokumentacijos kokybė
- **Išsamūs kodo pavyzdžiai**: Praktiniai, išbandyti kodo pavyzdžiai
- **Nuoseklios instrukcijos**: Aiškios, pritaikomos gairės
- **Išsamus klaidų apdorojimas**: Dažnų problemų trikčių šalinimas
- **Geriausios praktikos integravimas**: Pramonės standartai ir rekomendacijos
- **Versijų suderinamumas**: Atnaujinta pagal naujausias Azure paslaugas ir azd funkcijas

## Planuojami būsimi patobulinimai

### 3.1.0 versija (Planuojama)
#### DI platformos plėtra
- **Kelių modelių palaikymas**: Hugging Face, Azure Machine Learning ir tinkintų modelių integravimo šablonai
- **DI agentų sistemos**: LangChain, Semantic Kernel ir AutoGen diegimo šablonai
- **Pažangūs RAG šablonai**: Vektorinių duomenų bazių parinktys, neapsiribojant Azure AI Search (Pinecone, Weaviate ir kt.)
- **DI stebimumas**: Patobulintas modelių našumo, žetonų naudojimo ir atsakymų kokybės stebėjimas

#### Kūrėjo patirtis
- **VS Code plėtinys**: Integruota AZD ir Microsoft Foundry kūrimo aplinka
- **GitHub Copilot integravimas**: DI padedamas AZD šablonų generavimas
- **Interaktyvios mokomosios pamokos**: Praktinės kodavimo užduotys su automatiniu DI scenarijų patvirtinimu
- **Vaizdo medžiaga**: Papildomos vaizdo pamokos besimokantiems vizualiai, daugiausia dėmesio skiriant DI diegimui

### 4.0.0 versija (Planuojama)
#### Įmonių DI šablonai
- **Valdymo sistema**: DI modelių valdymas, atitiktis ir audito sekos
- **Daugi nuomininkų DI**: Šablonai, skirti teikti paslaugas keliems klientams, izoliuojant DI paslaugas
- **DI diegimas tinklo pakraštyje**: Integravimas su Azure IoT Edge ir konteinerių egzemplioriais
- **Hibridinis debesijos DI**: Kelių debesijų ir hibridinio DI apkrovų diegimo šablonai

#### Pažangios funkcijos
- **DI konvejerių automatizavimas**: MLOps integravimas su Azure Machine Learning konvejeriais
- **Pažangi sauga**: Nulinio pasitikėjimo šablonai, privatūs galiniai punktai ir pažangi apsauga nuo grėsmių
- **Našumo optimizavimas**: Pažangios didelio pralaidumo DI programų derinimo ir mastelio keitimo strategijos
- **Visuotinis paskirstymas**: DI programų turinio pristatymo ir spartinančiojo podėlio tinklo pakraštyje šablonai

### 3.0.0 versija (Planuojama) – Pakeista dabartiniu leidimu
#### Siūlyti papildymai – įgyvendinti v3.0.0 versijoje
- ✅ **Į DI orientuotas turinys**: Išsamus Microsoft Foundry integravimas (Užbaigta)
- ✅ **Interaktyvios mokomosios pamokos**: Praktinė DI seminaro laboratorija (Užbaigta)
- ✅ **Pažangios saugos modulis**: DI skirti saugos šablonai (Užbaigta)
- ✅ **Našumo optimizavimas**: DI darbo krūvio derinimo strategijos (Užbaigta)

### 2.1.0 versija (Suplanuota) - Iš dalies įgyvendinta 3.0.0 versijoje
#### Nedideli patobulinimai – kai kurie įgyvendinti dabartiniame leidime
- ✅ **Papildomi pavyzdžiai**: DI diegimo scenarijai (Užbaigta)
- ✅ **Išplėstiniai DUK**: Su DI susiję klausimai ir trikčių šalinimas (Užbaigta)
- **Įrankių integravimas**: Patobulinti IDE ir redaktorių integravimo vadovai
- ✅ **Stebėsenos išplėtimas**: DI stebėsenos ir įspėjimų šablonai (Užbaigta)

#### Dar planuojama būsimame leidime
- **Dokumentacija, pritaikyta mobiliesiems įrenginiams**: Prisitaikantis dizainas, skirtas mokytis mobiliuosiuose įrenginiuose
- **Prieiga neprisijungus**: Atsisiunčiami dokumentacijos paketai
- **Patobulintas IDE integravimas**: VS Code plėtinys, skirtas AZD ir DI darbo eigoms
- **Bendruomenės skydelis**: Bendruomenės rodikliai ir indėlio stebėjimas realiuoju laiku

## Pakeitimų žurnalo pildymas

### Pakeitimų pateikimas
Pildydami šios saugyklos pakeitimų žurnalą, įsitikinkite, kad įrašai apima:

1. **Versijos numeris**: Pagal semantinį versijavimą (major.minor.patch)
2. **Data**: Leidimo arba atnaujinimo data formatu YYYY-MM-DD
3. **Kategorija**: Pridėta, Pakeista, Pasenusi, Pašalinta, Ištaisyta, Saugumas
4. **Aiškus aprašymas**: Trumpas pakeitimo aprašymas
5. **Poveikio vertinimas**: Kaip pakeitimai veikia esamus naudotojus

### Pakeitimų kategorijos

#### Pridėta
- Naujos funkcijos, dokumentacijos skyriai arba galimybės
- Nauji pavyzdžiai, šablonai arba mokymosi ištekliai
- Papildomi įrankiai, scenarijai arba paslaugų programos

#### Pakeista
- Esamų funkcijų arba dokumentacijos pakeitimai
- Atnaujinimai, skirti aiškumui arba tikslumui pagerinti
- Turinio arba struktūros pertvarkymas

#### Nebenaudojama
- Funkcijos arba metodai, kurių palaipsniui atsisakoma
- Dokumentacijos skyriai, kuriuos numatyta pašalinti
- Metodai, kuriems yra geresnių alternatyvų

#### Pašalinta
- Funkcijos, dokumentacija arba pavyzdžiai, kurie nebėra aktualūs
- Pasenusi informacija arba nebenaudojami metodai
- Perteklinis arba sujungtas turinys

#### Ištaisyta
- Dokumentacijos arba kodo klaidų taisymai
- Praneštų problemų sprendimai
- Tikslumo arba funkcionalumo patobulinimai

#### Saugumas
- Su saugumu susiję patobulinimai arba pataisymai
- Saugumo geriausios praktikos atnaujinimai
- Saugumo spragų pašalinimas

### Semantinio versijavimo gairės

#### Pagrindinė versija (X.0.0)
- Nesuderinami pakeitimai, dėl kurių naudotojas turi imtis veiksmų
- Reikšmingas turinio arba struktūros pertvarkymas
- Pakeitimai, keičiantys pagrindinį metodą arba metodiką

#### Nedidelė versija (X.Y.0)
- Naujos funkcijos arba papildytas turinys
- Patobulinimai, išlaikantys atgalinį suderinamumą
- Papildomi pavyzdžiai, įrankiai arba ištekliai

#### Pataisų versija (X.Y.Z)
- Klaidų taisymai ir pataisymai
- Nedideli esamo turinio patobulinimai
- Paaiškinimai ir smulkūs patobulinimai

## Bendruomenės atsiliepimai ir pasiūlymai

Aktyviai skatiname bendruomenę teikti atsiliepimus, kad šis mokymosi išteklius būtų geresnis:

### Kaip pateikti atsiliepimų
- **GitHub problemos**: Praneškite apie problemas arba pasiūlykite patobulinimų (Laukiame su DI susijusių problemų pranešimų)
- **Diskusijos „Discord“**: Dalinkitės idėjomis ir bendraukite su Microsoft Foundry bendruomene
- **Pakeitimų užklausos**: Tiesiogiai prisidėkite prie turinio tobulinimo, ypač prie DI šablonų ir vadovų
- **Microsoft Foundry „Discord“**: Dalyvaukite #Azure kanale vykstančiose AZD ir DI diskusijose
- **Bendruomenės forumai**: Dalyvaukite platesnėse Azure kūrėjų diskusijose

### Atsiliepimų kategorijos
- **DI turinio tikslumas**: DI paslaugų integravimo ir diegimo informacijos pataisymai
- **Mokymosi patirtis**: Pasiūlymai, kaip pagerinti DI kūrėjų mokymosi eigą
- **Trūkstamas DI turinys**: Prašymai pateikti daugiau DI šablonų, metodų arba pavyzdžių
- **Pritaikymas neįgaliesiems**: Patobulinimai, atitinkantys įvairius mokymosi poreikius
- **DI įrankių integravimas**: Pasiūlymai, kaip geriau integruoti DI į kūrimo darbo eigą
- **DI šablonai gamybinėms aplinkoms**: Prašymai pateikti DI diegimo įmonėse šablonų

### Įsipareigojimai dėl atsakymų
- **Atsakymas į problemas**: Per 48 valandas nuo pranešimo apie problemą
- **Naujų funkcijų užklausos**: Įvertinimas per savaitę
- **Bendruomenės indėlis**: Peržiūra per savaitę
- **Saugumo problemos**: Skubus prioritetas ir paspartintas atsakymas

## Priežiūros tvarkaraštis

### Reguliarūs atnaujinimai
- **Mėnesinės peržiūros**: Turinio tikslumo ir nuorodų tikrinimas
- **Ketvirtiniai atnaujinimai**: Reikšmingi turinio papildymai ir patobulinimai
- **Pusmetinės peržiūros**: Išsamus pertvarkymas ir tobulinimas
- **Metiniai leidimai**: Pagrindinių versijų atnaujinimai su reikšmingais patobulinimais

### Stebėsena ir kokybės užtikrinimas
- **Automatinis testavimas**: Reguliarus kodo pavyzdžių ir nuorodų tikrinimas
- **Bendruomenės atsiliepimų integravimas**: Reguliarus naudotojų pasiūlymų įtraukimas
- **Technologijų atnaujinimai**: Suderinimas su naujausiomis Azure paslaugomis ir azd leidimais
- **Pritaikymo neįgaliesiems auditai**: Reguliari įtraukiojo dizaino principų peržiūra

## Versijų palaikymo politika

### Dabartinės versijos palaikymas
- **Naujausia pagrindinė versija**: Visapusiškas palaikymas ir reguliarūs atnaujinimai
- **Ankstesnė pagrindinė versija**: Saugumo atnaujinimai ir svarbūs pataisymai 12 mėnesių
- **Pasenusios versijos**: Tik bendruomenės teikiamas palaikymas, oficialūs atnaujinimai neteikiami

### Perėjimo gairės
Išleidę pagrindines versijas, pateikiame:
- **Perėjimo vadovai**: Nuoseklios perėjimo instrukcijos
- **Suderinamumo pastabos**: Išsami informacija apie nesuderinamus pakeitimus
- **Įrankių palaikymas**: Scenarijai arba paslaugų programos, padedančios pereiti prie naujos versijos
- **Bendruomenės palaikymas**: Specialūs forumai klausimams apie perėjimą

---

**Naršymas**
- **Ankstesnė pamoka**: [Mokymosi vadovas](resources/study-guide.md)
- **Kita pamoka**: Grįžti į [Pagrindinį README failą](README.md)

**Gaukite naujienas**: Stebėkite šią saugyklą, kad gautumėte pranešimus apie naujus leidimus ir svarbius mokymosi medžiagos atnaujinimus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->