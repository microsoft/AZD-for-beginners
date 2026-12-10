# Muudatuste logi – AZD algajatele

## Sissejuhatus

See muudatuste logi dokumenteerib kõik AZD algajatele mõeldud hoidla märkimisväärsed muudatused, uuendused ja täiustused. Järgime semantilise versioonimise põhimõtteid ja peame seda logi, et aidata kasutajatel mõista, mis versioonide vahel muutunud on.

## Õpieesmärgid

Seda muudatuste logi läbi vaadates saad:
- olla kursis uute funktsioonide ja lisatud sisuga
- mõista olemasoleva dokumentatsiooni täiustusi
- jälgida veaparandusi ja parandusi, mis tagavad täpsuse
- jälgida õppematerjalide arengut aja jooksul

## Õpitulemused

Pärast muudatuste logi kirjete ülevaatamist oskad:
- tuvastada uusi õppesisu ja -ressursse
- mõista, milliseid jaotisi on uuendatud või täiustatud
- kavandada oma õpiteekonda kõige ajakohasemate materjalide põhjal
- anda tagasisidet ja teha ettepanekuid edasisteks täiustusteks

## Versiooniajalugu

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry laiendus 1.0 on nüüd üldiselt saadaval

Versioon `microsoft.foundry` 1.0 komplekt on **välja antud ja üldiselt saadaval**, nagu teatati [5. novembril 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kursusel õpetatakse nüüd välja antud GA töövoogu, mitte veel saabumata versiooni. Alustamiseks kasuta AZD **versiooni 1.37.0 või uuemat** ja `azd ext install microsoft.foundry`.

#### Selle kursuse uuendusega lisandus
- Ingliskeelsetes juhistes kasutatakse GA komplekti vaikepaigaldusteena ning selgitatakse selle seitset sõltumatult versioonitavat põhilaiendust.
- Üks [majutatud agendi juhend](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käsitleb algse Python Agent Frameworki Responses API näidist, ajakohast uv-d, Python 3.13+, uut/olemasoleva projekti valikut, mudeli taaskasutamist ja ülevaatamist `azure.yaml`.
- Kohalikust keskkonnast pilve viiv töövoog hõlmab Agent Inspectori abil testimist, Azure'i toel tehtavate mudelikutsete kulusid, koodi kaugkoostamist, juurutatud rakenduse käivitamist, pilvepõhist jälgimist, juurutuse eelvaadet, logisid ja diagnostikat.
- Eraldi hindamisjuhised käsitlevad andmestike loomist ja ülevaatamist/hindamiskriteeriumide koostamist, nimelise hindamise konfigureerimist, varade registreerimist ja tulemuste kontrollimist. Varasemad hindamise/optimeerimisjuhised on migratsiooniajalugu, mitte praeguse versiooni lähtealus.
- Foundry CI/CD-juhised hõlmavad käituskeskkonna laienduse paigaldamist, autentitud juurutamist, hindamisvaradele/juurdepääsu ning selgesõnalist kvaliteediväravat.
- Puhastusjuhistes eristatakse vastloodud ja taaskasutatavaid Foundry projekte. Töötoa link viib eraldi GA-harjutuse juurde ega asenda näidispõhiseid teste.
- Kursuse navigeerimine, õpieesmärgid, seadistuse eeltingimused, spikker, KKK ja õpijuhend kajastavad GA töövoogu. Genereeritud tõlkeid käsitsi ei muudeta.

#### Ülevaatuse ulatus
- Tugineb GA teadaandele, lingitud Microsoft Learni juhistele ja algse näidise konfiguratsioonile. Azure'i ressursse reaalajas ei loodud, juurutatud ega kasutatud mudeli käivitamiseks või hindamiseks.
- Komplekti GA-staatus ei tähenda, et kõik valikulised funktsioonid, sõltumatud laiendused või SDK-d oleksid GA-staatusega, ega tõenda näidete tootmiskõlblikkust.

### [v3.24.0]- 2026-11-04

#### Parandatud
- Parandati ingliskeelset kursuse navigeerimist, teisaldatud lehtede teid, puuduvaid ankruid ja aegunud välisviiteid, sealhulgas 2. peatüki linki tootmisvalmis tehisintellekti juhendile.
- Kontrolliti ajakohaste juhiste vastavust avaldatud AZD 1.37.2-le, agents 1.0.0-beta.23-le ja evaluations 1.0.0-beta.2-le. Dokumenteeriti eraldi `azd ai eval` töövoo ja optimeerimiskonfiguratsiooni migratsioon.
- Parandati toetamata CLI lipud, autentimise piirid, lihttekstina keskkonnamuutujates hoitavate/saladuste juhised, taristu uuendused, mudeli konfiguratsioon ja hävitava taastamise näited.
- Töötuba viidi vastavusse praeguse AI Agentsi näidisega, sealhulgas tegelike hook'ide, konfiguratsioonisisendite, hindamistestide, red teamingu alguspunktide ja jälgitavusega.
- Parandati näite teostuse väited ning nendega seotud rakenduse/taristu/konfiguratsiooniprobleemid. Jaemüügi arhitektuurimaterjal on selgesõnaliselt eristatud täielikult töötavast rakendusest.
- Taastati CodeQL-i keelemateriks, valiti arenduskonteinerisse toetatud Node.js 24 ning seadistuse valideerijad pandi ebaõnnestunud versioonikäskudest teatama.

#### Lisati
- ainult ingliskeelne võrguühenduseta linkide/ankrute kontrollija, regressioonitestid ja dokumentatsiooni töövoog, mis koostab töötoa ka rangrežiimis. Genereeritud tõlked ja tõlgitud pildid on välja jäetud.

#### Valideerimise ulatus
- Lähtekoodi, süntaksi, konfiguratsiooni, kohaliku käitumise ja võrgulinkide kontroll ei tõenda Azure'i reaalajas juurutatavust, kvoote, RBAC-i, mudelite saadavust piirkonnas, arveldust, turbenõuetele vastavust ega tootmiskõlblikkust.
- Allpool olevad vanemad kirjed on ajaloolised andmed, mitte kehtivad käskude või versioonide juhised.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 värskendus: versioonide ajakohasuse uuendus
**Selles versioonis kontrollitakse kursuse vastavust versioonile `azd` `1.27.1` (juuli 2026, uusim stabiilne versioon) ja praegusele eelvaate tehisintellekti agendilaiendusele `azure.ai.agents` `1.0.0-beta.5`, ajakohastades kõigi „valideeritud versiooni suhtes” bännerite kuupäevad pärast versioonide 1.26.0, 1.27.0 ja 1.27.1 väljaandmist.**

#### Muudetud
- **✅ Valideerimise lähtealus uuendati** kuult `azd 1.25.6` (juuni 2026) kuule `azd 1.27.1` (juuli 2026) juur-README-s, kõigi peatükkide README-des, 1. peatüki arenduskonteineri õppetunnis (sealhulgas fikseeritud versioonidega näidetes), 4. peatüki kohandatud mallide õppetunnis, 5. peatüki mitme agendi õppetunnis ja töötoa dokumentatsioonis
- **🤖 2. peatüki lähtealus uuendati** kuult `azd 1.23.12` (märts 2026) kuule `azd 1.27.1` jaotistes `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`ning `microsoft-foundry-integration.md`valideerimismärkuste kuupäevad uuendati väärtusele 2026-07-13
- **🧩 AI agendilaiendus uuendati** versioonilt `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` praegusele `1.0.0-beta.5` versioonile 2. peatüki README-s ja `agents.md`
- **🧪 töötoa valideerimisnäite** (`azd version` väljund) uuendati versioonile `1.27.1`

#### Märkused asjakohaste azd-versioonide kohta (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions for Flex Consumptioni Go tugi, `azd config sub-filter` rentnikupõhised tellimusefiltrid, iseseisvad laienduskomplektid (`azd x pack --bundle`)ning `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry projektide modelleerimine/agendid otse `azure.yaml` (Bicepita/Terraformita lähtestamine), App Service'i konteinerite juurutamise tugi (`host: appservice` + `language: docker`), otsene `-s/--source` käskude jaoks `azd extension` ning `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` lipp `azd extension install`, kataloogist vaikimisi välja jäetud aegunud mudelid/kvoodiviipades ning mitu veaparandust

#### Uuendatud failid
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

#### Algajatele mõeldud lünkade täitmine #2: mallide koostamine, arenduskonteinerid, Pulumi, Azure DevOps, teenuse põhisaladused ja muu
**See versioon täidab azd-coverage'i analüüsi käigus tuvastatud allesjäänud kesktaseme lüngad: kuidas koostada ja avaldada oma mall, reprodutseeritavad arenduskonteineri/Codespacesi keskkonnad, Pulumi taristupakkuja, Azure DevOpsi CI/CD juhend, teenuse põhisaladusega autentimine, hosti valiku juhised (AKS-i/Spring Appsi), `azd restore`/`azd package` selgitused, hook'ide veakäsitlus ning meeskonna/ühiskeskkondade tavad.**

#### Lisatud
- **🧱 Uus 4. peatüki õppetund** `docs/chapter-04-infrastructure/custom-templates.md` — oma azd-malli koostamine: nõutav struktuur (`azure.yaml`, `infra/`, `src/`), `metadata.template` väli, taristu parameetriteks muutmine järgmise abil: `uniqueString()` ressursi tunnus ja `azd-env-name` silt, kohalik testimine järgmise abil: `azd init --template <local-path>`, GitHubis avaldamine ja Awesome AZD galeriisse esitamine
- **📦 Uus 1. peatüki õppetund** `docs/chapter-01-foundation/dev-containers.md` — reprodutseeritavad azd-keskkonnad arenduskonteinerite ja GitHub Codespacesi abil: minimaalne `.devcontainer/devcontainer.json` ametliku `ghcr.io/azure/azure-dev/azd` funktsiooni, keelespetsiifiliste funktsioonide, `docker-in-docker` konteinerimajutuse jaoks ning `azd auth login --use-device-code` kaug-sisselogimiseks
- **🧩 Pulumi azd-ga** jaotis `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi kaustastruktuur, azd-keskkondadega vastendatud virnad, nõutavad väljundid/sildistamine ja samasugune `azd up` / `azd down` töövoog
- **🎯 Hosti valimise juhised** jaotises `docs/chapter-04-infrastructure/provisioning.md` — algajasõbralik võrdlus `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ja `springapp`ning juhised, millal valida AKS või Azure Spring Apps
- **🛠️ Azure DevOpsi CI/CD juhend** jaotises `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, töökoormuse identiteedi ühendamisega teenuseühendus (OIDC), genereeritud `azure-dev.yml`ning muutujarühma seadistamine
- **🔑 Teenuse põhisaladused (Muster 4)** lisati `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, mitteinteraktiivne `azd auth login` kliendisaladusega autentimine võrreldes ühendatud/OIDC mandaatidega, kasutusjuhud ja mandaatide turvaline talletamine
- **🪝 Hook'ide veakäsitluse** alajaotis `docs/chapter-04-infrastructure/deployment-guide.md` — väljumiskoodid ja `set -e`, `continueOnError`, hook'ide eraldi testimine järgmise abil: `azd hooks run`, operatsioonisüsteemipõhised käsukestad ja `--debug`
- **👥 Meeskonna / ühiskeskkonnad** jaotis `docs/chapter-03-configuration/configuration.md` — mida hoitakse kaustas `.azure/`, mida lisada gitignore'i, arendajapõhised keskkonnad, `azd env list`/`select`ning keskkonnaväärtuste edastamine CI-s/CD-s
- **🧰 `azd restore` ja laiendatud `azd package`** selgitused `resources/cheat-sheet.md` — sõltuvuste taastamine ja juurutatava artefakti koostamine ilma juurutamata

#### Muudetud
- **🧭 4. peatüki õppetundide tabel** uuendati, lisades uue õppetunni „Oma malli koostamine” (3. õppetund)
- **🧭 1. peatüki õppetundide tabel** uuendati, lisades uue õppetunni „Arenduskonteinerid ja Codespaces” (5. õppetund); navigeerimise jalused ühendati omavahel `bring-your-own-app.md` ja `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Algajatele mõeldud lünkade täitmine: praktiline mitme agendi õppetund, „Kasuta oma rakendust”, Terraformi ja CI/CD juhend
**See versioon täidab algajatele mõeldud tervikliku juhendi suurimad lüngad, lisades kaks uut praktilist õppetundi (juurutatava mitme agendi juhendi ning azd lisamise olemasolevale rakendusele), algajasõbraliku hook'ide sissejuhatuse, Terraformi ja azd jaotise, GitHub Actionsi torujuhtme samm-sammulise juhendi, uute eelvaatelaienduste selgituse ning selgesõnalise juurutuse kontrollnimekirja.**

#### Lisatud
- **🤝 Uus 5. peatüki õppetund** `docs/chapter-05-multi-agent/multi-agent-basics.md` — täielikult praktiline, juurutatav kahe agendiga juhend (orchestraator + spetsialistid) päris malli abil (`contoso-creative-writer`), mis käsitleb, millal kasutada mitut agenti, `azd up` töövoogu, juurutatud ressursside mõistmist, agentidevahelist jälgimist, kohandamist ja puhastamist
- **📦 Uus 1. peatüki õppetund** `docs/chapter-01-foundation/bring-your-own-app.md` — azd lisamine olemasolevale projektile, kasutades valikut `azd init` („kasuta praeguse kataloogi koodi”), mõistes `azure.yaml` ja `infra/`, `azd infra generate`, hosti tuvastamist ning juurutamist käsuga `azd up`
- **🌐 Terraform azd-ga** jaotis lisati `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguratsiooni, `.tf` kaustastruktuuri, nõutavate `AZURE_*` väljundite ja `azd-env-name` sildistamise ning samasuguse `azd up` / `azd down` töövooga (täidab lünga, kus Terraformi tuge küll väideti, kuid näidati ainult Bicepi)
- **⚙Samm-sammuline GitHub Actionsi juhend** jaotises `docs/chapter-08-production/production-ai-practices.md` — GitHubi repositooriumist automaatsete juurutusteni: `azd pipeline config`, OIDC-liitmandaadid (salvestatud saladusi pole vaja), genereeritud `azure-dev.yml`ning juhised saladuste ja muutujate kohta
- **🪝 Algajatele mõeldud sissejuhatus „Hookid on sinu jaoks uued?”** jaotises `docs/chapter-04-infrastructure/deployment-guide.md` — mis on hook, hooki etappide tabel, esimene minimaalne hook ja hookide käsitsi käivitamine käsuga `azd hooks run`
- **✅ "Juurutuse kontrollimise kontrollnimekiri** lisatud 5. sammu juurde jaotises `docs/chapter-01-foundation/first-project.md` — suitsutest, tervisekontrolli lõpp-punkti kontroll ja selged edukriteeriumid
- **🧩 Selgitus uute eelvaatelaienduste kohta** `azure.ai.skills` ning `azure.ai.connections` (mis need on ja millal neid kasutada) jaotises `docs/chapter-08-production/production-ai-practices.md`

#### Muudetud
- **🧭 5. peatüki õppetundide tabel** parandatud: `multi-agent-basics.md` on nüüd 1. õppetund (ainus täielikult praktiline õppetund), kusjuures märgitud on ausalt, et 2. õppetund asub 6. peatükis ja jaemüügi stsenaarium on arhitektuuriline kavand, mitte ühe käsuga kasutatav mall
- **🧭 1. peatüki õppetundide tabel** sisaldab nüüd uut õppetundi „Too kaasa oma rakendus“ (4. õppetund)
- **🔗 Navigeerimise jalused** uuendatud: `first-project.md` viitab nüüd edasi jaotisele `bring-your-own-app.md`

#### Parandatud
- **🧱 Täidetud Terraformi lünk, mille kohta oli väidetud, et tuge pakutakse, kuid seda polnud näidatud** — kursusel viidati varem Terraformi toele, kuid seda ei näidatud
- **🔀 Parandatud eksitavad 5. peatüki ristviited** mis jätsid mulje, et täielik mitme agendi lahendus on olemas, kuigi olemas oli vaid arhitektuuriline kavand

#### Uuendatud failid
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(uus)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(uus)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 värskendus, agendi täieliku elutsükli käsud ja Aspire'i kaubamärgi uuendus
**See versioon kontrollib kursuse vastavust versioonile `azd` `1.25.6` (juuni 2026) ja `azure.ai.agents` `0.1.40-preview` laiendab tehisintellekti juhiseid agendi karkassi loomisest kogu agendi elutsüklini (testimine → hindamine → optimeerimine → kontrollimine → kustutamine), toob esile uued `azure.ai.skills` ja `azure.ai.connections` eelvaatelaiendused ning märgib toote kaubamärgi uuenduse „.NET Aspire” → „Aspire”.**

#### Lisatud
- **🔁 Agendi kogu elutsükli käsitlus** algajatele ja tehisintellekti inseneridele kogu dokumentatsioonis:
  - `docs/chapter-01-foundation/azd-basics.md` — elutsükli tabel (karkassi loomine → testimine → mõõtmine → täiustamine → kontrollimine → puhastamine) lisatud jaotisse „Laiendid ja tehisintellekti käsud“
  - `docs/chapter-08-production/production-ai-practices.md` — uus jaotis „Agendi elutsükli haldamine“, mis käsitleb käske `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`ja `delete --force`
  - `resources/cheat-sheet.md` — laiendatud tehisintellekti agendi käsud koos käskudega `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`ja `delete --force`
- **🧩 Uued eelvaatelaiendid** dokumenteeritud: `azure.ai.skills` (taaskasutatavad agendi oskused) ja `azure.ai.connections` (Foundry ühendused) lisatud laienduste tabelisse ja spikrilehele
- **⏱Vastamisaja juhised** — `azd ai agent invoke` näidetes märgitakse nüüd, et väljastatakse kogu latentsus ja aeg esimese baidini
- **📌 Versioonibänner** juur-README-failis, mis suunab õppijad versioonile `azd version` ja `azd upgrade`

#### Muudetud
- **✅ Valideerimise lähteversiooni uuendatud** märtsi `azd 1.23.12` (2026) juuni `azd 1.25.6` (2026) kõigis peatükkide README-failides ja töötoa dokumentides
- **🤖 2. peatüki laienduse märkus** uuendatud väärtuselt `azure.ai.agents` `0.1.18-preview` väärtusele `0.1.40-preview`
- **🧪 Töötoa valideerimisnäite** (`azd version` väljund) uuendatud versioonile `1.25.6`
- **🧭 README jaotis „Mis on uut azd-s täna“"** värskendatud, et tuua esile agendi täielik elutsükkel, uued tehisintellekti laiendused ning hiljutised kasutusmugavuse täiustused (`azd init` idempotentsus, `azd auth login` aegunud loa tühjendamine, `azd tool` esmakordse käivitamise viip)
- **📖 2. peatüki agents.md (4. valik)** suunab õppijad nüüd juurutamisjärgse elutsükli käskude juurde, selle asemel et peatuda käsul `azd up`

#### Parandatud
- **🏷Toote nimetus** — lisatud märkus Aspire'i kaubamärgi uuenduse kohta („.NET Aspire” on nüüd lihtsalt „Aspire”); azd Aspire'i tugi pole muutunud
- **🔎 Reaalajas versioonikontroll** kinnitatud Azure Developer CLI väljalaskevoo põhjal: stabiilne CLI `1.25.6` (2026-06-12) ja `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Uuendatud failid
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

#### Algajate sisseelamise täpsustus, häälestuse valideerimine ja AZD käskude lõplik puhastus
**See versioon jätkab AZD 1.23 valideerimiskontrolli algajatele mõeldud dokumentatsioonivärskendusega: see täpsustab AZD-põhist autentimisjuhist, lisab kohaliku häälestuse valideerimise skriptid, kontrollib olulisi käske reaalajas AZD CLI põhjal ning eemaldab viimased aegunud ingliskeelse lähteversiooni käskude viited väljastpoolt muudatuste logi.**

#### Lisatud
- **🧪 Algajatele mõeldud häälestuse valideerimise skriptid** koos `validate-setup.ps1` ja `validate-setup.sh` et õppijad saaksid enne 1. peatükiga alustamist vajalikud tööriistad üle kontrollida
- **✅ Häälestuse valideerimise sammud kohe alguses** juur-README-faili ja 1. peatüki README-faili, et puuduvad eeltingimused avastataks enne `azd up`

#### Muudetud
- **🔐 Algajatele mõeldud autentimisjuhis** käsitleb nüüd järjekindlalt `azd auth login` AZD töövoogude peamise valikuna, kusjuures `az login` on märgitud valikuliseks, välja arvatud juhul, kui Azure CLI käske kasutatakse otse
- **📚 1. peatüki sisseelamise töövoog** suunab nüüd õppijaid enne installimist, autentimist ja esimest juurutamist kohalikku häälestust valideerima
- **🛠Validaatori teated** eristavad nüüd selgelt AZD-põhisel algajate töövoos blokeerivaid nõudeid valikulistest Azure CLI hoiatustest
- **📖 Konfigureerimise, tõrkeotsingu ja näidete dokumentatsioon** eristab nüüd nõutavat AZD autentimist valikulisest Azure CLI sisselogimisest, kui varem esitati mõlemat kontekstita

#### Parandatud
- **📋 Ülejäänud ingliskeelse lähteversiooni käsuviited** uuendatud AZD praeguste vormide järgi, sealhulgas `azd config show` spikrilehel ja `azd monitor --overview` seal, kus oli mõeldud Azure Portali ülevaadet käsitlevat juhist
- **🧭 1. peatüki algajatele esitatud väited** sõnastatud tagasihoidlikumalt, et mitte lubada kõigi mallide ja Azure'i ressursside puhul ekslikult tõrgeteta töötamist või tagasipööramist
- **🔎 CLI reaalajas valideerimine** kinnitas praeguse toe järgmistele käskudele: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, ja `azd down --force --purge`

#### Uuendatud failid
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

#### AZD 1.23.12 valideerimine, töötoa keskkonna laiendamine ja tehisintellekti mudelite värskendamine
**See versioon valideerib dokumentatsiooni versiooni `azd` `1.23.12`põhjal, uuendab aegunud AZD käsunäiteid, värskendab tehisintellekti mudelite juhiseid praeguste vaikevalikutega ning laiendab töötoa juhiseid GitHub Codespacesist kaugemale, toetades ka arenduskonteinereid ja kohalikke kloone.**

#### Lisatud
- **✅ Valideerimismärkused põhipeatükkides ja töötoa dokumentides** et õppijatele oleks uuema või vanema CLI versiooni kasutamisel selge, millise AZD lähteversiooniga testiti
- **⏱Juurutuse ajalõpu juhised** kaua kestvate tehisintellekti rakenduste juurutamisel, kasutades käsku `azd deploy --timeout 1800`
- **🔎 Laienduste kontrollimise juhised** koos käsuga `azd extension show azure.ai.agents` tehisintellekti töövoogude dokumentides
- **🌐 Laiendatud juhised töötoa keskkondade kohta** mis hõlmavad GitHub Codespacesi, arenduskonteinereid ja kohalikke kloone koos MkDocsiga

#### Muudetud
- **📚 Peatükkide sissejuhatuste README-failid** märgivad nüüd järjepidevalt, et valideerimine tehti versiooniga `azd 1.23.12` aluste, konfigureerimise, taristu, mitme agendi, juurutuseelsete toimingute, tõrkeotsingu ja tootmiskeskkonna jaotistes
- **🛠AZD käsuviited** uuendatud dokumentatsioonis praegustele vormidele:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` või `azd env get-value(s)` olenevalt kontekstist
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` seal, kus on mõeldud Application Insightsi ülevaadet
- **🧪 Provisioni eelvaatenäited** lihtsustatud praegu toetatud kasutusviisidele, näiteks `azd provision --preview` ja `azd provision --preview -e production`
- **🧭 Töötoa töövoog** uuendatud nii, et õppijad saavad laboritööd teha Codespacesis, arenduskonteineris või kohalikus kloonis, selle asemel et eeldada ainult Codespacesi kasutamist
- **🔐 Autentimisjuhis** eelistab nüüd käsku `azd auth login` AZD töövoogude jaoks, kusjuures `az login` on valikuline, kui Azure CLI käske kasutatakse otse

#### Parandatud
- **🪟 Windowsi installikäsud** ühtlustatud praeguse järgi `winget` paketikirjapilt paigaldusjuhendis
- **🐧 Linuxi paigaldusjuhised** parandatud, et vältida toetamata distributsioonipõhiseid `azd` paketihalduri juhiseid, ning viidata sobivatel juhtudel selle asemel väljalaskevaradele
- **📦 Tehisintellekti mudelite näited** uuendatud vanematelt vaikevalikutelt, näiteks `gpt-35-turbo` ja `text-embedding-ada-002` praegustele näidetele, näiteks `gpt-4.1-mini`, `gpt-4.1`, ja `text-embedding-3-large`
- **📋 Juurutamise ja diagnostika koodinäited** parandatud nii, et logides, skriptides ja tõrkeotsingu juhistes kasutatakse praeguseid keskkonna- ja olekukäske
- **⚙GitHub Actionsi juhised** uuendatud käsult `Azure/setup-azd@v1.0.0` käsule `Azure/setup-azd@v2`
- **🤖 MCP/Copiloti nõusoleku juhised** uuendatud väärtuselt `azd mcp consent` väärtusele `azd copilot consent list`

#### Täiustatud
- **🧠 Tehisintellekti peatüki juhised** selgitavad nüüd paremini eelvaatega seotud `azd ai` käitumist, rentnikupõhist sisselogimist, laienduste praegust kasutamist ja uuendatud mudelite juurutamise soovitusi
- **🧪 Töötoa juhised** kasutavad nüüd realistlikumaid versiooninäiteid ja selgemaid keskkonna häälestamise juhiseid praktiliste laboritööde jaoks
- **📈 Tootmiskeskkonna ja tõrkeotsingu dokumentatsioon** vastab nüüd paremini praegustele seire, varumudeli ja kulutaseme näidetele

#### Uuendatud failid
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

#### AZD AI CLI käsud, sisu valideerimine ja mallide laiendamine
**See versioon lisab `azd ai`, `azd extension`, ja `azd mcp` käsitleb kõiki tehisintellektiga seotud peatükke, parandab failis agents.md katkised lingid ja aegunud koodi, uuendab spikrit ning uuendab jaotise Example Templates põhjalikult, lisades valideeritud kirjeldused ja uued Azure AI AZD-mallid.**

#### Lisatud
- **🤖 AZD AI CLI käsitlus** seitsmes failis (varem ainult 8. peatükis):
  - `docs/chapter-01-foundation/azd-basics.md` — Uus jaotis „Laiendused ja AI-käsud“, mis tutvustab `azd extension`, `azd ai agent init`, ja `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Valik 4: `azd ai agent init` koos võrdlustabeliga (malli- ja manifestipõhine lähenemine)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Alajaotised „AZD laiendused Foundry jaoks“ ja „Agendipõhine juurutamine“
  - `docs/chapter-05-multi-agent/README.md` — Kiirstart tutvustab nüüd nii malli- kui ka manifestipõhist juurutamist
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Juurutamise jaotis sisaldab nüüd `azd ai agent init` valikut
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Alajaotis „AZD AI laienduskäsud diagnostikaks“
  - `resources/cheat-sheet.md` — Uus jaotis „AI ja laienduste käsud“, mis sisaldab `azd extension`, `azd ai agent init`, `azd mcp`ja `azd infra generate`
- **📦 Uued AZD AI näidismallid** asukohas `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET-i RAG-vestlus Blazor WebAssembly, Semantic Kerneli ja häälvestluse toega
  - **azure-search-openai-demo-java** — Java RAG-vestlus Langchain4J ja ACA abil/AKS-i juurutusvalikud
  - **contoso-creative-writer** — Mitme agendiga loomingulise kirjutamise rakendus, mis kasutab Azure AI Agent Service'i, Bing Groundingut ja Promptyt
  - **serverless-chat-langchainjs** — Serverita RAG, mis kasutab Azure Functionsi, LangChain.js-i ja Cosmos DB-d ning toetab kohalikku Ollama arenduskeskkonda
  - **chat-with-your-data-solution-accelerator** — Ettevõtetele mõeldud RAG-kiirendi haldusportaali, Teamsi integratsiooni ja PostgreSQL-iga/Cosmos DB valikud
  - **azure-ai-travel-agents** — Mitme agendiga MCP-orkestreerimise näidisrakendus, mille serverid on loodud .NETis, Pythonis, Javas ja TypeScriptis
  - **azd-ai-starter** — Minimaalne Azure AI taristu Bicepi stardimall
  - **🔗 Link Awesome AZD AI galeriile** — Viide [Awesome AZD AI galeriile](https://azure.github.io/awesome-azd/?tags=ai) (üle 80 malli)

#### Parandatud
- **🔗 agents.md navigeerimine**: Eelmise ja järgmise lingid vastavad nüüd peatüki 2 README õppetundide järjestusele/Eelmise ja järgmise lingid vastavad nüüd peatüki 2 README õppetundide järjestusele (Microsoft Foundry integratsioon → agendid → AI mudeli juurutamine)
- **🔗 agents.md katkised lingid**: `production-ai-practices.md` parandatud kujule `../chapter-08-production/production-ai-practices.md` (3 esinemiskohta)
- **📦 agents.md aegunud kood**: Asendatud `opencensus` järgmisega: `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md sobimatu API**: Teisaldatud `max_tokens` asukohast `create_agent()` asukohta `create_run()` kujule `max_completion_tokens`
- **🔢 agents.md tokenite loendamine**: Ligikaudne `len//4` hinnang asendati väärtusega `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Teenused parandati kujult „Cognitive Search + App Service“ kujule „Azure AI Search + Azure Container Apps“ (vaikehosti muudeti 2024. aasta oktoobris)
- **contoso-chat**: Kirjeldust uuendati, et see viitaks Azure AI Foundryle ja Promptyle ning vastaks hoidla tegelikule pealkirjale ja tehnoloogiapinule

#### Eemaldatud
- **ai-document-processing**: Eemaldati mittetoimiv viide mallile (hoidla pole AZD-mallina avalikult kättesaadav)

#### Täiustatud
- **📝 agents.md harjutused**: Harjutus 1 näitab nüüd oodatavat väljundit ja `azd monitor` sammu; harjutus 2 sisaldab kogu `FunctionTool` registreerimiskoodi; harjutuses 3 asendati ebamäärased juhised konkreetsete `prepdocs.py` käskudega
- **📚 agents.md ressursid**: Dokumentatsiooni lingid uuendati praegustele Azure AI Agent Service'i dokumentidele ja kiirjuhendile
- **📋 agents.md järgmiste sammude tabel**: Lisati AI Workshop Labi link, et peatükk oleks terviklikult käsitletud

#### Uuendatud failid
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Kursuse navigeerimise täiustus
**See versioon täiustab faili README.md peatükkide navigeerimist, kasutades paremat tabelivormingut.**

#### Muudetud
- **Kursuse ülevaate tabel**: Täiustatud otselinkide, kestuse hinnangute ja keerukusastmetega
- **Kaustade korrastamine**: Eemaldati üleliigsed vanad kaustad (juurutamine/, alustamine/, juurutuseelne/, tõrkeotsing/)
- **Linkide valideerimine**: Kõik kursuse ülevaate tabeli enam kui 21 siselinki kontrolliti

### [v3.16.0] - 2026-02-05

#### Tootenimede uuendused
**Selles versioonis uuendatakse tooteviited vastavaks Microsofti praegusele kaubamärgikasutusele.**

#### Muudetud
- **Microsoft Foundry → Microsoft Foundry**: Kõik viited uuendati tõlkimata failides
- **Azure AI Agent Service → Foundry Agents**: Teenuse nimi uuendati, et see vastaks praegusele kaubamärgile

#### Uuendatud failid
- `README.md` - Kursuse avaleht
- `changelog.md` - Versiooniajalugu
- `course-outline.md` - Kursuse struktuur
- `docs/chapter-02-ai-development/agents.md` - AI-agentide juhend
- `examples/README.md` - Näidete dokumentatsioon
- `workshop/README.md` - Töötoa avaleht
- `workshop/docs/index.md` - Töötoa register
- `workshop/docs/instructions/*.md` - Kõik töötoa juhisfailid

---

### [v3.15.0] - 2026-02-05

#### Hoidla põhjalik ümberkorraldamine: peatükkide nimed kaustades
**Selles versioonis korraldatakse dokumentatsioon ümber spetsiaalseteks peatükikaustadeks, et navigeerimine oleks selgem.**

#### Kaustade ümbernimetamine
Vanad kaustad on asendatud peatükinumbritega kaustadega:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Lisatud uus: `docs/chapter-05-multi-agent/`

#### Failide teisaldamine
| Fail | Asukohast | Asukohta |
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
| Kõik juurutuseelsed failid | pre-deployment/ | chapter-06-pre-deployment/ |
| Kõik tõrkeotsingu failid | troubleshooting/ | chapter-07-troubleshooting/ |

#### Lisatud
- **📚 Peatükkide README-failid**: Igasse peatükikausta loodi fail README.md, mis sisaldab järgmist:
  - õpieesmärgid ja kestus
  - kirjeldustega õppetundide tabel
  - kiirkäivituskäsud
  - lingid teiste peatükkide juurde

#### Muudetud
- **🔗 Kõik siselingid uuendati**: Üle 78 tee uuendati kõigis dokumentatsioonifailides
- **🗺️ Fail README.md**: Kursuse ülevaadet uuendati uue peatükkide struktuuriga
- **📝 näited/README.md**: Peatükkide kaustadele viitavad ristviited uuendati

#### Eemaldatud
- Vana kaustastruktuur (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Hoidla ümberkorraldamine: peatükkide navigeerimine
**Selles versioonis lisati peatükkide navigeerimise README-failid (asendati versiooniga v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Uus AI-agentide juhend
**Selles versioonis lisatakse põhjalik juhend AI-agentide juurutamiseks Azure Developer CLI abil.**

#### Lisatud
- **🤖 docs/microsoft-foundry/agents.md**: Põhjalik juhend käsitleb järgmist:
  - mis on AI-agendid ja mille poolest need vestlusrobotitest erinevad
  - kolm agendi kiirstardimalli (Foundry Agents, Prompty, RAG)
  - agendi arhitektuurimustrid (üksikagent, RAG, mitu agenti)
  - tööriistade seadistamine ja kohandamine
  - seire ja mõõdikute jälgimine
  - kuludega arvestamine ja optimeerimine
  - levinud tõrkeotsingu olukorrad
  - kolm praktilist harjutust edukriteeriumidega

#### Sisu struktuur
- **Sissejuhatus**: Agendi mõisted algajatele
- **Kiirstart**: Juuruta agendid käsuga `azd init --template get-started-with-ai-agents`
- **Arhitektuurimustrid**: Agendimustrite visuaalsed skeemid
- **Konfigureerimine**: Tööriistade seadistamine ja keskkonnamuutujad
- **Seire**: Application Insightsi integratsioon
- **Harjutused**: Järkjärguline praktiline õpe (igaüks 20–45 minutit)

---

### [v3.12.0] - 2026-02-05

#### DevContaineri keskkonna uuendus
**Selles versioonis uuendatakse arenduskonteineri konfiguratsiooni, lisades AZD õppimiseks nüüdisaegsed tööriistad ja paremad vaikesätted.**

#### Muudetud
- **🐳 Baastõmmis**: Uuendatud versioonilt `python:3.12-bullseye` versioonile `python:3.12-bookworm` (Debiani uusim stabiilne versioon)
- **📛 Konteineri nimi**: Selguse huvides muudeti nimi „Python 3“ nimeks „AZD algajatele“

#### Lisatud
- **🔧 Uued Dev Containeri funktsioonid**:
  - `azure-cli` koos Bicepi toe lubamisega
  - `node:20` (AZD mallide LTS-versioon)
  - `github-cli` mallide haldamiseks
  - `docker-in-docker` konteinerirakenduste juurutamiseks

- **🔌 Portide edastamine**: Eelkonfigureeritud pordid levinud arendustööde jaoks:
  - 8000 (MkDocsi eelvaade)
  - 3000 (veebirakendused)
  - 5000 (Python Flask)
  - 8080 (API-d)

- **🧩 Uued VS Code'i laiendused**:
  - `ms-python.vscode-pylance` - Täiustatud Pythoni IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functionsi tugi
  - `ms-azuretools.vscode-docker` - Dockeri tugi
  - `ms-azuretools.vscode-bicep` - Bicepi keele tugi
  - `ms-azure-devtools.azure-resource-groups` - Azure'i ressursside haldamine
  - `yzhang.markdown-all-in-one` - Markdowni redigeerimine
  - `DavidAnson.vscode-markdownlint` - Markdowni lintimine
  - `bierner.markdown-mermaid` - Mermaid-skeemide tugi
  - `redhat.vscode-yaml` - YAML-i tugi (faili azure.yaml jaoks)
  - `eamodio.gitlens` - Giti visualiseerimine
  - `mhutchie.git-graph` - Giti ajalugu

- **⚙️ VS Code'i sätted**: Lisati Pythoni interpretaatori, salvestamisel vormindamise ja tühikute eemaldamise vaikesätted

- **📦 Uuendatud fail requirements-dev.txt**:
  - Lisati MkDocsi minimeerimisplugin
  - Lisati koodikvaliteedi tagamiseks pre-commit
  - Lisati Azure SDK paketid (azure-identity, azure-mgmt-resource)

#### Parandatud
- **Loomisjärgne käsk**: Nüüd kontrollib AZD ja Azure CLI paigaldust konteineri käivitamisel

---

### [v3.11.0] - 2026-02-05

#### Algajasõbraliku README põhjalik uuendus
**Selles versioonis täiustatakse oluliselt faili README.md, et see oleks algajatele arusaadavam, ning lisatakse AI-arendajatele olulisi ressursse.**

#### Lisatud
- **🆚 Azure CLI ja AZD võrdlus**: Selge selgitus selle kohta, millal kumbagi tööriista kasutada, koos praktiliste näidetega
- **🌟 Awesome AZD lingid**: Otseviited kogukonna malligaleriile ja panustamisressurssidele:
  - [Awesome AZD galerii](https://azure.github.io/awesome-azd/) - Üle 200 kohe juurutatava malli
  - [Esita mall](https://github.com/Azure/awesome-azd/issues) - Kogukonna panus
- **🎯 Kiirstardi juhend**: Lihtsustatud kolm sammu alustamiseks (Paigalda → logi sisse → juuruta)
- **📊 Kogemuspõhine navigeerimistabel**: Selged juhised alustamiseks arenduskogemuse põhjal

#### Muudetud
- **README struktuur**: Korraldati ümber järkjärguliseks tutvumiseks – oluline teave on esimesena
- **Sissejuhatuse jaotis**: Kirjutati ümber, et selgitada algajatele „The Magic of `azd up`“
- **Eemaldatud dubleeritud sisu**: Eemaldati korduv tõrkeotsingu jaotis
- **Tõrkeotsingukäsud**: Parandatud `azd logs` viide kehtiva kasutamiseks `azd monitor --logs`

#### Parandatud
- **🔐 Autentimiskäsud**: Lisatud `azd auth login` ja `azd auth logout` faili cheat-sheet.md
- **Vigased käsuviited**: Eemaldati ülejäänud `azd logs` README tõrkeotsingu jaotisest

#### Märkused
- **Ulatus**: Muudatused tehti failidesse main README.md ja resources/cheat-sheet.md
- **Sihtrühm**: Täiustused on suunatud eelkõige AZD-ga alustavatele arendajatele

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI käskude täpsuse värskendus
**See versioon parandab dokumentatsioonis olematud AZD-käsud, tagades, et kõigis koodinäidetes kasutatakse kehtivat Azure Developer CLI süntaksit.**

#### Parandatud
- **🔧 Eemaldati olematud AZD-käsud**: Kehtetute käskude põhjalik audit ja parandamine:
  - `azd logs` (pole olemas) → asendati käsuga `azd monitor --logs` või Azure CLI alternatiividega
  - `azd service` alamkäske (pole olemas) → asendati käskudega `azd show` ja Azure CLI
  - `azd infra import/export/validate` (pole olemas) → eemaldati või asendati kehtivate alternatiividega
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` lippe (pole olemas) → eemaldati
  - `azd provision --what-if/--rollback` lippe (pole olemas) → värskendati kasutama `--preview`
  - `azd config validate` (pole olemas) → asendati käsuga `azd config list`
  - `azd info`, `azd history`, `azd metrics` (pole olemas) → eemaldati

- **📚 Käsuparandustega värskendatud failid**:
  - `resources/cheat-sheet.md`: käsuviidete põhjalik uuendamine
  - `docs/deployment/deployment-guide.md`: tagasipööramise ja juurutamise strateegiad parandatud
  - `docs/troubleshooting/debugging.md`: logianalüüsi jaotised parandatud
  - `docs/troubleshooting/common-issues.md`: tõrkeotsingukäsud värskendatud
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD silumisjaotis parandatud
  - `docs/getting-started/azd-basics.md`: jälgimiskäsud parandatud
  - `docs/getting-started/first-project.md`: jälgimise ja silumise näited värskendatud
  - `docs/getting-started/installation.md`: abi- ja versiooninäited parandatud
  - `docs/pre-deployment/application-insights.md`: logide vaatamise käsud parandatud
  - `docs/pre-deployment/coordination-patterns.md`: agendi silumiskäsud parandatud

- **📝 Versiooniviide värskendatud**: 
  - `docs/getting-started/installation.md`: muudetud kõvakodeeritud `1.5.0` versioon üldiseks `1.x.x` koos lingiga väljalasetele

#### Muudetud
- **Tagasipööramise strateegiad**: Dokumentatsiooni värskendati nii, et see kasutaks Git-põhist tagasipööramist (AZD-l pole sisseehitatud tagasipööramisfunktsiooni)
- **Logide vaatamine**: Asendati `azd logs` viited käsuga `azd monitor --logs`, `azd monitor --live`ning Azure CLI käskudega
- **Jõudluse jaotis**: Eemaldati olematud paralleelse/ja astmelise juurutamise lipud ning esitati kehtivad alternatiivid

#### Tehnilised üksikasjad
- **Kehtivad AZD-käsud**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Kehtivad azd monitor lipud**: `--live`, `--logs`, `--overview`
- **Eemaldatud funktsioonid**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Märkused
- **Kontrollimine**: Käsud kinnitati Azure Developer CLI v1.23.x põhjal

---

### [v3.9.0] - 2026-02-05

#### Töötoa lõpetamise ja dokumentatsiooni kvaliteedi värskendus
**See versioon lõpetab interaktiivsed töötoa moodulid, parandab kõik katkised dokumentatsioonilingid ja täiustab Microsoft AZD-d kasutavate tehisintellektiarendajate jaoks sisu üldist kvaliteeti.**

#### Lisatud
- **📝 CONTRIBUTING.md**: Uus kaastöö tegemise juhend sisaldab järgmist:
  - Selged juhised probleemidest teatamiseks ja muudatuste ettepanekute tegemiseks
  - Uue sisu dokumentatsioonistandardid
  - Koodinäidete juhised ja sissekandeteadete kokkulepped
  - Teave kogukonna kaasamise kohta

#### Lõpetatud
- **🎯 Töötoa moodul 7 (Kokkuvõte)**: Täielikult valminud kokkuvõttemoodul sisaldab järgmist:
  - Töötoa saavutuste põhjalik kokkuvõte
  - Omandatud põhikontseptsioonide jaotis, mis hõlmab AZD-d, malle ja Microsoft Foundryt
  - Soovitused õpiteekonna jätkamiseks
  - Töötoa väljakutseülesanded koos raskusastmetega
  - Kogukonna tagasiside ja tugilingid

- **📚 Töötoa moodul 3 (Osadeks lahutamine)**: Õpieesmärke värskendati järgmiselt:
  - Juhised GitHub Copiloti aktiveerimiseks koos MCP-serveritega
  - AZD mallikaustade struktuuri mõistmine
  - Taristukood (Bicep) korraldusmustrid
  - Praktilise labori juhised

- **🔧 Töötoa moodul 6 (Taristu eemaldamine)**: Lõpetatud, sisaldab järgmist:
  - Ressursside puhastamise ja kulude haldamise eesmärgid
  - `azd down` kasutus taristu ohutuks kasutuselt kõrvaldamiseks
  - Pehmelt kustutatud kognitiivteenuste taastamise juhised
  - Boonusülesanded GitHub Copiloti ja Azure Portali uurimiseks

#### Parandatud
- **🔗 Katkiste linkide parandused**: Parandati üle 15 katkise sisemise dokumentatsioonilingi:
  - `docs/ai-foundry/ai-model-deployment.md`: teekonnad failini microsoft-foundry-integration.md parandatud
  - `docs/troubleshooting/ai-troubleshooting.md`: failide ai-model-deployment.md ja production-ai-practices.md teekonnad parandatud
  - `docs/getting-started/first-project.md`: olematu cicd-integration.md asendati failiga deployment-guide.md
  - `examples/retail-scenario.md`: KKK ja tõrkeotsingu juhendi teekonnad parandatud
  - `examples/container-app/microservices/README.md`: kursuse avalehe ja juurutusjuhendi teekonnad parandatud
  - `resources/faq.md` ja `resources/glossary.md`: tehisintellekti peatüki viited värskendatud
  - `course-outline.md`: juhendaja juhendi ja tehisintellekti töötoa labori viited parandatud

- **📅 Töötoa olekuriba**: Olekuriba muudeti olekust „Koostamisel” aktiivse töötoa olekuks, kuupäevaks veebruar 2026

- **🔗 Töötoa navigeerimine**: Parandati katkised navigeerimislingid töötoa failis README.md, mis osutasid olematule kaustale lab-1-azd-basics

#### Muudetud
- **Töötoa esitlus**: Eemaldati hoiatus „koostamisel”; töötuba on nüüd valmis ja kasutamiseks avatud
- **Navigeerimise järjepidevus**: Tagati, et kõigil töötoa moodulitel oleks korrektne moodulitevaheline navigeerimine
- **Õpitee viited**: Peatükkide ristviited värskendati kasutama õigeid microsoft-foundry teekondi

#### Kinnitatud
- ✅ Kõik ingliskeelsed Markdown-failid sisaldavad kehtivaid siselinke
- ✅ Töötoa moodulid 0–7 on koos õpieesmärkidega valmis
- ✅ Peatükkide ja moodulite vaheline navigeerimine toimib õigesti
- ✅ Sisu sobib Microsoft AZD-d kasutavatele tehisintellektiarendajatele
- ✅ Läbivalt on säilitatud algajatele sobiv keelekasutus ja struktuur
- ✅ CONTRIBUTING.md annab kogukonna kaastöölistele selged juhised

#### Tehniline teostus
- **Linkide valideerimine**: Automatiseeritud PowerShelli skript kontrollis kõiki .md-failide siselinke
- **Sisu audit**: Töötoa täielikkuse ja algajatele sobivuse käsitsi ülevaatus
- **Navigeerimissüsteem**: Rakendati ühtsed peatükkide ja moodulite navigeerimismustrid

#### Märkused
- **Ulatus**: Muudatused tehti ainult ingliskeelses dokumentatsioonis
- **Tõlked**: Selles versioonis tõlkekatalooge ei värskendatud (automaatne tõlge sünkroonitakse hiljem)
- **Töötoa kestus**: Valmis töötuba pakub nüüd 3–4 tundi praktilist õpet

---

### [v3.8.0] - 2025-11-19

#### Täiustatud dokumentatsioon: jälgimine, turve ja mitme agendi mustrid
**See versioon lisab põhjalikud A-taseme õppetunnid Application Insightsi integreerimise, autentimismustrite ja mitme agendi koordineerimise kohta tootmiskeskkonda juurutamisel.**

#### Lisatud
- **📊 Application Insightsi integreerimise õppetund**: jaotises `docs/pre-deployment/application-insights.md`:
  - AZD-le keskenduv juurutus automaatse ettevalmistamisega
  - Täielikud Bicepi mallid Application Insightsi ja Log Analyticsi jaoks
  - Toimivad kohandatud telemeetriaga Pythoni rakendused (üle 1200 rea)
  - tehisintellekti/LLM-i jälgimise mustrid (Microsoft Foundry Modelsi tokenite/kulude jälgimine)
  - 6 Mermaid-diagrammi (arhitektuur, hajusjälitus, telemeetria voog)
  - 3 praktilist harjutust (teavitused, armatuurlauad, tehisintellekti jälgimine)
  - Kusto päringunäited ja kulude optimeerimise strateegiad
  - Reaalajas mõõdikute voogedastus ja silumine
  - 40–50 minutit õppeaega koos tootmiskõlblike mustritega

- **🔐 Autentimise ja turbe mustrite õppetund**: jaotises `docs/getting-started/authsecurity.md`:
  - 3 autentimismustrit (ühendusstringid, Key Vault, hallatav identiteet)
  - Täielikud Bicepi taristumallid turvaliseks juurutamiseks
  - Node.js-i rakendusekood Azure SDK integreerimisega
  - 3 täielikku harjutust (hallatava identiteedi lubamine, kasutajale määratud identiteet, Key Vaulti pööramine)
  - Turbe parimad tavad ja RBAC-i konfiguratsioonid
  - Tõrkeotsingu juhend ja kulude analüüs
  - Tootmiskõlblikud paroolivaba autentimise mustrid

- **🤖 Mitme agendi koordineerimise mustrite õppetund**: jaotises `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordineerimismustrit (järjestikune, paralleelne, hierarhiline, sündmuspõhine, konsensusel põhinev)
  - Orkestreerimisteenuse täielik teostus (Python/Flask, üle 1500 rea)
  - 3 spetsialiseeritud agendi teostust (Uurija, kirjutaja, toimetaja)
  - Service Busi integreerimine sõnumite järjekorda panemiseks
  - Cosmos DB olekuhaldus hajussüsteemide jaoks
  - 6 Mermaid-diagrammi, mis näitavad agentide vastastikmõju
  - 3 edasijõudnutele mõeldud harjutust (ajalõpu käsitlemine, korduskatsete loogika, kaitselüliti)
  - Kulude jaotus ($240-565/kuu) koos optimeerimisstrateegiatega
  - Application Insightsi integreerimine jälgimiseks

#### Täiustatud
- **Juurutamiseelse peatükk**: Sisaldab nüüd põhjalikke jälgimis- ja koordineerimismustreid
- **Alustamise peatükk**: Täiustatud professionaalsete autentimismustritega
- **Tootmiskeskkonnaks valmisolek**: Täielik käsitlus turbest jälgitavuseni
- **Kursuse kava**: Värskendatud, et viidata peatükkide 3 ja 6 uutele õppetundidele

#### Muudetud
- **Õppimise edenemine**: Turve ja jälgimine on kogu kursuse jooksul paremini lõimitud
- **Dokumentatsiooni kvaliteet**: Ühtsed A-taseme standardid (95-97%) uutes õppetundides
- **Tootmismustrid**: Ettevõtte juurutuste täielik läbiv käsitlus

#### Täiustatud
- **Arendajakogemus**: Selge tee arendusest tootmiskeskkonna jälgimiseni
- **Turbestandardid**: Professionaalsed autentimise ja saladuste haldamise mustrid
- **Jälgitavus**: Application Insightsi täielik integreerimine AZD-ga
- **Tehisintellekti töökoormused**: Microsoft Foundry Modelsi ja mitme agendiga süsteemide spetsialiseeritud jälgimine

#### Valideeritud
- ✅ Kõik õppetunnid sisaldavad täielikku töötavat koodi (mitte koodijuppe)
- ✅ Mermaid-diagrammid visuaalseks õppimiseks (kokku 19 kolmes õppetunnis)
- ✅ Praktilised harjutused koos kontrollsammudega (kokku 9)
- ✅ Tootmiskõlblikud Bicepi mallid, mida saab juurutada käsuga `azd up`
- ✅ Kulude analüüs ja optimeerimisstrateegiad
- ✅ Tõrkeotsingu juhendid ja parimad tavad
- ✅ Teadmiste kontrollpunktid koos kontrollkäskudega

#### Dokumentatsiooni hindamise tulemused
- **docs/pre-deployment/application-insights.md**: - Põhjalik jälgimisjuhend
- **docs/getting-started/authsecurity.md**: - Professionaalsed turbemustrid
- **docs/pre-deployment/coordination-patterns.md**: - Täiustatud mitme agendi arhitektuurid
- **Uue sisu üldhinnang**: - Ühtsed kõrge kvaliteedi standardid

#### Tehniline teostus
- **Application Insights**: Log Analytics + kohandatud telemeetria + hajusjälitus
- **Autentimine**: Hallatav identiteet + Key Vault + RBAC-i mustrid
- **Mitu agenti**: Service Bus + Cosmos DB + Container Apps + orkestreerimine
- **Jälgimine**: Reaalaja mõõdikud + Kusto päringud + teavitused + armatuurlauad
- **Kulude haldamine**: Valimistrateegiad, säilituspoliitikad, eelarvekontrollid

### [v3.7.0] - 2025-11-19

#### Dokumentatsiooni kvaliteedi täiustused ja uus Microsoft Foundry Modelsi näide
**See versioon täiustab kogu hoidla dokumentatsiooni kvaliteeti ja lisab täieliku Microsoft Foundry Modelsi juurutusnäite gpt-4.1 vestlusliidesega.**

#### Lisatud
- **🤖 Microsoft Foundry Modelsi vestlusnäide**: Täielik gpt-4.1 juurutus koos toimiva teostusega failis `examples/azure-openai-chat/`:
  - Microsoft Foundry Modelsi täielik taristu (gpt-4.1 mudeli juurutus)
  - Pythoni käsurea vestlusliides vestlusajalooga
  - Key Vaulti integreerimine API-võtme turvaliseks talletamiseks
  - Tokenite kasutuse jälgimine ja kulude hindamine
  - Kiiruse piiramine ja vigade käsitlemine
  - Põhjalik README koos 35–45-minutilise juurutusjuhendiga
  - 11 tootmiskõlblikku faili (Bicepi mallid, Pythoni rakendus, konfiguratsioon)
- **📚 Dokumentatsiooni harjutused**: Konfiguratsioonijuhendisse lisati praktilised harjutused:
  - Harjutus 1: mitme keskkonna konfiguratsioon (15 minutit)
  - Harjutus 2: saladuste haldamise praktika (10 minutit)
  - Selged edutunnused ja kontrollsammud
- **✅ Juurutuse kontrollimine**: Juurutusjuhendisse lisati kontrollimise jaotis:
  - Tervisekontrolli protseduurid
  - Edutunnuste kontroll-loend
  - Kõigi juurutuskäskude eeldatavad väljundid
  - Tõrkeotsingu kiirjuhend

#### Täiustatud
- **näited/README.md**: Värskendatud A-taseme kvaliteedile (93%):
  - azure-openai-chat lisati kõigisse asjakohastesse jaotistesse
  - Kohalike näidete arv muudeti 3-lt 4-le
  - Lisati tehisintellekti rakenduste näidete tabelisse
  - Lõimiti kesktaseme kasutajate kiirkäivituse jaotisse
  - Lisati Microsoft Foundry mallide jaotisse
  - Võrdlusmaatriksit ja tehnoloogiate leidmise jaotisi värskendati
- **Dokumentatsiooni kvaliteet**: paranes tasemelt B&#43; (87%) → tasemele A&#45; (92%) kogu docs&#45;kaustas&#58;
  - Lisati oluliste käsunäidete juurde eeldatavad väljundid
  - Lisati konfiguratsioonimuudatuste kontrollimise sammud
  - Praktiliste harjutustega täiustati õppimist

#### Muudetud
- **Õppimise edenemine**: AI&#45;näited on nüüd vahepealse taseme õppijatele paremini lõimitud
- **Dokumentatsiooni struktuur**: Rohkem praktilisi harjutusi selgete tulemustega
- **Kontrollimisprotsess**: Olulistele töövoogudele lisati selged edukriteeriumid

#### Täiustatud
- **Arendajakogemus**: Microsoft Foundry Modelsi juurutamine võtab nüüd 35–45 minutit (keerukamate alternatiivide puhul 60–90 minuti asemel)
- **Kulude läbipaistvus**: Selged kuluhinnangud ($50-200/kuu) Microsoft Foundry Modelsi näite jaoks
- **Õppeteekond**: AI&#45;arendajatele on nüüd selge alguspunkt&#58; azure&#45;openai&#45;chat
- **Dokumentatsioonistandardid**: Ühtsed eeldatavad väljundid ja kontrollimise sammud

#### Kontrollitud
- ✅ Microsoft Foundry Modelsi näide töötab täielikult koos `azd up`
- ✅ Kõik 11 teostusfaili on süntaktiliselt korrektsed
- ✅ README juhised vastavad tegelikule juurutuskogemusele
- ✅ Dokumentatsiooni lingid uuendati enam kui kaheksas kohas
- ✅ Näidete register kajastab täpselt nelja kohalikku näidet
- ✅ Tabelites pole dubleerivaid välislinke
- ✅ Kõik navigeerimisviited on õiged

#### Tehniline teostus
- **Microsoft Foundry Modelsi arhitektuur**: gpt&#45;4&#46;1 &#43; Key Vault &#43; Container Appsi muster
- **Turvalisus**: Hallatud identiteet on kasutamiseks valmis, saladused asuvad Key Vaultis
- **Seire**: Application Insightsi lõiming
- **Kulude haldus**: Tokenite jälgimine ja kasutuse optimeerimine
- **Juurutamine**: Üks `azd up` käsk täielikuks seadistamiseks

### [v3.6.0] - 2025-11-19

#### Suur uuendus&#58; Container Appsi juurutamise näited
**See versioon sisaldab põhjalikke ja tootmiskeskkonnaks valmis konteinerirakenduste juurutamise näiteid Azure Developer CLI abil (AZD), koos täieliku dokumentatsiooni ja lõiminguga õppeteekonda.**

#### Lisatud
- **🚀 Container Appsi näited**: Uued kohalikud näited asuvad kaustas `examples/container-app/`:
  - [Põhijuhend](examples/container-app/README.md)&#58; konteinerjuurutuste, kiirkäivituse, tootmiskeskkonna ja täiustatud mustrite täielik ülevaade
  - [Lihtne Flaski API](../../examples/container-app/simple-flask-api)&#58; algajasõbralik REST API, millel on nulli skaleerimine, tervisekontrollid, seire ja tõrkeotsing
  - [Mikroteenuste arhitektuur](../../examples/container-app/microservices)&#58; tootmiskeskkonnaks valmis mitme teenuse juurutus (API Gateway, Product, Order, User, Notification), asünkroonne sõnumivahetus, Service Bus, Cosmos DB, Azure SQL, hajutatud jälitus ning sinine&#45;roheline/ja canary&#45;juurutus
- **Parimad tavad**: Turvalisuse, seire, kulude optimeerimise ja CI/CD&#45;juhised konteineripõhiste töökoormuste jaoks
- **Koodinäited**: Täielik `azure.yaml`, Bicepi mallid ja mitmes keeles teenuste teostused (Python, Node.js, C#, Go)
- **Testimine ja tõrkeotsing**: Lõpust lõpuni testimisstsenaariumid, seirekäsud ja tõrkeotsingu juhised

#### Muudetud
- **README.md**: Uuendati nii, et see tutvustaks uusi konteinerirakenduste näiteid ja lingiks neile jaotises „Kohalikud näited – konteinerirakendused“
- **näidete/README.md**: Uuendati konteinerirakenduste näidete esiletõstmiseks, võrdlusmaatriksi kirjete lisamiseks ning tehnoloogia/ja arhitektuuri viidete uuendamiseks
- **Kursuse kava ja õppejuhend**: Uuendati, et viidata uutele konteinerirakenduste näidetele ja juurutusmustritele asjakohastes peatükkides

#### Kontrollitud
- ✅ Kõiki uusi näiteid saab juurutada käsuga `azd up` ja need järgivad parimaid tavasid
- ✅ Dokumentatsiooni ristlingid ja navigeerimine on uuendatud
- ✅ Näited hõlmavad stsenaariume algajast edasijõudnuni, sealhulgas tootmiskeskkonna mikroteenuseid

#### Märkused
- **Ulatus**: Ainult ingliskeelne dokumentatsioon ja näited
- **Järgmised sammud**: Lisada tulevastes väljalasetes täiendavaid täiustatud konteinerimustreid ja CI/CD&#45;automaatika

### [v3.5.0] - 2025-11-19

#### Toote kaubamärgi muutmine&#58; Microsoft Foundry
**Selles versioonis muudetakse põhjalikult kõigis ingliskeelsetes dokumentides tootenimi „Microsoft Foundry“ nimeks „Microsoft Foundry“, kajastades Microsofti ametlikku kaubamärgimuutust.**

#### Muudetud
- **🔄 Tootenime uuendus**: Täielik kaubamärgimuutus nimelt „Microsoft Foundry“ nimele „Microsoft Foundry“
  - Uuendati kõiki viiteid ingliskeelses dokumentatsioonis kaustas `docs/` kaust
  - Kaust nimetati ümber&#58; `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Fail nimetati ümber&#58; `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kokku uuendati 23 sisuviidet seitsmes dokumentatsioonifailis

- **📁 Kaustastruktuuri muudatused**:
  - `docs/ai-foundry/` nimetati ümber nimeks `docs/microsoft-foundry/`
  - Kõiki ristviiteid uuendati, et need kajastaksid uut kaustastruktuuri
  - Navigeerimislingid kontrolliti kogu dokumentatsioonis

- **📄 Failide ümbernimetamised**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kõik siselingid uuendati, et need viitaksid uuele failinimele

#### Uuendatud failid
- **Peatükkide dokumentatsioon** (7 faili):
  - `docs/microsoft-foundry/ai-model-deployment.md` &#45; 3 navigeerimislingi uuendust
  - `docs/microsoft-foundry/ai-workshop-lab.md` &#45; 4 tootenime viidet uuendatud
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` &#45; Microsoft Foundry oli juba kasutusel (eelmiste uuenduste käigus)
  - `docs/microsoft-foundry/production-ai-practices.md` &#45; 3 viidet uuendatud (ülevaade, kogukonna tagasiside, dokumentatsioon)
  - `docs/getting-started/azd-basics.md` &#45; 4 ristviidet uuendatud
  - `docs/getting-started/first-project.md` &#45; 2 peatüki navigeerimislinki uuendatud
  - `docs/getting-started/installation.md` &#45; 2 järgmise peatüki linki uuendatud
  - `docs/troubleshooting/ai-troubleshooting.md` &#45; 3 viidet uuendatud (navigeerimine, Discordi kogukond)
  - `docs/troubleshooting/common-issues.md` &#45; 1 navigeerimislink uuendatud
  - `docs/troubleshooting/debugging.md` &#45; 1 navigeerimislink uuendatud

- **Kursuse struktuurifailid** (2 faili):
  - `README.md` &#45; 17 viidet uuendatud (kursuse ülevaade, peatükkide pealkirjad, mallide jaotis, kogukonna vaated)
  - `course-outline.md` &#45; 14 viidet uuendatud (ülevaade, õpieesmärgid, kursuse ressursid)

#### Kontrollitud
- ✅ Ingliskeelses dokumentatsioonis pole enam ühtegi „ai&#45;foundry“ kaustatee viidet
- ✅ Ingliskeelses dokumentatsioonis pole enam ühtegi „Microsoft Foundry“ tootenime viidet
- ✅ Kõik navigeerimislingid töötavad uue kaustastruktuuriga
- ✅ Failid ja kaustad nimetati edukalt ümber
- ✅ Peatükkidevahelised ristviited on kontrollitud

#### Märkused
- **Ulatus**: Muudatused tehti ingliskeelses dokumentatsioonis ainult kaustas `docs/` kaust
- **Tõlked**: Tõlkekaustad (`translations/`) selles versioonis ei uuendatud
- **Töötuba**: Töötoa materjalid (`workshop/`) selles versioonis ei uuendatud
- **Näited**: Näidisfailides võib endiselt leiduda viiteid vanale nimetusele (mis lahendatakse tulevases uuenduses)
- **Välislingid**: Välised URL&#45;id ja GitHubi hoidla viited jäävad muutmata

#### Kaastööliste migreerimisjuhend
Kui teil on kohalikke harusid või dokumentatsiooni, mis viitab vanale struktuurile&#58;
1. Uuendage kaustaviited&#58; `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Uuendage failiviited&#58; `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Asendage tootenimi&#58; „Microsoft Foundry“ → „Microsoft Foundry“
4. Kontrollige, et kõik dokumentatsiooni siselingid töötaksid endiselt

---

### [v3.4.0] - 2025-10-24

#### Taristu eelvaate ja valideerimise täiustused
**See versioon lisab põhjaliku toe Azure Developer CLI uuele taristu eelvaate funktsioonile ja täiustab töötoa kasutuskogemust.**

#### Lisatud
- **🧪 azd provision &#45;&#45;preview funktsiooni dokumentatsioon**: Uue taristu eelvaate võimaluse põhjalik käsitlus
  - Käsuviite ja kasutusnäited spikris
  - Üksikasjalik lõiming taristu ettevalmistamise juhendisse koos kasutusjuhtude ja eelistega
  - Eelkontrolli lõiming juurutuse turvalisemaks valideerimiseks
  - Alustamisjuhendi uuendused, mis tutvustavad turvalisust esikohale seadvaid juurutustavasid
- **🚧 Töötoa olekuriba**: Professionaalne HTML&#45;riba, mis näitab töötoa arendusolekut
  - Selgeks kasutajateavituseks mõeldud gradientkujundus ja ehitust tähistavad elemendid
  - Läbipaistvuse tagamiseks viimase uuenduse ajatempel
  - Kõigile seadmetüüpidele sobiv mobiilikujundus

#### Täiustatud
- **Taristu turvalisus**: Eelvaate funktsioon on lõimitud juurutusdokumentatsiooni
- **Juurutuseelne valideerimine**: Automatiseeritud skriptid sisaldavad nüüd taristu eelvaate testimist
- **Arendaja töövoog**: Käsujadasid uuendati, et eelvaade oleks kaasatud parima tavana
- **Töötoa kogemus**: Kasutajatele antakse selged ootused sisu arendusoleku kohta

#### Muudetud
- **Juurutamise parimad tavad**: Eelvaatel põhinev töövoog on nüüd soovitatav lähenemisviis
- **Dokumentatsiooni ülesehitus**: Taristu valideerimine toodi õppeprotsessis varasemaks
- **Töötoa esitlus**: Professionaalne olekuteavitus selge arenduse ajakavaga

#### Täiustatud
- **Turvalisus esikohale**: Taristumuudatusi saab nüüd enne juurutamist valideerida
- **Meeskonnatöö**: Eelvaate tulemusi saab ülevaatuseks ja heakskiitmiseks jagada
- **Kuluteadlikkus**: Ressursikuludest saadakse enne taristu ettevalmistamist parem ülevaade
- **Riskide maandamine**: Eelneva valideerimise abil väheneb juurutuse ebaõnnestumise oht

#### Tehniline teostus
- **Lõiming mitmesse dokumenti**: Eelvaate funktsiooni kirjeldatakse neljas olulises failis
- **Käsulaused**: Dokumentatsioonis kasutatakse ühtset süntaksit ja näiteid
- **Parimate tavade lõiming**: Eelvaade on kaasatud valideerimise töövoogudesse ja skriptidesse
- **Visuaalsed tähised**: Uute funktsioonide selged tähised hõlbustavad nende leidmist

#### Töötoa taristu
- **Oleku teavitamine**: Professionaalne HTML&#45;riba gradiendistiiliga
- **Kasutajakogemus**: Selge arendusolek aitab segadust vältida
- **Professionaalne esitus**: Säilitab hoidla usaldusväärsuse ja seab samal ajal ootused
- **Ajakava läbipaistvus**: Vastutuse tagamiseks on märgitud viimase uuenduse kuupäev&#58; oktoober 2025

### [v3.3.0] - 2025-09-24

#### Täiustatud töötoa materjalid ja interaktiivne õpikogemus
**See versioon sisaldab põhjalikke töötoa materjale, brauseripõhiseid interaktiivseid juhendeid ja struktureeritud õppeteekondi.**

#### Lisatud
- **🎥 Interaktiivne töötoa juhend**: Brauseripõhine töötuba MkDocsi eelvaate võimalusega
- **📝 Struktureeritud töötoa juhised**: Seitsmeastmeline juhendatud õppeteekond avastamisest kohandamiseni
  - 0&#45;Sissejuhatus&#58; töötoa ülevaade ja seadistamine
  - 1&#45;Vali&#45;AI&#45;mall&#58; mallide avastamine ja valimine
  - 2&#45;Valideeri&#45;AI&#45;mall&#58; juurutamine ja valideerimine
  - 3&#45;Tee&#45;AI&#45;mall&#45;osadeks&#58; malli arhitektuuri mõistmine
  - 4&#45;Konfigureeri&#45;AI&#45;mall&#58; konfigureerimine ja kohandamine
  - 5&#45;Kohanda&#45;AI&#45;malli&#58; täiustatud muudatused ja iteratsioonid
  - 6&#45;Eemalda&#45;taristu&#58; puhastamine ja ressursside haldus
  - 7&#45;Kokkuvõte&#58; kokkuvõte ja järgmised sammud
- **🛠Töötoa tööriistad**: MkDocsi konfiguratsioon koos Materiali teemaga täiustatud õpikogemuse jaoks
- **🎯 Praktiline õppeteekond**: Kolmeastmeline metoodika (Avastamine → juurutamine → kohandamine)
- **📱 GitHub Codespacesi lõiming**: Arenduskeskkonna sujuv seadistamine

#### Täiustatud
- **AI&#45;töötoa labor**: Täiendatud põhjaliku 2–3&#45;tunnise struktureeritud õpikogemusega
- **Töötoa dokumentatsioon**: Professionaalne esitus koos navigeerimise ja visuaalsete abivahenditega
- **Õppimise edenemine**: Selged samm&#45;sammulised juhised alates malli valimisest kuni tootmiskeskkonda juurutamiseni
- **Arendajakogemus**: Lõimitud tööriistad sujuvamate arendustöövoogude jaoks

#### Täiustatud
- **Ligipääsetavus**: Brauseripõhine kasutajaliides otsingu, kopeerimisfunktsiooni ja teemavahetusega
- **Iseseisev õpe**: Paindlik töötoa ülesehitus sobib erineva õpitempoga õppijatele
- **Praktiline rakendamine**: Reaalse maailma AI&#45;mallide juurutamise stsenaariumid
- **Kogukonnaga lõimimine**: Discordi lõiming töötoa toe ja koostöö jaoks

#### Töötoa funktsioonid
- **Sisseehitatud otsing**: Võtmesõnade ja õppetundide kiire leidmine
- **Koodiplokkide kopeerimine**: Kõikide koodinäidete kopeerimine hõljutamise abil
- **Teema vahetamine**: Tume/ja hele režiim eri eelistuste jaoks
- **Visuaalsed materjalid**: Ekraanipildid ja diagrammid arusaadavuse parandamiseks
- **Abiteave**: Otsene juurdepääs Discordile kogukonna toe saamiseks

### [v3.2.0] - 2025-09-17

#### Navigeerimise põhjalik ümberkorraldus ja peatükkidel põhinev õppesüsteem
**See versioon tutvustab põhjalikku peatükkidel põhinevat õppestruktuuri ja täiustab navigeerimist kogu hoidlas.**

#### Lisatud
- **📚 Peatükkidel põhinev õppesüsteem**: Kogu kursus korraldati ümber kaheksaks järjestikuseks õppepeatükiks
  - 1&#46; peatükk&#58; alused ja kiirkäivitus (⭐ – 30–45 min)
  - 2&#46; peatükk&#58; AI&#45;põhine arendus (⭐⭐ – 1–2 tundi)
  - 3&#46; peatükk&#58; konfigureerimine ja autentimine (⭐⭐ – 45–60 min)
  - 4&#46; peatükk&#58; taristu koodina ja juurutamine (⭐⭐⭐ – 1–1,5 tundi)
  - 5&#46; peatükk&#58; mitme agendiga AI&#45;lahendused (⭐⭐⭐⭐ – 2–3 tundi)
  - 6&#46; peatükk&#58; juurutuseelne valideerimine ja planeerimine (⭐⭐ – 1 tund)
  - 7&#46; peatükk&#58; tõrkeotsing ja silumine (⭐⭐ – 1–1,5 tundi)
  - 8&#46; peatükk&#58; tootmis&#45; ja ettevõttemustrid (⭐⭐⭐⭐ – 2–3 tundi)
- **📚 Põhjalik navigeerimissüsteem**: Ühtsed navigeerimispäised ja jalused kogu dokumentatsioonis
- **🎯 Edenemise jälgimine**: Kursuse läbimise kontrollnimekiri ja õpitulemuste kontrollimise süsteem
- **🗺Õppeteekonna juhised**: Selged alguspunktid eri kogemustaseme ja eesmärkidega õppijatele
- **🔗 Ristviidete kaudu navigeerimine**: Seotud peatükid ja eeldused on selgelt lingitud

#### Täiustatud
- **README ülesehitus**: Muudeti peatükkidel põhineva korraldusega struktureeritud õppeplatvormiks
- **Dokumentatsiooni navigeerimine**: Igal lehel on nüüd peatüki kontekst ja juhised edasiliikumiseks
- **Mallide korraldus**: Näited ja mallid seostati sobivate õppepeatükkidega
- **Ressursside lõiming**: Spikrid, KKK&#45;d ja õppejuhendid seoti asjakohaste peatükkidega
- **Töötoa lõiming**: Praktilised laborid seostati mitme peatüki õpieesmärkidega

#### Muudetud
- **Õppimise edenemine**: Lineaarselt dokumentatsioonilt mindi üle paindlikule peatükkidepõhisele õppele
- **Konfiguratsiooni asukoht**: Konfiguratsioonijuhend paigutati parema õppimisvoo huvides ümber 3. peatükiks
- **Tehisintellekti sisu lõimimine**: Tehisintellektipõhine sisu on kogu õppeteekonda paremini lõimitud
- **Tootmiskeskkonna sisu**: Täiustatud mustrid koondati ettevõtete õppijatele mõeldud 8. peatükki

#### Täiustatud
- **Kasutajakogemus**: Selged navigeerimisrajad ja peatükkide edenemisnäidikud
- **Juurdepääsetavus**: Ühtsed navigeerimismustrid kursusel hõlpsamaks liikumiseks
- **Professionaalne esitlus**: Ülikoolilaadne kursuse ülesehitus, mis sobib akadeemiliseks ja ettevõttesiseks koolituseks
- **Õppimise tõhusus**: Täiustatud korraldus lühendas asjakohase sisu leidmiseks kuluvat aega

#### Tehniline teostus
- **Navigeerimispäised**: Ühtlustatud peatükkide navigeerimine enam kui 40 dokumentatsioonifailis
- **Jaluse navigeerimine**: Ühtsed edasiliikumise juhised ja peatüki lõpetamise näidikud
- **Ristviitamine**: Põhjalik siselinkide süsteem, mis ühendab seotud mõisteid
- **Peatükkide kaardistus**: Mallid ja näited on selgelt seotud õpieesmärkidega

#### Õppematerjali täiustamine
- **📚 Põhjalikud õpieesmärgid**: Õppematerjal korraldati ümber 8 peatükiga süsteemile vastavaks
- **🎯 Peatükkidepõhine hindamine**: Iga peatükk sisaldab konkreetseid õpieesmärke ja praktilisi harjutusi
- **📋 Edenemise jälgimine**: Nädalapõhine õppegraafik mõõdetavate tulemuste ja läbimise kontrollnimekirjadega
- **❓ Hindamisküsimused**: Iga peatüki teadmiste kontrollküsimused koos professionaalsete õpitulemustega
- **🛠️ Praktilised harjutused**: Praktilised tegevused tegelike juurutusstsenaariumide ja tõrkeotsinguga
- **📊 Oskuste areng**: Selge edasiminek algmõistetest ettevõtte tasemel mustriteni, keskendudes karjääri arengule
- **🎓 Sertifitseerimise raamistik**: Professionaalse arengu õpitulemused ja kogukonna tunnustussüsteem
- **⏱️ Ajakava haldamine**: Struktureeritud 10-nädalane õppeplaan vahe-eesmärkide kontrolliga

### [v3.1.0] - 2025-09-17

#### Täiustatud mitme agendiga tehisintellektilahendused
**See versioon täiustab mitme agendiga jaemüügilahendust paremate agendinimede ja täiendatud dokumentatsiooniga.**

#### Muudetud
- **Mitme agendiga lahenduse terminoloogia**: Selgema arusaamise huvides asendati kogu mitme agendiga jaemüügilahenduses „Cora agent” nimetusega „Customer agent”
- **Agentide arhitektuur**: Kogu dokumentatsioonis, ARM-mallides ja koodinäidetes kasutatakse nüüd ühtselt nimetust „Customer agent”
- **Konfiguratsiooninäited**: Agendi konfiguratsioonimustreid ajakohastati uute nimetamistavadega
- **Dokumentatsiooni ühtsus**: Tagati, et kõik viited kasutavad professionaalseid ja kirjeldavaid agendinimesid

#### Täiustatud
- **ARM-mallide pakett**: Paketti retail-multiagent-arm-template uuendati, lisades viited Customer agentile
- **Arhitektuuridiagrammid**: Mermaidi diagramme värskendati uute agendinimedega
- **Koodinäited**: Pythoni klassides ja teostusnäidetes kasutatakse nüüd nime CustomerAgent
- **Keskkonnamuutujad**: Kõik juurutusskriptid uuendati, et kasutada CUSTOMER_AGENT_NAME tavasid

#### Täiustatud
- **Arendajakogemus**: Dokumentatsioonis on agendi rollid ja kohustused selgemad
- **Valmidus tootmiseks**: Parem kooskõla ettevõtete nimetamistavadega
- **Õppematerjalid**: Õppimiseks intuitiivsemad agendinimed
- **Mallide kasutatavus**: Agendi funktsioonide ja juurutusmustrite mõistmine on lihtsam

#### Tehnilised üksikasjad
- Mermaidi arhitektuuridiagramme uuendati viidetega CustomerAgentile
- Pythoni näidetes asendati klassinimed CoraAgent nimega CustomerAgent
- ARM-malli JSON-konfiguratsioone muudeti nii, et agendi tüübina kasutataks väärtust „customer”
- Keskkonnamuutujad muudeti väärtustest CORA_AGENT_* väärtusteks CUSTOMER_AGENT_* mustrid
- Kõiki juurutuskäske ja konteinerikonfiguratsioone värskendati

### [v3.0.0] - 2025-09-12

#### Suured muudatused – tehisintellektiarendajatele suunamine ja Microsoft Foundry lõimimine
**See versioon muudab hoidla põhjalikuks tehisintellektikeskseks õpperessursiks, kuhu on lõimitud Microsoft Foundry.**

#### Lisatud
- **🤖 Tehisintellektikeskne õpitee**: Täielikult ümber korraldatud sisu, mis seab esikohale tehisintellekti arendajad ja insenerid
- **Microsoft Foundry lõimimise juhend**: Põhjalik dokumentatsioon AZD ühendamiseks Microsoft Foundry teenustega
- **Tehisintellekti mudelite juurutusmustrid**: Üksikasjalik juhend mudelite valiku, konfigureerimise ja tootmiskeskkonda juurutamise strateegiate kohta
- **Tehisintellekti töötoa labor**: 2–3-tunnine praktiline töötuba tehisintellektirakenduste AZD abil juurutatavateks lahendusteks muutmiseks
- **Tehisintellekti tootmiskeskkonna head tavad**: Ettevõtetele sobivad mustrid tehisintellekti töökoormuste skaleerimiseks, jälgimiseks ja turvamiseks
- **Tehisintellektipõhine tõrkeotsingu juhend**: Põhjalik tõrkeotsing Microsoft Foundry Modelsi, Cognitive Servicesi ja tehisintellekti juurutamise probleemide lahendamiseks
- **Tehisintellekti mallide galerii**: Microsoft Foundry mallide valik koos keerukusastmete hinnangutega
- **Töötoa materjalid**: Täielik töötoa ülesehitus praktiliste laborite ja teatmematerjalidega

#### Täiustatud
- **README ülesehitus**: Tehisintellekti arendajatele suunatud; Microsoft Foundry Discordi kogukonna huviandmeid on 45%
- **Õpiteed**: Õpilaste ja DevOpsi inseneride tavapäraste õpiteede kõrval on nüüd eraldi teekond tehisintellekti arendajatele
- **Mallide soovitused**: Esiletõstetud tehisintellekti mallid, sealhulgas azure-search-openai-demo, contoso-chat ja openai-chat-app-quickstart
- **Kogukonna lõimimine**: Täiustatud Discordi kogukonna tugi tehisintellektile pühendatud kanalite ja aruteludega

#### Turvalisus ja tootmiskesksus
- **Hallatava identiteedi mustrid**: Tehisintellektipõhised autentimis- ja turbekonfiguratsioonid
- **Kulude optimeerimine**: Tehisintellekti töökoormuste tokenikasutuse jälgimine ja eelarvehaldus
- **Mitme piirkonna juurutamine**: Tehisintellektirakenduste üleilmse juurutamise strateegiad
- **Jõudluse jälgimine**: Tehisintellektipõhised mõõdikud ja Application Insightsi lõimimine

#### Dokumentatsiooni kvaliteet
- **Lineaarne kursuse ülesehitus**: Loogiline areng algtasemelt täiustatud tehisintellekti juurutusmustriteni
- **Kontrollitud URL-id**: Kõik välised hoidlate lingid kontrolliti ja need on kättesaadavad
- **Täielik teatmematerjal**: Kõik sisemised dokumentatsiooni lingid kontrolliti ja need toimivad
- **Valmis tootmiskeskkonnaks**: Ettevõtetele mõeldud juurutusmustrid koos tegeliku elu näidetega

### [v2.0.0] - 2025-09-09

#### Suured muudatused – hoidla ümberkorraldamine ja professionaalsemaks muutmine
**See versioon kujutab endast hoidla struktuuri ja sisu esituse põhjalikku uuendamist.**

#### Lisatud
- **Struktureeritud õpperaamistik**: Kõik dokumentatsiooni lehed sisaldavad nüüd jaotisi „Sissejuhatus”, „Õpieesmärgid” ja „Õpitulemused”
- **Navigeerimissüsteem**: Lisati eelmise/ja järgmise õppetunni lingid kogu dokumentatsiooni, et õppija saaks juhendatud viisil edasi liikuda
- **Õppematerjal**: Põhjalik study-guide.md õpieesmärkide, praktiliste harjutuste ja hindamismaterjalidega
- **Professionaalne esitlus**: Juurdepääsetavuse ja professionaalse väljanägemise parandamiseks eemaldati kõik emotikonid
- **Täiustatud sisu struktuur**: Õppematerjalide korraldust ja voogu parandati

#### Muudetud
- **Dokumentatsiooni vorming**: Kogu dokumentatsioon ühtlustati, kasutades järjepidevat õppimisele keskenduvat ülesehitust
- **Navigeerimisvoog**: Kõigis õppematerjalides rakendati loogilist edenemisjärjestust
- **Sisu esitlus**: Selge ja professionaalse vorminduse huvides eemaldati dekoratiivsed elemendid
- **Linkide struktuur**: Kõiki siselinke uuendati uue navigeerimissüsteemi toetamiseks

#### Täiustatud
- **Juurdepääsetavus**: Ekraanilugejatega parema ühilduvuse tagamiseks eemaldati sõltuvus emotikonidest
- **Professionaalne välimus**: Puhas, akadeemilises stiilis esitlus, mis sobib ettevõtetes õppimiseks
- **Õppimiskogemus**: Struktureeritud lähenemine, kus iga õppetunni eesmärgid ja tulemused on selgelt määratletud
- **Sisu korraldus**: Seotud teemade loogilisem järjestus ja parem seostatus

### [v1.0.0] - 2025-09-09

#### Esialgne väljalase – põhjalik AZD õppehoidla

#### Lisatud
- **Põhidokumentatsiooni struktuur**
  - Täielik alustamisjuhendite sari
  - Põhjalik juurutamise ja ressursside ettevalmistamise dokumentatsioon
  - Üksikasjalikud tõrkeotsingu materjalid ja silumisjuhendid
  - Juurutamiseelsed valideerimistööriistad ja protseduurid

- **Alustamismoodul**
  - AZD alused: põhimõisted ja terminoloogia
  - Installijuhend: platvormipõhised häälestusjuhised
  - Konfiguratsioonijuhend: keskkonna häälestamine ja autentimine
  - Esimese projekti õpetus: praktiline samm-sammuline õpe

- **Juurutamise ja ressursside ettevalmistamise moodul**
  - Juurutusjuhend: täieliku töövoo dokumentatsioon
  - Ressursside ettevalmistamise juhend: taristu koodina Bicepiga
  - Tootmiskeskkonda juurutamise head tavad
  - Mitme teenusega arhitektuurimustrid

- **Juurutamiseelse valideerimise moodul**
  - Võimsuse planeerimine: Azure'i ressursside saadavuse valideerimine
  - SKU valimine: põhjalikud juhised teenusetaseme valimiseks
  - Käivituseelsed kontrollid: automatiseeritud valideerimisskriptid (PowerShell ja Bash)
  - Kulude hindamise ja eelarve planeerimise tööriistad

- **Tõrkeotsingu moodul**
  - Levinud probleemid: sageli ette tulevad tõrked ja nende lahendused
  - Silumisjuhend: süstemaatilised tõrkeotsingu meetodid
  - Täiustatud diagnostikatehnikad ja -tööriistad
  - Jõudluse jälgimine ja optimeerimine

- **Ressursid ja teatmematerjalid**
  - Käskude spikker: oluliste käskude kiirviide
  - Sõnastik: põhjalikud terminite ja lühendite selgitused
  - KKK: üksikasjalikud vastused levinud küsimustele
  - Väliste ressursside lingid ja kogukonna kontaktid

- **Näited ja mallid**
  - Lihtsa veebirakenduse näide
  - Staatilise veebisaidi juurutusmall
  - Konteinerrakenduse konfiguratsioon
  - Andmebaasi lõimimise mustrid
  - Mikroteenuste arhitektuuri näited
  - Serverita funktsioonide teostused

#### Funktsioonid
- **Mitme platvormi tugi**: Windowsi, macOS-i ja Linuxi installi- ja konfiguratsioonijuhendid
- **Erinevatele oskustasemetele**: Sisu on mõeldud nii õpilastele kui ka professionaalsetele arendajatele
- **Praktiline fookus**: Praktilised näited ja tegeliku elu stsenaariumid
- **Põhjalik käsitlus**: Algmõistetest täiustatud ettevõttetaseme mustriteni
- **Turvalisus esikohal**: Head turbetavad on lõimitud kogu materjali ulatuses
- **Kulude optimeerimine**: Juhised kulutõhusate juurutuste ja ressursside haldamiseks

#### Dokumentatsiooni kvaliteet
- **Üksikasjalikud koodinäited**: Praktilised ja testitud koodinäited
- **Samm-sammulised juhised**: Selged ja rakendatavad juhised
- **Põhjalik tõrgete käsitlemine**: Levinud probleemide tõrkeotsing
- **Heade tavade lõimimine**: Valdkonna standardid ja soovitused
- **Versioonide ühilduvus**: Ajakohane uusimate Azure'i teenuste ja azd funktsioonidega

## Kavandatud tulevased täiustused

### Versioon 3.1.0 (Kavandatud)
#### Tehisintellekti platvormi laiendamine
- **Mitme mudeli tugi**: Lõimimismustrid Hugging Face'i, Azure Machine Learningu ja kohandatud mudelite jaoks
- **Tehisintellekti agendiraamistikud**: Mallid LangChaini, Semantic Kerneli ja AutoGeni juurutamiseks
- **Täiustatud RAG-mustrid**: Vektoriandmebaaside valikud lisaks Azure AI Searchile (Pinecone, Weaviate jne)
- **Tehisintellekti jälgitavus**: Täiustatud jälgimine mudeli jõudluse, tokenikasutuse ja vastuste kvaliteedi jaoks

#### Arendajakogemus
- **VS Code'i laiendus**: AZD ja Microsoft Foundry lõimitud arenduskogemus
- **GitHub Copiloti lõimimine**: Tehisintellekti abil AZD mallide loomine
- **Interaktiivsed õpetused**: Praktilised kodeerimisharjutused koos tehisintellektistsenaariumide automaatse valideerimisega
- **Videosisu**: Täiendavad videoõpetused visuaalsetele õppijatele, keskendudes tehisintellekti juurutamisele

### Versioon 4.0.0 (Kavandatud)
#### Ettevõtete tehisintellektimustrid
- **Juhtimisraamistik**: Tehisintellekti mudelite juhtimine, nõuetele vastavus ja auditeerimisjäljed
- **Mitme rentnikuga tehisintellekt**: Mustrid mitme kliendi teenindamiseks isoleeritud tehisintellektiteenustega
- **Servatehisintellekti juurutamine**: Lõimimine Azure IoT Edge'i ja konteinerintsidentidega
- **Hübriidpilve tehisintellekt**: Tehisintellekti töökoormuste mitmikpilve- ja hübriidjuurutuse mustrid

#### Täiustatud funktsioonid
- **Tehisintellekti töövoogude automatiseerimine**: MLOpsi lõimimine Azure Machine Learningu töövoogudega
- **Täiustatud turvalisus**: Nullusaldusmustrid, privaatlõpp-punktid ja täiustatud ohukaitse
- **Jõudluse optimeerimine**: Täiustatud häälestus- ja skaleerimisstrateegiad suure läbilaskevõimega tehisintellektirakendustele
- **Üleilmne levitamine**: Tehisintellektirakenduste sisu edastamise ja servavahemällu salvestamise mustrid

### Versioon 3.0.0 (Kavandatud) – Asendatud praeguse väljalaskega
#### Kavandatud täiendused – nüüd v3.0.0-s teostatud
- ✅ **Tehisintellektikeskne sisu**: Põhjalik Microsoft Foundry lõimimine (Valmis)
- ✅ **Interaktiivsed õpetused**: Praktiline tehisintellekti töötoa labor (Valmis)
- ✅ **Täiustatud turvalisuse moodul**: Tehisintellektipõhised turvalisusmustrid (Valmis)
- ✅ **Jõudluse optimeerimine**: Tehisintellekti töökoormuste häälestamise strateegiad (Valmis)

### Versioon 2.1.0 (Kavandatud) – Osaliselt teostatud versioonis v3.0.0
#### Väiksemad täiustused – osa neist valmis praeguses väljalaskes
- ✅ **Täiendavad näited**: Tehisintellektikesksed juurutusstsenaariumid (Valmis)
- ✅ **Laiendatud KKK**: Tehisintellektipõhised küsimused ja tõrkeotsing (Valmis)
- **Tööriistade lõimimine**: Täiustatud IDE ja tekstiredaktori lõimimise juhendid
- ✅ **Jälgimise laiendamine**: Tehisintellektipõhised jälgimis- ja teavitusmustrid (Valmis)

#### Kavandatud tulevaseks väljalaskeks
- **Mobiilisõbralik dokumentatsioon**: Mobiilseadmetes õppimiseks kohanduv kujundus
- **Võrguühenduseta juurdepääs**: Allalaaditavad dokumentatsioonipaketid
- **Täiustatud IDE lõimimine**: VS Code'i laiendus AZD ja tehisintellekti töövoogude jaoks
- **Kogukonna juhtpaneel**: Kogukonna mõõdikud ja kaastööde jälgimine reaalajas

## Muudatuste logisse panustamine

### Muudatustest teatamine
Sellesse hoidlasse panustades veenduge, et muudatuste logi kirjed sisaldaksid järgmist:

1. **Versiooninumber**: Semantilise versioonimise järgi (major.minor.patch)
2. **Kuupäev**: Väljalaske või uuendamise kuupäev vormingus YYYY-MM-DD
3. **Kategooria**: Lisatud, Muudetud, Aegunud, Eemaldatud, Parandatud, Turvalisus
4. **Selge kirjeldus**: Lühike kirjeldus tehtud muudatustest
5. **Mõju hinnang**: Kuidas muudatused mõjutavad olemasolevaid kasutajaid

### Muudatuste kategooriad

#### Lisatud
- Uued funktsioonid, dokumentatsiooni jaotised või võimalused
- Uued näited, mallid või õppematerjalid
- Täiendavad tööriistad, skriptid või utiliidid

#### Muudetud
- Olemasolevate funktsioonide või dokumentatsiooni muudatused
- Täpsuse või selguse parandamiseks tehtud uuendused
- Sisu või korralduse ümberstruktureerimine

#### Aegunud
- Funktsioonid või lähenemisviisid, mille kasutamine lõpetatakse järk-järgult
- Dokumentatsiooni jaotised, mis on kavas eemaldada
- Meetodid, millele on paremad alternatiivid

#### Eemaldatud
- Funktsioonid, dokumentatsioon või näited, mis pole enam asjakohased
- Aegunud teave või vananenud lähenemisviisid
- Ülearune või koondatud sisu

#### Parandatud
- Dokumentatsiooni või koodi vigade parandused
- Teatatud probleemide lahendamine
- Täpsuse või funktsionaalsuse täiustused

#### Turvalisus
- Turvalisusega seotud täiustused või parandused
- Turvalisuse heade tavade uuendused
- Turvanõrkuste kõrvaldamine

### Semantilise versioonimise juhised

#### Põhiversioon (X.0.0)
- Muudatused, mis nõuavad kasutajalt tegevust
- Sisu või struktuuri oluline ümberkorraldamine
- Muudatused, mis muudavad põhimõttelist lähenemisviisi või metoodikat

#### Väiksem versioon (X.Y.0)
- Uued funktsioonid või lisatud sisu
- Täiustused, mis säilitavad tagasiühilduvuse
- Lisanäited, tööriistad või ressursid

#### Paikversioon (X.Y.Z)
- Veaparandused ja parandused
- Olemasoleva sisu väikesed täiustused
- Täpsustused ja väikesed täiustused

## Kogukonna tagasiside ja ettepanekud

Julgustame aktiivselt kogukonna tagasisidet, et seda õppematerjali täiustada:

### Kuidas tagasisidet anda
- **GitHubi probleemid**: Teata probleemidest või soovita täiustusi (AI-ga seotud probleemid on teretulnud)
- **Discordi arutelud**: Jaga ideid ja osale Microsoft Foundry kogukonna aruteludes
- **Pull-päringud**: Aita sisu vahetult täiustada, eriti AI-mallide ja juhendite osas
- **Microsoft Foundry Discord**: Osale #Azure'i kanal AZD + AI aruteludeks
- **Kogukonna foorumid**: Osale laiemates Azure'i arendajate aruteludes

### Tagasiside kategooriad
- **AI-sisu täpsus**: AI-teenuste integreerimist ja juurutamist puudutava teabe parandused
- **Õppimiskogemus**: Ettepanekud AI-arendajate õpiteekonna täiustamiseks
- **Puuduv AI-sisu**: Taotlused täiendavate AI-mallide, mustrite või näidete lisamiseks
- **Juurdepääsetavus**: Täiustused erinevate õppimisvajaduste toetamiseks
- **AI-tööriistade integreerimine**: Ettepanekud AI-arenduse töövoo paremaks integreerimiseks
- **AI tootmiskeskkonnas kasutamise mustrid**: Taotlused ettevõtetele mõeldud AI juurutusmustrite lisamiseks

### Vastamiskohustus
- **Probleemidele reageerimine**: Teatatud probleemidele vastatakse 48 tunni jooksul
- **Funktsioonitaotlused**: Hindamine ühe nädala jooksul
- **Kogukonna kaastööd**: Läbivaatamine ühe nädala jooksul
- **Turbeprobleemid**: Kohene prioriteet ja kiirendatud reageerimine

## Hooldusgraafik

### Regulaarsed uuendused
- **Igakuised ülevaatused**: Sisu täpsuse kontroll ja linkide valideerimine
- **Kvartaliuuendused**: Olulised sisulised täiendused ja täiustused
- **Poolaastaülevaatused**: Põhjalik ümberkorraldamine ja täiustamine
- **Iga-aastased väljalasked**: Oluliste täiustustega suuremate versioonide uuendused

### Seire ja kvaliteedi tagamine
- **Automatiseeritud testimine**: Koodinäidete ja linkide regulaarne valideerimine
- **Kogukonna tagasiside arvestamine**: Kasutajate ettepanekute regulaarne kaasamine
- **Tehnoloogiauuendused**: Kooskõla uusimate Azure'i teenuste ja azd väljalasetega
- **Juurdepääsetavuse auditid**: Kaasava disaini põhimõtete regulaarne ülevaatus

## Versioonide tugipoliitika

### Praeguse versiooni tugi
- **Uusim suurversioon**: Täielik tugi koos regulaarsete uuendustega
- **Eelmine suurversioon**: Turbeuuendused ja kriitilised parandused 12 kuu jooksul
- **Pärandversioonid**: Ainult kogukonna tugi, ametlikke uuendusi ei tehta

### Üleviimise juhised
Suurversioonide väljalaskmisel pakume järgmist:
- **Üleviimisjuhendid**: Samm-sammulised üleminekujuhised
- **Ühilduvuse märkused**: Üksikasjad ühildumatute muudatuste kohta
- **Tööriistade tugi**: Üleviimist hõlbustavad skriptid või utiliidid
- **Kogukonna tugi**: Üleviimisega seotud küsimuste jaoks mõeldud foorumid

---

**Navigeerimine**
- **Eelmine õppetund**: [Õppejuhend](resources/study-guide.md)
- **Järgmine õppetund**: Naase lehele [Peamine README](README.md)

**Hoia end kursis**: Jälgi seda repositooriumi, et saada teateid õppematerjalide uute väljalasete ja oluliste uuenduste kohta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->