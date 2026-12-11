# AZD algajatele: struktureeritud õppeteekond

![AZD algajatele](../../translated_images/et/azdbeginners.5527441dd9f74068.webp) 

[![GitHubi jälgijad](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHubi harud](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHubi tärnid](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automaatsed tõlked (Alati ajakohane)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[araabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaaria](../bg/README.md) | [birma (Myanmar)](../my/README.md) | [hiina (lihtsustatud)](../zh-CN/README.md) | [hiina (traditsiooniline, Hongkong)](../zh-HK/README.md) | [hiina (traditsiooniline, Macau)](../zh-MO/README.md) | [hiina (traditsiooniline, Taiwan)](../zh-TW/README.md) | [horvaadi](../hr/README.md) | [tšehhi](../cs/README.md) | [taani](../da/README.md) | [hollandi](../nl/README.md) | [eesti](./README.md) | [soome](../fi/README.md) | [prantsuse](../fr/README.md) | [saksa](../de/README.md) | [kreeka](../el/README.md) | [heebrea](../he/README.md) | [hindi](../hi/README.md) | [ungari](../hu/README.md) | [indoneesia](../id/README.md) | [itaalia](../it/README.md) | [jaapani](../ja/README.md) | [kannada](../kn/README.md) | [khmeeri](../km/README.md) | [korea](../ko/README.md) | [leedu](../lt/README.md) | [malai](../ms/README.md) | [malajalami](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [Nigeeria pidžin](../pcm/README.md) | [norra](../no/README.md) | [pärsia (farsi)](../fa/README.md) | [poola](../pl/README.md) | [portugali (Brasiilia)](../pt-BR/README.md) | [portugali (Portugal)](../pt-PT/README.md) | [pandžabi (gurmukhi)](../pa/README.md) | [rumeenia](../ro/README.md) | [vene](../ru/README.md) | [serbia (kirillitsa)](../sr/README.md) | [slovaki](../sk/README.md) | [sloveeni](../sl/README.md) | [hispaania](../es/README.md) | [suahiili](../sw/README.md) | [rootsi](../sv/README.md) | [tagalogi (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [tai](../th/README.md) | [türgi](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnami](../vi/README.md)

> **Eelista kloonimist kohalikku masinasse?**
>
> See hoidla sisaldab tõlkeid enam kui 50 keelde, mis suurendab märkimisväärselt allalaaditava sisu mahtu. Tõlgeteta kloonimiseks kasuta hõredat väljavõtet:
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
> Nii saad kõik kursuse läbimiseks vajaliku ning allalaadimine on palju kiirem.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Mis on täna azd-s uut

> 📌 **Foundry üldkättesaadavuse värskendus (2026-11-09):** See **`microsoft.foundry` 1.0 komplekt on nüüd üldkättesaadav**, teatati [5. novembril 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kasutage **`azd >= 1.37.0`** ja installige see käsuga `azd ext install microsoft.foundry`. Järgige [hostitud agendi juhendit](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) häälestamiseks, kohalikuks testimiseks ja juurutamiseks. See värskendus põhineb avaldatud juhistel, mitte Azure'is tehtud reaalajas juurutusel; komplekti üldkättesaadavus ei tähenda, et kõik valikulised funktsioonid, laiendused või SDK-d oleksid üldkättesaadavad.

Azure Developer CLI toetab paljusid rakendusetüüpe, sealhulgas veebirakendusi, API-sid ja tehisintellekti agente, kasutades toetatud majutuskeskkondi, malle ja laiendusi.

Mida see sinu jaoks tähendab:

- **Foundry arenduse üldkättesaadav komplekt.** `microsoft.foundry` installib seitse põhilaiendust, sealhulgas agendid, projektid ja Agent Inspectori. Agendi kood ja juurutussätted jäävad kokku faili `azure.yaml`.
- **Testi kohapeal ja seejärel juuruta kood.** Kasuta `azd ai agent init --deploy-mode code`, `azd provision`, ning `azd ai agent run` kohalike päringute ja vastuste uurimiseks. Seejärel kasuta `azd deploy` Foundry kaugjärgu koostamiseks ilma kohalikku konteinerit koostamata.
- **Hinda kvaliteeti eraldi.** Installi **`azure.ai.evaluations`** jaoks `azd ai eval generate`, `init`, ning `run start`; see ei kuulu komplekti. Hoia üle vaadatud andmestikud ja hindamiskriteeriumid koos koodiga. Vanemate projektide puhul järgi [hindamise ja optimeerimise migratsioonijuhendit](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Kasuta konfiguratsiooni CI-s uuesti/CD-s.** Pärast edukat `azd up`seadista konveier käsuga `azd pipeline config`. Installi komplekt käitajas ja säilita loodud autentimis- ning keskkonnasätted.
- **Igapäevase töö sujuvamaks muutmine.** Hiljutised versioonid muutsid `azd init` idempotentseks (ohutuks korduskäivitamiseks), muutsid `azd auth login` aegunud tokenid automaatselt selgeks ning lisasid kasutajasõbraliku `azd tool` esmase käivitamise häälestusviiba.
- **Põhitöövoog pole muutunud.** Ükskõik, kas juurutad ülesannete rakendust, mikroteenust või mitme agendiga tehisintellektilahendust, käsud on samad.

> **Märkus Aspire'i kasutajatele:** Microsoft nimetab toodet nüüd lihtsalt **Aspire'iks** (varem „.NET Aspire”). azd-i Aspire'i tugi pole muutunud – uuendati ainult nime.

Kui oled azd-d varem kasutanud, on tehisintellekti tugi loomulik laiendus, mitte eraldi tööriist ega edasijõudnute õpperada. Kui alustad algusest, õpid ühe töövoo, mis sobib kõigeks.

---

## 🚀 Mis on Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** on arendajasõbralik käsureatööriist, mis muudab rakenduste Azure'i juurutamise lihtsaks. Selle asemel et luua ja ühendada käsitsi kümneid Azure'i ressursse, saad terveid rakendusi juurutada ühe käsuga.

### Maagiline `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Mall sisaldab rakenduse ja taristu konfiguratsiooni. Edukaks juurutamiseks on siiski vaja toetatud teenuseid/mudeleid, piisavat kvooti ja õigusi, õigeid sisendeid ning juurutatud rakenduse kontrollimist. `azd up` ei taga automaatselt malli turvalisust, nõuetele vastavust ega tootmiskõlblikkust.

---

## ❓ Azure Developer CLI ja Azure CLI: mis vahe neil on?

See on kõige levinum algajate küsimus. Lihtne vastus on järgmine:

| Funktsioon | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Eesmärk** | Üksikute Azure'i ressursside haldamine | Tervete rakenduste juurutamine |
| **Lähenemine** | Taristukeskne | Rakendusekeskne |
| **Näide** | `az webapp create --name myapp...` | `azd up` |
| **Õppimiskõver** | Peab tundma Azure'i teenuseid | Piisab oma rakenduse tundmisest |
| **Sobib kõige paremini** | DevOps, taristu | Arendajad, prototüüpimine |

### Lihtne võrdlus

- **Azure CLI** on nagu kõik maja ehitamiseks vajalikud tööriistad – haamrid, saed ja naelad. Nendega saab ehitada mida tahes, kuid selleks pead ehitust tundma.
- **Azure Developer CLI** on nagu töövõtja palkamine – kirjeldad, mida soovid, ja tema korraldab ehitustööd.

### Millal kumbagi kasutada

| Olukord | Kasuta seda |
|----------|----------|
| „Soovin oma veebirakenduse kiiresti juurutada” | `azd up` |
| „Pean looma ainult salvestuskonto” | `az storage account create` |
| „Ehitan terviklikku tehisintellektirakendust” | `azd init --template azure-search-openai-demo` |
| „Pean siluma konkreetset Azure'i ressurssi” | `az resource show` |
| „Soovin juurutada oma konfigureeritud tootmiskeskkonda” | Enne juurutamist vaata üle konfiguratsioon, juurdepääs, kulud ja käitamise kontrollpunktid `azd up --environment production` |

### Need töötavad koos!!

AZD-l ja Azure CLI-l on eraldi autentimine ja konfiguratsioon. Kasuta `azd auth login` AZD jaoks ja `az login` siis, kui konks või diagnostikakäsk vajab selgesõnaliselt Azure CLI-d. Võid kasutada mõlemat:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Leia malle Awesome AZD-ist

Ära alusta nullist! **Awesome AZD** on kogukonna loodud kasutusvalmis mallide kogu:

| Ressurss | Kirjeldus |
|----------|-------------|
| 🔗 [**Awesome AZD galerii**](https://azure.github.io/awesome-azd/) | Sirvi enam kui 200 malli ja juuruta need ühe klõpsuga |
| 🔗 [**Esita mall**](https://github.com/Azure/awesome-azd/issues) | Jaga kogukonnaga enda loodud malli |
| 🔗 [**GitHubi hoidla**](https://github.com/Azure/awesome-azd) | Lisa tärn ja tutvu lähtekoodiga |

### Populaarsed tehisintellektimallid Awesome AZD-ist

Vali üks mall eraldi tühja kataloogi; alltoodud käsud on alternatiivid. Lõpus olev `.` initsialiseerib selle kataloogi.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Alustamine kolme sammuga

Enne alustamist veendu, et su arvuti on valmis juurutatava malli jaoks:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Kui mõni nõutud kontroll ebaõnnestub, lahenda see enne jätkamist.

### 1. samm: installi AZD (2 minutit)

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

### 2. samm: autendi end AZD kasutamiseks

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Kui sa ei tea, millist neist vajad, järgi täielikku häälestusjuhendit jaotises [Installimine ja häälestamine](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. samm: juuruta oma esimene rakendus

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Valmis!** Sinu rakendus on nüüd Azure'is saadaval.

### Puhastamine (Ära unusta!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Kuidas seda kursust kasutada

See kursus on mõeldud **järk-järguliseks õppimiseks** – alusta sealt, kus tunned end mugavalt, ja liigu omas tempos edasi:

| Sinu kogemus | Alusta siit |
|-----------------|------------|
| **Azure on täiesti uus** | [1. peatükk: alused](#-chapter-1-foundation--quick-start) |
| **Tunned Azure'i, aga AZD on uus** | [1. peatükk: alused](#-chapter-1-foundation--quick-start) |
| **Soovid juurutada tehisintellektirakendusi** | [2. peatükk: tehisintellektikeskne arendus](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Soovid praktilist harjutamist** | [🎓 Interaktiivne töötuba](workshop/README.md) – 3–4-tunnine juhendatud labor |
| **Vajad tootmiskeskkonna mustreid** | [8. peatükk: tootmine ja ettevõttekasutus](#-chapter-8-production--enterprise-patterns) |

### Kiire häälestus

1. **Tee sellest hoidlast oma haru**: [![GitHubi harud](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klooni hoidla**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Küsi abi**: [Azure Discordi kogukond](https://discord.com/invite/ByRwuEEgH4)

> **Eelistad kloonida kohalikku masinasse?**

> See hoidla sisaldab üle 50 keele tõlkeid, mis suurendavad allalaaditava sisu mahtu märkimisväärselt. Tõlgeteta kloonimiseks kasuta osalist väljavõtet:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Nii saad kõik kursuse läbimiseks vajaliku, kuid allalaadimine on palju kiirem.


## Kursuse ülevaade

Õpi Azure Developer CLI põhjalikult selgeks (azd) järk-järguliseks õppimiseks loodud peatükkide abil. **Erilist tähelepanu pööratakse AI-rakenduste juurutamisele koos Microsoft Foundry integratsiooniga.**

### Miks on see kursus tänapäeva arendajatele hädavajalik

AI töökoormusi juurutavad arendajad vajavad sageli juhiseid järgmistes valdkondades:
- Keerukad mitmest teenusest koosnevad AI-arhitektuurid
- AI juurutamise head tavad tootmiskeskkonnas  
- Azure AI teenuste integreerimine ja konfigureerimine
- AI töökoormuste kulude optimeerimine
- AI-põhiste juurutamisprobleemide tõrkeotsing

### Õpieesmärgid

Selle struktureeritud kursuse läbimisel oskad:
- **AZD põhialused selgeks saada**: Põhimõisted, paigaldamine ja konfigureerimine
- **AI-rakendusi juurutada**: Kasutada AZD-d Microsoft Foundry teenustega
- **Taristu koodina rakendada**: Hallata Azure’i ressursse Bicepi mallidega
- **Juurutamiste tõrkeid kõrvaldada**: Lahendada levinud probleeme ja siluda vigu
- **Tootmiskeskkonna jaoks optimeerida**: Turvalisus, skaleerimine, seire ja kulude haldamine
- **Mitme agendiga lahendusi luua**: Juurutada keerukaid AI-arhitektuure

## Enne alustamist: kontod, juurdepääs ja eeldused

Enne 1. peatüki alustamist veendu, et järgmised asjad oleksid valmis. Selle juhendi hilisemates paigaldusetappides eeldatakse, et need põhiasjad on juba tehtud.

- **Azure’i tellimus**: Võid kasutada olemasolevat tööalast või isiklikku tellimust või luua [tasuta prooviperioodi](https://aka.ms/azurefreetrial) alustamiseks.
- **Õigus Azure’i ressursse luua**: Enamiku harjutuste jaoks peaks sul olema vähemalt **Contributor-õigus** sihttellimusele või ressursirühmale. Mõnes peatükis eeldatakse ka, et saad luua ressursirühmi ja hallatavaid identiteete ning määrata RBAC-rolle.
- [**GitHubi konto**](https://github.com): sellest on abi hoidla harundamisel, enda muudatuste jälgimisel ja töötoa jaoks GitHub Codespacesi kasutamisel.
- **Mallide käituskeskkonna eeldused**: Mõned mallid vajavad kohalikke tööriistu, näiteks Node.js-i, Pythonit, Javat või Dockerit. Käivita enne alustamist seadistuse valideerija, et puuduvad tööriistad varakult avastada.
- **Põhilised terminali kasutamise oskused**: Sa ei pea olema ekspert, kuid peaksid oskama käivitada selliseid käske nagu `git clone`, `azd auth login`ja `azd up`.

> **Ettevõtte tellimuse kasutamine?**
> Kui sinu Azure’i keskkonda haldab administraator, veendu aegsasti, et sul oleks õigus juurutada ressursse tellimusse või ressursirühma, mida kavatsed kasutada. Kui seda õigust pole, küsi enne alustamist liivakasti tellimust või Contributor-õigust.

> **Azure’iga alles alustad??**
> Alusta enda Azure’i prooviversiooni või kasutuspõhise tellimusega aadressil https://aka.ms/azurefreetrial nii saad harjutused algusest lõpuni läbida, ilma et peaksid ootama rentniku tasemel kinnitusi.

## 🗺️ Kursuse kaart: peatükkide kiire ülevaade

Igal peatükil on oma README, mis sisaldab õpieesmärke, kiirstarte ja harjutusi:

| Peatükk | Teema | Õppetunnid | Kestus | Keerukus |
|---------|-------|---------|----------|------------|
| **[1. peatükk: Alused](docs/chapter-01-foundation/README.md)** | Alustamine | [AZD põhialused](docs/chapter-01-foundation/azd-basics.md) &#124; [Paigaldamine](docs/chapter-01-foundation/installation.md) &#124; [Esimene projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[2. peatükk: AI-arendus](docs/chapter-02-ai-development/README.md)** | AI-põhised rakendused | [Foundry integratsioon](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-agendid](docs/chapter-02-ai-development/agents.md) &#124; [Mudeli juurutamine](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Töötuba](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 tundi | ⭐⭐ |
| **[3. peatükk: Konfigureerimine](docs/chapter-03-configuration/README.md)** | Autentimine ja turvalisus | [Konfigureerimine](docs/chapter-03-configuration/configuration.md) &#124; [Autentimine ja turvalisus](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[4. peatükk: Taristu](docs/chapter-04-infrastructure/README.md)** | Taristu koodina ja juurutamine | [Juurutamisjuhend](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Ettevalmistamine](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 tundi | ⭐⭐⭐ |
| **[5. peatükk: Mitu agenti](docs/chapter-05-multi-agent/README.md)** | AI-agendilahendused | [Jaemüügi stsenaarium](examples/retail-scenario.md) &#124; [Koordineerimismustrid](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 tundi | ⭐⭐⭐⭐ |
| **[6. peatükk: Juurutamiseelne ettevalmistus](docs/chapter-06-pre-deployment/README.md)** | Planeerimine ja valideerimine | [Eelkontrollid](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Võimsuse planeerimine](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU valik](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 tund | ⭐⭐ |
| **[7. peatükk: Tõrkeotsing](docs/chapter-07-troubleshooting/README.md)** | Silumine ja parandamine | [Levinud probleemid](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Silumine](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-ga seotud probleemid](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 tundi | ⭐⭐ |
| **[8. peatükk: Tootmiskeskkond](docs/chapter-08-production/README.md)** | Ettevõttetaseme mustrid | [Tootmiskeskkonna head tavad](docs/chapter-08-production/production-ai-practices.md) | 2–3 tundi | ⭐⭐⭐⭐ |
| **[🎓 Töötuba](workshop/README.md)** | Praktiline labor | [Sissejuhatus](workshop/docs/instructions/0-Introduction.md) &#124; [Valimine](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Valideerimine](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Osadeks lahutamine](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigureerimine](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Kohandamine](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Eemaldamine](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Kokkuvõte](workshop/docs/instructions/7-Wrap-up.md) | 3–4 tundi | ⭐⭐ |

**Kursuse kogukestus:** ~10–14 tundi | **Oskuste areng:** Algajast tootmiskeskkonnaks valmis tegijaks

---

## 📚 Õppepeatükid

*Vali oma kogemuse ja eesmärkide põhjal sobiv õpperada*

### 🚀 1. peatükk: Alused ja kiirstart
**Eeldused**: Azure’i tellimus, käsurea kasutamise põhioskused  
**Kestus**: 30–45 minutit  
**Keerukus**: ⭐

#### Mida õpid
- Azure Developer CLI põhialuste mõistmine
- AZD paigaldamine oma platvormile
- Esimese eduka juurutamise tegemine

#### Õppematerjalid
- **🎯 Alusta siit**: [Mis on Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teooria**: [AZD põhialused](docs/chapter-01-foundation/azd-basics.md) – Põhimõisted ja terminoloogia
- **⚙Seadistamine**: [Paigaldamine ja seadistamine](docs/chapter-01-foundation/installation.md) – Platvormipõhised juhendid
- **🛠Praktiline töö**: [Sinu esimene projekt](docs/chapter-01-foundation/first-project.md) – Samm-sammuline juhend
- **📋 Kiirjuhend**: [Käskude spikker](resources/cheat-sheet.md)

#### Praktilised harjutused
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Peatüki tulemus**: Juurutad AZD abil edukalt Azure’i lihtsa veebirakenduse

**✅ Edu kontrollimine:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Ajahinnang:** 30–45 minutit  
**📈 Oskuste tase pärast peatükki:** Oskad iseseisvalt juurutada lihtsaid rakendusi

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
- **🤖 AI-agendid**: [AI-agentide juhend](docs/chapter-02-ai-development/agents.md) – Juuruta AZD abil nutikaid agente
- **📖 Mustrid**: [AI-mudeli juurutamine](docs/chapter-02-ai-development/ai-model-deployment.md) – Juuruta ja halda AI-mudeleid
- **🛠Töötuba**: [AI-töötoa labor](docs/chapter-02-ai-development/ai-workshop-lab.md) – Valmista oma AI-lahendused AZD-ga kasutamiseks ette
- **🎥 Interaktiivne juhend**: [Töötoa materjalid](workshop/README.md) – MkDocsi abil brauseris õppimine * DevContaineri keskkond
- **📋 Mallid**: [Microsoft Foundry mallid](#featured-microsoft-foundry-templates)
- **📝 Näited**: [AZD juurutamisnäited](examples/README.md)

#### Praktilised harjutused
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Peatüki tulemus**: Juurutad ja konfigureerid RAG-võimalustega AI-põhise vestlusrakenduse

**✅ Edu kontrollimine:**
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

**📊 Ajahinnang:** 1–2 tundi  
**📈 Oskuste tase pärast peatükki:** Oskad juurutada AI-õpperakendusi ja tuvastada täiendavaid tootmiskeskkonna valmiduse nõudeid
**💰 Kuludest teadlik olemine:** Mõistad $80-150/kuu arenduskulusid ja $300-3500/kuu tootmiskulusid

#### 💰 AI juurutamisega seotud kulud

**Arenduskeskkond (Hinnanguliselt $80-150/kuus):**
- Microsoft Foundry mudelid (Kasutuspõhine): $0-50/kuus (olenevalt tokenite kasutusest)
- AI Search (Põhitase): $75/kuus
- Container Apps (Tarbimispõhine): $0-20/kuus
- Salvestusruum (Standardne): $1-5/kuus

**Tootmiskeskkond (Hinnanguliselt $300-3,500+/kuus):**
- Microsoft Foundry mudelid (PTU ühtlase jõudluse tagamiseks): $3,000+/kuus VÕI suure mahu korral kasutuspõhine
- AI Search (Standardtase): $250/kuus
- Container Apps (Spetsiaalne): $50-100/kuus
- Application Insights: $5-50/kuus
- Salvestusruum (Premium): $10-50/kuus

**💡 Kulude optimeerimise näpunäited:**
- Kontrolli mudeli järeldamise hindu ja kontopõhiseid krediite; Azure OpenAI ei sisalda universaalset 50 000 tokeni suurust tasuta kuukvooti
- Käivita käsk `azd down` ressursside kustutamiseks, kui neid enam vaja pole; vaata enne valitud keskkond üle
- Alusta tarbimispõhise arveldusega ja võta PTU kasutusele ainult tootmiskeskkonnas
- Kasuta käsku `azd provision --preview` kavandatava taristu kontrollimiseks ning seejärel hinda tekkivaid ressursse Azure’i hinnakalkulaatoriga
- Lülita sisse automaatne skaleerimine: maksad ainult tegeliku kasutuse eest

**Kulude jälgimine:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 3. peatükk: Konfigureerimine ja autentimine
**Eeldused**: 1. peatükk läbitud  
**Kestus**: 45–60 minutit  
**Keerukus**: ⭐⭐

#### Mida õpid
- Keskkondade konfigureerimine ja haldamine
- Autentimise ja turvalisuse head tavad
- Ressursside nimetamine ja korraldamine

#### Õppematerjalid
- **📖 Konfigureerimine**: [Konfigureerimisjuhend](docs/chapter-03-configuration/configuration.md) – Keskkonna seadistamine
- **🔐 Turvalisus**: [Autentimismustrid ja hallatav identiteet](docs/chapter-03-configuration/authsecurity.md) – Autentimismustrid
- **📝 Näited**: [Andmebaasirakenduse näide](examples/database-app/README.md) – AZD andmebaasinäited

#### Praktilised harjutused
- Mitme keskkonna konfigureerimine (arendus-, testimis- ja tootmiskeskkond)
- Hallatava identiteediga autentimise seadistamine
- Keskkonnapõhiste konfiguratsioonide rakendamine

**💡 Peatüki tulemus**: Haldad mitut keskkonda, kasutades sobivat autentimist ja turvalisust

---

### 🏗️ 4. peatükk: Taristu koodina ja juurutamine
**Eeldused**: Peatükid 1–3 läbitud  
**Kestus**: 1–1,5 tundi  
**Keerukus**: ⭐⭐⭐

#### Mida õpid
- Täiustatud juurutusmustrid
- Taristu koodina Bicepiga
- Ressursside ettevalmistamise strateegiad

#### Õppematerjalid
- **📖 Juurutamine**: [Juurutamisjuhend](docs/chapter-04-infrastructure/deployment-guide.md) – Täielikud töövood
- **🏗Ettevalmistamine**: [Ressursside ettevalmistamine](docs/chapter-04-infrastructure/provisioning.md) – Azure’i ressursside haldamine
- **📝 Näited**: [Container Appi näide](../../examples/container-app) – Konteineritel põhinevad juurutused

#### Praktilised harjutused
- Loo kohandatud Bicepi malle
- Juuruta mitmest teenusest koosnevaid rakendusi
- Rakenda sinine-roheline juurutuse strateegia

**💡 Peatüki tulemus**: Juurutad kohandatud taristumallide abil keerukaid mitmest teenusest koosnevaid rakendusi

---

### 🎯 5. peatükk: Mitme agendiga AI-lahendused (Edasijõudnutele)
**Eeldused**: Peatükid 1–2 läbitud  
**Kestus**: 2–3 tundi  
**Keerukus**: ⭐⭐⭐⭐

#### Mida õpid
- Mitme agendiga arhitektuurimustrid
- Agentide orkestreerimine ja koordineerimine
- Tootmiskeskkonnaks valmis AI-juurutused

#### Õppematerjalid
- **🤖 Esiletõstetud disain**: [Retail Multi-Agent Solution](examples/retail-scenario.md) - Arhitektuurijoonis, mitte terviklik rakendus
- **🛠ARM-mallid**: [ARM Template Package](../../examples/retail-multiagent-arm-template) - Taristu karkass; vaadake üle eeltingimused ja puuduvad rakenduskomponendid
- **📖 Arhitektuur**: [Mitme agendi koordineerimismustrid](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mustrid

#### Praktilised harjutused
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Peatüki tulemus**: Mõista mitme agendi disaini ning teha kindlaks taristu karkassist kaugemale jäävad rakendus-, valideerimis- ja käitustööd

---

### 🔍 6. peatükk: juurutamiseelne valideerimine ja planeerimine
**Eeltingimused**: 4. peatükk läbitud  
**Kestus**: 1 tund  
**Keerukus**: ⭐⭐

#### Mida õpid
- Võimsuse planeerimine ja ressursside valideerimine
- SKU-de valimise strateegiad
- Juurutuseelsed kontrollid ja automatiseerimine

#### Õppematerjalid
- **📊 Planeerimine**: [Võimsuse planeerimine](docs/chapter-06-pre-deployment/capacity-planning.md) - Ressursside valideerimine
- **💰 Valik**: [SKU valimine](docs/chapter-06-pre-deployment/sku-selection.md) - Kulutõhusad valikud
- **✅ Valideerimine**: [Juurutuseelsed kontrollid](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatiseeritud skriptid

#### Praktilised harjutused
- Käivita võimsuse valideerimise skriptid
- Optimeeri SKU valikuid kulude vähendamiseks
- Rakenda automatiseeritud juurutuseelsed kontrollid

**💡 Peatüki tulemus**: Valideeri ja optimeeri juurutused enne nende käivitamist

---

### 🚨 7. peatükk: tõrkeotsing ja silumine
**Eeltingimused**: Vähemalt üks juurutamise peatükk läbitud  
**Kestus**: 1–1,5 tundi  
**Keerukus**: ⭐⭐

#### Mida õpid
- Süstemaatilised silumisviisid
- Levinud probleemid ja lahendused
- Tehisintellektiga seotud tõrkeotsing

#### Õppematerjalid
- **🔧 Levinud probleemid**: [Levinud probleemid](docs/chapter-07-troubleshooting/common-issues.md) - KKK ja lahendused
- **🕵Silumine**: [Silumisjuhend](docs/chapter-07-troubleshooting/debugging.md) - Samm-sammulised strateegiad
- **🤖 Tehisintellekti probleemid**: [Tehisintellektiga seotud tõrkeotsing](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Tehisintellekti teenuste probleemid

#### Praktilised harjutused
- Diagnoosi juurutamise tõrkeid
- Lahenda autentimisprobleeme
- Siluge tehisintellekti teenuste ühenduvust

**💡 Peatüki tulemus**: Diagnoosi ja lahenda iseseisvalt levinud juurutusprobleeme

---

### 🏢 8. peatükk: tootmis- ja ettevõttemustrid
**Eeltingimused**: Peatükid 1–4 läbitud  
**Kestus**: 2–3 tundi  
**Keerukus**: ⭐⭐⭐⭐

#### Mida õpid
- Tootmiskeskkonda juurutamise strateegiad
- Ettevõttetaseme turbepraktikad
- Seire ja kulude optimeerimine

#### Õppematerjalid
- **🏭 Tootmiskeskkond**: [Tehisintellekti parimad tavad tootmiskeskkonnas](docs/chapter-08-production/production-ai-practices.md) - Ettevõttemustrid
- **📝 Näited**: [Mikroteenuste näide](../../examples/microservices) - Keerukad arhitektuurid
- **📊 Seire**: [Application Insightsi integreerimine](docs/chapter-06-pre-deployment/application-insights.md) - Seire

#### Praktilised harjutused
- Rakenda ettevõttetaseme turbepraktikaid
- Seadista kõikehõlmav seire
- Juuruta tootmiskeskkonda nõuetekohase juhtimisega

**💡 Peatüki tulemus**: Juuruta ettevõtte vajadustele vastavaid rakendusi kõigi tootmiskeskkonna võimalustega

---

## 🎓 Töötoa ülevaade: praktiline õpikogemus

> **⚠TÖÖTOA OLEK: aktiivne arendus**  
> Töötoa materjale töötatakse praegu välja ja täiustatakse. Põhimoodulid toimivad, kuid mõned edasijõudnute jaotised on puudulikud. Töötame aktiivselt kogu sisu valmimise nimel. [Jälgi edenemist →](workshop/README.md)

### Interaktiivsed töötoa materjalid
**Põhjalik praktiline õpe brauseripõhiste tööriistade ja juhendatud harjutustega**

Meie töötoa materjalid pakuvad struktureeritud ja interaktiivset õpikogemust, mis täiendab ülaltoodud peatükkide kaupa õppekava. Töötuba sobib nii iseseisvaks õppimiseks kui ka juhendajaga läbiviidavateks tundideks.

#### 🛠️ Töötoa funktsioonid
- **Brauseripõhine liides**: Täielik MkDocsi toel töötuba otsingu-, kopeerimis- ja teemafunktsioonidega
- **GitHub Codespacesi integratsioon**: Ühe klõpsuga arenduskeskkonna seadistamine
- **Struktureeritud õpitee**: 8 juhendatud harjutuste moodulit (Kokku 3–4 tundi)
- **Järk-järguline metoodika**: Sissejuhatus → valimine → valideerimine → lahtivõtmine → konfigureerimine → kohandamine → eemaldamine → kokkuvõte
- **Interaktiivne DevContaineri keskkond**: Eelkonfigureeritud tööriistad ja sõltuvused

#### 📚 Töötoa moodulite struktuur
Töötuba järgib **8 moodulist koosnevat järkjärgulist metoodikat** mis viib sind avastamisest juurutamise meisterlikkuseni:

| Moodul | Teema | Mida teed | Kestus |
|--------|-------|----------------|----------|
| **0. Sissejuhatus** | Töötoa ülevaade | Tutvu õpieesmärkide, eeltingimuste ja töötoa ülesehitusega | 15 min |
| **1. Valimine** | Mallide avastamine | Uuri AZD malle ja vali oma olukorrale sobiv tehisintellekti mall | 20 min |
| **2. Valideerimine** | Juuruta ja kontrolli | Juuruta mall käsuga `azd up` ja kontrolli taristu toimimist | 30 min |
| **3. Lahtivõtmine** | Struktuuri mõistmine | Uuri GitHub Copiloti abil malli arhitektuuri, Bicepi faile ja koodi korraldust | 30 min |
| **4. Konfigureerimine** | azure.yaml põhjalik käsitlus | Valda `azure.yaml` konfiguratsiooni, elutsükli konkse ja keskkonnamuutujaid | 30 min |
| **5. Kohandamine** | Muuda see enda omaks | Luba AI Search, jälgimine ja hindamine ning kohanda lahendus oma olukorra jaoks | 45 min |
| **6. Eemaldamine** | Koristamine | Eemalda ressursid turvaliselt käsuga `azd down --purge` | 15 min |
| **7. Kokkuvõte** | Järgmised sammud | Vaata üle saavutused ja põhimõisted ning jätka oma õpiteekonda | 15 min |

**Töötoa töövoog:**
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
Töötoa läbimise järel osalejad:
- **Juuruta tehisintellekti rakendusi tootmiskeskkonda**: Kasuta AZD-d koos Microsoft Foundry teenustega
- **Valda mitme agendi arhitektuure**: Rakenda koordineeritud tehisintellekti agendilahendusi
- **Rakenda turbe parimaid tavasid**: Seadista autentimine ja juurdepääsu reguleerimine
- **Optimeeri skaleeritavust**: Kavanda kulutõhusaid ja suure jõudlusega juurutusi
- **Tõrkeotsing juurutamisel**: Lahenda levinud probleemid iseseisvalt

#### 📖 Töötoa ressursid
- **🎥 Interaktiivne juhend**: [Töötoa materjalid](workshop/README.md) - Brauseripõhine õpikeskkond
- **📋 Moodulite kaupa juhised**:
  - [0. Sissejuhatus](workshop/docs/instructions/0-Introduction.md) - Töötoa ülevaade ja eesmärgid
  - [1. Valimine](workshop/docs/instructions/1-Select-AI-Template.md) - Leia ja vali tehisintellekti mallid
  - [2. Valideerimine](workshop/docs/instructions/2-Validate-AI-Template.md) - Juuruta ja kontrolli malle
  - [3. Lahtivõtmine](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Uuri malli arhitektuuri
  - [4. Konfigureerimine](workshop/docs/instructions/4-Configure-AI-Template.md) - Valda faili azure.yaml
  - [5. Kohandamine](workshop/docs/instructions/5-Customize-AI-Template.md) - Kohanda lahendus oma olukorra jaoks
  - [6. Eemaldamine](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Kustuta ressursid
  - [7. Kokkuvõte](workshop/docs/instructions/7-Wrap-up.md) - Ülevaade ja järgmised sammud
- **🛠AI-töötoa labor**: [AI Workshop Lab](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tehisintellektile keskenduvad harjutused
- **💡 Kiiralustus**: [Töötoa seadistamise juhend](workshop/README.md#browser-based-guide) - Keskkonna konfigureerimine

**Sobib suurepäraselt**: Ettevõttesisesteks koolitusteks, ülikoolikursusteks, iseseisvaks õppimiseks ja arendajate intensiivkursusteks.

---

## 📖 Süvitsi: AZD võimalused

Lisaks põhialustele pakub AZD võimsaid funktsioone tootmiskeskkonda juurutamiseks:

- **Mallipõhised juurutused** - Kasuta levinud rakendusmustrite jaoks valmis malle
- **Taristu koodina** - Halda Azure'i ressursse Bicepi või Terraformi abil  
- **Integreeritud töövood** - Varusta, juuruta ja jälgi rakendusi sujuvalt
- **Arendajasõbralik** - Optimeeritud arendajate tööviljakuse ja kasutuskogemuse jaoks

### **AZD + Microsoft Foundry: ideaalne tehisintellekti juurutamiseks**

**Miks kasutada tehisintellektilahenduste jaoks AZD-d?** AZD aitab lahendada peamisi probleeme, millega tehisintellekti arendajad kokku puutuvad:

- **Tehisintellektiks valmis mallid** - Eelkonfigureeritud mallid Microsoft Foundry mudelite, Azure AI Servicesi ja masinõppe töökoormuste jaoks
- **Turvalised tehisintellekti juurutused** - Sisseehitatud turbemustrid tehisintellekti teenuste, API-võtmete ja mudeli lõpp-punktide jaoks  
- **Tehisintellekti tootmismustrid** - Parimad tavad skaleeritavate ja kulutõhusate tehisintellektirakenduste juurutamiseks
- **Täielikud tehisintellekti töövood** - Mudeli arendamisest tootmiskeskkonda juurutamiseni koos nõuetekohase seirega
- **Kulude optimeerimine** - Tehisintellekti töökoormuste nutikad ressursside jaotamise ja skaleerimise strateegiad
- **Microsoft Foundry integratsioon** - Sujuv ühendus Microsoft Foundry mudelikataloogi ja lõpp-punktidega

---

## 🎯 Mallide ja näidete kogu

### Esiletõstetud: Microsoft Foundry mallid
**Alusta siit, kui juurutad tehisintellekti rakendusi!**

> **Märkus:** Need mallid demonstreerivad mitmesuguseid tehisintellekti mustreid. Mõned on välised Azure Sample'id, teised kohalikud teostused.

| Mall | Peatükk | Keerukus | Teenused | Tüüp |
|----------|---------|------------|----------|------|
| [**Alusta tehisintellekti vestlusrakendusega**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 2. peatükk | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Väline |
| [**Alusta tehisintellekti agentidega**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2. peatükk | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Väline |
| [**Azure Search + OpenAI demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2. peatükk | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (vaikimisi) + Storage | Väline |
| [**OpenAI vestlusrakenduse kiirjuhend**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2. peatükk | ⭐ | AzureOpenAI + Container Apps + Application Insights | Väline |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5. peatükk | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Väline |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 8. peatükk | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Väline |
| [**Retail Multi-Agent Solution**](examples/retail-scenario.md) | 5. peatükk | ⭐⭐⭐⭐ | Kavandatud arhitektuur ja taristu karkass; rakenduse teostus tuleb teha | **Kohalik arhitektuurijoonis** |

### Esiletõstetud: terviklikud õppestsenaariumid
**Tootmiskeskkonnaks valmis rakendusmallid, mis on seostatud õppepeatükkidega**

| Mall | Õppepeatükk | Keerukus | Peamine õpitulemus |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2. peatükk | ⭐ | Tehisintellekti juurutamise põhimustrid |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2. peatükk | ⭐⭐ | RAG-i teostus Azure AI Searchiga |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2. peatükk | ⭐⭐ | Agentidega vestlus ja näidispõhised hindamistestid |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5. peatükk | ⭐⭐⭐ | Agendiraamistik ja funktsioonide väljakutsumine |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 8. peatükk | ⭐⭐⭐ | Ettevõttetaseme tehisintellekti orkestreerimine |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 5. peatükk | ⭐⭐⭐⭐ | Mitme agendi arhitektuur Customer- ja Inventory-agentidega |

### Näidete tüübi järgi õppimine

> **📌 Kohalikud ja välised näited:**  
> **Kohalikud näited** (selles repos) = Vaata teostuse oleku ja eeltingimuste kohta näite README-faili
> **Välised näited** (Azure Samples) = Klooni lingitud repositooriumidest

#### Kohalikud näited (Kasutusvalmis)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Arhitektuurijoonis koos ARM-i taristukarkassiga
  - Kavandatud Customer- ja Inventory-agentide rollid
  - Seire, hindamine ja rakenduse kood tuleb teostada ja kontrollida
  - Ainuüksi ressursside eraldamine ei loo toimivat jaemüügirakendust

#### Kohalikud näited – konteinerirakendused (Peatükid 2–5)
**Selles repositooriumis toodud põhjalikud konteineripõhise juurutamise näited:**
- [**Container Appsi näited**](examples/container-app/README.md) - Täielik juhend konteineriseeritud juurutuste kohta
  - [Lihtne Flaski API](../../examples/container-app/simple-flask-api) - Põhiline REST API, mis skaleerub nullini
  - [Mikroteenuste arhitektuur](../../examples/container-app/microservices) - Kahe teenusega õppimisnäidis; tootmiskeskkonna jaoks on vaja täiendavat tugevdamist
  - Kiiralustuse, tootmiskeskkonna ja edasijõudnute juurutusmustrid
  - Seire, turbe ja kulude optimeerimise juhised

#### Välised näited – lihtsad rakendused (Peatükid 1–2)
**Alustamiseks klooni need Azure Samplesi repositooriumid:**
- [Lihtne veebirakendus – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Juurutamise põhimustrid
- [Staatiline veebisait – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Staatilise sisu juurutamine
- [Konteinerirakendus – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API juurutamine

#### Välised näited – andmebaasiga integreerimine (Peatükid 3–4)  
- [Andmebaasirakendus – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Andmebaasiga ühendamise mustrid
- [Funktsioonid + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverita andmetöövoog

#### Välised näited – täiustatud mustrid (Peatükid 4–8)
- [Java mikroteenused](https://github.com/Azure-Samples/java-microservices-aca-lab) - Mitme teenusega arhitektuurid
- [Container Apps Jobsi ülesanded](https://github.com/Azure-Samples/container-apps-jobs) - Taustatöötlus  
- [Ettevõtte ML-konveier](https://github.com/Azure/mlops-v2) - MLOpsi viitemustrid; ei ole kohe kasutusvalmis AZD mall

### Väliste mallide kogud
- [**Ametlik AZD mallide galerii**](https://azure.github.io/awesome-azd/) - Valik ametlikest ja kogukonna mallidest
- [**Azure Developer CLI mallid**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn mallide dokumentatsioon
- [**Näidete kataloog**](examples/README.md) - Kohalikud õppenäited üksikasjalike selgitustega

---

## 📚 Õppematerjalid ja viited

### Kiirviited
- [**Käskude spikker**](resources/cheat-sheet.md) - Olulised azd-käsud peatükkide kaupa
- [**Sõnastik**](resources/glossary.md) - Azure’i ja azd terminoloogia  
- [**KKK**](resources/faq.md) - Levinud küsimused õppepeatükkide kaupa
- [**Õppejuhend**](resources/study-guide.md) - Põhjalikud harjutused

### Praktilised töötoad
- [**AI-töötoa labor**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Muuda oma AI-lahendused AZD abil juurutatavaks (2–3 tundi)
- [**Interaktiivne töötuba**](workshop/README.md) - 8 mooduliga juhendatud harjutused MkDocsi ja GitHub Codespacesiga
  - Järgib voogu: sissejuhatus → valik → valideerimine → lahtivõtmine → konfigureerimine → kohandamine → eemaldamine → kokkuvõte

### Välised õppematerjalid
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure’i arhitektuurikeskus](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure’i hinnakalkulaator](https://azure.microsoft.com/pricing/calculator/)
- [Azure’i teenuste olek](https://status.azure.com/)

### AI-agendi oskused sinu redaktoris
- [**Microsoft Azure’i oskused saidil skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 avatud agendioskust Azure AI, Foundry, juurutamise, diagnostika, kulude optimeerimise ja muu jaoks. Paigalda need GitHub Copiloti, Cursori, Claude Code’i või mis tahes toetatud agendi jaoks:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Kiirjuhend tõrkeotsinguks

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
<summary><strong>❌ „azd up” nurjub poole peal</strong></summary>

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
<summary><strong>❌ „Autentimine nurjus” või „Pääsuluba on aegunud”</strong></summary>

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
- AI-rakendused: 15–25 minutit (OpenAI ettevalmistamine on aeglane)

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

### 📚 Põhjalikud tõrkeotsingu materjalid

- **Levinud probleemide juhend:** [Üksikasjalikud lahendused](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-spetsiifilised probleemid:** [AI tõrkeotsing](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Silumisjuhend:** [Samm-sammuline silumine](docs/chapter-07-troubleshooting/debugging.md)
- **Abi saamine:** [Azure’i Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursuse läbimine ja sertifikaat

### Edusammude jälgimine
Jälgi oma õppimise edenemist igas peatükis:

- [ ] **Peatükk 1**: Alused ja kiirstart ✅
- [ ] **Peatükk 2**: AI-keskne arendus ✅  
- [ ] **Peatükk 3**: Konfigureerimine ja autentimine ✅
- [ ] **Peatükk 4**: Taristu koodina ja juurutamine ✅
- [ ] **Peatükk 5**: Mitme agendiga AI-lahendused ✅
- [ ] **Peatükk 6**: Juurutamiseelne valideerimine ja planeerimine ✅
- [ ] **Peatükk 7**: Tõrkeotsing ja silumine ✅
- [ ] **Peatükk 8**: Tootmiskeskkonna ja ettevõtete mustrid ✅

### Õpitu kontrollimine
Pärast iga peatüki läbimist kontrolli oma teadmisi järgmiselt:
1. **Praktiline harjutus**: Tee läbi peatüki praktiline juurutus
2. **Teadmiste kontroll**: Vaata üle oma peatüki KKK-osa
3. **Kogukonna arutelu**: Jaga oma kogemust Azure’i Discordis
4. **Järgmine peatükk**: Liigu järgmisele keerukustasemele

### Kursuse läbimise eelised
Kõigi peatükkide läbimisel oled:
- **Tootmiskogemus**: Juurutanud Azure’i päris AI-rakendusi
- **Kutsetöö oskused**: Omandanud ettevõttekasutuseks valmis juurutusoskused  
- **Kogukonna tunnustus**: Azure’i arendajate kogukonna aktiivne liige
- **Karjääri edendamine**: Nõutud AZD- ja AI-juurutamise oskused

---

## 🤝 Kogukond ja tugi

### Abi ja tugi
- **Tehnilised probleemid**: [Teata vigadest ja esita funktsioonisoove](https://github.com/microsoft/azd-for-beginners/issues)
- **Õppimisega seotud küsimused**: [Microsoft Azure’i Discordi kogukond](https://discord.gg/microsoft-azure) ja [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-spetsiifiline abi**: Liitu kanaliga [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentatsioon**: [Azure Developer CLI ametlik dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discordi kogukonna mõtted

**Kogukonna arutatud teemad:**
- Mitme teenuse juurutused, mandaadihaldus ja tootmiskeskkonna valmidus
- AI-spetsiifilised mallid, tõrkeotsingujuhendid ja parimad tavad

**Liitu meie kogukonnaga, et:**
- Jagada oma AZD + AI kogemusi ja saada abi
- Saada varakult ligipääs uutele AI-mallide eelvaadetele
- Aidata kaasa AI juurutamise parimate tavade kujundamisele
- Mõjutada tulevaste AI + AZD funktsioonide arendamist

### Kursusele kaasaaitamine
Ootame kaastöid! Palun tutvu meie [kaastööde juhendiga](CONTRIBUTING.md) üksikasjade saamiseks järgmise kohta:
- **Sisu täiustamine**: Täienda olemasolevaid peatükke ja näiteid
- **Uued näited**: Lisa päriselulisi kasutusjuhtumeid ja malle  
- **Tõlkimine**: Aita säilitada mitmekeelset tuge
- **Veateated**: Paranda täpsust ja selgust
- **Kogukonna põhimõtted**: Järgi meie kaasava kogukonna juhiseid

---

## 📄 Kursuse teave

### Litsents
See projekt on litsentsitud MIT-litsentsi alusel – lisateavet leiad failist [LICENSE](../../LICENSE) .

### Seotud Microsofti õppematerjalid

Meie meeskond koostab ka teisi põhjalikke õppematerjale:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j algajatele](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js algajatele](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain algajatele](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agendid
[![AZD algajatele](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI algajatele](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP algajatele](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agendid algajatele](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivse AI sari
[![Generatiivne AI algajatele](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivne AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivne AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivne AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Põhiõpe
[![Masinõpe algajatele](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Andmeteadus algajatele](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI algajatele](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Küberturvalisus algajatele](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Veebiarendus algajatele](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Asjade internet algajatele](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-arendus algajatele](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copiloti sari
[![Copilot tehisintellektiga paarisprogrammeerimiseks](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copiloti seiklus](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursuse navigeerimine

**🚀 Kas oled valmis õppima asuma?**

**Algajad**: Alusta siit: [Peatükk 1: Alused ja kiirstart](#-chapter-1-foundation--quick-start)  
**AI-arendajad**: Hüppa peatükki [Peatükk 2: AI-keskne arendus](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Kogenud arendajad**: Alusta siit: [Peatükk 3: Konfigureerimine ja autentimine](#️-chapter-3-configuration--authentication)

**Järgmised sammud**: [Alusta 1. peatükiga – AZD alused](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->