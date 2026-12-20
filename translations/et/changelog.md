# Muudatuste logi – AZD algajatele

## Sissejuhatus

Selles muudatuste logis on dokumenteeritud kõik AZD algajatele hoidlas tehtud märkimisväärsed muudatused, uuendused ja täiustused. Järgime semantilise versioonimise põhimõtteid ja peame seda logi, et aidata kasutajatel mõista, mis on versioonide vahel muutunud.

## Õpieesmärgid

Seda muudatuste logi läbi vaadates saad:
- olla kursis uute funktsioonide ja lisatud sisuga
- mõista olemasolevasse dokumentatsiooni tehtud täiustusi
- jälgida veaparandusi ja täpsustusi, et tagada teabe õigsus
- jälgida õppematerjalide arengut aja jooksul

## Õpitulemused

Pärast muudatuste logi kirjete läbivaatamist oskad:
- tuvastada õppimiseks saadaval olevat uut sisu ja ressursse
- mõista, milliseid jaotisi on uuendatud või täiustatud
- kavandada oma õpiteekonda kõige ajakohasemate materjalide põhjal
- anda tagasisidet ja teha ettepanekuid edasiste täiustuste kohta

## Versiooniajalugu

### [Unreleased] - 2026-12-10

#### Näidete kaasajastamine ja verifitseerimine
- Salvestati azd **1.40.2**, praegused kohaliku rakenduse sõltuvused ning erinevus praeguse põhiversiooni ja Foundry komplekti minimaalse versiooni vahel.
- Kaasajastati neli kohalikku rakendust ja kontrolliti nende dokumenteeritud Azure’i-põhist käitumist: Flaski CRUD, lüüsi/tootepäringud ja seotud telemeetria, SQL-i püsimälu koos õige hallatava identiteediga ning paroolivaba vestlus koos vestlusajalooga.
- Parandati jaemüügi mudeli/versiooni/SKU vaikeväärtusi ning lisati sünteetiline Entra-põhine järelduskontroll, mis sisaldab lõpetatud vastuse, täpse vastuse, manustamisvektori kuju, ümbersuunamise ja privaatsete tõrgete kaitsemeetmeid. Dokumentatsiooni CI-s läbitakse üksteist jaemüügi regressioonitesti ilma Azure’i mandaatideta.
- Koostati täielik Bookwormi arenduskonteineri funktsioonidega tõmmis ning parandati Docker Feature’i, valikulise Node’i paketi paigaldamise ja Azure CLI pakendamise probleemid.
- Kinnitati kümme välist hoidlat ja dokumenteeriti kõigi 20 komponendi tulemused: neli tõmmist, kaks C# API kompileerimist ja viis Java mooduli järgu/testi edukalt läbitud; üheksa üksust jäid takistatuks.

#### Dokumentatsioon ja õpiteekond
- Lisati link [näidete valideerimise kirjele](examples/VALIDATION.md) kursuse ja peatükkide sisenemispunktidest, hoides varasemate peatükkide ülevaated eraldi äsja tehtud näidete kontrollidest.
- Uuendati [õppejuhendit](resources/study-guide.md) ja algajatele mõeldud kiirjuhendeid, et need kasutaksid arhiivi pandud ülesandemallide asemel hooldatavat Flaski näidet.
- Eristati käivitatavaid kohalikke rakendusi, jaemüügi kohatäitjaid, väliseid lähtekoodi järke, mudeli järeldamist ja tootmiskõlblikkuse töid.
- Dokumenteeriti viis eraldi välist juurutusplaani, ainult sünteetilised sisendid, paroolivaba autentimine ja selge koristustööde vastutus.

#### Piirangud ja privaatsus
- Jaemüügi täieliku mitme piirkonna taristu provisioneerimine on teenusemahu piirangute ja teenusepoolsest provisioneerimispiirangust tingituna endiselt blokeeritud. Edukas laoseisu/manustamisvektori järeldamine ei tõenda kogu jaemüügirakenduse toimivust.
- Arenduskonteineri vaikeväärtusega loomise järeltoiming puutus kokku avaliku PyPI TLS-i tõrgetega; selgesõnaline sertifikaadiga kontrollitud peegeltee läbis kontrolli. Privilegeeritud Docker-in-Docker käituskeskkonda ja Codespacesi interaktiivset käivitamist ei testitud.
- Väliste järkude kontrollimisel kasutati puhast avalikku lähtekoodi ja alternatiivsed avalikud paketiedastusviisid märgistati selgesõnaliselt; väliseid pilvejuurutusi, privaatseid andmeid, talletatud API-võtmeid ega paroole ei kasutatud.
- Avalikud kirjed ei sisalda privaatseid konto- ega/ressursiidentifikaatoreid, lõpp-punktide väärtusi, keskkonna väljavõtteid, tokeneid, mudeli väljundeid ega vektoreid. Arhiiviviited ja vanemad muudatuste logi kirjed on ajaloolised, mitte kehtivad juurutussoovitused.
- Eraldi heaks kiidetud jaemüügiressursside koristamine on lõpetatud ning ressursirühma puudumine on selgesõnaliselt kontrollitud. Vestlusele pühendatud Foundry rühm on alles ja säilitatakse; algsed ajutised rühmad ja kasutamata varurühm puuduvad. Kustutamist uuesti ei esitatud ning sõltumatuid ressursse ei kustutatud ega pehmekustutatud ressursse lõplikult tühjendatud.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry laiendus 1.0 on nüüd üldiselt saadaval

See `microsoft.foundry` 1.0 komplekt on **kasutusele võetud ja üldiselt saadaval**, nagu teatati [5. novembril 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kursusel õpetatakse nüüd välja antud GA töövoogu, mitte tulevast väljalaset. Alustamiseks kasuta AZD-d **versiooniga 1.37.0 või uuemaga** ning `azd ext install microsoft.foundry`.

#### Saadaval selles kursuse uuenduses
- Ingliskeelses juhendis kasutatakse GA komplekti paigaldamise vaikeviisina ning selgitatakse selle seitset sõltumatult versioonitavat põhilaiendust.
- Üks [majutatud agendi ülevaade](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käsitleb ülesvoolu Python Agent Frameworki Responses API näidet, praegust uv-d, Pythonit 3.13 või uuemat, uue/või olemasoleva projekti valimist, mudeli taaskasutamist ja ülevaatust `azure.yaml`.
- Kohalikust keskkonnast pilve viiv töövoog hõlmab Agent Inspectori testimist, Azure’i-põhiste mudelikutsungite kulusid, koodi kaugjärku, juurutatud rakenduse käivitamist, pilvejälitust, juurutuse eelvaadet, logisid ja diagnostikat.
- Eraldi hindamisjuhend käsitleb andmekogumite loomist ja läbivaatamist/hindamismaatriksite loomist, nimetatud hindamise konfigureerimist, varade registreerimist ja tulemuste kontrollimist. Vanemad hindamise/optimeerimise juhised jäävad migratsiooniajalooks ega ole praeguse väljalaske lähtealus.
- Foundry CI/CD-juhised käsitlevad käitaja laienduse paigaldamist, autentitud juurutamist, hindamisvarade/juurdepääsu ja selgesõnalist kvaliteediväravat.
- Koristusjuhistes eristatakse äsja loodud ja taaskasutatud Foundry projekte. Töötoa link viib eraldi GA-harjutuse juurde, asendamata selle näitepõhiseid teste.
- Kursuse navigeerimine, õpieesmärgid, seadistamise eeltingimused, spikker, KKK ja õppejuhend kajastavad GA töövoogu. Genereeritud tõlkeid ei muudeta käsitsi.

#### Ülevaatuse ulatus
- Põhineb GA teadaandel, lingitud Microsoft Learn juhendil ja ülesvoolu näidise konfiguratsioonil. Azure’i reaalajas provisioneerimist, juurutamist, mudeli käivitamist ega hindamist ei tehtud.
- Komplekti GA-staatus ei tähenda, et iga valikuline funktsioon, sõltumatu laiendus või SDK oleks GA-staatuses, ega tõenda näidete tootmiskõlblikkust.

### [v3.24.0]- 2026-11-04

#### Parandatud
- Parandati ingliskeelse kursuse navigeerimine, teisaldatud lehtede teed, puuduvad ankrud ja aegunud välisviited, sealhulgas 2. peatüki link tootmiskeskkonna tehisintellekti juhendile.
- Vaadati kehtiv juhend üle AZD 1.37.2, agents 1.0.0-beta.23 ja evaluations 1.0.0-beta.2 avaldatud versioonidega võrreldes. Dokumenteeriti eraldi `azd ai eval` töövoo ja optimeerimise konfiguratsiooni migratsioon.
- Parandati toetamata CLI lipud, autentimise piirid, lihttekstina salvestatud keskkonna/saladuste juhised, taristu uuendused, mudeli konfiguratsioon ja destruktiivse taastamise näited.
- Töötuba värskendati praeguse AI Agentsi näidise alusel, sh tegelikud hook’id, konfiguratsiooni sisendid, hindamistestid, red teaming’u alguspunktid ja jälgitavus.
- Parandati näidete rakendamise kohta esitatud väiteid ning nendega seotud rakenduse/taristu/konfiguratsiooni probleeme. Jaemüügiarhitektuuri materjal on selgesõnaliselt eristatud täielikult töötavast rakendusest.
- Taastati CodeQL-i keelematrix, valiti arenduskonteinerile toetatud Node.js 24 ning seadistati kontrollijad teatama ebaõnnestunud versioonikäskudest.

#### Lisati
- ainult ingliskeelne võrguühenduseta linkide/ankrute kontrollija, regressioonitestid ja dokumentatsiooni töövoog, mis koostab töötoa ka ranges režiimis. Genereeritud tõlked ja tõlgitud pildid jäetakse välja.

#### Valideerimise ulatus
- Lähtekoodi, süntaksi, konfiguratsiooni, kohaliku käitumise ja võrgulinkide kontroll ei tõenda Azure’i reaalajas juurutatavust, kvoote, RBAC-i, mudelite piirkondlikku saadavust, arveldamist, turbenõuetele vastavust ega tootmiskõlblikkust.
- Allpool olevad vanemad kirjed on ajaloolised ega sisalda kehtivaid käskude või väljalasete juhiseid.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 värskendus: versioonide ajakohastamine
**Selles versioonis kontrollitakse kursuse vastavust `azd` `1.27.1` (2026. aasta juuli uusimale stabiilsele väljalaskele) ja praegusele AI-agendi laienduse eelversioonile `azure.ai.agents` `1.0.0-beta.5`, uuendades kõik „valideeritud versiooni alusel” ribad pärast versioonide 1.26.0, 1.27.0 ja 1.27.1 väljalaskmist.**

#### Muudetud
- **✅ Valideerimise lähtealus uuendati** alates `azd 1.25.6` (2026. aasta juunist) kuni `azd 1.27.1` (2026. aasta juulini) juur-README-s, kõigi peatükkide README-des, 1. peatüki arenduskonteineri õppetunnis (sh fikseeritud versiooniga näidetes), 4. peatüki kohandatud mallide õppetunnis, 5. peatüki mitme agendi õppetunnis ja töötoa dokumentides
- **🤖 2. peatüki lähtealus värskendati** alates `azd 1.23.12` (2026. aasta märtsist) kuni `azd 1.27.1` järgmistes kohtades `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`ning `microsoft-foundry-integration.md`valideerimismärkmete kuupäevad uuendati kujule 2026-07-13
- **🧩 AI-agendi laienduse versioon tõsteti** versioonilt `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` praegusele versioonile `1.0.0-beta.5` 2. peatüki README-s ja `agents.md`
- **🧪 töötoa valideerimise näite** (`azd version` väljund) uuendati kujule `1.27.1`

#### Märkused asjakohaste azd väljalasete kohta (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions for Flex Consumptioni Go tugi, `azd config sub-filter` rentnikupõhised tellimuse filtrid, iseseisvad laienduste komplektid (`azd x pack --bundle`)ning `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry projektide modelleerimine/agendid otse `azure.yaml` (ilma Bicepita/ilma Terraformita käivitamisega), App Service’i konteinerjuurutuse tugi (`host: appservice` + `language: docker`), otsene `-s/--source` kasutamiseks `azd extension` käsud ning `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` lipp `azd extension install`, kataloogist jäetakse aegunud mudelid välja/kvoodipäringud tehakse vaikimisi ning parandati mitu viga

#### Muudetud failid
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

#### Algajate teadmislünkade täitmine #2: mallide loomine, arenduskonteinerid, Pulumi, Azure DevOps, teenuse põhiüksused ja palju muud
**See versioon täidab azd-coverage’i analüüsis esile toodud ülejäänud kesktaseme lüngad: kuidas luua ja avaldada oma mall, korratavad arenduskonteineri/Codespacesi keskkonnad, Pulumi taristupakkuja, Azure DevOpsi CI/CD ülevaade, teenuse põhiüksusega autentimine, hosti valimise juhised (AKS-i/Spring Appsi), `azd restore`/`azd package` selgitused, hook’i tõrgete käsitlemine ning meeskonna/ühiskeskkonna kasutamise tavad.**

#### Lisatud
- **🧱 Uus õppetund 4. peatükki** `docs/chapter-04-infrastructure/custom-templates.md` — oma azd malli loomine: nõutav struktuur (`azure.yaml`, `infra/`, `src/`), `metadata.template` väli, taristu parameetrite seadmine järgmise abil: `uniqueString()` ressursitoken ja `azd-env-name` silt, kohalik testimine järgmise abil: `azd init --template <local-path>`, GitHubis avaldamine ja Awesome AZD galeriisse esitamine
- **📦 Uus õppetund 1. peatükki** `docs/chapter-01-foundation/dev-containers.md` — korratavad azd keskkonnad Dev Containersi ja GitHub Codespacesiga: minimaalne `.devcontainer/devcontainer.json` ametliku `ghcr.io/azure/azure-dev/azd` funktsiooni abil, keelepõhised funktsioonid, `docker-in-docker` konteineri hostide jaoks ja `azd auth login --use-device-code` kaugsisselogimiseks
- **🧩 Pulumi azd-ga** jaotis `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi kaustastruktuur, azd keskkondadega seotud stack’id, nõutavad väljundid/sildistamine ja identne `azd up` / `azd down` töövoog
- **🎯 Hosti valimise juhised** jaotises `docs/chapter-04-infrastructure/provisioning.md` — algajasõbralik võrdlus `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ning `springapp`koos juhistega, millal valida AKS või Azure Spring Apps
- **🛠️ Azure DevOpsi CI/CD ülevaade** jaotises `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, töökoormuse identiteedi liitkasutusega teenuseühendus (OIDC), genereeritud `azure-dev.yml`ning muutujaterühma seadistamine
- **🔑 Teenuse põhiüksused (Muster 4)** lisati `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`jaotisse; mitteinteraktiivne `azd auth login` kliendisaladusega vs. liitkasutusega/OIDC mandaadid, nende kasutamine ja mandaatide turvaline talletamine
- **🪝 Hook’i tõrgete käsitlemine** alajaotis `docs/chapter-04-infrastructure/deployment-guide.md` — väljumiskoodid ja `set -e`, `continueOnError`, hook’ide eraldi testimine järgmise abil: `azd hooks run`, operatsioonisüsteemipõhised kestad ja `--debug`
- **👥 Meeskonna / ühiskeskkonnad** jaotis `docs/chapter-03-configuration/configuration.md` — mis asub `.azure/`jaotises, mida gitignore’iga välistada, arendajapõhised keskkonnad, `azd env list`/`select`ning keskkonnaväärtuste edastamine CI-s/CD
- **🧰 `azd restore` ja laiendatud `azd package`** selgitustega `resources/cheat-sheet.md` — taastab sõltuvused ja koostab juurutamiseks valmis artefakti ilma seda juurutamata

#### Muudetud
- **🧭 4. peatüki õppetundide tabelit** värskendati, et lisada uus „Oma malli loomine” õppetund (Õppetund 3)
- **🧭 1. peatüki õppetundide tabelit** värskendati, et lisada uus „Dev-konteinerid ja Codespaces” õppetund (Õppetund 5); navigeerimise jalused ühendati `bring-your-own-app.md` ja `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Algajatele mõeldud praktiline mitme agendiga õppetund, „Kasuta oma rakendust”, Terraform ja CI/CD läbivaatus
**See versioon täidab täieliku algajate juhendi suurimad lüngad, lisades kaks uut praktilist õppetundi (juurutatava mitme agendiga läbivaatuse ja azd lisamise olemasolevasse rakendusse), algajatele mõeldud sissejuhatuse hook’idesse, Terraformi ja azd-i jaotise, GitHub Actionsi töövoo üksikasjaliku läbivaatuse, selgituse uute eelvaatelaienduste kohta ning selgesõnalise juurutamise kontrollnimekirja.**

#### Lisatud
- **🤝 Uus 5. peatüki õppetund** `docs/chapter-05-multi-agent/multi-agent-basics.md` — täielikult praktiline, juurutatav kahe agendiga läbivaatus (orkestreerija + spetsialistid) päris malli abil (`contoso-creative-writer`), mis käsitleb, millal mitut agenti kasutada, `azd up` töövoogu, juurutatud ressursside mõistmist, agentidevahelist jälitamist, kohandamist ja koristamist
- **📦 Uus 1. peatüki õppetund** `docs/chapter-01-foundation/bring-your-own-app.md` — kuidas lisada azd olemasolevale projektile, kasutades valikut `azd init` („kasuta praeguse kataloogi koodi”), mõistes `azure.yaml` ja `infra/`, `azd infra generate`, hosti tuvastamist ning juurutamist käsuga `azd up`
- **🌐 Terraform azd-iga** jaotis lisati jaotisse `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguratsioon, `.tf` kaustastruktuur, nõutavad `AZURE_*` väljundid ja `azd-env-name` sildistamine ning sama `azd up` / `azd down` töövoog (täidab lünga: Terraformi tuge mainiti, kuid näidati ainult Bicepi kasutamist)
- **⚙️ GitHub Actionsi töövoo üksikasjalik läbivaatus** jaotises `docs/chapter-08-production/production-ai-practices.md` — GitHubi hoidlast automaatsete juurutusteni: `azd pipeline config`, OIDC föderaalidentimisteave (salvestatud saladusi pole vaja), genereeritud `azure-dev.yml`ning juhised saladuste ja muutujate kasutamiseks
- **🪝 Algajatele mõeldud sissejuhatus „Hook’id on sinu jaoks uued?”** jaotises `docs/chapter-04-infrastructure/deployment-guide.md` — mis on hook, hook’i etappide tabel, esimene minimaalne hook ning hook’ide käsitsi käitamine käsuga `azd hooks run`
- **✅ "kontrollnimekiri „Kontrolli juurutust”** lisati jaotise 5. sammu juurde `docs/chapter-01-foundation/first-project.md` — suitsutest, tervisekontrolli lõpp-punkti kontroll ja selgesõnalised edutingimused
- **🧩 Uute eelvaatelaienduste selgitus** `azure.ai.skills` ja `azure.ai.connections` (mis need on ja millal neid kasutada) jaotises `docs/chapter-08-production/production-ai-practices.md`

#### Muudetud
- **🧭 5. peatüki õppetundide tabelit** parandati: `multi-agent-basics.md` on nüüd 1. õppetund (ainus täielikult praktiline õppetund), märkides ausalt, et 2. õppetund asub 6. peatükis ja jaemüügi stsenaarium on arhitektuurilahendus, mitte ühe käsuga kasutatav mall
- **🧭 1. peatüki õppetundide tabelit** täiendati uue õppetunniga „Kasuta oma rakendust” (4. õppetund)
- **🔗 Navigeerimise jaluseid** värskendati: `first-project.md` viitab nüüd edasi jaotisele `bring-your-own-app.md`

#### Parandatud
- **🧱 Täideti Terraformi lünk, kus tuge mainiti, kuid seda ei näidatud** — varem viitas kursus Terraformi toele seda näitamata
- **🔀 Parandati eksitavad 5. peatüki ristviited** mis jätsid ekslikult mulje, et täielik mitme agendiga teostus on olemas, kuigi olemas oli ainult arhitektuurilahendus

#### Värskendatud failid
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

#### AZD 1.25.6 värskendus, täielikud agendi elutsükli käsud ja Aspire’i kaubamärgi uuendus
**See versioon kontrollib kursuse vastavust versioonile `azd` `1.25.6` (juuni 2026) ja `azure.ai.agents` `0.1.40-preview` laiendab tehisintellekti juhiseid agendi raamistiku loomiselt kogu agendi elutsüklile (testimine → hindamine → optimeerimine → kontrollimine → kustutamine), toob esile uued `azure.ai.skills` ja `azure.ai.connections` eelvaatelaiendused ning märgib tootenime muutuse „.NET Aspire” → „Aspire”.**

#### Lisatud
- **🔁 Agendi täieliku elutsükli käsitlus** algajatele ja tehisintellekti inseneridele kogu dokumentatsioonis:
  - `docs/chapter-01-foundation/azd-basics.md` — elutsükli tabel (raamistiku loomine → testimine → mõõtmine → täiustamine → kontrollimine → koristamine) lisati jaotisse „Laiendused ja tehisintellekti käsud”
  - `docs/chapter-08-production/production-ai-practices.md` — uus jaotis „Agendi elutsükli haldamine”, mis käsitleb `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`ning `delete --force`
  - `resources/cheat-sheet.md` — tehisintellekti agendi käskude laiendamine käsuga `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`ning `delete --force`
- **🧩 Uued eelvaatelaiendused** dokumenteeriti: `azure.ai.skills` (korduvkasutatavad agendioskused) ja `azure.ai.connections` (Foundry ühendused) lisati laienduste tabelisse ja spikrisse
- **⏱️ Vastamisaja juhised** — `azd ai agent invoke` näidetes märgitakse nüüd, et kuvatakse kogulatentsus ja aeg esimese baidini
- **📌 Versiooniriba** juur-README-failis suunab õppijaid versioonidele `azd version` ja `azd upgrade`

#### Muudetud
- **✅ Valideerimise lähteversiooni uuendati** märtsist `azd 1.23.12` (2026. aasta märts) juunini `azd 1.25.6` (juuni 2026) kõigis peatükkide README-failides ja töötoa dokumentides
- **🤖 2. peatüki laienduse märkust** uuendati versioonilt `azure.ai.agents` `0.1.18-preview` versioonile `0.1.40-preview`
- **🧪 Töötoa valideerimise näite** (`azd version` väljundit) värskendati kujule `1.25.6`
- **🧭 README jaotist „Mis on azd-is uut?”"** värskendati, et tõsta esile agendi täielikku elutsüklit, uusi tehisintellekti laiendusi ja hiljutisi kasutusmugavuse parandusi (`azd init` idempotentsus, `azd auth login` aegunud loa eemaldamine, `azd tool` esmakordse käivitamise viip)
- **📖 2. peatüki agents.md-faili (valik 4)** suunab nüüd õppijaid juurutamisjärgsete elutsüklikäskude juurde, mitte ei piirdu käsuga `azd up`

#### Parandatud
- **🏷️ Tootenimetus** — lisati märkus Aspire’i kaubamärgi uuendamise kohta („.NET Aspire” kannab nüüd lihtsalt nime „Aspire”); azd-i Aspire’i tugi ei muutunud
- **🔎 Väljalaske reaalajas valideerimine** kinnitati Azure Developer CLI väljalaskevoo põhjal: CLI stabiilne versioon `1.25.6` (2026-06-12) ja `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Värskendatud failid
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

#### Algajate sisseelamise täpsustused, seadistuse valideerimine ja AZD käskude lõplik korrastus
**See versioon jätkab AZD 1.23 valideerimiskontrolli algajatele suunatud dokumentatsioonitäiendusega: täpsustab AZD-põhiseid autentimisjuhiseid, lisab kohaliku seadistuse valideerimisskriptid, kontrollib olulisi käske AZD CLI reaalajas versiooniga ning eemaldab viimased aegunud ingliskeelse lähteteksti käsuviited, mis ei olnud muudatuste logis.**

#### Lisatud
- **🧪 Algajatele mõeldud seadistuse valideerimisskriptid** koos käskudega `validate-setup.ps1` ja `validate-setup.sh` et õppijad saaksid enne 1. peatüki alustamist vajalikud tööriistad üle kontrollida
- **✅ Esialgsed seadistuse valideerimise sammud** juur-README-faili ja 1. peatüki README-faili, et puuduvad eeltingimused tuvastataks enne `azd up`

#### Muudetud
- **🔐 Algajatele mõeldud autentimisjuhised** käsitlevad nüüd järjepidevalt `azd auth login` AZD-i töövoogude põhilahendusena, kusjuures `az login` on märgitud valikuliseks, välja arvatud juhul, kui Azure CLI käske kasutatakse otse
- **📚 1. peatüki sisseelamisvoogu** muudeti nii, et see suunab õppijaid kohalikku seadistust enne installimist, autentimist ja esimest juurutamist kontrollima
- **🛠️ Valideerija teateid** muudeti nii, et AZD-d üksi kasutavate algajate jaoks on blokeerivad nõuded valikulistest Azure CLI hoiatustest selgelt eristatud
- **📖 Konfiguratsiooni-, tõrkeotsingu- ja näitedokumente** muudeti nii, et need eristaksid nõutavat AZD-autentimist valikulisest Azure CLI sisselogimisest juhtudel, kus varem esitati mõlemat kontekstita

#### Parandatud
- **📋 Allesjäänud ingliskeelse lähteteksti käsuviited** uuendati AZD praegustele vormidele, sealhulgas `azd config show` spikris ja `azd monitor --overview` kus oli mõeldud Azure Portali ülevaatejuhis
- **🧭 1. peatüki algajatele suunatud väiteid** leevendati, et vältida kõigi mallide ja Azure’i ressursside puhul garanteeritud veavaba töö või tagasipööramise lubamist
- **🔎 CLI reaalajas valideerimine** kinnitas praeguse toe järgmistele käskudele: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`ja `azd down --force --purge`

#### Värskendatud failid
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

#### AZD 1.23.12 valideerimine, töötoa keskkondade laiendamine ja tehisintellekti mudelite värskendamine
**See versioon valideerib dokumentatsiooni versiooni põhjal `azd` `1.23.12`, uuendab aegunud AZD-käskude näiteid, värskendab tehisintellekti mudelite juhised praegustele vaikeväärtustele ning laiendab töötoa juhiseid GitHub Codespacesist kaugemale, et toetada ka dev-konteinereid ja kohalikke kloone.**

#### Lisatud
- **✅ Valideerimismärkused põhipeatükkides ja töötoa dokumentides** et uuemaid või vanemaid CLI järke kasutavad õppijad teaksid selgelt, millise AZD-i lähteversiooni alusel testiti
- **⏱️ Juurutamise ajalõpu juhised** kaua kestvate tehisintellekti rakenduste juurutamiseks käsuga `azd deploy --timeout 1800`
- **🔎 Laienduste kontrollimise juhised** koos käsuga `azd extension show azure.ai.agents` tehisintellekti töövoo dokumentides
- **🌐 Laiemad töötoa keskkondade juhised** GitHub Codespacesi, dev-konteinerite ja MkDocsiga kohalike kloonide kohta

#### Muudetud
- **📚 Peatükkide sissejuhatavad README-failid** märgivad nüüd järjepidevalt, et valideeriti versiooni põhjal `azd 1.23.12` aluste, konfiguratsiooni, taristu, mitme agendi, juurutamiseelse, tõrkeotsingu ja tootmiskeskkonna jaotistes
- **🛠️ AZD-käskude viiteid** uuendati kogu dokumentatsioonis praegustele vormidele:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` või `azd env get-value(s)` olenevalt kontekstist
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` kus on mõeldud Application Insightsi ülevaade
- **🧪 Eelvaate ettevalmistamise näiteid** lihtsustati, et kasutada praegu toetatud viise, näiteks `azd provision --preview` ja `azd provision --preview -e production`
- **🧭 Töötoa voogu** muudeti nii, et õppijad saaksid laborid läbida Codespacesis, dev-konteineris või kohalikus kloonis, selle asemel et eeldada ainult Codespacesi kasutamist
- **🔐 Autentimisjuhistes** eelistatakse nüüd käsku `azd auth login` AZD-i töövoogude jaoks, kusjuures `az login` on märgitud valikuliseks, kui Azure CLI käske kasutatakse otse

#### Parandatud
- **🪟 Windowsi installikäsud** ühtlustati praeguse `winget` paketivorminguga installijuhendis
- **🐧 Linuxi installijuhiseid** parandati, et vältida toetamata distributsioonipõhiseid `azd` paketihalduri juhiseid ja viidata selle asemel vajaduse korral väljalaskevaradele
- **📦 AI-mudeli näited** värskendati vanematelt vaikeväärtustelt, näiteks `gpt-35-turbo` ja `text-embedding-ada-002` praeguste näideteni, näiteks `gpt-4.1-mini`, `gpt-4.1`ning `text-embedding-3-large`
- **📋 Juurutamise ja diagnostika koodinäited** parandati nii, et logides, skriptides ja tõrkeotsingu juhistes kasutataks ajakohaseid keskkonna- ja olekukäske
- **⚙GitHub Actionsi juhiseid** värskendati väärtuselt `Azure/setup-azd@v1.0.0` väärtusele `Azure/setup-azd@v2`
- **🤖 MCP/Copiloti nõusoleku juhised** värskendati väärtuselt `azd mcp consent` väärtusele `azd copilot consent list`

#### Täiustatud
- **🧠 AI peatüki juhised** selgitavad nüüd paremini eelvaatest sõltuvat `azd ai` käitumist, rentnikupõhist sisselogimist, praegust laienduste kasutamist ja ajakohastatud mudelite juurutamise soovitusi
- **🧪 Töötoa juhised** kasutavad nüüd realistlikumaid versiooninäiteid ja praktiliste laborite jaoks selgemaid keskkonna seadistamise juhiseid
- **📈 Tootmise ja tõrkeotsingu dokumentatsioon** on nüüd paremini kooskõlas praeguste seire-, varumudeli- ja hinnataseme näidetega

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
**See versioon lisab `azd ai`, `azd extension`, ning `azd mcp` käsukirjeldused kõikidesse AI-ga seotud peatükkidesse, parandab agents.md katkised lingid ja aegunud koodi, uuendab spikrit ning teeb jaotise Example Templates põhjaliku ümberkorralduse valideeritud kirjelduste ja uute Azure AI AZD mallidega.**

#### Lisatud
- **🤖 AZD AI CLI käsukirjeldused** 7 failis (varem ainult 8. peatükis):
  - `docs/chapter-01-foundation/azd-basics.md` — Uus jaotis „Extensions and AI Commands”, mis tutvustab `azd extension`, `azd ai agent init`ning `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 4. valik: `azd ai agent init` koos võrdlustabeliga (mallipõhine lähenemine vs manifestipõhine lähenemine)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Alajaotised „AZD Extensions for Foundry” ja „Agent-First Deployment”
  - `docs/chapter-05-multi-agent/README.md` — Kiirkäivitus näitab nüüd nii mallipõhist kui ka manifestipõhist juurutust
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Juurutamise jaotis sisaldab nüüd ka `azd ai agent init` valikut
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Alajaotis „AZD AI Extension Commands for Diagnostics”
  - `resources/cheat-sheet.md` — Uus jaotis „AI & Extensions Commands” koos käskudega `azd extension`, `azd ai agent init`, `azd mcp`ning `azd infra generate`
- **📦 Uued AZD AI näitemallid** asukohas `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET-i RAG-vestlus Blazor WebAssembly, Semantic Kerneli ja häälvestluse toega
  - **azure-search-openai-demo-java** — Java RAG-vestlus Langchain4J abil, ACA-ga/AKS-i juurutusvalikud
  - **contoso-creative-writer** — Mitme agendiga loovkirjutamise rakendus, mis kasutab Azure AI Agent Service'i, Bing Groundingut ja Promptyt
  - **serverless-chat-langchainjs** — Serverless RAG Azure Functionsi, LangChain.js-i ja Cosmos DB abil ning Ollama kohaliku arenduse toega
  - **chat-with-your-data-solution-accelerator** — Ettevõtetele mõeldud RAG-kiirendi haldusportaali, Teamsi integratsiooni ja PostgreSQL-iga/Cosmos DB valikud
  - **azure-ai-travel-agents** — Mitme agendiga MCP orkestreerimise näiterakendus, mille serverid kasutavad .NET-i, Pythoni, Javat ja TypeScripti
  - **azd-ai-starter** — Minimaalne Azure AI taristu Bicepi käivitusmall
  - **🔗 Link Awesome AZD AI galeriile** — Viide galeriile [awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (üle 80 malli)

#### Parandatud
- **🔗 agents.md navigeerimine**: Eelmise ja järgmise lingid vastavad nüüd 2. peatüki README õppetundide järjestusele/Microsoft Foundry integratsioon → agendid → AI-mudelite juurutamine (agents.md katkised lingid)
- **🔗 parandati**: `production-ai-practices.md` 3 esinemiskohta `../chapter-08-production/production-ai-practices.md` (agents.md aegunud kood)
- **📦 Asendati**: järgmisega `opencensus` + OpenTelemetry SDK `azure-monitor-opentelemetry` agents.md vigane API
- **🐛 Teisaldati**: asukohast `max_tokens` asukohta `create_agent()` kuna `create_run()` agents.md tokenite loendamine `max_completion_tokens`
- **🔢 Ligikaudne**: hinnang asendati väärtusega `len//4` azure-search-openai-demo `tiktoken.encoding_for_model()`
- **Teenused parandati kujult „Cognitive Search + App Service” kujule „Azure AI Search + Azure Container Apps”**: vaikehosti muudeti oktoobris 2024 (contoso-chat)
- **Kirjeldust uuendati, et see viitaks Azure AI Foundryle ja Promptyle ning vastaks hoidla tegelikule pealkirjale ja tehnoloogiatele**: Eemaldatud

#### ai-document-processing
- **Eemaldati mittetoimiv malliviide**: hoidla pole AZD mallina avalikult kättesaadav (Täiustatud)

#### agents.md harjutused
- **📝 Harjutus 1 näitab nüüd oodatavat väljundit ja**: sammu; harjutus 2 sisaldab täielikku `azd monitor` registreerimiskoodi; harjutuses 3 asendati ebamäärased juhised konkreetsete `FunctionTool` käskudega `prepdocs.py` agents.md ressursid
- **📚 Dokumentatsiooni lingid uuendati Azure AI Agent Service'i ajakohaste dokumentide ja kiirkäivituse juurde**: agents.md järgmiste sammude tabel
- **📋 Täieliku peatükikatte jaoks lisati viide AI Workshop Labile**: Uuendatud failid

#### Kursuse navigeerimise täiustus
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### See versioon täiustab faili README.md peatükkide vahel navigeerimist, kasutades paremat tabelivormingut
**Muudetud.**

#### Kursuse ülevaate tabel
- **Täiendatud otselinkide, kestuse hinnangute ja keerukustasemetega**: Kaustade korrastus
- **Eemaldati üleliigsed vanad kaustad**: juurutamine (, alustamine/, juurutuseelne/, tõrkeotsing/Linkide valideerimine/)
- **Kõik kursuse ülevaate tabeli enam kui 21 siselinki kontrolliti**: Tootenimede uuendused

### [v3.16.0] - 2026-02-05

#### See versioon uuendab tootemärgistuse praegustele Microsofti kaubamärkidele vastavaks
**Muudetud.**

#### Microsoft Foundry → Microsoft Foundry
- **Kõik viited uuendati tõlkimata failides**: Azure AI Agent Service → Foundry Agents
- **Teenuse nimi uuendati, et see vastaks praegusele kaubamärgile**: Uuendatud failid

#### - Kursuse peamine avaleht
- `README.md` - Versiooniajalugu
- `changelog.md` - Kursuse struktuur
- `course-outline.md` - AI-agentide juhend
- `docs/chapter-02-ai-development/agents.md` - Näidete dokumentatsioon
- `examples/README.md` - Töötoa avaleht
- `workshop/README.md` - Töötoa register
- `workshop/docs/index.md` - Kõik töötoa juhendfailid
- `workshop/docs/instructions/*.md` Hoidla põhjalik ümberkorraldus: peatükkide kaupa nimetatud kaustad

---

### [v3.15.0] - 2026-02-05

#### Selles versioonis korraldatakse dokumentatsioon ümber eraldi peatükikaustadesse, et navigeerimine oleks selgem
**Kaustade ümbernimetamine.**

#### Vanad kaustad asendati peatükinumbritega kaustadega:
Lisati uus:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Failide teisaldamine `docs/chapter-05-multi-agent/`

#### Fail
| Asukohast | Asukohta | azd-basics.md |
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
| deployment | chapter-04-infrastructure/ | Kõik juurutuseelsed failid/ |
| pre-deployment | chapter-06-pre-deployment/ | Kõik tõrkeotsingu failid/ |
| troubleshooting | chapter-07-troubleshooting/ | Lisatud/ |

#### Peatükkide README-failid
- **📚 Igasse peatükikausta loodi README.md, mis sisaldab järgmist:**: Õpieesmärgid ja kestus
  - Kirjeldustega õppetundide tabel
  - Kiirkäivituse käsud
  - Lingid teistele peatükkidele
  - Muudetud

#### Kõik siselingid uuendati
- **🔗 Dokumentatsioonifailides uuendati enam kui 78 asukohaviidet**: Peamine README.md
- **🗺Kursuse ülevaadet uuendati uue peatükistruktuuriga**: näited
- **📝 README.md/Peatükikaustadevahelised viited uuendati**: Eemaldatud

#### Vana kaustastruktuur
- getting-started (, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/Hoidla ümberkorraldus: peatükkide vaheline navigeerimine/)

---

### [v3.14.0] - 2026-02-05

#### Selles versioonis lisati peatükkide navigeerimise README-failid
**asendati versiooniga v3.15.0 (Uus AI-agentide juhend).**

---

### [v3.13.0] - 2026-02-05

#### See versioon lisab põhjaliku juhendi AI-agentide juurutamiseks Azure Developer CLI abil
**Lisatud.**

#### docs
- **🤖 microsoft-foundry/agents.md/Põhjalik juhend hõlmab järgmist:**: Mis on AI-agendid ja mille poolest need vestlusrobotitest erinevad
  - Kolm agendi kiirkäivituse malli
  - Foundry Agents, Prompty, RAG (Agendi arhitektuurimustrid)
  - üksik agent, RAG, mitu agenti (Tööriistade seadistamine ja kohandamine)
  - Seire ja mõõdikute jälgimine
  - Kuludega arvestamine ja optimeerimine
  - Levinud tõrkeotsingu olukorrad
  - Kolm praktilist harjutust koos edupõhimõtetega
  - Sisu struktuur

#### Sissejuhatus
- **Agendikontseptsioonid algajatele**: Kiirkäivitus
- **Agentide juurutamine käsuga**: Arhitektuurimustrid `azd init --template get-started-with-ai-agents`
- **Agendimustrite visuaalsed diagrammid**: Konfigureerimine
- **Tööriistade seadistamine ja keskkonnamuutujad**: Seire
- **Application Insightsi integratsioon**: Harjutused
- **Järk-järguline praktiline õpe**: igaüks 20–45 minutit (DevContaineri keskkonna uuendus)

---

### [v3.12.0] - 2026-02-05

#### See versioon uuendab arenduskonteineri konfiguratsiooni tänapäevaste tööriistade ja paremate vaikeväärtustega, et AZD õppimine oleks sujuvam
**Muudetud.**

#### Baastõmmis
- **🐳 Uuendati versioonilt**: versioonile `python:3.12-bullseye` Debiani uusim stabiilne versioon `python:3.12-bookworm` (Konteineri nimi)
- **📛 Selguse huvides nimetati „Python 3” ümber „AZD for Beginners”**: Lisatud

#### Uued Dev Containeri funktsioonid
- **🔧 Bicepi tugi on lubatud**:
  - `azure-cli` AZD mallide LTS-versioon
  - `node:20` (mallide haldamiseks)
  - `github-cli` konteinerirakenduste juurutamiseks
  - `docker-in-docker` Portide edastamine

- **🔌 Levinud arendustööde jaoks eelkonfigureeritud pordid:**: MkDocsi eelvaade
  - 8000 (Veebirakendused)
  - 3000 (Python Flask)
  - 5000 (API-d)
  - 8080 (Uued VS Code'i laiendused)

- **🧩 - Täiustatud Pythoni IntelliSense**:
  - `ms-python.vscode-pylance` - Azure Functionsi tugi
  - `ms-azuretools.vscode-azurefunctions` - Azure Functionsi tugi
  - `ms-azuretools.vscode-docker` - Dockeri tugi
  - `ms-azuretools.vscode-bicep` - Bicepi keele tugi
  - `ms-azure-devtools.azure-resource-groups` - Azure’i ressursside haldus
  - `yzhang.markdown-all-in-one` - Markdowni redigeerimine
  - `DavidAnson.vscode-markdownlint` - Markdowni lintimine
  - `bierner.markdown-mermaid` - Mermaid-diagrammide tugi
  - `redhat.vscode-yaml` - YAML-i tugi (azure.yaml-i jaoks)
  - `eamodio.gitlens` - Giti visualiseerimine
  - `mhutchie.git-graph` - Giti ajalugu

- **⚙️ VS Code’i sätted**: Lisati Pythoni interpretaatori, salvestamisel vormindamise ja tühikute eemaldamise vaikesätted

- **📦 Uuendati faili requirements-dev.txt**:
  - Lisati MkDocsi minimeerimisplugin
  - Lisati koodi kvaliteedi tagamiseks pre-commit
  - Lisati Azure’i SDK paketid (azure-identity, azure-mgmt-resource)

#### Parandatud
- **Loomisjärgne käsk**: Nüüd kontrollitakse konteineri käivitamisel AZD ja Azure CLI installimist

---

### [v3.11.0] - 2026-02-05

#### Algajasõbralik README põhjalik uuendus
**See versioon muudab faili README.md algajatele oluliselt ligipääsetavamaks ning lisab AI-arendajatele olulised ressursid.**

#### Lisatud
- **🆚 Azure CLI ja AZD võrdlus**: Selge selgitus selle kohta, millal kumbagi tööriista kasutada, koos praktiliste näidetega
- **🌟 Suurepärased AZD lingid**: Otselingid kogukonna malligaleriile ja kaastöö tegemise ressurssidele:
  - [Suurepäraste AZD mallide galerii](https://azure.github.io/awesome-azd/) - Üle 200 kohe juurutatava malli
  - [Esita mall](https://github.com/Azure/awesome-azd/issues) - Kogukonna kaastöö
- **🎯 Kiirjuhend alustamiseks**: Lihtsustatud kolmeastmeline alustamisjuhend (Installimine → sisselogimine → juurutamine)
- **📊 Kogemuspõhine navigeerimistabel**: Selged juhised alustamiseks arenduskogemuse põhjal

#### Muudetud
- **README struktuur**: Korraldati ümber järkjärgulise teabe esitamise põhimõttel – oluline teave on esikohal
- **Sissejuhatuse jaotis**: Kirjutati ümber, et selgitada täiesti algajatele „The Magic of `azd up`“ võlu
- **Eemaldati dubleeritud sisu**: Eemaldati dubleeritud tõrkeotsingu jaotis
- **Tõrkeotsingu käsud**: Parandati `azd logs` viide, et kasutada kehtivat `azd monitor --logs`

#### Parandati
- **🔐 Autentimiskäsud**: Lisati `azd auth login` ja `azd auth logout` faili cheat-sheet.md
- **Kehtetud käsuviited**: Eemaldati ülejäänud `azd logs` README tõrkeotsingu jaotisest

#### Märkused
- **Ulatus**: Muudatused tehti peamises failis README.md ja failis/cheat-sheet.md
- **Sihtrühm**: Täiustused on mõeldud eelkõige arendajatele, kes alles tutvuvad AZD-ga

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI käskude täpsuse uuendus
**See versioon parandab dokumentatsioonis olematuid AZD käske, tagades, et kõigis koodinäidetes kasutatakse kehtivat Azure Developer CLI süntaksit.**

#### Parandatud
- **🔧 Eemaldati olematud AZD käsud**: Kehtetute käskude põhjalik audit ja parandamine:
  - `azd logs` (pole olemas) → asendati käsuga `azd monitor --logs` või Azure CLI alternatiividega
  - `azd service` alamkäske (pole olemas) → asendati käskudega `azd show` ja Azure CLI käskudega
  - `azd infra import/export/validate` (pole olemas) → eemaldati või asendati kehtivate alternatiividega
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` lippe (pole olemas) → eemaldati
  - `azd provision --what-if/--rollback` lippe (pole olemas) → uuendati nii, et kasutatakse `--preview`
  - `azd config validate` (pole olemas) → asendati käsuga `azd config list`
  - `azd info`, `azd history`, `azd metrics` (pole olemas) → eemaldati

- **📚 Käsuparandustega uuendatud failid**:
  - `resources/cheat-sheet.md`: Käskude viite põhjalik uuendus
  - `docs/deployment/deployment-guide.md`: Parandati ennistamise ja juurutamise strateegiaid
  - `docs/troubleshooting/debugging.md`: Parandati logianalüüsi jaotisi
  - `docs/troubleshooting/common-issues.md`: Uuendati tõrkeotsingu käske
  - `docs/troubleshooting/ai-troubleshooting.md`: Parandati AZD silumise jaotist
  - `docs/getting-started/azd-basics.md`: Parandati seirekäske
  - `docs/getting-started/first-project.md`: Uuendati seire- ja silumisnäiteid
  - `docs/getting-started/installation.md`: Parandati abi- ja versiooninäiteid
  - `docs/pre-deployment/application-insights.md`: Parandati logide vaatamise käske
  - `docs/pre-deployment/coordination-patterns.md`: Parandati agendi silumise käske

- **📝 Versiooniviide uuendatud**: 
  - `docs/getting-started/installation.md`: Kõvakodeeritud `1.5.0` versioon muudeti üldiseks `1.x.x` koos väljalasete lingiga

#### Muudetud
- **Ennistamise strateegiad**: Dokumentatsiooni uuendati, et kasutada Git-põhist ennistamist (AZD-l puudub sisseehitatud ennistamisfunktsioon)
- **Logide vaatamine**: Asendati `azd logs` viited käsuga `azd monitor --logs`, `azd monitor --live`, samuti Azure CLI käskudega
- **Jõudluse jaotis**: Eemaldati olematud paralleelse juurutamise/ja astmelise juurutamise lipud ning esitati kehtivad alternatiivid

#### Tehnilised üksikasjad
- **Kehtivad AZD käsud**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Kehtivad azd monitor lipud**: `--live`, `--logs`, `--overview`
- **Eemaldatud funktsioonid**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Märkused
- **Kontrollimine**: Käsud valideeriti Azure Developer CLI v1.23.x alusel

---

### [v3.9.0] - 2026-02-05

#### Töötoa lõpetamine ja dokumentatsiooni kvaliteedi uuendus
**See versioon viib interaktiivsed töötoa moodulid lõpule, parandab kõik katkised dokumentatsioonilingid ja täiustab Microsoft AZD-d kasutavate AI-arendajate jaoks sisu üldist kvaliteeti.**

#### Lisatud
- **📝 CONTRIBUTING.md**: Uus kaastöö juhiste dokument, mis sisaldab järgmist:
  - Selged juhised probleemidest teatamiseks ja muudatuste esitamiseks
  - Uue sisu dokumenteerimisstandardid
  - Koodinäidete juhised ja sissekannete sõnumite kokkulepped
  - Teave kogukonna kaasamise kohta

#### Lõpule viidud
- **🎯 Töötoa moodul 7 (Kokkuvõte)**: Täielikult valmis kokkuvõttev moodul, mis sisaldab järgmist:
  - Töötoa saavutuste põhjalik kokkuvõte
  - Omandatud põhikontseptsioonide jaotis, mis käsitleb AZD-d, malle ja Microsoft Foundryt
  - Soovitused õpiteekonna jätkamiseks
  - Töötoa väljakutseülesanded koos raskusastmetega
  - Kogukonna tagasiside- ja tugilingid

- **📚 Töötoa moodul 3 (Lahtivõtmine)**: Uuendatud õpieesmärgid, mis hõlmavad järgmist:
  - GitHub Copiloti aktiveerimisjuhised MCP-serveritega
  - AZD mallide kaustastruktuuri mõistmine
  - Taristukood (Bicep) korraldusmustrid
  - Praktilise labori juhised

- **🔧 Töötoa moodul 6 (Mahavõtmine)**: Lõpule viidud, hõlmates järgmist:
  - Ressursside puhastamise ja kulude haldamise eesmärgid
  - `azd down` kasutamine taristu turvaliseks kasutusest kõrvaldamiseks
  - Kustutatuks märgitud kognitiivteenuste taastamise juhised
  - Boonusülesanded GitHub Copiloti ja Azure Portali uurimiseks

#### Parandatud
- **🔗 Katkiste linkide parandused**: Parandati üle 15 katkise siselingi dokumentatsioonis:
  - `docs/ai-foundry/ai-model-deployment.md`: Parandati viited failile microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Parandati failide ai-model-deployment.md ja production-ai-practices.md teed
  - `docs/getting-started/first-project.md`: Asendati olematu cicd-integration.md failiga deployment-guide.md
  - `examples/retail-scenario.md`: Parandati KKK ja tõrkeotsingu juhendi teed
  - `examples/container-app/microservices/README.md`: Parandati kursuse avalehe ja juurutamisjuhendi teed
  - `resources/faq.md` ja `resources/glossary.md`: Uuendati tehisintellekti peatüki viiteid
  - `course-outline.md`: Parandati juhendaja juhendi ja AI töötoa labori viiteid

- **📅 Töötoa olekuriba**: Olekuriba uuendati olekust „Koostamisel“ aktiivseks töötoaks ning lisati kuupäev veebruar 2026

- **🔗 Töötoa navigeerimine**: Parandati töötoa failis README.md katkised navigeerimislingid, mis osutasid olematule kaustale lab-1-azd-basics

#### Muudetud
- **Töötoa esitlus**: Eemaldati hoiatus „koostamisel“; töötuba on nüüd valmis ja kasutamiseks saadaval
- **Navigeerimise järjepidevus**: Tagati, et kõikidel töötoa moodulitel oleksid korrektsed moodulitevahelised navigeerimislingid
- **Õpitee viited**: Peatükkide ristviited uuendati nii, et need kasutaksid õigeid microsoft-foundry teid

#### Kontrollitud
- ✅ Kõik ingliskeelsed Markdown-failid sisaldavad kehtivaid siselinke
- ✅ Töötoa moodulid 0–7 on koos õpieesmärkidega valmis
- ✅ Peatükkide ja moodulite vaheline navigeerimine toimib õigesti
- ✅ Sisu sobib Microsoft AZD-d kasutavatele AI-arendajatele
- ✅ Kogu materjalis on säilitatud algajasõbralik keel ja struktuur
- ✅ CONTRIBUTING.md sisaldab kogukonna kaastöölistele selgeid juhiseid

#### Tehniline teostus
- **Linkide valideerimine**: Automatiseeritud PowerShelli skript kontrollis kõiki .md failide siselinke
- **Sisu audit**: Töötoa täielikkuse ja algajatele sobivuse käsitsi ülevaatus
- **Navigeerimissüsteem**: Rakendati ühtsed peatükkide ja moodulite navigeerimismustrid

#### Märkused
- **Ulatus**: Muudatused tehti ainult ingliskeelses dokumentatsioonis
- **Tõlked**: Selles versioonis tõlkekatalooge ei uuendatud (automaatne tõlge sünkroonitakse hiljem)
- **Töötoa kestus**: Valmis töötuba pakub nüüd 3–4 tundi praktilist õpet

---

### [v3.8.0] - 2025-11-19

#### Täiustatud dokumentatsioon: seire, turvalisus ja mitme agendi mustrid
**See versioon lisab põhjalikud A-tasemel õppetunnid Application Insightsi integreerimise, autentimismustrite ja tootmisjuurutuste mitme agendi koordineerimise kohta.**

#### Lisatud
- **📊 Application Insightsi integreerimise õppetund**: asukohas `docs/pre-deployment/application-insights.md`:
  - AZD-le keskenduv juurutus automaatse ettevalmistamisega
  - Täielikud Bicepi mallid Application Insightsi ja Log Analyticsi jaoks
  - Töötavad Pythoni rakendused kohandatud telemeetriaga (Üle 1200 rea)
  - AI/LLM-i seiremustrid (Microsoft Foundry Modelsi tokenite/kulude jälgimine)
  - 6 Mermaid-diagrammi (arhitektuur, hajusjälitus, telemeetria voog)
  - 3 praktilist harjutust (hoiatused, armatuurlauad, AI seire)
  - Kusto päringunäited ja kulude optimeerimise strateegiad
  - Reaalajas mõõdikute voogedastus ja silumine
  - 40–50 minutit õppimiseks koos tootmisvalmis mustritega

- **🔐 Autentimise ja turvalisuse mustrite õppetund**: asukohas `docs/getting-started/authsecurity.md`:
  - 3 autentimismustrit (ühendusstringid, Key Vault, hallatav identiteet)
  - Täielikud Bicepi taristumallid turvaliseks juurutamiseks
  - Node.js-i rakendusekood Azure SDK integreerimisega
  - 3 täielikku harjutust (hallatava identiteedi lubamine, kasutajale määratud identiteet, Key Vaulti pööramine)
  - Turbe head tavad ja RBAC-i konfiguratsioonid
  - Tõrkeotsingu juhend ja kulude analüüs
  - Tootmisvalmis paroolivaba autentimise mustrid

- **🤖 Mitme agendi koordineerimismustrite õppetund**: asukohas `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordineerimismustrit (järjestikune, paralleelne, hierarhiline, sündmuspõhine, konsensus)
  - Orkestreerimisteenuse täielik teostus (Python/Flask, üle 1500 rea)
  - 3 spetsialiseeritud agendi teostust (Uurija, kirjutaja, toimetaja)
  - Service Busi integreerimine sõnumijärjekorra jaoks
  - Cosmos DB olekuhaldus hajussüsteemide jaoks
  - 6 Mermaid-diagrammi agentide vastasmõju kohta
  - 3 edasijõudnute harjutust (ajalõpu käsitlemine, korduskatsete loogika, kaitselüliti)
  - Kulude jaotus ($240-565/kuu) koos optimeerimisstrateegiatega
  - Application Insightsi integreerimine seireks

#### Täiustatud
- **Juurutuseelse peatükk**: Sisaldab nüüd põhjalikke seire- ja koordineerimismustreid
- **Alustamise peatükk**: Täiustatud professionaalsete autentimismustritega
- **Tootmiskeskkonna valmidus**: Täielik käsitlus turvalisusest jälgitavuseni
- **Kursuse kava**: Uuendati, et viidata 3. ja 6. peatüki uutele õppetundidele

#### Muudetud
- **Õppimise järkjärgulisus**: Turvalisus ja seire on kogu kursusega paremini lõimitud
- **Dokumentatsiooni kvaliteet**: Ühtsed A-taseme standardid (95-97%) uutes õppetundides
- **Tootmismustrid**: Ettevõtete juurutuste täielik algusest lõpuni käsitlus

#### Täiustatud
- **Arendajakogemus**: Selge tee arendusest tootmisseire juurde
- **Turbestandardid**: Professionaalsed autentimise ja saladuste haldamise mustrid
- **Jälgitavus**: Application Insightsi täielik integreerimine AZD-ga
- **AI töökoormused**: Microsoft Foundry Modelsi ja mitme agendi süsteemide spetsialiseeritud seire

#### Kontrollitud
- ✅ Kõik õppetunnid sisaldavad täielikku töötavat koodi (mitte koodikatkeid)
- ✅ Visuaalseks õppimiseks Mermaid-diagrammid (kokku 19 kolme õppetunni peale)
- ✅ Praktilised harjutused koos kontrollimise etappidega (kokku 9)
- ✅ Tootmisvalmis Bicepi mallid, mida saab juurutada käsuga `azd up`
- ✅ Kulude analüüs ja optimeerimisstrateegiad
- ✅ Tõrkeotsingu juhendid ja head tavad
- ✅ Teadmiste kontrollpunktid koos kontrollkäskudega

#### Dokumentatsiooni hindamistulemused
- **docs/pre-deployment/application-insights.md**: - Põhjalik seirejuhend
- **docs/getting-started/authsecurity.md**: - Professionaalsed turbemustrid
- **docs/pre-deployment/coordination-patterns.md**: - Täiustatud mitme agendi arhitektuurid
- **Üldine uus sisu**: - Ühtlaselt kõrged kvaliteedistandardid

#### Tehniline teostus
- **Application Insights**: Log Analytics + kohandatud telemeetria + hajus jälitus
- **Autentimine**: Hallatav identiteet + Key Vault + RBAC-i mustrid
- **Mitme agendiga lahendus**: Service Bus + Cosmos DB + Container Apps + orkestreerimine
- **Seire**: Reaalaja mõõdikud + Kusto päringud + teavitused + armatuurlauad
- **Kulude haldus**: Valimistrateegiad, säilituspoliitikad, eelarvekontrollid

### [v3.7.0] - 2025-11-19

#### Dokumentatsiooni kvaliteedi täiustused ja uue Microsoft Foundry mudeli näide
**See versioon täiustab kogu hoidla dokumentatsiooni kvaliteeti ja lisab täieliku Microsoft Foundry mudeli juurutamise näite koos gpt-4.1 vestlusliidesega.**

#### Lisatud
- **🤖 Microsoft Foundry mudeli vestlusnäide**: Täielik gpt-4.1 juurutus koos töötava teostusega asukohas `examples/azure-openai-chat/`:
  - Microsoft Foundry täielik taristu (gpt-4.1 mudeli juurutus)
  - Pythoni käsurea vestlusliides vestlusajalooga
  - Key Vaulti integratsioon API-võtme turvaliseks salvestamiseks
  - Märgikasutuse jälgimine ja kulude hindamine
  - Päringute sageduse piiramine ja veakäsitlus
  - Põhjalik README koos 35–45-minutilise juurutamisjuhendiga
  - 11 tootmiskõlblikku faili (Bicepi mallid, Pythoni rakendus, konfiguratsioon)
- **📚 Dokumentatsiooni harjutused**: Konfiguratsioonijuhendisse lisati praktilised harjutused:
  - Harjutus 1: Mitme keskkonna konfiguratsioon (15 minutit)
  - Harjutus 2: Saladuste haldamise harjutus (10 minutit)
  - Selged edutunnused ja kontrolltoimingud
- **✅ Juurutuse kontrollimine**: Juurutamisjuhendisse lisati kontrollimise jaotis:
  - Seisundi kontrollimise toimingud
  - Edutunnuste kontrollnimekiri
  - Kõigi juurutuskäskude eeldatavad väljundid
  - Tõrkeotsingu kiirjuhend

#### Täiustatud
- **näited/README.md**: Uuendatud A-taseme kvaliteedini (93%):
  - azure-openai-chat lisati kõigisse asjakohastesse jaotistesse
  - Kohalike näidete arv muudeti 3-lt 4-le
  - Lisati tehisintellekti rakenduste näidete tabelisse
  - Lõimiti kesktaseme kasutajate kiirkäivitusega
  - Lisati Microsoft Foundry mallide jaotisesse
  - Uuendati võrdlusmaatriksit ja tehnoloogiate leidmise jaotisi
- **Dokumentatsiooni kvaliteet**: Täiustatud B+ (87%) → A- (92%) dokumentatsiooni kaustas:
  - Oluliste käskude näidetele lisati eeldatavad väljundid
  - Konfiguratsioonimuudatustele lisati kontrolltoimingud
  - Praktiliste harjutustega täiustati käed-külge õppimist

#### Muudetud
- **Õppimise edenemine**: Tehisintellekti näidete parem lõimimine kesktaseme õppijatele
- **Dokumentatsiooni struktuur**: Selgete tulemustega praktilisemad harjutused
- **Kontrollimisprotsess**: Oluliste töövoogude juurde lisati selged edutunnused

#### Täiustatud
- **Arendajakogemus**: Microsoft Foundry mudeli juurutamine võtab nüüd 35–45 minutit (võrreldes keerukamate alternatiivide 60–90 minutiga)
- **Kulude läbipaistvus**: Selged kuluhinnangud ($50-200/kuu) Microsoft Foundry mudeli näite puhul
- **Õpitee**: Tehisintellekti arendajatel on azure-openai-chatiga selge alguspunkt
- **Dokumentatsioonistandardid**: Ühtsed eeldatavad väljundid ja kontrolltoimingud

#### Kontrollitud
- ✅ Microsoft Foundry mudeli näide töötab täielikult, kasutades `azd up`
- ✅ Kõik 11 teostusfaili on süntaktiliselt korrektsed
- ✅ README juhised vastavad tegelikule juurutuskogemusele
- ✅ Dokumentatsiooni lingid uuendati rohkem kui 8 kohas
- ✅ Näidete register kajastab täpselt 4 kohalikku näidet
- ✅ Tabelites pole dubleeritud väliseid linke
- ✅ Kõik navigeerimisviited on õiged

#### Tehniline teostus
- **Microsoft Foundry mudeli arhitektuur**: gpt-4.1 + Key Vault + Container Apps muster
- **Turvalisus**: Hallatav identiteet kasutusvalmis, saladused Key Vaultis
- **Seire**: Application Insightsi integratsioon
- **Kulude haldus**: Märgikasutuse jälgimine ja kasutuse optimeerimine
- **Juurutus**: Üks `azd up` käsk täielikuks seadistamiseks

### [v3.6.0] - 2025-11-19

#### Suur uuendus: Container Appsi juurutamise näited
**See versioon tutvustab Azure Developer CLI abil loodud põhjalikke, tootmiskasutuseks valmis konteinerirakenduste juurutamise näiteid (AZD), koos täieliku dokumentatsiooni ja õpiteesse lõimimisega.**

#### Lisatud
- **🚀 Container Appsi näited**: Uued kohalikud näited asukohas `examples/container-app/`:
  - [Põhijuhend](examples/container-app/README.md): konteinerjuurutuste täielik ülevaade, kiirkäivitus, tootmiskeskkond ja täiustatud mustrid
  - [Lihtne Flaski API](../../examples/container-app/simple-flask-api): algajasõbralik REST API skaleerimisega nullini, seisundikontrollide, seire ja tõrkeotsinguga
  - [Mikroteenuste arhitektuur](../../examples/container-app/microservices): tootmiskasutuseks valmis mitme teenuse juurutus (API Gateway, Product, Order, User, Notification), asünkroonne sõnumivahetus, Service Bus, Cosmos DB, Azure SQL, hajus jälitus, blue-green/canary-juurutus
- **Head tavad**: Turvalisuse, seire, kulude optimeerimise ja CI/CD-juhised konteinerpõhiste töökoormuste jaoks
- **Koodinäited**: Täielikud `azure.yaml`, Bicepi mallid ja mitmekeelsed teenuserakendused (Python, Node.js, C#, Go)
- **Testimine ja tõrkeotsing**: Lõpust lõpuni testimise stsenaariumid, seirekäsud, tõrkeotsingu juhised

#### Muudetud
- **README.md**: Uuendati nii, et see tutvustaks uusi Container Appsi näiteid ja lingiks neile jaotises „Kohalikud näited – konteinerirakendused“
- **näited/README.md**: Uuendati nii, et see tõstaks esile Container Appsi näiteid, lisaks võrdlusmaatriksi kirjed ja uuendaks tehnoloogia/arhitektuuriviiteid
- **Kursuse kava ja õppejuhend**: Uuendati, et viidata asjakohastes peatükkides uutele Container Appsi näidetele ja juurutusmustritele

#### Kontrollitud
- ✅ Kõik uued näited saab juurutada käsuga `azd up` ja need järgivad häid tavasid
- ✅ Dokumentatsiooni ristlingid ja navigeerimine uuendati
- ✅ Näited hõlmavad algajast edasijõudnuni ulatuvaid stsenaariume, sealhulgas tootmiskeskkonna mikroteenuseid

#### Märkused
- **Ulatus**: Ainult ingliskeelne dokumentatsioon ja näited
- **Järgmised sammud**: Laiendada tulevastes versioonides täiendavate täiustatud konteinerimustrite ja CI/CD automatiseerimisega

### [v3.5.0] - 2025-11-19

#### Toote ümbernimetamine: Microsoft Foundry
**See versioon muudab põhjalikult tootenime kõigis ingliskeelsetes dokumentides: „Microsoft Foundry“ asemel „Microsoft Foundry“, kajastades Microsofti ametlikku nimevahetust.**

#### Muudetud
- **🔄 Tootenime uuendus**: Täielik ümbernimetamine „Microsoft Foundry“ asemel „Microsoft Foundry“
  - Uuendati kõik viited ingliskeelses dokumentatsioonis kaustas `docs/` kaust
  - Kaust nimetati ümber: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Fail nimetati ümber: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kokku uuendati 23 sisus esinevat viidet 7 dokumentatsioonifailis

- **📁 Kaustastruktuuri muudatused**:
  - `docs/ai-foundry/` nimetati ümber kujule `docs/microsoft-foundry/`
  - Kõiki ristviiteid uuendati uue kaustastruktuuri järgi
  - Navigeerimislingid kontrolliti kogu dokumentatsioonis

- **📄 Failide ümbernimetamised**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kõiki siselinke uuendati nii, et need viitaksid uuele failinimele

#### Uuendatud failid
- **Peatükkide dokumentatsioon** (7 faili):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Uuendati 3 navigeerimislinki
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Uuendati 4 tootenime viidet
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Microsoft Foundry nimi oli juba kasutusel (eelmistes uuendustes)
  - `docs/microsoft-foundry/production-ai-practices.md` - Uuendati 3 viidet (ülevaade, kogukonna tagasiside, dokumentatsioon)
  - `docs/getting-started/azd-basics.md` - Uuendati 4 ristviite linki
  - `docs/getting-started/first-project.md` - Uuendati 2 peatüki navigeerimislinki
  - `docs/getting-started/installation.md` - Uuendati 2 järgmise peatüki linki
  - `docs/troubleshooting/ai-troubleshooting.md` - Uuendati 3 viidet (navigeerimine, Discordi kogukond)
  - `docs/troubleshooting/common-issues.md` - Uuendati 1 navigeerimislink
  - `docs/troubleshooting/debugging.md` - Uuendati 1 navigeerimislink

- **Kursuse struktuurifailid** (2 faili):
  - `README.md` - Uuendati 17 viidet (kursuse ülevaade, peatükkide pealkirjad, mallide jaotis, kogukonna ülevaated)
  - `course-outline.md` - Uuendati 14 viidet (ülevaade, õpieesmärgid, peatüki ressursid)

#### Kontrollitud
- ✅ Ingliskeelses dokumentatsioonis pole enam „ai-foundry“ kaustatee viiteid
- ✅ Ingliskeelses dokumentatsioonis pole enam „Microsoft Foundry“ tootenime viiteid
- ✅ Kõik navigeerimislingid töötavad uue kaustastruktuuriga
- ✅ Failide ja kaustade ümbernimetamine õnnestus
- ✅ Peatükkide ristviited kontrolliti

#### Märkused
- **Ulatus**: Muudatused rakendati ingliskeelse dokumentatsiooni puhul ainult kaustas `docs/` kaustas
- **Tõlked**: Tõlkekaustu (`translations/`) selles versioonis ei uuendatud
- **Töötuba**: Töötoa materjale (`workshop/`) selles versioonis ei uuendatud
- **Näited**: Näitefailid võivad endiselt kasutada vana nimekuju (see lahendatakse tulevases uuenduses)
- **Välislingid**: Välised URL-id ja GitHubi hoidla viited jäävad muutmata

#### Kaastööliste migreerimisjuhend
Kui teil on vanale struktuurile viitavaid kohalikke harusid või dokumentatsiooni:
1. Uuendage kaustaviited: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Uuendage failiviited: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Asendage tootenimi: „Microsoft Foundry“ → „Microsoft Foundry“
4. Kontrollige, et kõik dokumentatsiooni siselingid töötaksid endiselt

---

### [v3.4.0] - 2025-10-24

#### Taristu eelvaate ja valideerimise täiustused
**See versioon lisab põhjaliku toe Azure Developer CLI uuele eelvaatefunktsioonile ja täiustab töötoa kasutuskogemust.**

#### Lisatud
- **🧪 azd provision --preview funktsiooni dokumentatsioon**: Uue taristu eelvaatefunktsiooni põhjalik käsitlus
  - Käskude viited ja kasutusnäited spikris
  - Üksikasjalik lõiming juurutusjuhendisse koos kasutusjuhtude ja eelistega
  - Juurutuse turvalisemaks valideerimiseks lõimiti eelkontroll
  - Alustamisjuhendi uuendused, milles juurutamisel seatakse ohutus esikohale
- **🚧 Töötoa olekuriba**: Professionaalne HTML-riba, mis näitab töötoa arendusolekut
  - Selgeks teavituseks mõeldud ehitusindikaatoritega gradientkujundus
  - Läbipaistvuse tagamiseks viimase uuenduse ajatempel
  - Mobiilseadmetele kohanduv kujundus kõigi seadmetüüpide jaoks

#### Täiustatud
- **Taristu turvalisus**: Eelvaatefunktsioon lõimiti kogu juurutusdokumentatsiooni
- **Juurutuseelne valideerimine**: Automatiseeritud skriptid hõlmavad nüüd taristu eelvaate testimist
- **Arendaja töövoog**: Käskude järjestusi uuendati, et lisada eelvaade hea tavana
- **Töötoa kogemus**: Kasutajatele selgitatakse selgelt sisu arendusolekuga seotud ootusi

#### Muudetud
- **Juurutamise head tavad**: Nüüd soovitatakse eelvaatel põhinevat töövoogu
- **Dokumentatsiooni ülesehitus**: Taristu valideerimine toodi õppeprotsessis varasemasse etappi
- **Töötoa esitlus**: Professionaalne olekuteavitus selge arendusgraafikuga

#### Täiustatud
- **Ohutus ennekõike**: Taristumuudatusi saab nüüd enne juurutamist valideerida
- **Meeskonnatöö**: Eelvaate tulemusi saab ülevaatamiseks ja heakskiitmiseks jagada
- **Kuluteadlikkus**: Ressursikuludest saab enne ettevalmistamist parema ülevaate
- **Riskide maandamine**: Eelvalideerimine vähendab juurutamise nurjumisi

#### Tehniline teostus
- **Lõiming mitme dokumendiga**: Eelvaatefunktsiooni dokumenteeriti neljas võtmefailis
- **Käsumustrid**: Dokumentatsioonis on kasutusel ühtne süntaks ja näited
- **Heade tavade lõimimine**: Eelvaade lisati valideerimise töövoogudesse ja skriptidesse
- **Visuaalsed tähised**: Avastatavuse parandamiseks on uued funktsioonid selgelt märgistatud

#### Töötoa taristu
- **Oleku teavitus**: Professionaalne gradientkujundusega HTML-riba
- **Kasutuskogemus**: Selge arendusolek väldib segadust
- **Professionaalne esitlus**: Säilitab hoidla usaldusväärsuse, seades samal ajal ootusi
- **Ajakava läbipaistvus**: Vastutuse tagamiseks lisati viimase uuenduse ajatempel: oktoober 2025

### [v3.3.0] - 2025-09-24

#### Täiustatud töötoa materjalid ja interaktiivne õpikogemus
**See versioon tutvustab põhjalikke töötoa materjale koos brauseripõhiste interaktiivsete juhendite ja struktureeritud õpiteedega.**

#### Lisatud
- **🎥 Interaktiivne töötoa juhend**: Brauseripõhine töötoa kogemus MkDocsi eelvaatevõimalusega
- **📝 Struktureeritud töötoa juhised**: 7-etapiline juhendatud õpitee avastamisest kohandamiseni
  - 0-Sissejuhatus: töötoa ülevaade ja seadistamine
  - 1-Vali-AI-mall: mallide avastamine ja valimine
  - 2-Valideeri-AI-mall: juurutus- ja valideerimistoimingud
  - 3-Lahka-AI-mall: malli arhitektuuri mõistmine
  - 4-Konfigureeri-AI-mall: konfigureerimine ja kohandamine
  - 5-Kohanda-AI-mall: täiustatud muudatused ja kordused
  - 6-Lammuta-taristu: puhastamine ja ressursside haldamine
  - 7-Kokkuvõte: kokkuvõte ja järgmised sammud
- **🛠️ Töötoa tööriistad**: Täiustatud õpikogemuse jaoks konfigureeriti MkDocs koos Materiali teemaga
- **🎯 Käed-külge õpitee**: 3-etapiline metoodika (Avastamine → juurutamine → kohandamine)
- **📱 GitHub Codespacesi integratsioon**: Arenduskeskkonna sujuv seadistamine

#### Täiustatud
- **AI töötoa labor**: Laiendati põhjalikuks 2–3-tunniseks struktureeritud õpikogemuseks
- **Töötoa dokumentatsioon**: Professionaalne esitus navigeerimise ja visuaalsete abivahenditega
- **Õppimise edenemine**: Selged sammhaaval juhised malli valimisest tootmiskeskkonda juurutamiseni
- **Arendajakogemus**: Lõimitud tööriistad sujuvamate arendustöövoogude jaoks

#### Täiustatud
- **Ligipääsetavus**: Brauseripõhine liides otsingu, kopeerimisfunktsiooni ja teemavahetusega
- **Iseseisvas tempos õppimine**: Paindlik töötoa ülesehitus sobib erineva õppimiskiirusega osalejatele
- **Praktiline rakendamine**: Tehisintellekti mallide juurutamise reaalse maailma stsenaariumid
- **Kogukonna kaasamine**: Discordi integratsioon töötoa toe ja koostöö jaoks

#### Töötoa funktsioonid
- **Sisseehitatud otsing**: Märksõnade ja õppetundide kiire leidmine
- **Koodiplokkide kopeerimine**: Kõigi koodinäidete kopeerimine hõljutamisel
- **Teema vahetamine**: Tume/heleda režiimi tugi eri eelistustele
- **Visuaalsed materjalid**: Ekraanipildid ja diagrammid paremaks arusaamiseks
- **Abiteave**: Otsene juurdepääs Discordile kogukonna toe saamiseks

### [v3.2.0] - 2025-09-17

#### Põhjalik navigeerimise ümberkorraldus ja peatükkidel põhinev õppesüsteem
**See versioon toob kogu hoidlas kasutusele tervikliku peatükkidel põhineva õpistruktuuri koos täiustatud navigeerimisega.**

#### Lisatud
- **📚 Peatükkidel põhinev õppesüsteem**: Kogu kursus korraldati ümber kaheksaks järk&#45;järgult edenevaks õppepeatükiks
  - 1&#46; peatükk&#58; alused ja kiire alustamine (⭐ – 30–45 min)
  - 2&#46; peatükk&#58; tehisintellektikeskne arendus (⭐⭐ – 1–2 tundi)
  - 3&#46; peatükk&#58; konfigureerimine ja autentimine (⭐⭐ – 45–60 min)
  - 4&#46; peatükk&#58; taristu koodina ja juurutamine (⭐⭐⭐ – 1–1,5 tundi)
  - 5&#46; peatükk&#58; mitme agendiga tehisintellektilahendused (⭐⭐⭐⭐ – 2–3 tundi)
  - 6&#46; peatükk&#58; juurutuseelne valideerimine ja kavandamine (⭐⭐ – 1 tund)
  - 7&#46; peatükk&#58; tõrkeotsing ja silumine (⭐⭐ – 1–1,5 tundi)
  - 8&#46; peatükk&#58; tootmis&#45; ja ettevõttemustrid (⭐⭐⭐⭐ – 2–3 tundi)
- **📚 Terviklik navigeerimissüsteem**: Kõigis dokumentides on ühtsed navigeerimispäised ja jalused
- **🎯 Edenemise jälgimine**: Kursuse läbimise kontroll&#45;loend ja õpitu kontrollimise süsteem
- **🗺Õpperaja juhised**: Selged lähtepunktid eri kogemustasemete ja eesmärkide jaoks
- **🔗 Ristviidete kaudu navigeerimine**: Seotud peatükid ja eeldused on selgelt lingitud

#### Täiustatud
- **README ülesehitus**: Muudeti struktureeritud õppeplatvormiks, mis on korraldatud peatükkide kaupa
- **Dokumentatsiooni navigeerimine**: Igal lehel on nüüd peatüki kontekst ja juhised edasiliikumiseks
- **Mallide korraldus**: Näited ja mallid seoti vastavate õppepeatükkidega
- **Ressursside lõimimine**: Spikrid, KKK&#45;d ja õppejuhendid seoti asjakohaste peatükkidega
- **Töötoa lõimimine**: Praktilised laboritööd seoti mitme peatüki õpieesmärkidega

#### Muudetud
- **Õppimise edenemine**: Lineaarselt dokumentatsioonilt mindi üle paindlikule, peatükkidel põhinevale õppimisele
- **Konfigureerimisjuhendi asukoht**: Konfigureerimisjuhend paigutati paremaks õppevooguks 3&#46; peatükki
- **Tehisintellekti sisu lõimimine**: Tehisintellektispetsiifiline sisu lõimiti õppeprotsessi paremini
- **Tootmissisu**: Täpsemad mustrid koondati 8&#46; peatükki ettevõtete õppijate jaoks

#### Täiustatud
- **Kasutuskogemus**: Selged navigeerimisrajad ja peatükkide edenemise tähised
- **Ligipääsetavus**: Ühtsed navigeerimismustrid kursusel lihtsamaks liikumiseks
- **Professionaalne esitus**: Ülikoolilaadne kursuse struktuur, mis sobib akadeemiliseks ja ettevõttesiseks koolituseks
- **Õppimise tõhusus**: Täiustatud korralduse abil kulub asjakohase sisu leidmiseks vähem aega

#### Tehniline teostus
- **Navigeerimispäised**: Ühtlustatud peatükkidevaheline navigeerimine enam kui 40 dokumentatsioonifailis
- **Jaluse navigeerimine**: Ühtsed edasiliikumise juhised ja peatükkide lõpetamise tähised
- **Ristlinkimine**: Põhjalik siselinkide süsteem, mis seob omavahel seotud mõisted
- **Peatükkide kaardistamine**: Mallid ja näited on selgelt seotud õpieesmärkidega

#### Õppejuhendi täiustamine
- **📚 Põhjalikud õpieesmärgid**: Õppejuhend korraldati ümber, et see vastaks kaheksast peatükist koosnevale süsteemile
- **🎯 Peatükkidel põhinev hindamine**: Iga peatükk sisaldab konkreetseid õpieesmärke ja praktilisi harjutusi
- **📋 Edenemise jälgimine**: Nädalapõhine õppekava mõõdetavate tulemuste ja läbimise kontroll&#45;loenditega
- **❓ Hindamisküsimused**: Iga peatüki teadmiste kontrollküsimused koos professionaalsete õpitulemustega
- **🛠Praktilised harjutused**: Praktilised tegevused päris juurutusstsenaariumide ja tõrkeotsinguga
- **📊 Oskuste areng**: Selge areng põhikontseptsioonidest ettevõttemustriteni, keskendudes karjääri arengule
- **🎓 Sertifitseerimisraamistik**: Professionaalse arengu tulemused ja kogukonna tunnustamise süsteem
- **⏱Ajaplaneerimine**: Struktureeritud 10&#45;nädalane õppekava koos vahe&#45;eesmärkide kontrollimisega

### [v3.1.0] - 2025-09-17

#### Täiustatud mitme agendiga tehisintellektilahendused
**See versioon täiustab mitme agendiga jaemüügilahendust, parandades agentide nimetusi ja dokumentatsiooni.**

#### Muudetud
- **Mitme agendi terminoloogia**: Mitme agendiga jaemüügilahenduses asendati „Cora agent” kõikjal selgema nimetusega „Customer agent”
- **Agentide arhitektuur**: Kogu dokumentatsiooni, ARM&#45;malle ja koodinäiteid uuendati, et kasutada ühtset nimetust „Customer agent”
- **Konfigureerimisnäited**: Agentide konfigureerimismustreid ajakohastati uute nimetustavadega
- **Dokumentatsiooni järjepidevus**: Tagati, et kõik viited kasutavad professionaalseid ja kirjeldavaid agentide nimetusi

#### Täiustatud
- **ARM&#45;mallide pakett**: Retail&#45;multiagent&#45;arm&#45;template uuendati Customer agendi viidetega
- **Arhitektuuridiagrammid**: Mermaid&#45;diagramme värskendati uuendatud agentide nimetustega
- **Koodinäited**: Pythoni klassides ja teostusnäidetes kasutatakse nüüd nimetust CustomerAgent
- **Keskkonnamuutujad**: Kõik juurutusskriptid uuendati kasutama CUSTOMER_AGENT_NAME tavasid

#### Täiustatud
- **Arendajakogemus**: Dokumentatsioonis on agentide rollid ja vastutusalad selgemalt kirjeldatud
- **Tootmisvalmidus**: Parem kooskõla ettevõtete nimetustavadega
- **Õppematerjalid**: Õppeotstarbeks intuitiivsemad agentide nimetused
- **Mallide kasutatavus**: Agentide funktsioonide ja juurutusmustrite lihtsam mõistmine

#### Tehnilised üksikasjad
- Mermaid&#45;arhitektuuridiagramme uuendati CustomerAgent&#45;viidetega
- Pythoni näidetes asendati CoraAgent&#45;klassinimed nimetusega CustomerAgent
- ARM&#45;malli JSON&#45;konfiguratsioone muudeti nii, et kasutataks agenditüüpi „customer”
- Keskkonnamuutujad muudeti kujult CORA_AGENT_* kujule CUSTOMER_AGENT_* mustritega
- Kõik juurutuskäsud ja konteinerikonfiguratsioonid värskendati

### [v3.0.0] - 2025-09-12

#### Suured muudatused – tehisintellekti arendajatele keskendumine ja Microsoft Foundry lõimimine
**See versioon muudab hoidla terviklikuks tehisintellektikeskseks õppematerjaliks, mis on lõimitud Microsoft Foundryga.**

#### Lisatud
- **🤖 Tehisintellektikeskne õpperada**: Täielik ümberkorraldus, mis seab esikohale tehisintellekti arendajad ja insenerid
- **Microsoft Foundry lõimimise juhend**: Põhjalik dokumentatsioon AZD ühendamiseks Microsoft Foundry teenustega
- **Tehisintellekti mudelite juurutusmustrid**: Üksikasjalik juhend mudeli valimise, konfigureerimise ja tootmisse juurutamise strateegiate kohta
- **Tehisintellekti töötuba**: 2–3&#45;tunnine praktiline töötuba tehisintellektirakenduste AZD&#45;ga juurutatavateks lahendusteks muutmiseks
- **Tehisintellekti tootmise parimad tavad**: Ettevõttevalmidusega mustrid tehisintellekti töökoormuste skaleerimiseks, jälgimiseks ja turvamiseks
- **Tehisintellektispetsiifiline tõrkeotsingu juhend**: Põhjalik tõrkeotsing Microsoft Foundry mudelite, Cognitive Servicesi ja tehisintellekti juurutamise probleemide jaoks
- **Tehisintellekti mallide galerii**: Valitud Microsoft Foundry mallide kogu koos keerukusastmetega
- **Töötoa materjalid**: Täielik töötoa ülesehitus koos praktiliste laboritööde ja teatmematerjalidega

#### Täiustatud
- **README ülesehitus**: Tehisintellekti arendajatele suunatud; Microsoft Foundry Discordi kogukonna huviandmete põhjal on huvi 45%
- **Õpperajad**: Traditsiooniliste õpperadade kõrval on eraldi teekond tehisintellekti arendajatele, õppuritele ja DevOpsi inseneridele
- **Mallisoovitused**: Esiletõstetud tehisintellektimallid&#58; azure&#45;search&#45;openai&#45;demo, contoso&#45;chat ja openai&#45;chat&#45;app&#45;quickstart
- **Kogukonna lõimimine**: Täiustatud Discordi kogukonnatugi tehisintellektile pühendatud kanalite ja aruteludega

#### Turvalisus ja tootmiskesksus
- **Hallatava identiteedi mustrid**: Tehisintellektispetsiifilised autentimis&#45; ja turbekonfiguratsioonid
- **Kulude optimeerimine**: Tehisintellekti töökoormuste tokenikasutuse jälgimine ja eelarvepiirangud
- **Mitme piirkonna juurutamine**: Tehisintellektirakenduste ülemaailmse juurutamise strateegiad
- **Jõudluse jälgimine**: Tehisintellektispetsiifilised mõõdikud ja Application Insightsi lõimimine

#### Dokumentatsiooni kvaliteet
- **Lineaarne kursuse ülesehitus**: Loogiline areng algtasemelt tehisintellekti täiustatud juurutusmustriteni
- **Kontrollitud URL&#45;id**: Kõik välised hoidlate lingid on kontrollitud ja neile pääseb ligi
- **Täielik teatmematerjal**: Kõik sisemised dokumentatsioonilingid on kontrollitud ja toimivad
- **Tootmisvalmis**: Ettevõtte juurutusmustrid koos tegelike näidetega

### [v2.0.0] - 2025-09-09

#### Suured muudatused – hoidla ümberkorraldus ja professionaalne täiustamine
**See versioon kujutab endast hoidla struktuuri ja sisu esituse ulatuslikku uuendamist.**

#### Lisatud
- **Struktureeritud õpperaamistik**: Kõik dokumentatsioonilehed sisaldavad nüüd sissejuhatuse, õpieesmärkide ja õpitulemuste jaotisi
- **Navigeerimissüsteem**: Lisati eelmise/ja järgmise õppetunni lingid kogu dokumentatsiooni ulatuses, et toetada juhendatud edenemist
- **Õppejuhend**: Põhjalik study&#45;guide&#46;md koos õpieesmärkide, harjutusülesannete ja hindamismaterjalidega
- **Professionaalne esitus**: Ligipääsetavuse ja professionaalsema väljanägemise parandamiseks eemaldati kõik emotikonid
- **Täiustatud sisustruktuur**: Õppematerjalide korraldust ja voogu parandati

#### Muudetud
- **Dokumentatsiooni vorming**: Kogu dokumentatsioon ühtlustati järjepideva, õppimisele keskenduva struktuuriga
- **Navigeerimisvoog**: Kõigis õppematerjalides rakendati loogilist edenemisjärjestust
- **Sisu esitus**: Selge ja professionaalse vorminduse kasuks eemaldati dekoratiivsed elemendid
- **Linkide struktuur**: Kõiki siselinke uuendati uue navigeerimissüsteemi toetamiseks

#### Täiustatud
- **Ligipääsetavus**: Ekraanilugejatega parema ühilduvuse huvides eemaldati sõltuvus emotikonidest
- **Professionaalne välimus**: Korralik akadeemilises stiilis esitus, mis sobib ettevõtete õppeks
- **Õpikogemus**: Struktureeritud lähenemine, mille iga õppetunni eesmärgid ja tulemused on selgelt esitatud
- **Sisu korraldus**: Seotud teemade vahel on parem loogiline voog ja seos

### [v1.0.0] - 2025-09-09

#### Esialgne väljalase – põhjalik AZD õppehoidla

#### Lisatud
- **Põhidokumentatsiooni struktuur**
  - Täielik alustamisjuhendite sari
  - Põhjalik juurutamise ja ettevalmistamise dokumentatsioon
  - Üksikasjalikud tõrkeotsingu materjalid ja silumisjuhendid
  - Juurutuseelse valideerimise tööriistad ja protseduurid

- **Alustamise moodul**
  - AZD alused&#58; põhimõisted ja terminoloogia
  - Paigaldusjuhend&#58; platvormipõhised seadistusjuhised
  - Konfigureerimisjuhend&#58; keskkonna seadistamine ja autentimine
  - Esimese projekti õpetus&#58; praktiline õpe samm&#45;sammult

- **Juurutamise ja ettevalmistamise moodul**
  - Juurutusjuhend&#58; töövoo täielik dokumentatsioon
  - Ettevalmistusjuhend&#58; taristu koodina Bicepiga
  - Tootmiskeskkonda juurutamise parimad tavad
  - Mitme teenusega arhitektuurimustrid

- **Juurutuseelse valideerimise moodul**
  - Mahutavuse kavandamine&#58; Azure’i ressursside saadavuse valideerimine
  - SKU valimine&#58; põhjalikud juhised teenusetasemete kohta
  - Lennueelsed kontrollid&#58; automatiseeritud valideerimisskriptid (PowerShell ja Bash)
  - Kulude hindamise ja eelarve kavandamise tööriistad

- **Tõrkeotsingu moodul**
  - Levinud probleemid&#58; sageli esinevad probleemid ja nende lahendused
  - Silumisjuhend&#58; süstemaatilised tõrkeotsingu meetodid
  - Täiustatud diagnostikatehnikad ja &#45;tööriistad
  - Jõudluse jälgimine ja optimeerimine

- **Ressursid ja viited**
  - Käskude spikker&#58; oluliste käskude kiirviide
  - Sõnastik&#58; põhjalikud terminite ja lühendite määratlused
  - KKK&#58; üksikasjalikud vastused levinud küsimustele
  - Lingid välistele ressurssidele ja kogukondadele

- **Näited ja mallid**
  - Lihtsa veebirakenduse näide
  - Staatilise veebisaidi juurutusmall
  - Konteinerrakenduse konfiguratsioon
  - Andmebaasi lõimimise mustrid
  - Mikroteenuste arhitektuuri näited
  - Serverita funktsioonide teostused

#### Funktsioonid
- **Mitme platvormi tugi**: Paigaldus&#45; ja konfigureerimisjuhendid Windowsi, macOS&#45;i ja Linuxi jaoks
- **Mitu oskustaset**: Sisu on mõeldud õppuritest professionaalsete arendajateni
- **Praktiline fookus**: Praktilised näited ja tegelikud stsenaariumid
- **Põhjalik käsitlus**: Põhimõistetest täiustatud ettevõttemustriteni
- **Turvalisus esikohal**: Parimad turbetavad on lõimitud kogu materjali ulatuses
- **Kulude optimeerimine**: Juhised kulutõhusaks juurutamiseks ja ressursside haldamiseks

#### Dokumentatsiooni kvaliteet
- **Üksikasjalikud koodinäited**: Praktilised ja testitud koodinäited
- **Samm&#45;sammulised juhised**: Selged ja rakendatavad juhised
- **Põhjalik veakäsitlus**: Levinud probleemide tõrkeotsing
- **Parimate tavade lõimimine**: Valdkonna standardid ja soovitused
- **Versioonide ühilduvus**: Ajakohane uusimate Azure’i teenuste ja azd funktsioonidega

## Kavandatud tulevased täiustused

### Versioon 3&#46;1&#46;0 (Kavandatud)
#### Tehisintellekti platvormi laiendamine
- **Mitme mudeli tugi**: Hugging Face’i, Azure Machine Learningu ja kohandatud mudelite lõimimismustrid
- **Tehisintellekti agentide raamistikud**: LangChaini, Semantic Kerneli ja AutoGeni juurutusmallid
- **Täiustatud RAG&#45;mustrid**: Vektoriandmebaaside valikud lisaks Azure AI Searchile (Pinecone, Weaviate jne)
- **Tehisintellekti jälgitavus**: Täiustatud mudeli jõudluse, tokenikasutuse ja vastuste kvaliteedi jälgimine

#### Arendajakogemus
- **VS Code’i laiendus**: Lõimitud AZD ja Microsoft Foundry arenduskogemus
- **GitHub Copiloti lõimimine**: Tehisintellekti toel AZD&#45;mallide loomine
- **Interaktiivsed õpetused**: Praktilised kodeerimisharjutused tehisintellektistsenaariumide automaatse valideerimisega
- **Videosisu**: Täiendavad videoõpetused visuaalsetele õppijatele, keskendudes tehisintellekti juurutustele

### Versioon 4&#46;0&#46;0 (Kavandatud)
#### Ettevõtete tehisintellektimustrid
- **Juhtimisraamistik**: Tehisintellekti mudelite juhtimine, vastavusnõuded ja auditijäljed
- **Mitme rentnikuga tehisintellekt**: Mustrid mitme kliendi teenindamiseks isoleeritud tehisintellektiteenustega
- **Tehisintellekti juurutamine äärealal**: Lõimimine Azure IoT Edge’i ja konteinerieksemplaridega
- **Hübriidpilve tehisintellekt**: Tehisintellekti töökoormuste mitmikpilve&#45; ja hübriidjuurutuse mustrid

#### Täiustatud funktsioonid
- **Tehisintellekti torujuhtmete automatiseerimine**: MLOpsi lõimimine Azure Machine Learningu torujuhtmetega
- **Täiustatud turvalisus**: Nullusaldusmustrid, privaatlõpp&#45;punktid ja täiustatud ohukaitse
- **Jõudluse optimeerimine**: Täiustatud häälestus&#45; ja skaleerimisstrateegiad suure läbilaskevõimega tehisintellektirakendustele
- **Ülemaailmne levitamine**: Tehisintellektirakenduste sisu edastamise ja ääremälu vahemällu salvestamise mustrid

### Versioon 3&#46;0&#46;0 (Kavandatud) – asendatud praeguse väljalaskega
#### Kavandatud lisandused – nüüd rakendatud versioonis v3&#46;0&#46;0
- ✅ **Tehisintellektikeskne sisu**: Põhjalik Microsoft Foundry lõimimine (Valmis)
- ✅ **Interaktiivsed õpetused**: Praktiline tehisintellekti töötoa labor (Valmis)
- ✅ **Täiustatud turvalisuse moodul**: Tehisintellektispetsiifilised turvamustrid (Valmis)
- ✅ **Jõudluse optimeerimine**: AI-töökoormuse häälestamise strateegiad (Valmis)

### Versioon 2.1.0 (Kavandatud) - Osaliselt rakendatud versioonis v3.0.0
#### Väiksemad täiendused – mõned on praeguses väljalaskes valmis
- ✅ **Täiendavad näited**: AI-põhised juurutusstsenaariumid (Valmis)
- ✅ **Laiendatud KKK**: AI-spetsiifilised küsimused ja tõrkeotsing (Valmis)
- **Tööriistade integreerimine**: Täiustatud IDE-de ja redaktorite integreerimise juhendid
- ✅ **Seire laiendamine**: AI-spetsiifilised seire- ja hoiatusmustrid (Valmis)

#### Kavandatud tulevaste väljalasete jaoks
- **Mobiilisõbralik dokumentatsioon**: Kohanduv kujundus mobiilis õppimiseks
- **Võrguühenduseta juurdepääs**: Allalaaditavad dokumentatsioonipaketid
- **Täiustatud IDE-integratsioon**: VS Code'i laiendus AZD + AI töövoogude jaoks
- **Kogukonna juhtpaneel**: Kogukonna reaalajas mõõdikud ja panuste jälgimine

## Muudatuste logisse panustamine

### Muudatustest teatamine
Sellesse hoidlasse panustades veenduge, et muudatuste logi kirjed sisaldaksid järgmist:

1. **Versiooninumber**: Semantilise versioonimise järgi (major.minor.patch)
2. **Kuupäev**: Väljalaske või uuenduse kuupäev vormingus YYYY-MM-DD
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
- Selguse või täpsuse parandamiseks tehtud uuendused
- Sisu või struktuuri ümberkorraldamine

#### Aegunud
- Funktsioonid või lähenemisviisid, mille kasutamisest loobutakse
- Eemaldamiseks kavandatud dokumentatsiooni jaotised
- Meetodid, millele on olemas paremad alternatiivid

#### Eemaldatud
- Funktsioonid, dokumentatsioon või näited, mis pole enam asjakohased
- Aegunud teave või kasutuselt kõrvaldatud lähenemisviisid
- Üleliigne või koondatud sisu

#### Parandatud
- Dokumentatsiooni või koodi vigade parandused
- Teatatud probleemide lahendamine
- Täpsuse või funktsionaalsuse täiustused

#### Turvalisus
- Turvalisusega seotud täiustused või parandused
- Turvalisuse parimate tavade uuendused
- Turvaaukude kõrvaldamine

### Semantilise versioonimise juhised

#### Põhiversioon (X.0.0)
- Murrangulised muudatused, mis nõuavad kasutajapoolseid toiminguid
- Sisu või struktuuri märkimisväärne ümberkorraldamine
- Muudatused, mis muudavad põhimõttelist lähenemisviisi või metoodikat

#### Väiksem versioon (X.Y.0)
- Uued funktsioonid või sisulisad
- Täiustused, mis säilitavad tagasiühilduvuse
- Täiendavad näited, tööriistad või ressursid

#### Paikversioon (X.Y.Z)
- Vigade parandused ja täpsustused
- Olemasoleva sisu väiksemad täiustused
- Selgitused ja väikesed täiendused

## Kogukonna tagasiside ja ettepanekud

Julgustame aktiivselt kogukonna tagasisidet selle õppematerjali täiustamiseks:

### Tagasiside andmine
- **GitHubi probleemid**: Teata probleemidest või soovita täiustusi (Ootame ka AI-spetsiifilistest probleemidest teatamist)
- **Discordi arutelud**: Jaga ideid ja suhtle Microsoft Foundry kogukonnaga
- **Tõmbetaotlused**: Panusta otseselt sisu täiustamisse, eriti AI-mallide ja juhendite puhul
- **Microsoft Foundry Discord**: Osale #Azure'i kanalis AZD + AI teemadel arutlemiseks
- **Kogukonna foorumid**: Osale laiemates Azure'i arendajate aruteludes

### Tagasiside kategooriad
- **AI-sisu täpsus**: AI-teenuste integreerimise ja juurutamise teabe parandused
- **Õppimiskogemus**: Ettepanekud AI-arendajate õppevoo täiustamiseks
- **Puuduv AI-sisu**: Taotlused täiendavate AI-mallide, mustrite või näidete lisamiseks
- **Ligipääsetavus**: Täiustused erinevate õppimisvajaduste toetamiseks
- **AI-tööriistade integreerimine**: Ettepanekud AI-arenduse töövoo paremaks integreerimiseks
- **AI tootmiskeskkonna mustrid**: Taotlused ettevõtetele mõeldud AI juurutusmustrite kohta

### Vastamise kohustus
- **Probleemidele reageerimine**: Teatatud probleemidele vastatakse 48 tunni jooksul
- **Funktsioonitaotlused**: Hindamine ühe nädala jooksul
- **Kogukonna panused**: Ülevaatus ühe nädala jooksul
- **Turbeprobleemid**: Kohene prioriteet ja kiirendatud reageerimine

## Hooldusgraafik

### Regulaarsed uuendused
- **Igakuised ülevaatused**: Sisu täpsus ja linkide valideerimine
- **Kvartaliuuendused**: Olulised sisulisad ja täiustused
- **Poolaastaülevaatused**: Põhjalik ümberkorraldamine ja täiustamine
- **Iga-aastased väljalasked**: Oluliste täiustustega põhiversiooni uuendused

### Seire ja kvaliteedi tagamine
- **Automatiseeritud testimine**: Koodinäidete ja linkide regulaarne valideerimine
- **Kogukonna tagasiside kaasamine**: Kasutajate ettepanekute regulaarne arvestamine
- **Tehnoloogiauuendused**: Kooskõla uusimate Azure'i teenuste ja azd väljalasetega
- **Ligipääsetavuse auditid**: Kaasava disaini põhimõtete regulaarne ülevaatus

## Versioonide toe põhimõtted

### Praeguse versiooni tugi
- **Uusim põhiversioon**: Täielik tugi ja regulaarsed uuendused
- **Eelmine põhiversioon**: Turvauuendused ja kriitilised parandused 12 kuu jooksul
- **Pärandversioonid**: Ainult kogukonna tugi, ametlikke uuendusi ei pakuta

### Üleviimise juhised
Põhiversiooni väljalaskmisel pakume järgmist:
- **Üleviimisjuhendid**: Üksikasjalikud ülemineku juhised
- **Ühilduvuse märkused**: Üksikasjad murranguliste muudatuste kohta
- **Tööriistade tugi**: Üleviimist hõlbustavad skriptid või utiliidid
- **Kogukonna tugi**: Üleviimise küsimustele pühendatud foorumid

---

**Navigeerimine**
- **Eelmine õppetund**: [Õppematerjal](resources/study-guide.md)
- **Järgmine õppetund**: Tagasi [Peamine README](README.md)

**Hoia end kursis**: Jälgi seda hoidlat, et saada teavitusi õppematerjalide uutest väljalasetest ja olulistest uuendustest.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->