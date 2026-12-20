# AZD algajatele: struktureeritud õppeteekond

![AZD algajatele](../../translated_images/et/azdbeginners.5527441dd9f74068.webp) 

[![GitHubi jälgijad](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHubi kahveldused](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHubi tärnid](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure'i Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automaattõlked (Alati ajakohased)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Araabia](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaaria](../bg/README.md) | [Birma (Myanmar)](../my/README.md) | [Hiina (lihtsustatud)](../zh-CN/README.md) | [Hiina (traditsiooniline, Hongkong)](../zh-HK/README.md) | [Hiina (traditsiooniline, Macau)](../zh-MO/README.md) | [Hiina (traditsiooniline, Taiwan)](../zh-TW/README.md) | [Horvaadi](../hr/README.md) | [Tšehhi](../cs/README.md) | [Taani](../da/README.md) | [Hollandi](../nl/README.md) | [Eesti](./README.md) | [Soome](../fi/README.md) | [Prantsuse](../fr/README.md) | [Saksa](../de/README.md) | [Kreeka](../el/README.md) | [Heebrea](../he/README.md) | [Hindi](../hi/README.md) | [Ungari](../hu/README.md) | [Indoneesia](../id/README.md) | [Itaalia](../it/README.md) | [Jaapani](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeeri](../km/README.md) | [Korea](../ko/README.md) | [Leedu](../lt/README.md) | [Malai](../ms/README.md) | [Malajalami](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeeria pidžin](../pcm/README.md) | [Norra](../no/README.md) | [Pärsia (farsi)](../fa/README.md) | [Poola](../pl/README.md) | [Portugali (Brasiilia)](../pt-BR/README.md) | [Portugali (Portugal)](../pt-PT/README.md) | [Pandžabi (gurmukhi)](../pa/README.md) | [Rumeenia](../ro/README.md) | [Vene](../ru/README.md) | [Serbia (kirillitsa)](../sr/README.md) | [Slovaki](../sk/README.md) | [Sloveeni](../sl/README.md) | [Hispaania](../es/README.md) | [Suahiili](../sw/README.md) | [Rootsi](../sv/README.md) | [Tagalogi (filipino)](../tl/README.md) | [Tamili](../ta/README.md) | [Telugu](../te/README.md) | [Tai](../th/README.md) | [Türgi](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnami](../vi/README.md)

> **Eelistad kloonida kohalikku arvutisse?**
>
> See hoidla sisaldab tõlkeid enam kui 50 keelde, mis suurendab märkimisväärselt allalaaditavate andmete mahtu. Ilma tõlgeteta kloonimiseks kasuta valikulist väljavõtmist:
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
> Nii saad palju kiirema allalaadimisega kõik kursuse läbimiseks vajaliku.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Mis on azd-s uut

> **Näidete valideerimise lähtepunkt (2026-12-10):** Viimane stabiilne põhiversioon on
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> See väljalase muudab keskkonnamuutujate asendamist nii, et jutumärgid, kurakaldkriipsud
> ja reavahetused Bicepi/Terraformi parameetrites säilivad. Olemasolevad konveierid tuleks uuesti käivitada
> `azd pipeline config` ja vaadata loodud muudatused üle. Uus
> `azd infra generate` laienduspakkuja tugi on endiselt **eelversioonis**.
> Vaata [näidete valideerimise kirjeldust](examples/VALIDATION.md) , et näha, mida on tegelikult
> kontrollitud; väljalaske ülevaatus ei tõenda edukat pilvejuurutust.

### Mida tähendavad detsembrikuised näidete kontrollid õppimise jaoks

Alusta [neljast kohaliku rakenduse näitest](examples/README.md), mille kohta on
kuupäevaga varustatud tõendid Azure'is tehtud kontrollide kohta. Edukad olid ka jaevarude ja embedding-kutsed,
kuid täielik mitme piirkonna jaekaubanduse juurutus on endiselt takistatud;
selle konteinerid on kohatäited, mitte toimiv mitme agendiga rakendus.

Täielik Bookwormi [arenduskonteineri tõmmis](docs/chapter-01-foundation/dev-containers.md)
ehitub. Vaikimisi loomisejärgne seadistus takerdus valideerimisvõrgus avaliku PyPI TLS-i vigade tõttu;
seadistamine õnnestus selgesõnaliselt määratud sertifikaadiga kontrollitud peegli abil. Kümne fikseeritud versiooniga
välise hoidla puhul õnnestus 20 komponendi ehitus-/testikontrollist 11 ja üheksa
on endiselt takistatud. Need tulemused ei tõenda väliste Azure'i juurutuste edukust.
Kasuta [õppimisjuhendit](resources/study-guide.md) harjutamistee leidmiseks ja
[valideerimise kirjeldust](examples/VALIDATION.md) täpsete tõendite ja piirangutega tutvumiseks.

> 📌 **Foundry üldise saadavuse värskendus (2026-11-09):** Komplekt **`microsoft.foundry` 1.0 on üldiselt saadaval**, sellest teatati [5. novembril 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kasuta **`azd >= 1.37.0`** ja paigalda see käsuga `azd ext install microsoft.foundry`. Järgi [hostitud agendi juhendit](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) seadistamiseks, kohalikuks testimiseks ja juurutamiseks. See värskendus põhineb avaldatud juhistel, mitte tegelikul Azure'i juurutusel; komplekti üldine saadavus ei tähenda, et kõik valikulised funktsioonid, laiendused või SDK-d oleksid üldiselt saadaval.

Azure Developer CLI toetab toetatud hostide, mallide ja laienduste kaudu mitut tüüpi rakendusi, sealhulgas veebirakendusi, API-sid ja tehisintellekti agente.

See tähendab sinu jaoks järgmist:

- **Üldiselt saadaval komplekt Foundry arenduseks.** `microsoft.foundry` paigaldab seitse põhilaiendust, sealhulgas agendid, projektid ja Agent Inspector. Agendi kood ja juurutussätted püsivad koos asukohas `azure.yaml`.
- **Testi kohapeal, seejärel juuruta kood.** Kasuta `azd ai agent init --deploy-mode code`, `azd provision`, ja `azd ai agent run` kohalike päringute ja vastuste uurimiseks. Seejärel kasuta `azd deploy` kaugehituseks Foundrys ilma kohalikku konteinerit ehitamata.
- **Mõõda kvaliteeti eraldi.** Paigalda **`azure.ai.evaluations`** käskude jaoks `azd ai eval generate`, `init`, ja `run start`; see ei kuulu komplekti. Hoia üle vaadatud andmestikud ja hindamiskriteeriumid koos koodiga. Vanemate projektide puhul järgi [hindamise ja optimeerimise üleminekujuhendit](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Kasuta konfiguratsiooni CI-s/CD-s uuesti.** Pärast edukat käsku `azd up`seadista konveier käsuga `azd pipeline config`. Paigalda komplekt käivituskeskkonda ning säilita loodud autentimis- ja keskkonnasätted.
- **Sujuvamad igapäevatoimingud.** Viimased väljalasked muutsid käsu `azd init` idempotentseks (ohutu uuesti käivitada), muutsid käsu `azd auth login` aegunud tõendeid automaatselt kustutavaks ja lisasid käsule `azd tool` mugava esmase seadistamise viiba.
- **Põhitöövoog pole muutunud.** Olenemata sellest, kas juurutad ülesanneterakendust, mikroteenust või mitme agendiga tehisintellektilahendust, on käsud samad.

> **Märkus Aspire'i kasutajatele:** Microsoft nimetab toodet nüüd lihtsalt **Aspire'iks** (varem „.NET Aspire“). azd Aspire'i tugi on muutumatu — uuendati ainult nime.

Kui oled azd-d varem kasutanud, on tehisintellekti tugi selle loomulik laiendus, mitte eraldi tööriist või edasijõudnute õpperada. Kui alustad nullist, õpid ühe töövoo, mis sobib kõigeks.

---

## 🚀 Mis on Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** on arendajasõbralik käsureatööriist, mis teeb rakenduste Azure'i juurutamise lihtsaks. Selle asemel et kümneid Azure'i ressursse käsitsi luua ja ühendada, saad juurutada terveid rakendusi ühe käsuga.

### Maagiline käsk `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Mall sisaldab rakenduse ja taristu konfiguratsiooni. Edukaks juurutamiseks on siiski vaja toetatud teenuseid/mudeleid, piisavat kvooti ja õigusi, õigeid sisendeid ning juurutatud rakenduse kontrollimist. `azd up` ei muuda malli automaatselt turvaliseks, nõuetele vastavaks ega tootmiskõlblikuks.

---

## ❓ Azure Developer CLI ja Azure CLI: mis vahe neil on?

See on algajate kõige sagedasem küsimus. Siin on lihtne vastus:

| Omadus | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Eesmärk** | Üksikute Azure'i ressursside haldamine | Terviklike rakenduste juurutamine |
| **Lähenemine** | Taristukeskne | Rakenduskeskne |
| **Näide** | `az webapp create --name myapp...` | `azd up` |
| **Õppimiskõver** | Peab tundma Azure'i teenuseid | Piisab oma rakenduse tundmisest |
| **Sobib kõige paremini** | DevOps, taristu | Arendajad, prototüüpimine |

### Lihtne võrdlus

- **Azure CLI** on nagu kõik maja ehitamiseks vajalikud tööriistad: haamrid, saed ja naelad. Saad ehitada kõike, kuid pead ehitamist tundma.
- **Azure Developer CLI** on nagu ehitusettevõtja palkamine: kirjeldad oma soovi ja tema hoolitseb ehitamise eest.

### Millal kumbagi kasutada

| Olukord | Kasuta seda |
|----------|----------|
| „Tahan oma veebirakenduse kiiresti juurutada“ | `azd up` |
| „Mul on vaja luua ainult salvestusruumikonto“ | `az storage account create` |
| „Ehitan terviklikku tehisintellektirakendust“ | `azd init --template azure-search-openai-demo` |
| „Mul on vaja siluda üht konkreetset Azure'i ressurssi“ | `az resource show` |
| „Tahan juurutada oma seadistatud tootmiskeskkonda“ | Vaata konfiguratsioon, juurdepääs, kulud ja töökorralduslikud kontrollpunktid üle enne käsku `azd up --environment production` |

### Need töötavad koos!

AZD-l ja Azure CLI-l on eraldi autentimine ja konfiguratsioon. Kasuta `azd auth login` AZD jaoks ja `az login` siis, kui haak või diagnostikakäsk vajab selgesõnaliselt Azure CLI-d. Võid kasutada mõlemat:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Leia malle kogust Awesome AZD

Ära alusta nullist! **Awesome AZD** on kogukonna juurutusvalmis mallide kogu:

| Ressurss | Kirjeldus |
|----------|-------------|
| 🔗 [**Awesome AZD galerii**](https://azure.github.io/awesome-azd/) | Sirvi enam kui 200 ühe klõpsuga juurutatavat malli |
| 🔗 [**Esita mall**](https://github.com/Azure/awesome-azd/issues) | Lisa kogukonnale oma mall |
| 🔗 [**GitHubi hoidla**](https://github.com/Azure/awesome-azd) | Lisa tärn ja uuri lähtekoodi |

### Populaarsed tehisintellektimallid kogust Awesome AZD

Vali üks mall ja kasuta selle jaoks eraldi tühja kataloogi; allolevad käsud on alternatiivid. Lõpus olev `.` initsialiseerib selle kataloogi.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Alusta kolme sammuga

Enne alustamist veendu, et sinu arvuti on soovitud malli juurutamiseks valmis:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Kui mõni nõutav kontroll ebaõnnestub, lahenda see esmalt ja jätka seejärel kiirjuhendiga.

### 1. samm: paigalda AZD (2 minutit)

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

### 2. samm: autendi end AZD jaoks

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Kui sa ei ole kindel, kumba vajad, järgi täielikku seadistusjuhendit jaotises [Paigaldamine ja seadistamine](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. samm: esimese rakenduse juurutamine

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Oodatav tulemus: HTTP 200 ja `"status": "healthy"`Juurutamise lõpetamise teade
üksi ei tõenda, et rakendus töötab. Vanem `todo-nodejs-mongo`
mall on arhiveeritud; kasuta selle kiirkäivituse jaoks hooldatavat kohalikku näidist.

### Puhastamine (Ära unusta!)

```bash
# Review the resources before confirming their removal
azd down
```

Käivita puhastus valitud näidise kataloogist ning vaata enne kinnitamist üle täpne keskkond
ja ressursirühm. Kontrolli Azure'is, et ressursid on eemaldatud; kustutamistaotluse esitamine
ei tähenda, et kustutamine oleks lõpule viidud. Taaskasutatud Foundry ressursid ja Retaili ARM-i
juurutused vajavad eraldi [puhastamise ülevaatust](examples/README.md#cleanup).
Ära lisa mandaate, privaatseid konto/ressursiidentifikaatoreid ega keskkonna väljavõtteid
commit'idesse, probleemikirjeldustesse ega pull request'idesse.

---

## 📚 Kuidas seda kursust kasutada

See kursus on mõeldud **järk-järguliseks õppimiseks** – alusta sealt, kus tunned end mugavalt, ja liigu sammhaaval edasi:

| Sinu kogemus | Alusta siit |
|-----------------|------------|
| **Azure on täiesti uus** | [1. peatükk: alused](#-chapter-1-foundation--quick-start) |
| **Tunned Azure'i, AZD on uus** | [1. peatükk: alused](#-chapter-1-foundation--quick-start) |
| **Soovid AI-rakendusi juurutada** | [2. peatükk: AI-põhine arendus](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Soovid praktilist harjutamist** | [🎓 Interaktiivne töötuba](workshop/README.md) – 3–4-tunnine juhendatud labor |
| **Vajad tootmiskeskkonna mustreid** | [8. peatükk: tootmiskeskkond ja ettevõtted](#-chapter-8-production--enterprise-patterns) |

### Kiirseadistus

1. **Tee sellest hoidlast fork**: [![GitHubi fork'id](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klooni hoidla**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Vajad abi**: [Azure Discordi kogukond](https://discord.com/invite/ByRwuEEgH4)

> **Eelistad kohalikku klooni?**

> See hoidla sisaldab üle 50 keele tõlkeid, mis suurendab allalaaditava sisu mahtu märkimisväärselt. Tõlgeteta kloonimiseks kasuta hõredat väljavõtet:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Nii saad kõik kursuse läbimiseks vajaliku, kuid allalaadimine on palju kiirem.


## Kursuse ülevaade

Õpi Azure Developer CLI-d (azd) järk-järguliseks õppimiseks loodud peatükkide kaudu. **Eriline tähelepanu on AI-rakenduste juurutamisel Microsoft Foundry integratsiooni abil.**

### Miks on see kursus tänapäeva arendajatele hädavajalik

AI töökoormusi juurutavad arendajad vajavad sageli juhiseid järgmistes valdkondades:
- Keerukad mitme teenusega AI-arhitektuurid
- AI tootmiskeskkonda juurutamise head tavad  
- Azure AI teenuste integreerimine ja konfigureerimine
- AI töökoormuste kulude optimeerimine
- AI-põhiste juurutusprobleemide tõrkeotsing

### Õpieesmärgid

Selle struktureeritud kursuse läbimisel oskad:
- **AZD põhialuseid valitseda**: Põhimõisted, paigaldamine ja konfigureerimine
- **AI-rakendusi juurutada**: Kasutada AZD-d koos Microsoft Foundry teenustega
- **Taristut koodina rakendada**: Hallata Azure'i ressursse Bicepi mallidega
- **Juurutuste tõrkeotsingut teha**: Lahendada levinud probleeme ja siluda vigu
- **Tootmiskeskkonna jaoks optimeerida**: Turvalisus, skaleerimine, seire ja kulude haldamine
- **Mitme agendiga lahendusi luua**: Juurutada keerukaid AI-arhitektuure

## Enne alustamist: kontod, juurdepääs ja eeldused

Enne 1. peatüki alustamist veendu, et järgmised asjad on paigas. Selle juhendi hilisemad paigaldusjuhised eeldavad, et need põhiasjad on juba lahendatud.

- **Azure'i tellimus**: Võid kasutada olemasolevat töökoha või isiklikku tellimust või luua [tasuta prooviperioodi](https://aka.ms/azurefreetrial) alustamiseks.
- **Õigus Azure'i ressursse luua**: Enamiku harjutuste jaoks peaks sul olema vähemalt **Contributori** õigused sihttellimuses või ressursirühmas. Mõnes peatükis eeldatakse ka, et saad luua ressursirühmi ja hallatavaid identiteete ning määrata RBAC-rolle.
- [**GitHubi konto**](https://github.com): See on kasulik hoidla fork'imiseks, enda muudatuste jälgimiseks ja töötoa jaoks GitHub Codespacesi kasutamiseks.
- **Mallide käituskeskkonna eeldused**: Mõned mallid vajavad kohalikke tööriistu, näiteks Node.js-i, Pythonit, Java't või Dockerit. Käivita enne alustamist seadistuse valideerija, et puuduvad tööriistad varakult tuvastada.
- **Põhiline terminali kasutamise oskus**: Sa ei pea olema ekspert, kuid peaksid oskama käivitada selliseid käske nagu `git clone`, `azd auth login`ja `azd up`.

> **Ettevõtte tellimuses töötamine?**
> Kui sinu Azure'i keskkonda haldab administraator, kontrolli aegsasti, kas saad juurutada ressursse tellimusse või ressursirühma, mida kavatsed kasutada. Kui ei saa, küsi enne alustamist liivakasti tellimust või Contributor-õigusi.

> **Azure on sinu jaoks uus?**
> Alustamiseks loo enda Azure'i prooviversioon või kasuta tasulist tellimust aadressil https://aka.ms/azurefreetrial et saaksid harjutused algusest lõpuni läbi teha, ootamata rentniku taseme kinnitusi.

## 🗺️ Kursuse kaart: peatükkide kiirülevaade

Igal peatükil on eraldi README koos õpieesmärkide, kiirkäivituste ja harjutustega:

| Peatükk | Teema | Õppetunnid | Kestus | Keerukus |
|---------|-------|---------|----------|------------|
| **[1. peatükk: alused](docs/chapter-01-foundation/README.md)** | Alustamine | [AZD põhitõed](docs/chapter-01-foundation/azd-basics.md) &#124; [Paigaldamine](docs/chapter-01-foundation/installation.md) &#124; [Esimene projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[2. peatükk: AI-arendus](docs/chapter-02-ai-development/README.md)** | AI-põhised rakendused | [Foundry integratsioon](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agendid](docs/chapter-02-ai-development/agents.md) &#124; [Mudeli juurutamine](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Töötuba](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 tundi | ⭐⭐ |
| **[3. peatükk: konfigureerimine](docs/chapter-03-configuration/README.md)** | Autentimine ja turvalisus | [Konfigureerimine](docs/chapter-03-configuration/configuration.md) &#124; [Autentimine ja turvalisus](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[4. peatükk: taristu](docs/chapter-04-infrastructure/README.md)** | Taristu koodina ja juurutamine | [Juurutamise juhend](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Ettevalmistamine](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 tundi | ⭐⭐⭐ |
| **[5. peatükk: mitu agenti](docs/chapter-05-multi-agent/README.md)** | AI-agendi lahendused | [Jaemüügi stsenaarium](examples/retail-scenario.md) &#124; [Koordineerimismustrid](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 tundi | ⭐⭐⭐⭐ |
| **[6. peatükk: juurutamiseelne ettevalmistus](docs/chapter-06-pre-deployment/README.md)** | Planeerimine ja valideerimine | [Juurutuseelsed kontrollid](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Mahutavuse planeerimine](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU valimine](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 tund | ⭐⭐ |
| **[7. peatükk: tõrkeotsing](docs/chapter-07-troubleshooting/README.md)** | Silumine ja parandamine | [Levinud probleemid](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Silumine](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-probleemid](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 tundi | ⭐⭐ |
| **[8. peatükk: tootmiskeskkond](docs/chapter-08-production/README.md)** | Ettevõttemustrid | [Tootmiskeskkonna head tavad](docs/chapter-08-production/production-ai-practices.md) | 2–3 tundi | ⭐⭐⭐⭐ |
| **[🎓 Töötuba](workshop/README.md)** | Praktiline labor | [Sissejuhatus](workshop/docs/instructions/0-Introduction.md) &#124; [Valimine](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Valideerimine](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Lahtivõtmine](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigureerimine](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Kohandamine](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Eemaldamine](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Kokkuvõte](workshop/docs/instructions/7-Wrap-up.md) | 3–4 tundi | ⭐⭐ |

**Kursuse kogukestus:** ~10–14 tundi | **Oskuste areng:** Algajast tootmiskeskkonnaks valmis arendajaks

---

## 📚 Õppepeatükid

*Vali oma kogemuse ja eesmärkide põhjal sobiv õpitee*

### 🚀 1. peatükk: alused ja kiirkäivitus
**Eeldused**: Azure'i tellimus ja käsurea kasutamise põhiteadmised  
**Kestus**: 30–45 minutit  
**Keerukus**: ⭐

#### Mida õpid
- Azure Developer CLI põhialuste mõistmine
- AZD paigaldamine oma platvormile
- Esimese eduka juurutuse tegemine

#### Õppematerjalid
- **🎯 Alusta siit**: [Mis on Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teooria**: [AZD põhitõed](docs/chapter-01-foundation/azd-basics.md) – põhikontseptsioonid ja terminoloogia
- **⚙️ Seadistus**: [Paigaldamine ja seadistamine](docs/chapter-01-foundation/installation.md) – platvormipõhised juhendid
- **🛠️ Praktiline töö**: [Sinu esimene projekt](docs/chapter-01-foundation/first-project.md) – samm-sammuline juhend
- **📋 Kiirviide**: [Käskude spikker](resources/cheat-sheet.md)

#### Praktilised harjutused
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Peatüki tulemus**: Juurutada AZD abil edukalt Azure'i lihtne veebirakendus

**✅ Edu valideerimine:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Ajapanus:** 30–45 minutit  
**📈 Oskuste tase pärast peatükki:** Oskab iseseisvalt juurutada lihtsaid rakendusi

---

### 🤖 2. peatükk: AI-põhine arendus (Soovitatav AI-arendajatele)
**Eeldused**: 1. peatükk läbitud  
**Kestus**: 1–2 tundi  
**Keerukus**: ⭐⭐

#### Mida õpid
- Microsoft Foundry integreerimine AZD-ga
- AI-põhiste rakenduste juurutamine
- AI-teenuste konfiguratsioonide mõistmine

#### Õppematerjalid
- **🎯 Alusta siit**: [Microsoft Foundry integratsioon](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-agendid**: [AI-agentide juhend](docs/chapter-02-ai-development/agents.md) – juuruta AZD abil nutikaid agente
- **📖 Mustrid**: [AI-mudeli juurutamine](docs/chapter-02-ai-development/ai-model-deployment.md) – juuruta ja halda AI-mudeleid
- **🛠️ Töötuba**: [AI-töötuba](docs/chapter-02-ai-development/ai-workshop-lab.md) – valmista oma AI-lahendused AZD-ga kasutamiseks ette
- **🎥 Interaktiivne juhend**: [Töötoa materjalid](workshop/README.md) – brauseripõhine õpe MkDocsi abil * DevContaineri keskkond
- **📋 Mallid**: [Microsoft Foundry mallid](#featured-microsoft-foundry-templates)
- **📝 Näited**: [AZD juurutamise näited](examples/README.md)

#### Praktilised harjutused
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Peatüki tulemus**: Juurutada ja konfigureerida RAG-võimekusega AI-põhine vestlusrakendus

**✅ Edu valideerimine:**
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

**📊 Ajapanus:** 1–2 tundi  
**📈 Oskuste tase pärast peatükki:** Oskab juurutada AI-õpperakendusi ja tuvastada täiendavaid tootmiskeskkonna valmisoleku nõudeid
**💰 Kuluteadlikkus:** Mõistab $80-150/kuu arenduskulusid, $300-3500/kuu tootmiskulusid

#### 💰 AI juurutamisega seotud kulud

**Arenduskeskkond (Hinnanguline $80-150/kuus):**
- Microsoft Foundry mudelid (Kasutuspõhine tasumine): $0-50/kuus (sõltuvalt tokenite kasutusest)
- AI Search (Põhitase): $75/kuus
- Container Apps (Kasutuspõhine): $0-20/kuus
- Salvestusruum (Standard): $1-5/kuus

**Tootmiskeskkond (Hinnanguline $300-3,500+/kuus):**
- Microsoft Foundry mudelid (PTU ühtlase jõudluse tagamiseks): $3,000+/kuus VÕI suure mahu korral kasutuspõhine tasumine
- AI Search (Standardtase): $250/kuus
- Container Apps (Pühendatud): $50-100/kuus
- Application Insights: $5-50/kuus
- Salvestusruum (Premium): $10-50/kuus

**💡 Kulude optimeerimise nõuanded:**
- Kontrolli mudelite järeldushinnastust ja kontopõhiseid krediite; Azure OpenAI ei paku kõigile ühist 50 000 tasuta tokeni kuupiirangut
- Käivita `azd down` ressursside kustutamiseks, kui neid enam vaja pole, pärast valitud keskkonna ülevaatamist
- Alusta kasutuspõhisest arveldamisest ja kasuta PTU-d ainult tootmiskeskkonnas
- Kasuta `azd provision --preview` kavandatava taristu kontrollimiseks, seejärel arvuta loodavate ressursside hinnad Azure'i hinnakalkulaatoriga
- Luba automaatne skaleerimine: maksad ainult tegeliku kasutuse eest

**Kulude jälgimine:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 3. peatükk: konfigureerimine ja autentimine
**Eeldused**: 1. peatükk läbitud  
**Kestus**: 45–60 minutit  
**Keerukus**: ⭐⭐

#### Mida õpid
- Keskkonna seadistamine ja haldamine
- Autentimise ja turvalisuse head tavad
- Ressursside nimetamine ja korraldamine

#### Õppematerjalid
- **📖 Konfigureerimine**: [Konfigureerimisjuhend](docs/chapter-03-configuration/configuration.md) - Keskkonna seadistamine
- **🔐 Turvalisus**: [Autentimismustrid ja hallatav identiteet](docs/chapter-03-configuration/authsecurity.md) - Autentimismustrid
- **📝 Näited**: [Andmebaasirakenduse näide](examples/database-app/README.md) - AZD andmebaasinäited

#### Praktilised harjutused
- Mitme keskkonna konfigureerimine (arendus, testimine, tootmine)
- Hallatava identiteediga autentimise seadistamine
- Keskkonnapõhiste konfiguratsioonide rakendamine

**💡 Peatüki õpitulemus**: Mitme keskkonna haldamine nõuetekohase autentimise ja turvalisusega

---

### 🏗️ Peatükk 4: Taristu koodina ja juurutamine
**Eeltingimused**: Peatükid 1–3 läbitud  
**Kestus**: 1–1,5 tundi  
**Keerukus**: ⭐⭐⭐

#### Mida õpid
- Täiustatud juurutusmustrid
- Taristu koodina Bicepi abil
- Ressursside ettevalmistamise strateegiad

#### Õppematerjalid
- **📖 Juurutamine**: [Juurutusjuhend](docs/chapter-04-infrastructure/deployment-guide.md) - Täielikud töövood
- **🏗️ Ettevalmistamine**: [Ressursside ettevalmistamine](docs/chapter-04-infrastructure/provisioning.md) - Azure'i ressursside haldamine
- **📝 Näited**: [Konteinerrakenduse näide](../../examples/container-app) - Konteinerjuurutused

#### Praktilised harjutused
- Kohandatud Bicepi mallide loomine
- Mitmest teenusest koosnevate rakenduste juurutamine
- Sinise-rohelise juurutusstrateegia rakendamine

**💡 Peatüki õpitulemus**: Keerukate, mitmest teenusest koosnevate rakenduste juurutamine kohandatud taristumallide abil

---

### 🎯 Peatükk 5: Mitme agendiga tehisintellektilahendused (Edasijõudnutele)
**Eeltingimused**: Peatükid 1–2 läbitud  
**Kestus**: 2–3 tundi  
**Keerukus**: ⭐⭐⭐⭐

#### Mida õpid
- Mitme agendiga arhitektuurimustrid
- Agentide orkestreerimine ja koordineerimine
- Tootmiskõlblikud tehisintellekti juurutused

#### Õppematerjalid
- **🤖 Esiletõstetud kujundus**: [Mitme agendiga jaemüügilahendus](examples/retail-scenario.md) - Arhitektuuri kavand, mitte täielik rakendus
- **🛠️ ARM-mallid**: [ARM-mallide pakett](../../examples/retail-multiagent-arm-template) - Taristu karkass; vaata üle eeltingimused ja rakenduskomponentide puudumine
- **📖 Arhitektuur**: [Mitme agendi koordineerimise mustrid](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mustrid

#### Praktilised harjutused
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Peatüki õpitulemus**: Mitme agendiga lahenduste kujunduse mõistmine ning taristu karkassist kaugemale jääva teostuse, valideerimise ja käitamise töö tuvastamine

---

### 🔍 Peatükk 6: juurutuseelne valideerimine ja kavandamine
**Eeltingimused**: Peatükk 4 läbitud  
**Kestus**: 1 tund  
**Keerukus**: ⭐⭐

#### Mida õpid
- Võimsuse planeerimine ja ressursside valideerimine
- SKU-de valimise strateegiad
- Juurutuseelsed kontrollid ja automatiseerimine

#### Õppematerjalid
- **📊 Planeerimine**: [Võimsuse planeerimine](docs/chapter-06-pre-deployment/capacity-planning.md) - Ressursside valideerimine
- **💰 Valimine**: [SKU valimine](docs/chapter-06-pre-deployment/sku-selection.md) - Soodsad valikud
- **✅ Valideerimine**: [Juurutuseelsed kontrollid](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatiseeritud skriptid

#### Praktilised harjutused
- Võimsuse valideerimise skriptide käivitamine
- SKU-valikute kulude optimeerimine
- Automatiseeritud juurutuseelsete kontrollide rakendamine

**💡 Peatüki õpitulemus**: Juurutuste valideerimine ja optimeerimine enne käivitamist

---

### 🚨 Peatükk 7: tõrkeotsing ja silumine
**Eeltingimused**: Läbitud on ükskõik milline juurutamise peatükk  
**Kestus**: 1–1,5 tundi  
**Keerukus**: ⭐⭐

#### Mida õpid
- Süstemaatilised silumisvõtted
- Levinud probleemid ja lahendused
- Tehisintellektiga seotud tõrkeotsing

#### Õppematerjalid
- **🔧 Levinud probleemid**: [Levinud probleemid](docs/chapter-07-troubleshooting/common-issues.md) - KKK ja lahendused
- **🕵️ Silumine**: [Silumisjuhend](docs/chapter-07-troubleshooting/debugging.md) - Samm-sammult strateegiad
- **🤖 Tehisintellekti probleemid**: [Tehisintellektiga seotud tõrkeotsing](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Tehisintellektiteenuste probleemid

#### Praktilised harjutused
- Juurutamise nurjumiste diagnoosimine
- Autentimisprobleemide lahendamine
- Tehisintellektiteenuse ühenduvuse silumine

**💡 Peatüki õpitulemus**: Levinud juurutusprobleemide iseseisev diagnoosimine ja lahendamine

---

### 🏢 Peatükk 8: tootmise ja ettevõtete mustrid
**Eeltingimused**: Peatükid 1–4 läbitud  
**Kestus**: 2–3 tundi  
**Keerukus**: ⭐⭐⭐⭐

#### Mida õpid
- Tootmiskeskkonna juurutusstrateegiad
- Ettevõtete turvalisusmustrid
- Seire ja kulude optimeerimine

#### Õppematerjalid
- **🏭 Tootmine**: [Tehisintellekti tootmiskeskkonna head tavad](docs/chapter-08-production/production-ai-practices.md) - Ettevõtete mustrid
- **📝 Näited**: [Mikroteenuste näide](../../examples/microservices) - Keerukad arhitektuurid
- **📊 Seire**: [Application Insightsi integreerimine](docs/chapter-06-pre-deployment/application-insights.md) - Seire

#### Praktilised harjutused
- Ettevõtete turvalisusmustrite rakendamine
- Põhjaliku seire seadistamine
- Tootmiskeskkonda juurutamine nõuetekohase haldusega

**💡 Peatüki õpitulemus**: Ettevõttekõlblike rakenduste juurutamine koos kõigi tootmisvõimalustega

---

## 🎓 Töötoa ülevaade: praktiline õpikogemus

> **⚠️ TÖÖTUBA: aktiivses arenduses**  
> Töötoa materjale arendatakse ja täiustatakse praegu. Põhimoodulid toimivad, kuid mõned täiustatud osad on veel lõpetamata. Töötame aktiivselt kogu sisu valmimise nimel. [Vaata edenemist →](workshop/README.md)

### Interaktiivsed töötoa materjalid
**Põhjalik praktiline õpe brauseripõhiste tööriistade ja juhendatud harjutustega**

Meie töötoa materjalid pakuvad struktureeritud ja interaktiivset õpikogemust, mis täiendab ülaltoodud peatükkidepõhist õppekava. Töötuba sobib nii iseseisvaks õppimiseks kui ka juhendaja juhitud sessioonideks.

#### 🛠️ Töötoa omadused
- **Brauseripõhine kasutajaliides**: Täielik MkDocsil põhinev töötuba otsingu-, kopeerimis- ja teemafunktsioonidega
- **GitHub Codespacesi integratsioon**: Arenduskeskkonna seadistamine ühe klõpsuga
- **Struktureeritud õpitee**: 8 juhendatud harjutuste moodulit (Kokku 3–4 tundi)
- **Astmeline metoodika**: Sissejuhatus → valimine → valideerimine → lahtivõtmine → konfigureerimine → kohandamine → eemaldamine → kokkuvõte
- **Interaktiivne DevContaineri keskkond**: Eelkonfigureeritud tööriistad ja sõltuvused

#### 📚 Töötoa moodulite ülesehitus
Töötuba järgib **8-moodulist astmelist metoodikat** mis viib sind avastamisest juurutamise valdamiseni:

| Moodul | Teema | Mida teed | Kestus |
|--------|-------|----------------|----------|
| **0. Sissejuhatus** | Töötoa ülevaade | Õpieesmärkide, eeltingimuste ja töötoa ülesehituse mõistmine | 15 min |
| **1. Valimine** | Mallide avastamine | AZD mallide uurimine ja oma stsenaariumi jaoks sobiva tehisintellektimalli valimine | 20 min |
| **2. Valideerimine** | Juurutamine ja kontrollimine | Malli juurutamine käsuga `azd up` ja taristu toimimise valideerimine | 30 min |
| **3. Lahtivõtmine** | Struktuuri mõistmine | GitHub Copiloti kasutamine malli arhitektuuri, Bicepi failide ja koodi korralduse uurimiseks | 30 min |
| **4. Konfigureerimine** | azure.yaml põhjalik käsitlus | Valda `azure.yaml` konfiguratsiooni, elutsükli konkse ja keskkonnamuutujaid | 30 min |
| **5. Kohandamine** | Tee see enda omaks | Tehisintellekti otsingu, jälituse ja hindamise lubamine ning lahenduse kohandamine oma stsenaariumi jaoks | 45 min |
| **6. Eemaldamine** | Koristamine | Ressursside turvaline eemaldamine käsuga `azd down --purge` | 15 min |
| **7. Kokkuvõte** | Järgmised sammud | Saavutuste ja põhimõistete ülevaatamine ning õpiteekonna jätkamine | 15 min |

**Töötoa käik:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Töötoaga alustamine
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Töötoa õpitulemused
Töötoa läbimise järel osalejad oskavad:
- **Juurutada tootmiskõlblikke tehisintellektirakendusi**: Kasutada AZD-d koos Microsoft Foundry teenustega
- **Valdada mitme agendiga arhitektuure**: Rakendada koordineeritud tehisintellektiagentide lahendusi
- **Rakendada turvalisuse häid tavasid**: Konfigureerida autentimist ja juurdepääsu reguleerimist
- **Skaleerimiseks optimeerida**: Kavandada kulutõhusaid ja suure jõudlusega juurutusi
- **Juurutuste tõrkeotsing**: Levinud probleemide iseseisev lahendamine

#### 📖 Töötoa materjalid
- **🎥 Interaktiivne juhend**: [Töötoa materjalid](workshop/README.md) - Brauseripõhine õpikeskkond
- **📋 Juhised moodulite kaupa**:
  - [0. Sissejuhatus](workshop/docs/instructions/0-Introduction.md) - Töötoa ülevaade ja eesmärgid
  - [1. Valimine](workshop/docs/instructions/1-Select-AI-Template.md) - Tehisintellektimallide leidmine ja valimine
  - [2. Valideerimine](workshop/docs/instructions/2-Validate-AI-Template.md) - Mallide juurutamine ja kontrollimine
  - [3. Lahtivõtmine](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Malli arhitektuuri uurimine
  - [4. Konfigureerimine](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml valdamine
  - [5. Kohandamine](workshop/docs/instructions/5-Customize-AI-Template.md) - Lahenduse kohandamine oma stsenaariumi jaoks
  - [6. Eemaldamine](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Ressursside koristamine
  - [7. Kokkuvõte](workshop/docs/instructions/7-Wrap-up.md) - Ülevaade ja järgmised sammud
- **🛠️ Tehisintellekti töötoa labor**: [Tehisintellekti töötoa labor](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tehisintellektile keskenduvad harjutused
- **💡 Kiiralustus**: [Töötoa seadistusjuhend](workshop/README.md#browser-based-guide) - Keskkonna konfigureerimine

**Sobib suurepäraselt**: Ettevõtete koolitusteks, ülikoolikursusteks, iseseisvaks õppeks ja arendajate intensiivkursusteks.

---

## 📖 Süvitsi: AZD võimalused

Lisaks põhifunktsioonidele pakub AZD tootmisjuurutusteks võimsaid võimalusi:

- **Mallipõhised juurutused** - Kasuta levinud rakendusmustrite jaoks valmis malle
- **Taristu koodina** - Halda Azure'i ressursse Bicepi või Terraformi abil  
- **Integreeritud töövood** - Ressursside ettevalmistamine, rakenduste juurutamine ja seire sujuvalt ühes töövoos
- **Arendajasõbralik** - Optimeeritud arendajate tootlikkuse ja kasutuskogemuse parandamiseks

### **AZD + Microsoft Foundry: ideaalne kombinatsioon tehisintellekti juurutamiseks**

**Miks kasutada tehisintellektilahenduste jaoks AZD-d?** AZD aitab lahendada peamisi probleeme, millega tehisintellekti arendajad kokku puutuvad:

- **Tehisintellektivalmid mallid** - Eelkonfigureeritud mallid Microsoft Foundry mudelite, Azure AI Servicesi ja masinõppe töökoormuste jaoks
- **Turvalised tehisintellekti juurutused** - Sisseehitatud turvamustrid tehisintellektiteenuste, API-võtmete ja mudeli lõpp-punktide jaoks  
- **Tehisintellekti tootmismustrid** - Head tavad skaleeritavate ja kulutõhusate tehisintellektirakenduste juurutamiseks
- **Tehisintellekti terviktöövood** - Mudeli arendamisest kuni tootmiskeskkonda juurutamiseni koos nõuetekohase seirega
- **Kulude optimeerimine** - Tehisintellekti töökoormuste nutikad ressursside jaotamise ja skaleerimise strateegiad
- **Microsoft Foundry integratsioon** - Sujuv ühendus Microsoft Foundry mudelikataloogi ja lõpp-punktidega

---

## 🎯 Mallide ja näidete kogu

### Esiletõstetud: Microsoft Foundry mallid
**Alusta siit, kui juurutad tehisintellektirakendusi!**

> **Märkus:** Need mallid tutvustavad mitmesuguseid tehisintellektimustreid. Mõned on välised Azure Sample'i näited, teised aga kohalikud teostused.

| Mall | Peatükk | Keerukus | Teenused | Tüüp |
|----------|---------|------------|----------|------|
| [**Alusta tehisintellektivestlusega**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Peatükk 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Väline |
| [**Alusta tehisintellektiagentidega**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Peatükk 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Väline |
| [**Azure Searchi ja OpenAI demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Peatükk 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (vaikimisi) + Storage | Väline |
| [**OpenAI vestlusrakenduse kiiralustus**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Peatükk 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Väline |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Peatükk 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Väline |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Peatükk 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Väline |
| [**Mitme agendiga jaemüügilahendus**](examples/retail-scenario.md) | Peatükk 5 | ⭐⭐⭐⭐ | Kavandatud arhitektuur ja taristu karkass; vajalik on rakenduse teostamine | **Kohalik kavand** |

### Esiletõstetud: täielikud õpistsenaariumid
**Peatükkidega seotud õppemallid; kontrolli iga lähtetprojekti olekut**

Järgmised `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, ja `contoso-chat` hoidlad olid **arhiveeritud**
kontrollimise ajal, 10. detsembril 2026. Allolevad lingid on ajaloolised viited,
mitte hooldatud juurutussoovitused. Kasuta
[kohalikke rakendusi](examples/README.md) või aktiivset malli, mille eeltingimused
oled üle vaadanud. Ühtegi välist malli pole siin tootmiskõlblikuks tunnistatud.

| Mall | Õppepeatükk | Keerukus | Peamine õpitulemus |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Peatükk 2 | ⭐ | Tehisintellekti juurutamise põhimustrid |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Peatükk 2 | ⭐⭐ | RAG-i rakendamine Azure AI Searchiga |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Peatükk 2 | ⭐⭐ | Agentidel põhinev vestlus ja näitepõhised hindamistestid |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Peatükk 5 | ⭐⭐⭐ | Agendiraamistik ja funktsioonide väljakutsumine |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Peatükk 8 | ⭐⭐⭐ | Ettevõtte tehisintellekti orkestreerimine |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Peatükk 5 | ⭐⭐⭐⭐ | Mitme agendiga arhitektuur, kus kasutatakse kliendi- ja laoseisuagente |

### Näidete põhjal õppimise tüüp

> **📌 Kohalikud ja välised näited:**  
> **Kohalikud näited** (selles repos) = Rakenduse oleku ja eeltingimuste kohta lugege näite README-failist
> **Välised näited** (Azure'i näited) = Kloonige lingitud repositooriumidest

#### Kohalikud näited (Kohe kasutamiseks valmis)
- [**Jaemüügi mitme agendiga lahendus**](examples/retail-scenario.md) - Arhitektuuri lähteplaan koos ARM-i taristu raamistikuga
  - Kliendi- ja laoseisuagentide kavandatud rollid
  - Seire, hindamine ja rakenduse kood tuleb ise rakendada ning kontrollida
  - Ainuüksi ressursside ettevalmistamine ei loo toimivat jaemüügirakendust

#### Kohalikud näited – konteinerirakendused (Peatükid 2–5)
**Selles repos on põhjalikud konteinerite juurutamise näited:**
- [**Konteinerirakenduste näited**](examples/container-app/README.md) - Konteineripõhiste juurutuste täielik juhend
  - [Lihtne Flaski API](../../examples/container-app/simple-flask-api) - Põhiline REST API, mille eksemplaride arvu saab nullini vähendada
  - [Mikroteenuste arhitektuur](../../examples/container-app/microservices) - Kahe teenusega õppimiseks mõeldud näide; tootmiskeskkonna jaoks on vaja teha lisatööd
  - Kiirkäivituse, tootmiskeskkonna ja täpsemad juurutusmustrid
  - Seire, turvalisuse ja kulude optimeerimise juhised

#### Välised näited – lihtsad rakendused (Peatükid 1–2)
**Ajaloolised viited ja aktiivne konteinerinäide (kontrollige enne kasutamist olekut):**
- [Lihtne veebirakendus – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Põhilised juurutusmustrid
- [Staatiline veebisait – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Staatilise sisu juurutamine
- [Konteinerirakendus – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API juurutamine

#### Välised näited – andmebaasiga integreerimine (Peatükid 3–4)  
- [Andmebaasirakendus – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Andmebaasiühenduse mustrid
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverita andmetöövoog

#### Välised näited – täiustatud mustrid (Peatükid 4–8)
- [Java mikroteenused](https://github.com/Azure-Samples/java-microservices-aca-lab) - Mitme teenusega arhitektuurid
- [Konteinerirakenduste tööd](https://github.com/Azure-Samples/container-apps-jobs) - Tausttöötlus  
- [Ettevõtte masinõppe torujuhe](https://github.com/Azure/mlops-v2) - MLOps-i viitemustrid; pole kohe kasutusvalmis AZD-mall

### Väliste mallide kogud
- [**Ametlik AZD malligalerii**](https://azure.github.io/awesome-azd/) - Valik ametlikest ja kogukonna mallidest
- [**Azure Developer CLI mallid**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) Microsoft Learn malli dokumentatsioon
- [**Näidete kataloog**](examples/README.md) - Kohalikud õppenäited üksikasjalike selgitustega

---

## 📚 Õppematerjalid ja viited

### Kiirviited
- [**Käskude spikker**](resources/cheat-sheet.md) - Olulised azd-käsud peatükkide kaupa
- [**Sõnastik**](resources/glossary.md) - Azure'i ja azd terminoloogia  
- [**KKK**](resources/faq.md) - Levinud küsimused õppepeatükkide kaupa
- [**Õppejuhend**](resources/study-guide.md) - Põhjalikud praktilised harjutused

### Praktilised töötoad
- [**Tehisintellekti töötoa labor**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Muutke oma tehisintellektilahendused AZD abil juurutatavaks (2–3 tundi)
- [**Interaktiivne töötuba**](workshop/README.md) - MkDocsi ja GitHub Codespacesi abil juhendatud 8 mooduliga harjutused
  - Järgib samme: sissejuhatus → valimine → valideerimine → lahtivõtmine → konfigureerimine → kohandamine → eemaldamine → kokkuvõte

### Välised õppematerjalid
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure'i arhitektuurikeskus](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure'i hinnakalkulaator](https://azure.microsoft.com/pricing/calculator/)
- [Azure'i teenuste olek](https://status.azure.com/)

### Tehisintellekti agendi oskused sinu redaktori jaoks
- [**Microsoft Azure'i oskused saidil skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 avatud agendi oskust Azure AI, Foundry, juurutamise, diagnostika, kulude optimeerimise ja muu jaoks. Installige need GitHub Copiloti, Cursori, Claude Code'i või mis tahes toetatud agendi jaoks:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Kiirjuhend probleemide lahendamiseks

**Levinud probleemid, millega algajad kokku puutuvad, ja kohesed lahendused:**

<details>
<summary><strong>❌ „azd: käsku ei leitud”</strong></summary>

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
<summary><strong>❌ „Tellimust ei leitud” või „Tellimus pole määratud”</strong></summary>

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
<summary><strong>❌ „InsufficientQuota” või „Kvoot ületatud”</strong></summary>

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
<summary><strong>❌ „azd up” nurjub poole pealt</strong></summary>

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
<summary><strong>❌ „Autentimine nurjus” või „Tõend on aegunud”</strong></summary>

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
<summary><strong>❌ „Ressurss on juba olemas” või nimekonfliktid</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Malli juurutamine võtab liiga kaua aega</strong></summary>

**Tavalised ooteajad:**
- Lihtne veebirakendus: 5–10 minutit
- Andmebaasiga rakendus: 10–15 minutit
- Tehisintellekti rakendused: 15–25 minutit (OpenAI ettevalmistamine on aeglane)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Juurdepääs keelatud” või „Keelatud”</strong></summary>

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
<summary><strong>❌ Juurutatud rakenduse URL-i ei leia</strong></summary>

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

### 📚 Probleemide lahendamise täielikud materjalid

- **Levinud probleemide juhend:** [Üksikasjalikud lahendused](docs/chapter-07-troubleshooting/common-issues.md)
- **Tehisintellektiga seotud probleemid:** [Tehisintellekti probleemide lahendamine](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Silumisjuhend:** [Samm-sammuline silumine](docs/chapter-07-troubleshooting/debugging.md)
- **Küsi abi:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursuse läbimine ja sertifikaat

### Edusammude jälgimine
Jälgige oma õppe edenemist igas peatükis:

- [ ] **Peatükk 1**: Alused ja kiirkäivitus ✅
- [ ] **Peatükk 2**: Tehisintellektikeskne arendus ✅  
- [ ] **Peatükk 3**: Konfigureerimine ja autentimine ✅
- [ ] **Peatükk 4**: Taristu koodina ja juurutamine ✅
- [ ] **Peatükk 5**: Mitme agendiga tehisintellektilahendused ✅
- [ ] **Peatükk 6**: Juurutamiseelne valideerimine ja kavandamine ✅
- [ ] **Peatükk 7**: Probleemide lahendamine ja silumine ✅
- [ ] **Peatükk 8**: Tootmiskeskkonna ja ettevõtte mustrid ✅

### Õppimise kontrollimine
Pärast iga peatüki läbimist kontrollige oma teadmisi järgmiselt:
1. **Praktiline harjutus**: Tehke peatüki praktiline juurutus läbi
2. **Teadmiste kontroll**: Vaadake läbi oma peatüki KKK jaotis
3. **Kogukonna arutelu**: Jagage oma kogemusi Azure Discordis
4. **Järgmine peatükk**: Liikuge edasi järgmisele keerukustasemele

### Kursuse läbimise eelised
Kõigi peatükkide läbimise järel on teil:
- **Tootmiskogemus**: Juurutanud Azure'i päris tehisintellektirakendusi
- **Professionaalsed oskused**: Ettevõttekasutuseks sobivad juurutusoskused  
- **Kogukonna tunnustus**: Azure'i arendajate kogukonna aktiivne liige
- **Karjääri edendamine**: Nõutud AZD ja tehisintellekti juurutamise oskusteave

---

## 🤝 Kogukond ja tugi

### Abi ja tugi
- **Tehnilised probleemid**: [Teatage vigadest ja esitage funktsioonisoove](https://github.com/microsoft/azd-for-beginners/issues)
- **Õppimisega seotud küsimused**: [Microsoft Azure Discordi kogukond](https://discord.gg/microsoft-azure) ja [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Tehisintellektiga seotud abi**: Liituge kanaliga [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentatsioon**: [Azure Developer CLI ametlik dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discordi kogukonna teadmised

**Kogukonnas arutatud teemad:**
- Mitme teenusega juurutamine, mandaatide haldamine ja tootmiskeskkonnaks valmisolek
- Tehisintellektipõhised mallid, probleemide lahendamise juhendid ja head tavad

**Liituge meie kogukonnaga, et:**
- Jagada oma AZD ja tehisintellekti kogemusi ning saada abi
- Saada varakult ligipääs uute tehisintellektimallide eelversioonidele
- Panustada tehisintellekti juurutamise headesse tavadesse
- Mõjutada tehisintellekti ja AZD funktsioonide edasist arendamist

### Kursusele panustamine
Ootame teie panust! Lugege palun meie [panustamisjuhendit](CONTRIBUTING.md) järgmiste teemade kohta:
- **Sisu täiustamine**: Täiustage olemasolevaid peatükke ja näiteid
- **Uued näited**: Lisage elulisi kasutusjuhtumeid ja malle  
- **Tõlkimine**: Aidake säilitada mitmekeelset tuge
- **Veateated**: Parandage täpsust ja selgust
- **Kogukonna standardid**: Järgige meie kaasava kogukonna juhiseid

---

## 📄 Kursuse teave

### Litsents
See projekt on litsentsitud MIT-litsentsi alusel – lisateavet leiate failist [LICENSE](../../LICENSE) .

### Seotud Microsofti õppematerjalid

Meie meeskond koostab ka teisi põhjalikke õppekursusi:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j algajatele](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js algajatele](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain algajatele](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / agendid
[![AZD algajatele](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge'i tehisintellekt algajatele](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP algajatele](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tehisintellekti agendid algajatele](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivse tehisintellekti sari
[![Generatiivne tehisintellekt algajatele](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivne tehisintellekt (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivne tehisintellekt (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivne tehisintellekt (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Põhiõpe
[![Masinõpe algajatele](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Andmeteadus algajatele](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tehisintellekt algajatele](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Küberturvalisus algajatele](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Veebiarendus algajatele](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Asjade internet algajatele](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-arendus algajatele](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copiloti sari
[![Copilot tehisintellekti abil paarisprogrammeerimiseks](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copiloti seiklus](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursuse navigeerimine

**🚀 Valmis õppima asuma?**

**Algajad**: Alusta peatükiga [1. peatükk: alused ja kiire algus](#-chapter-1-foundation--quick-start)  
**AI-arendajad**: Hüppa [2. peatükk: tehisintellektikeskne arendus](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Kogenud arendajad**: Alusta peatükiga [3. peatükk: seadistamine ja autentimine](#️-chapter-3-configuration--authentication)

**Järgmised sammud**: [Alusta 1. peatükki – AZD-i põhialused](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->