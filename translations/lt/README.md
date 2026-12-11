# AZD pradedantiesiems: struktūruota mokymosi kelionė

![AZD pradedantiesiems](../../translated_images/lt/azdbeginners.5527441dd9f74068.webp) 

[![GitHub stebėtojai](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub šakos](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub žvaigždutės](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatiniai vertimai (visada atnaujinami)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabų](../ar/README.md) | [Bengalų](../bn/README.md) | [Bulgarų](../bg/README.md) | [Birmiečių (Mianmaro)](../my/README.md) | [Kinų (supaprastinta)](../zh-CN/README.md) | [Kinų (tradicinė, Honkongas)](../zh-HK/README.md) | [Kinų (tradicinė, Makao)](../zh-MO/README.md) | [Kinų (tradicinė, Taivanas)](../zh-TW/README.md) | [Kroatų](../hr/README.md) | [Čekų](../cs/README.md) | [Danų](../da/README.md) | [Olandų](../nl/README.md) | [Estų](../et/README.md) | [Suomių](../fi/README.md) | [Prancūzų](../fr/README.md) | [Vokiečių](../de/README.md) | [Graikų](../el/README.md) | [Hebrajų](../he/README.md) | [Hindi](../hi/README.md) | [Vengrų](../hu/README.md) | [Indoneziečių](../id/README.md) | [Italų](../it/README.md) | [Japonų](../ja/README.md) | [Kanadų](../kn/README.md) | [Khmerų](../km/README.md) | [Korėjiečių](../ko/README.md) | [Lietuvių](./README.md) | [Malajų](../ms/README.md) | [Malajalių](../ml/README.md) | [Maratų](../mr/README.md) | [Nepalų](../ne/README.md) | [Nigerijos pidžinų](../pcm/README.md) | [Norvegų](../no/README.md) | [Persų (farsi)](../fa/README.md) | [Lenkų](../pl/README.md) | [Portugalų (Brazilija)](../pt-BR/README.md) | [Portugalų (Portugalija)](../pt-PT/README.md) | [Pandžabų (gurmukhi)](../pa/README.md) | [Rumunų](../ro/README.md) | [Rusų](../ru/README.md) | [Serbų (kirilica)](../sr/README.md) | [Slovakų](../sk/README.md) | [Slovėnų](../sl/README.md) | [Ispanų](../es/README.md) | [Suahilių](../sw/README.md) | [Švedų](../sv/README.md) | [Tagalų (filipiniečių)](../tl/README.md) | [Tamilų](../ta/README.md) | [Telugų](../te/README.md) | [Tajų](../th/README.md) | [Turkų](../tr/README.md) | [Ukrainiečių](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamiečių](../vi/README.md)

> **Norite klonuoti vietoje?**
>
> Šioje saugykloje yra daugiau nei 50 kalbų vertimų, kurie gerokai padidina atsisiuntimo dydį. Jei norite klonuoti be vertimų, naudokite dalinį išsiregistravimą:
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
> Taip gausite viską, ko reikia kursui baigti, o atsisiuntimas bus gerokai greitesnis.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Kas šiandien naujo azd

> 📌 **Foundry GA naujinys (2026-11-09):** **`microsoft.foundry` 1.0 paketas dabar yra visuotinai prieinamas** – apie tai paskelbta [2026 m. lapkričio 5 d.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Naudokite **`azd >= 1.37.0`** ir įdiekite jį su `azd ext install microsoft.foundry`. Peržiūrėkite [hosted-agent instrukciją](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga), kurioje aprašoma sąranka, vietinis testavimas ir diegimas. Šis naujinys paremtas paskelbtomis rekomendacijomis, o ne tiesioginiu „Azure“ diegimu; paketo GA statusas nereiškia, kad visos pasirenkamos funkcijos, plėtiniai ar SDK tapo visuotinai prieinami.

„Azure Developer CLI“ palaiko daugelį programų tipų, įskaitant žiniatinklio programas, API ir DI agentus, naudodamas palaikomas prieglobos aplinkas, šablonus ir plėtinius.

Štai ką tai reiškia jums:

- **GA paketas, skirtas „Foundry“ kūrimui.** `microsoft.foundry` įdiegia septynis pagrindinius plėtinius, įskaitant agentus, projektus ir „Agent Inspector“. Agento kodas ir diegimo parametrai lieka kartu faile `azure.yaml`.
- **Pirmiausia išbandykite vietoje, tada įdiekite savo kodą.** Naudokite `azd ai agent init --deploy-mode code`, `azd provision` ir `azd ai agent run`, kad patikrintumėte vietines užklausas ir atsakymus. Tada naudokite `azd deploy` nuotoliniam komponavimui „Foundry“ aplinkoje, nekurdami konteinerio vietoje.
- **Kokybę vertinkite atskirai.** Įdiekite **`azure.ai.evaluations`**, skirtą `azd ai eval generate`, `init` ir `run start`; jis neįtrauktas į paketą. Peržiūrėtus duomenų rinkinius ir vertinimo kriterijus laikykite kartu su savo kodu. Senesniuose projektuose vadovaukitės [vertinimo ir optimizavimo perkėlimo vadovu](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Pakartotinai naudokite konfigūraciją CI/CD procesuose.** Sėkmingai įvykdę `azd up`, sukonfigūruokite konvejerį naudodami `azd pipeline config`. Įdiekite paketą vykdymo aplinkoje ir išsaugokite sugeneruotus autentifikavimo bei aplinkos parametrus.
- **Sklandesni kasdieniai pagrindiniai veiksmai.** Naujausiose versijose `azd init` tapo idempotentine (saugu vykdyti pakartotinai), `azd auth login` automatiškai išvalo nebegaliojančius prieigos raktus, o `azd tool` pirmą kartą paleidus pateikiamas patogus sąrankos raginimas.
- **Pagrindinė darbo eiga nepasikeitė.** Nesvarbu, ar diegiate užduočių programą, mikropaslaugą, ar kelių agentų DI sprendimą – komandos tos pačios.

> **Pastaba „Aspire“ naudotojams:** „Microsoft“ dabar produktą vadina tiesiog **„Aspire“** (anksčiau – „.NET Aspire“). azd palaikymas „Aspire“ nepasikeitė – atnaujintas tik pavadinimas.

Jei anksčiau naudojote azd, DI palaikymas yra natūralus plėtinys, o ne atskiras įrankis ar pažangių temų kursas. Jei pradedate nuo pradžių, išmoksite vieną darbo eigą, tinkamą viskam.

---

## 🚀 Kas yra „Azure Developer CLI“ (azd)?

**„Azure Developer CLI“ (azd)** – tai kūrėjams pritaikytas komandinės eilutės įrankis, supaprastinantis programų diegimą į „Azure“. Užuot rankiniu būdu kūrę ir susieję dešimtis „Azure“ išteklių, galite įdiegti visas programas viena komanda.

### `azd up` magija

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Šablone pateikiama programos ir infrastruktūros konfigūracija. Kad diegimas būtų sėkmingas, vis tiek reikia palaikomų paslaugų / modelių, pakankamos kvotos ir reikiamų teisių, teisingų įvesties duomenų bei įdiegtos programos patikros. `azd up` automatiškai negarantuoja, kad šablonas yra saugus, atitinka reikalavimus ar paruoštas naudoti gamybinėje aplinkoje.

---

## ❓ „Azure Developer CLI“ ir „Azure CLI“: kuo jie skiriasi?

Tai dažniausias pradedančiųjų klausimas. Štai paprastas atsakymas:

| Funkcija | **„Azure CLI“ (`az`)** | **„Azure Developer CLI“ (`azd`)** |
|---------|---------------------|--------------------------------|
| **Paskirtis** | Atskirų „Azure“ išteklių valdymas | Visų programų diegimas |
| **Požiūris** | Dėmesys infrastruktūrai | Dėmesys programai |
| **Pavyzdys** | `az webapp create --name myapp...` | `azd up` |
| **Mokymosi kreivė** | Reikia išmanyti „Azure“ paslaugas | Pakanka išmanyti savo programą |
| **Geriausiai tinka** | „DevOps“, infrastruktūrai | Kūrėjams, prototipų kūrimui |

### Paprastas palyginimas

- **„Azure CLI“** – tarsi turėti visus namo statybai reikalingus įrankius: plaktukus, pjūklus ir vinis. Galite pastatyti bet ką, bet turite išmanyti statybas.
- **„Azure Developer CLI“** – tarsi samdyti rangovą: pasakote, ko norite, o jis pasirūpina statybomis.

### Kada kurį naudoti

| Scenarijus | Naudokite |
|----------|----------|
| „Noriu greitai įdiegti savo žiniatinklio programą“ | `azd up` |
| „Man reikia sukurti tik saugyklos paskyrą“ | `az storage account create` |
| „Kuriu visą DI programą“ | `azd init --template azure-search-openai-demo` |
| „Man reikia diagnozuoti konkretaus „Azure“ ištekliaus problemas“ | `az resource show` |
| „Noriu įdiegti į sukonfigūruotą gamybinę aplinką“ | Prieš vykdydami `azd up --environment production`, peržiūrėkite konfigūraciją, prieigą, išlaidas ir veikimo kontrolės priemones |

### Jie veikia kartu!

AZD ir „Azure CLI“ naudoja atskirus autentifikavimo duomenis ir konfigūraciją. AZD naudokite `azd auth login`, o `az login` – kai kabliui arba diagnostikos komandai aiškiai reikia „Azure CLI“. Galite naudoti abu:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Raskite šablonų „Awesome AZD“

Nepradėkite nuo nulio! **„Awesome AZD“** – tai bendruomenės paruoštų diegti šablonų rinkinys:

| Išteklius | Aprašas |
|----------|-------------|
| 🔗 [**„Awesome AZD“ galerija**](https://azure.github.io/awesome-azd/) | Peržiūrėkite daugiau nei 200 šablonų ir įdiekite vienu spustelėjimu |
| 🔗 [**Pateikite šabloną**](https://github.com/Azure/awesome-azd/issues) | Pasidalykite savo šablonu su bendruomene |
| 🔗 [**„GitHub“ saugykla**](https://github.com/Azure/awesome-azd) | Pažymėkite žvaigždute ir peržiūrėkite šaltinio kodą |

### Populiarūs DI šablonai iš „Awesome AZD“

Pasirinkite vieną šabloną ir naudokite jam atskirą tuščią katalogą; toliau pateiktos komandos yra alternatyvos. Pabaigoje esanti `.` inicijuoja tą katalogą.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Pradėkite nuo 3 žingsnių

Prieš pradėdami įsitikinkite, kad jūsų kompiuteris paruoštas diegti norimą šabloną:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jei bet kuris būtinas patikrinimas nepavyksta, pirmiausia išspręskite problemą, o tada tęskite greitąją pradžią.

### 1 žingsnis: įdiekite AZD (2 minutės)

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

### 2 žingsnis: autentifikuokitės AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Jei nežinote, kurio jums reikia, vadovaukitės visais sąrankos nurodymais skiltyje [Diegimas ir sąranka](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3 žingsnis: įdiekite pirmąją programą

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Štai ir viskas!** Jūsų programa dabar veikia „Azure“.

### Išvalykite išteklius (nepamirškite!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Kaip naudotis šiuo kursu

Šis kursas skirtas **laipsniškam mokymuisi** – pradėkite nuo jums patogios vietos ir pamažu gilinkite žinias:

| Jūsų patirtis | Pradėkite čia |
|-----------------|------------|
| **Visiškai naujokas „Azure“** | [1 skyrius: pagrindai](#-chapter-1-foundation--quick-start) |
| **Išmanote „Azure“, bet AZD dar nepažįstate** | [1 skyrius: pagrindai](#-chapter-1-foundation--quick-start) |
| **Norite diegti DI programas** | [2 skyrius: DI pirmiausia paremtas kūrimas](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Norite praktinių užsiėmimų** | [🎓 Interaktyvios dirbtuvės](workshop/README.md) – 3–4 valandų praktinis laboratorinis darbas su instrukcijomis |
| **Reikia gamybinės aplinkos šablonų** | [8 skyrius: gamybinė aplinka ir įmonės](#-chapter-8-production--enterprise-patterns) |

### Greitoji sąranka

1. **Sukurkite šios saugyklos šaką**: [![GitHub šakos](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonuokite ją**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Gaukite pagalbos**: [„Azure Discord“ bendruomenė](https://discord.com/invite/ByRwuEEgH4)

> **Norite klonuoti vietoje?**

> Šioje saugykloje yra daugiau nei 50 kalbų vertimų, todėl atsisiuntimo dydis gerokai padidėja. Norėdami klonuoti be vertimų, naudokite ribotąjį išsiregistravimą:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Taip gausite viską, ko reikia kursui užbaigti, ir atsisiuntimas bus gerokai greitesnis.


## Kurso apžvalga

Įvaldykite Azure Developer CLI (azd) mokydamiesi nuoseklių skyrių, sudarytų laipsniškam mokymuisi. **Ypatingas dėmesys skiriamas DI programų diegimui integruojant Microsoft Foundry.**

### Kodėl šis kursas būtinas šiuolaikiniams kūrėjams

DI darbo krūvius diegiantiems kūrėjams dažnai reikia pagalbos šiais klausimais:
- Sudėtingos kelių paslaugų DI architektūros
- Geriausia DI diegimo gamybinėje aplinkoje praktika  
- Azure DI paslaugų integravimas ir konfigūravimas
- DI darbo krūvių išlaidų optimizavimas
- Su DI susijusių diegimo problemų šalinimas

### Mokymosi tikslai

Baigę šį nuoseklų kursą, galėsite:
- **Įvaldyti AZD pagrindus**: pagrindines sąvokas, diegimą ir konfigūravimą
- **Diegti DI programas**: naudoti AZD su Microsoft Foundry paslaugomis
- **Įgyvendinti infrastruktūrą kaip kodą**: valdyti Azure išteklius naudojant Bicep šablonus
- **Šalinti diegimo triktis**: spręsti dažnai pasitaikančias problemas ir derinti klaidas
- **Optimizuoti darbą gamybinėje aplinkoje**: rūpintis sauga, mastelio keitimu, stebėsena ir išlaidų valdymu
- **Kurti kelių agentų sprendimus**: diegti sudėtingas DI architektūras

## Prieš pradedant: paskyros, prieiga ir prielaidos

Prieš pradėdami 1 skyrių įsitikinkite, kad turite toliau nurodytus dalykus. Vėliau šiame vadove pateiktuose diegimo veiksmuose daroma prielaida, kad šie pagrindiniai dalykai jau paruošti.

- **Azure prenumerata**: galite naudoti esamą darbo ar asmeninę paskyrą arba pradėti nuo [nemokamos bandomosios versijos](https://aka.ms/azurefreetrial).
- **Leidimas kurti Azure išteklius**: daugumai pratimų tikslinėje prenumeratoje arba išteklių grupėje reikės bent **Contributor** prieigos. Kai kuriuose skyriuose taip pat daroma prielaida, kad galite kurti išteklių grupes, valdomas tapatybes ir RBAC priskyrimus.
- [**GitHub paskyra**](https://github.com): ji pravers kuriant saugyklos šaką, sekant savo pakeitimus ir naudojant GitHub Codespaces praktinėse dirbtuvėse.
- **Šablonų vykdymo aplinkos būtinosios sąlygos**: kai kuriems šablonams reikia vietinių įrankių, pavyzdžiui, Node.js, Python, Java ar Docker. Prieš pradėdami paleiskite sąrankos tikrintuvą, kad iš anksto pastebėtumėte trūkstamus įrankius.
- **Pagrindiniai darbo terminalu įgūdžiai**: nebūtina būti ekspertu, tačiau turėtumėte mokėti vykdyti tokias komandas kaip `git clone`, `azd auth login` ir `azd up`.

> **Dirbate įmonės prenumeratoje?**
> Jei Azure aplinką administruoja administratorius, iš anksto įsitikinkite, kad galite diegti išteklius prenumeratoje arba išteklių grupėje, kurią ketinate naudoti. Jei negalite, prieš pradėdami paprašykite bandomosios prenumeratos arba Contributor prieigos.

> **Dar nesate naudoję Azure?**
> Pradėkite nuo asmeninės Azure bandomosios versijos arba mokėjimo pagal naudojimą prenumeratos adresu https://aka.ms/azurefreetrial, kad galėtumėte atlikti visus pratimus nuo pradžios iki galo nelaukdami nuomotojo lygmens patvirtinimų.

## 🗺️ Kurso žemėlapis: greita navigacija pagal skyrius

Kiekvienas skyrius turi atskirą README failą su mokymosi tikslais, greitos pradžios instrukcijomis ir pratimais:

| Skyrius | Tema | Pamokos | Trukmė | Sudėtingumas |
|---------|-------|---------|----------|------------|
| **[1 sk.: pagrindai](docs/chapter-01-foundation/README.md)** | Pradžia | [AZD pagrindai](docs/chapter-01-foundation/azd-basics.md) &#124; [Diegimas](docs/chapter-01-foundation/installation.md) &#124; [Pirmasis projektas](docs/chapter-01-foundation/first-project.md) | 30-45 min | ⭐ |
| **[2 sk.: DI kūrimas](docs/chapter-02-ai-development/README.md)** | Programos, kurių pagrindas – DI | [Foundry integravimas](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [DI agentai](docs/chapter-02-ai-development/agents.md) &#124; [Modelių diegimas](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Praktinės dirbtuvės](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 val. | ⭐⭐ |
| **[3 sk.: konfigūravimas](docs/chapter-03-configuration/README.md)** | Autentifikavimas ir sauga | [Konfigūravimas](docs/chapter-03-configuration/configuration.md) &#124; [Autentifikavimas ir sauga](docs/chapter-03-configuration/authsecurity.md) | 45-60 min | ⭐⭐ |
| **[4 sk.: infrastruktūra](docs/chapter-04-infrastructure/README.md)** | IaC ir diegimas | [Diegimo vadovas](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Aprūpinimas](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 val. | ⭐⭐⭐ |
| **[5 sk.: keli agentai](docs/chapter-05-multi-agent/README.md)** | DI agentų sprendimai | [Mažmeninės prekybos scenarijus](examples/retail-scenario.md) &#124; [Koordinavimo šablonai](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 val. | ⭐⭐⭐⭐ |
| **[6 sk.: prieš diegimą](docs/chapter-06-pre-deployment/README.md)** | Planavimas ir tikrinimas | [Parengties patikros](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Pajėgumo planavimas](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU pasirinkimas](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 val. | ⭐⭐ |
| **[7 sk.: trikčių šalinimas](docs/chapter-07-troubleshooting/README.md)** | Derinimas ir taisymas | [Dažnos problemos](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Derinimas](docs/chapter-07-troubleshooting/debugging.md) &#124; [DI problemos](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 val. | ⭐⭐ |
| **[8 sk.: gamybinė aplinka](docs/chapter-08-production/README.md)** | Įmonių šablonai | [Darbo gamybinėje aplinkoje praktika](docs/chapter-08-production/production-ai-practices.md) | 2-3 val. | ⭐⭐⭐⭐ |
| **[🎓 Praktinės dirbtuvės](workshop/README.md)** | Praktinis darbas | [Įvadas](workshop/docs/instructions/0-Introduction.md) &#124; [Pasirinkimas](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Patikrinimas](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Išskaidymas](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigūravimas](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Tinkinimas](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Išteklių šalinimas](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Apibendrinimas](workshop/docs/instructions/7-Wrap-up.md) | 3-4 val. | ⭐⭐ |

**Bendra kurso trukmė:** ~10-14 val. | **Įgūdžių lygio pažanga:** nuo pradedančiojo iki pasirengusio dirbti gamybinėje aplinkoje

---

## 📚 Mokymosi skyriai

*Pasirinkite mokymosi kelią pagal savo patirtį ir tikslus*

### 🚀 1 skyrius: pagrindai ir greita pradžia
**Būtinosios sąlygos**: Azure prenumerata, pagrindinės darbo komandų eilute žinios  
**Trukmė**: 30-45 minutės  
**Sudėtingumas**: ⭐

#### Ką išmoksite
- Suprasti Azure Developer CLI pagrindus
- Įdiegti AZD savo platformoje
- Sėkmingai atlikti pirmąjį diegimą

#### Mokymosi ištekliai
- **🎯 Pradėkite čia**: [Kas yra Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorija**: [AZD pagrindai](docs/chapter-01-foundation/azd-basics.md) - pagrindinės sąvokos ir terminija
- **⚙️ Sąranka**: [Diegimas ir sąranka](docs/chapter-01-foundation/installation.md) - konkrečioms platformoms skirti vadovai
- **🛠️ Praktinė veikla**: [Pirmasis projektas](docs/chapter-01-foundation/first-project.md) - nuosekli pamoka
- **📋 Trumpa atmintinė**: [Komandų atmintinė](resources/cheat-sheet.md)

#### Praktiniai pratimai
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Skyriaus rezultatas**: sėkmingai įdiegti paprastą žiniatinklio programą Azure naudojant AZD

**✅ Sėkmės patikrinimas:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Laiko sąnaudos:** 30-45 minutės  
**📈 Įgūdžių lygis baigus:** galite savarankiškai diegti pagrindines programas

---

### 🤖 2 skyrius: DI pirmiausia grindžiamas kūrimas (rekomenduojama DI kūrėjams)
**Būtinosios sąlygos**: baigtas 1 skyrius  
**Trukmė**: 1-2 valandos  
**Sudėtingumas**: ⭐⭐

#### Ką išmoksite
- Integruoti Microsoft Foundry su AZD
- Diegti DI pagrįstas programas
- Suprasti DI paslaugų konfigūracijas

#### Mokymosi ištekliai
- **🎯 Pradėkite čia**: [Microsoft Foundry integravimas](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 DI agentai**: [DI agentų vadovas](docs/chapter-02-ai-development/agents.md) - diekite išmaniuosius agentus naudodami AZD
- **📖 Šablonai**: [DI modelių diegimas](docs/chapter-02-ai-development/ai-model-deployment.md) - diekite ir valdykite DI modelius
- **🛠️ Praktinės dirbtuvės**: [DI praktinė laboratorija](docs/chapter-02-ai-development/ai-workshop-lab.md) - paruoškite DI sprendimus naudoti su AZD
- **🎥 Interaktyvus vadovas**: [Praktinių dirbtuvių medžiaga](workshop/README.md) - mokymasis naršyklėje su MkDocs * „DevContainer“ aplinka
- **📋 Šablonai**: [Microsoft Foundry šablonai](#featured-microsoft-foundry-templates)
- **📝 Pavyzdžiai**: [AZD diegimo pavyzdžiai](examples/README.md)

#### Praktiniai pratimai
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Skyriaus rezultatas**: įdiegti ir sukonfigūruoti DI pagrįstą pokalbių programą su RAG galimybėmis

**✅ Sėkmės patikrinimas:**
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

**📊 Laiko sąnaudos:** 1-2 valandos  
**📈 Įgūdžių lygis baigus:** galite diegti DI mokymosi programas ir nustatyti papildomus reikalavimus, kad jos būtų paruoštos naudoti gamybinėje aplinkoje
**💰 Išlaidų supratimas:** supraskite, kad kūrimo aplinkos išlaidos siekia $80-150 per mėnesį, o gamybinės aplinkos – $300-3500 per mėnesį

#### 💰 DI diegimo išlaidų aspektai

**Kūrimo aplinka (numatomos išlaidos: $80-150 per mėnesį):**
- Microsoft Foundry modeliai (mokėjimas pagal naudojimą): $0-50 per mėnesį (priklauso nuo žetonų naudojimo)
- AI Search (Basic lygmuo): $75 per mėnesį
- Container Apps (naudojimu pagrįstas): $0-20 per mėnesį
- Saugykla (Standard): $1-5 per mėnesį

**Gamybinė aplinka (numatomos išlaidos: $300-3,500+ per mėnesį):**
- Microsoft Foundry modeliai (PTU pastoviam našumui): $3,000+ per mėnesį ARBA mokėjimas pagal naudojimą, kai naudojimo apimtis didelė
- AI Search (Standard lygmuo): $250 per mėnesį
- Container Apps (dedikuotas): $50-100 per mėnesį
- Application Insights: $5-50 per mėnesį
- Saugykla (Premium): $10-50 per mėnesį

**💡 Išlaidų optimizavimo patarimai:**
- Patikrinkite modelių išvadų kainodarą ir konkrečiai paskyrai taikomus kreditus; Azure OpenAI netaiko universalaus 50,000 žetonų mėnesinio nemokamo limito
- Kai išteklių nebereikia, paleiskite `azd down`, prieš tai peržiūrėję pasirinktą aplinką
- Pradėkite nuo naudojimu pagrįsto atsiskaitymo, o prie PTU pereikite tik gamybinėje aplinkoje
- Naudokite `azd provision --preview` norėdami peržiūrėti suplanuotą infrastruktūrą, tada apskaičiuokite gautų išteklių kainą naudodami Azure kainų skaičiuoklę
- Įjunkite automatinį mastelio keitimą: mokėkite tik už faktinį naudojimą

**Išlaidų stebėsena:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 3 skyrius: konfigūravimas ir autentifikavimas
**Būtinosios sąlygos**: baigtas 1 skyrius  
**Trukmė**: 45-60 minučių  
**Sudėtingumas**: ⭐⭐

#### Ką išmoksite
- Konfigūruoti ir valdyti aplinkas
- Taikyti geriausią autentifikavimo ir saugos praktiką
- Nustatyti išteklių pavadinimus ir juos tvarkyti

#### Mokymosi ištekliai
- **📖 Konfigūravimas**: [Konfigūravimo vadovas](docs/chapter-03-configuration/configuration.md) - aplinkos sąranka
- **🔐 Sauga**: [Autentifikavimo šablonai ir valdoma tapatybė](docs/chapter-03-configuration/authsecurity.md) - autentifikavimo šablonai
- **📝 Pavyzdžiai**: [Duomenų bazės programos pavyzdys](examples/database-app/README.md) - AZD duomenų bazių pavyzdžiai

#### Praktiniai pratimai
- Sukonfigūruokite kelias aplinkas (dev, staging, prod)
- Nustatykite autentifikavimą naudojant valdomą tapatybę
- Įdiekite aplinkai pritaikytas konfigūracijas

**💡 Skyriaus rezultatas**: valdyti kelias aplinkas užtikrinant tinkamą autentifikavimą ir saugą

---

### 🏗️ 4 skyrius: infrastruktūra kaip kodas ir diegimas
**Būtinosios sąlygos**: baigti 1–3 skyriai  
**Trukmė**: 1-1.5 valandos  
**Sudėtingumas**: ⭐⭐⭐

#### Ką išmoksite
- Pažangius diegimo šablonus
- Infrastruktūrą kaip kodą naudojant Bicep
- Išteklių aprūpinimo strategijas

#### Mokymosi ištekliai
- **📖 Diegimas**: [Diegimo vadovas](docs/chapter-04-infrastructure/deployment-guide.md) - išsamios darbo eigos
- **🏗️ Aprūpinimas**: [Išteklių aprūpinimas](docs/chapter-04-infrastructure/provisioning.md) - Azure išteklių valdymas
- **📝 Pavyzdžiai**: [Container App pavyzdys](../../examples/container-app) - konteinerizuotų programų diegimas

#### Praktiniai pratimai
- Sukurkite pasirinktinius Bicep šablonus
- Diekite kelių paslaugų programas
- Įgyvendinkite mėlynos ir žalios aplinkų diegimo strategijas

**💡 Skyriaus rezultatas**: diegti sudėtingas kelių paslaugų programas naudojant pasirinktinius infrastruktūros šablonus

---

### 🎯 5 skyrius: kelių agentų DI sprendimai (pažengusiesiems)
**Būtinosios sąlygos**: baigti 1–2 skyriai  
**Trukmė**: 2-3 valandos  
**Sudėtingumas**: ⭐⭐⭐⭐

#### Ką išmoksite
- Kelių agentų architektūros šablonus
- Agentų orkestravimą ir koordinavimą
- DI diegimą gamybinėje aplinkoje

#### Mokymosi ištekliai
- **🤖 Išskirtinis dizainas**: [Mažmeninės prekybos kelių agentų sprendimas](examples/retail-scenario.md) – architektūros projektas, o ne užbaigta programa
- **🛠️ ARM šablonai**: [ARM šablonų paketas](../../examples/retail-multiagent-arm-template) – infrastruktūros pagrindas; peržiūrėkite būtinas sąlygas ir trūkstamus programos komponentus
- **📖 Architektūra**: [Kelių agentų koordinavimo šablonai](docs/chapter-06-pre-deployment/coordination-patterns.md) – šablonai

#### Praktinės užduotys
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Skyriaus rezultatas**: suprasti kelių agentų projektavimą ir nustatyti įgyvendinimo, patvirtinimo bei eksploatavimo darbus, kurių reikia be infrastruktūros pagrindo

---

### 🔍 6 skyrius: Patvirtinimas ir planavimas prieš diegimą
**Būtinos sąlygos**: baigtas 4 skyrius  
**Trukmė**: 1 valanda  
**Sudėtingumas**: ⭐⭐

#### Ko išmoksite
- Pajėgumų planavimas ir išteklių patvirtinimas
- SKU pasirinkimo strategijos
- Patikros prieš diegimą ir automatizavimas

#### Mokymosi ištekliai
- **📊 Planavimas**: [Pajėgumų planavimas](docs/chapter-06-pre-deployment/capacity-planning.md) – išteklių patvirtinimas
- **💰 Pasirinkimas**: [SKU pasirinkimas](docs/chapter-06-pre-deployment/sku-selection.md) – ekonomiškai efektyvūs pasirinkimai
- **✅ Patvirtinimas**: [Patikros prieš diegimą](docs/chapter-06-pre-deployment/preflight-checks.md) – automatizuoti scenarijai

#### Praktinės užduotys
- Paleiskite pajėgumų patvirtinimo scenarijus
- Optimizuokite SKU pasirinkimą, kad sumažintumėte išlaidas
- Įdiekite automatizuotas patikras prieš diegimą

**💡 Skyriaus rezultatas**: patvirtinti ir optimizuoti diegimus prieš juos vykdant

---

### 🚨 7 skyrius: Trikčių šalinimas ir derinimas
**Būtinos sąlygos**: baigtas bet kuris diegimo skyrius  
**Trukmė**: 1–1,5 valandos  
**Sudėtingumas**: ⭐⭐

#### Ko išmoksite
- Sisteminiai derinimo metodai
- Dažnos problemos ir sprendimai
- Su DI susijusių problemų šalinimas

#### Mokymosi ištekliai
- **🔧 Dažnos problemos**: [Dažnos problemos](docs/chapter-07-troubleshooting/common-issues.md) – DUK ir sprendimai
- **🕵️ Derinimas**: [Derinimo vadovas](docs/chapter-07-troubleshooting/debugging.md) – nuoseklios strategijos
- **🤖 DI problemos**: [Su DI susijusių problemų šalinimas](docs/chapter-07-troubleshooting/ai-troubleshooting.md) – DI paslaugų problemos

#### Praktinės užduotys
- Nustatykite diegimo nesėkmių priežastis
- Išspręskite autentifikavimo problemas
- Derinkite DI paslaugos ryšio problemas

**💡 Skyriaus rezultatas**: savarankiškai diagnozuoti ir išspręsti dažnas diegimo problemas

---

### 🏢 8 skyrius: Produkcinės aplinkos ir įmonių šablonai
**Būtinos sąlygos**: baigti 1–4 skyriai  
**Trukmė**: 2–3 valandos  
**Sudėtingumas**: ⭐⭐⭐⭐

#### Ko išmoksite
- Diegimo į produkcinę aplinką strategijos
- Įmonių saugos šablonai
- Stebėjimas ir išlaidų optimizavimas

#### Mokymosi ištekliai
- **🏭 Produkcinė aplinka**: [Geriausia DI praktika produkcinėje aplinkoje](docs/chapter-08-production/production-ai-practices.md) – įmonių šablonai
- **📝 Pavyzdžiai**: [Mikropaslaugų pavyzdys](../../examples/microservices) – sudėtingos architektūros
- **📊 Stebėjimas**: [Application Insights integravimas](docs/chapter-06-pre-deployment/application-insights.md) – stebėjimas

#### Praktinės užduotys
- Įdiekite įmonių saugos šablonus
- Nustatykite išsamų stebėjimą
- Įdiekite į produkcinę aplinką, taikydami tinkamą valdymą

**💡 Skyriaus rezultatas**: diegti įmonėms parengtas programas su visomis produkcinės aplinkos galimybėmis

---

## 🎓 Seminaro apžvalga: praktinė mokymosi patirtis

> **⚠️ SEMINARO BŪSENA: aktyviai kuriama**  
> Šiuo metu seminaro medžiaga kuriama ir tobulinama. Pagrindiniai moduliai veikia, tačiau kai kurie išplėstiniai skyriai dar neužbaigti. Aktyviai stengiamės užbaigti visą turinį. [Stebėti eigą →](workshop/README.md)

### Interaktyvi seminaro medžiaga
**Išsamus praktinis mokymasis naudojant naršyklės įrankius ir vadovaujamas užduotis**

Mūsų seminaro medžiaga suteikia struktūruotą interaktyvią mokymosi patirtį, papildančią pirmiau pateiktą skyrių mokymo programą. Seminaras skirtas ir savarankiškam mokymuisi, ir užsiėmimams su dėstytoju.

#### 🛠️ Seminaro ypatybės
- **Naršyklės sąsaja**: išsamus MkDocs pagrindu veikiantis seminaras su paieškos, kopijavimo ir temų funkcijomis
- **GitHub Codespaces integravimas**: kūrimo aplinkos parengimas vienu spustelėjimu
- **Struktūruotas mokymosi kelias**: 8 modulių vadovaujamos užduotys (iš viso 3–4 valandos)
- **Laipsniška metodika**: įvadas → pasirinkimas → patvirtinimas → išskaidymas → konfigūravimas → tinkinimas → išteklių pašalinimas → apibendrinimas
- **Interaktyvi DevContainer aplinka**: iš anksto sukonfigūruoti įrankiai ir priklausomybės

#### 📚 Seminaro modulių struktūra
Seminare taikoma **8 modulių laipsniška metodika**, kuri padės jums nuo pažinties iki meistriško diegimo:

| Modulis | Tema | Ką veiksite | Trukmė |
|--------|-------|----------------|----------|
| **0. Įvadas** | Seminaro apžvalga | Susipažinsite su mokymosi tikslais, būtinomis sąlygomis ir seminaro struktūra | 15 min. |
| **1. Pasirinkimas** | Šablonų paieška | Išnagrinėsite AZD šablonus ir pasirinksite tinkamą DI šabloną savo scenarijui | 20 min. |
| **2. Patvirtinimas** | Diegimas ir patikra | Įdiegsite šabloną naudodami `azd up` ir patikrinsite, ar infrastruktūra veikia | 30 min. |
| **3. Išskaidymas** | Struktūros supratimas | Naudosite GitHub Copilot šablono architektūrai, Bicep failams ir kodo organizavimui nagrinėti | 30 min. |
| **4. Konfigūravimas** | Išsami azure.yaml analizė | Išmoksite konfigūruoti `azure.yaml`, gyvavimo ciklo kablius ir aplinkos kintamuosius | 30 min. |
| **5. Tinkinimas** | Pritaikykite sau | Įjungsite AI Search, sekimą ir vertinimą bei pritaikysite sprendimą savo scenarijui | 45 min. |
| **6. Išteklių pašalinimas** | Išvalymas | Saugiai pašalinsite parengtus išteklius naudodami `azd down --purge` | 15 min. |
| **7. Apibendrinimas** | Tolesni žingsniai | Apžvelgsite pasiekimus ir pagrindines sąvokas bei tęsite mokymosi kelionę | 15 min. |

**Seminaro eiga:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Kaip pradėti seminarą
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Seminaro mokymosi rezultatai
Baigę seminarą, dalyviai gebės:
- **Diegti produkcijai parengtas DI programas**: naudoti AZD su Microsoft Foundry paslaugomis
- **Įvaldyti kelių agentų architektūras**: įgyvendinti koordinuotus DI agentų sprendimus
- **Taikyti geriausią saugos praktiką**: konfigūruoti autentifikavimą ir prieigos valdymą
- **Optimizuoti mastelį**: projektuoti ekonomiškus ir našius diegimus
- **Šalinti diegimo problemas**: savarankiškai spręsti dažnas problemas

#### 📖 Seminaro ištekliai
- **🎥 Interaktyvus vadovas**: [Seminaro medžiaga](workshop/README.md) – naršyklėje veikianti mokymosi aplinka
- **📋 Modulių instrukcijos**:
  - [0. Įvadas](workshop/docs/instructions/0-Introduction.md) – seminaro apžvalga ir tikslai
  - [1. Pasirinkimas](workshop/docs/instructions/1-Select-AI-Template.md) – DI šablonų paieška ir pasirinkimas
  - [2. Patvirtinimas](workshop/docs/instructions/2-Validate-AI-Template.md) – šablonų diegimas ir tikrinimas
  - [3. Išskaidymas](workshop/docs/instructions/3-Deconstruct-AI-Template.md) – šablono architektūros nagrinėjimas
  - [4. Konfigūravimas](workshop/docs/instructions/4-Configure-AI-Template.md) – azure.yaml įvaldymas
  - [5. Tinkinimas](workshop/docs/instructions/5-Customize-AI-Template.md) – pritaikymas savo scenarijui
  - [6. Išteklių pašalinimas](workshop/docs/instructions/6-Teardown-Infrastructure.md) – išteklių išvalymas
  - [7. Apibendrinimas](workshop/docs/instructions/7-Wrap-up.md) – apžvalga ir tolesni žingsniai
- **🛠️ DI seminaro laboratorija**: [DI seminaro laboratorija](docs/chapter-02-ai-development/ai-workshop-lab.md) – su DI susijusios užduotys
- **💡 Greitoji pradžia**: [Seminaro sąrankos vadovas](workshop/README.md#browser-based-guide) – aplinkos konfigūravimas

**Puikiai tinka**: įmonių mokymams, universitetiniams kursams, savarankiškam mokymuisi ir programuotojų intensyviems kursams.

---

## 📖 Išsamiau: AZD galimybės

Be pagrindinių funkcijų, AZD siūlo galingas galimybes diegti produkcinėje aplinkoje:

- **Šablonais pagrįsti diegimai** – naudokite iš anksto parengtus šablonus įprastiems programų modeliams
- **Infrastruktūra kaip kodas** – valdykite Azure išteklius naudodami Bicep arba Terraform  
- **Integruotos darbo eigos** – sklandžiai parenkite, diekite ir stebėkite programas
- **Patogu programuotojams** – optimizuota programuotojų produktyvumui ir patirčiai

### **AZD + Microsoft Foundry: puikiai tinka DI diegimams**

**Kodėl verta rinktis AZD DI sprendimams?** AZD padeda įveikti pagrindinius DI programuotojų iššūkius:

- **DI parengti šablonai** – iš anksto sukonfigūruoti šablonai, skirti Microsoft Foundry modeliams, Azure AI Services ir ML darbo krūviams
- **Saugūs DI diegimai** – integruoti DI paslaugų, API raktų ir modelių galinių punktų saugos šablonai  
- **DI šablonai produkcinei aplinkai** – geriausia praktika, kaip diegti plečiamo mastelio ir ekonomiškas DI programas
- **DI darbo eigos nuo pradžios iki pabaigos** – nuo modelio kūrimo iki diegimo produkcinėje aplinkoje su tinkamu stebėjimu
- **Išlaidų optimizavimas** – išmanus išteklių paskirstymas ir DI darbo krūvių mastelio keitimo strategijos
- **Microsoft Foundry integravimas** – sklandus prisijungimas prie Microsoft Foundry modelių katalogo ir galinių punktų

---

## 🎯 Šablonų ir pavyzdžių biblioteka

### Išskirtiniai: Microsoft Foundry šablonai
**Pradėkite čia, jei diegiate DI programas!**

> **Pastaba:** šie šablonai parodo įvairius DI modelius. Kai kurie yra išoriniai Azure Samples pavyzdžiai, o kiti – vietiniai sprendimai.

| Šablonas | Skyrius | Sudėtingumas | Paslaugos | Tipas |
|----------|---------|------------|----------|------|
| [**Pradėkite kurti DI pokalbių programą**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 2 skyrius | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Išorinis |
| [**Pradėkite kurti DI agentus**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2 skyrius | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Išorinis |
| [**Azure Search + OpenAI demonstracija**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2 skyrius | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (numatytoji parinktis) + Storage | Išorinis |
| [**OpenAI pokalbių programos greitoji pradžia**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2 skyrius | ⭐ | AzureOpenAI + Container Apps + Application Insights | Išorinis |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5 skyrius | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Išorinis |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 8 skyrius | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Išorinis |
| [**Mažmeninės prekybos kelių agentų sprendimas**](examples/retail-scenario.md) | 5 skyrius | ⭐⭐⭐⭐ | Siūloma architektūra ir infrastruktūros pagrindas; reikia įgyvendinti programą | **Vietinis projektas** |

### Išskirtiniai: išsamūs mokymosi scenarijai
**Produkcijai parengti programų šablonai, susieti su mokymosi skyriais**

| Šablonas | Mokymosi skyrius | Sudėtingumas | Pagrindinė mokymosi tema |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2 skyrius | ⭐ | Pagrindiniai DI diegimo modeliai |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2 skyrius | ⭐⭐ | RAG įgyvendinimas naudojant Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2 skyrius | ⭐⭐ | Agentu pagrįstas pokalbis ir konkretaus pavyzdžio vertinimo testai |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5 skyrius | ⭐⭐⭐ | Agentų sistema ir funkcijų iškvietimas |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 8 skyrius | ⭐⭐⭐ | Įmonių DI orkestravimas |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 5 skyrius | ⭐⭐⭐⭐ | Kelių agentų architektūra su klientų ir atsargų agentais |

### Mokymasis pagal pavyzdžio tipą

> **📌 Vietiniai ir išoriniai pavyzdžiai:**  
> **Vietiniai pavyzdžiai** (šiame saugyklos kataloge) = pavyzdžio įgyvendinimo būseną ir būtinas sąlygas peržiūrėkite faile README
> **Išoriniai pavyzdžiai** (Azure Samples) = klonuokite iš susietų saugyklų

#### Vietiniai pavyzdžiai (paruošti naudoti)
- [**Mažmeninės prekybos kelių agentų sprendimas**](examples/retail-scenario.md) – architektūros projektas su ARM infrastruktūros pagrindu
  - Siūlomi klientų ir atsargų agentų vaidmenys
  - Stebėjimą, vertinimą ir programos kodą reikia įgyvendinti ir patikrinti
  - Vien išteklių parengimas nesukuria veikiančios mažmeninės prekybos programos

#### Vietiniai pavyzdžiai – konteinerių programos (2–5 skyriai)
**Šiame saugyklos kataloge pateikiami išsamūs konteinerių diegimo pavyzdžiai:**
- [**Container App pavyzdžiai**](examples/container-app/README.md) – išsamus konteinerių diegimo vadovas
  - [Paprasta Flask API](../../examples/container-app/simple-flask-api) – pagrindinė REST API su mastelio sumažinimu iki nulio
  - [Mikropaslaugų architektūra](../../examples/container-app/microservices) – mokomasis dviejų paslaugų pavyzdys; paruošimas produkcinei aplinkai reikalauja papildomo darbo
  - Greitosios pradžios, produkcinės aplinkos ir išplėstiniai diegimo modeliai
  - Stebėjimo, saugos ir išlaidų optimizavimo gairės

#### Išoriniai pavyzdžiai – paprastos programos (1–2 skyriai)
**Norėdami pradėti, klonuokite šias Azure Samples saugyklas:**
- [Paprasta žiniatinklio programa – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) – pagrindiniai diegimo modeliai
- [Statinė svetainė – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) – statinio turinio diegimas
- [Container App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API diegimas

#### Išoriniai pavyzdžiai – duomenų bazės integravimas (3–4 skyriai)  
- [Duomenų bazės programa – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Duomenų bazės ryšio šablonai
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverless duomenų darbo eiga

#### Išoriniai pavyzdžiai – pažangūs šablonai (4–8 skyriai)
- [Java mikroservisai](https://github.com/Azure-Samples/java-microservices-aca-lab) - Kelių paslaugų architektūros
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Foninis apdorojimas  
- [Įmonės ML konvejeris](https://github.com/Azure/mlops-v2) - MLOps pavyzdiniai šablonai; tai nėra tiesiogiai naudotinas AZD šablonas

### Išorinių šablonų rinkiniai
- [**Oficiali AZD šablonų galerija**](https://azure.github.io/awesome-azd/) - Atrinktas oficialių ir bendruomenės šablonų rinkinys
- [**Azure Developer CLI šablonai**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn šablonų dokumentacija
- [**Pavyzdžių katalogas**](examples/README.md) - Vietiniai mokomieji pavyzdžiai su išsamiais paaiškinimais

---

## 📚 Mokymosi ištekliai ir nuorodos

### Trumpieji žinynai
- [**Komandų atmintinė**](resources/cheat-sheet.md) - Svarbiausios azd komandos, suskirstytos pagal skyrius
- [**Terminų žodynėlis**](resources/glossary.md) - Azure ir azd terminija  
- [**DUK**](resources/faq.md) - Dažniausiai užduodami klausimai, suskirstyti pagal mokymo skyrius
- [**Mokymosi vadovas**](resources/study-guide.md) - Išsamios praktinės užduotys

### Praktiniai seminarai
- [**AI seminaro laboratorija**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Paruoškite savo AI sprendimus diegti naudojant AZD (2–3 valandos)
- [**Interaktyvus seminaras**](workshop/README.md) - 8 modulių nuoseklios praktinės užduotys su MkDocs ir GitHub Codespaces
  - Eiga: įvadas → pasirinkimas → patvirtinimas → išskaidymas → konfigūravimas → pritaikymas → ištekliai → apibendrinimas

### Išoriniai mokymosi ištekliai
- [Azure Developer CLI dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure architektūros centras](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure kainų skaičiuoklė](https://azure.microsoft.com/pricing/calculator/)
- [Azure paslaugų būsena](https://status.azure.com/)

### AI agentų įgūdžiai jūsų redaktoriui
- [**Microsoft Azure įgūdžiai svetainėje skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 atviri agentų įgūdžiai, skirti Azure AI, Foundry, diegimui, diagnostikai, išlaidų optimizavimui ir kt. Įdiekite juos į GitHub Copilot, Cursor, Claude Code ar bet kurį palaikomą agentą:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Trumpas trikčių šalinimo vadovas

**Dažnos pradedančiųjų problemos ir neatidėliotini sprendimai:**

<details>
<summary><strong>❌ „azd: komanda nerasta“</strong></summary>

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
<summary><strong>❌ „Prenumerata nerasta“ arba „Prenumerata nenustatyta“</strong></summary>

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
<summary><strong>❌ „InsufficientQuota“ arba „Viršyta kvota“</strong></summary>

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
<summary><strong>❌ „azd up“ vykdymas nutrūksta pusiaukelėje</strong></summary>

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
<summary><strong>❌ „Autentifikavimas nepavyko“ arba „Baigėsi atpažinimo žetono galiojimas“</strong></summary>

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
<summary><strong>❌ „Išteklius jau yra“ arba vardų konfliktai</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Šablono diegimas užtrunka per ilgai</strong></summary>

**Įprasta laukimo trukmė:**
- Paprasta žiniatinklio programa: 5–10 minučių
- Programa su duomenų baze: 10–15 minučių
- AI programos: 15–25 minučių (OpenAI išteklių parengimas trunka ilgai)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Prieiga uždrausta“ arba „Uždrausta“</strong></summary>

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
<summary><strong>❌ Nepavyksta rasti įdiegtos programos URL</strong></summary>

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

### 📚 Išsamūs trikčių šalinimo ištekliai

- **Dažniausių problemų vadovas:** [Išsamūs sprendimai](docs/chapter-07-troubleshooting/common-issues.md)
- **Su AI susijusios problemos:** [AI trikčių šalinimas](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Derinimo vadovas:** [Nuoseklus derinimas](docs/chapter-07-troubleshooting/debugging.md)
- **Gaukite pagalbos:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kurso baigimas ir sertifikavimas

### Pažangos stebėjimas
Stebėkite mokymosi pažangą kiekviename skyriuje:

- [ ] **1 skyrius**: Pagrindai ir greita pradžia ✅
- [ ] **2 skyrius**: Į AI orientuotas kūrimas ✅  
- [ ] **3 skyrius**: Konfigūravimas ir autentifikavimas ✅
- [ ] **4 skyrius**: Infrastruktūra kaip kodas ir diegimas ✅
- [ ] **5 skyrius**: Kelių agentų AI sprendimai ✅
- [ ] **6 skyrius**: Patvirtinimas ir planavimas prieš diegimą ✅
- [ ] **7 skyrius**: Trikčių šalinimas ir derinimas ✅
- [ ] **8 skyrius**: Gamybinės ir įmonių aplinkoms skirtos praktikos ✅

### Mokymosi patikrinimas
Baigę kiekvieną skyrių, patikrinkite savo žinias:
1. **Praktinė užduotis**: Atlikite praktinį skyriaus diegimą
2. **Žinių patikrinimas**: Peržiūrėkite savo skyriaus DUK skiltį
3. **Bendruomenės diskusija**: Pasidalykite patirtimi Azure Discord bendruomenėje
4. **Kitas skyrius**: Pereikite prie kito sudėtingumo lygio

### Kurso baigimo privalumai
Baigę visus skyrius, turėsite:
- **Gamybinę patirtį**: Azure įdiegę tikras AI programas
- **Profesinius įgūdžius**: Įmonės poreikiams pritaikytas diegimo galimybes  
- **Bendruomenės pripažinimą**: Aktyvaus Azure kūrėjų bendruomenės nario statusą
- **Karjeros galimybes**: Paklausių AZD ir AI diegimo įgūdžių

---

## 🤝 Bendruomenė ir pagalba

### Gaukite pagalbos ir palaikymo
- **Techninės problemos**: [Praneškite apie klaidas ir pateikite funkcijų pasiūlymų](https://github.com/microsoft/azd-for-beginners/issues)
- **Klausimai apie mokymąsi**: [Microsoft Azure Discord bendruomenė](https://discord.gg/microsoft-azure) ir [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pagalba AI klausimais**: Prisijunkite prie [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentacija**: [Oficiali Azure Developer CLI dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord bendruomenės įžvalgos

**Bendruomenės aptariamos temos:**
- Kelių paslaugų diegimas, kredencialų tvarkymas ir parengtis gamybinei aplinkai
- AI skirti šablonai, trikčių šalinimo vadovai ir geriausios praktikos

**Prisijunkite prie mūsų bendruomenės ir:**
- dalinkitės savo AZD + AI patirtimi bei gaukite pagalbos
- gaukite išankstinę prieigą prie naujų AI šablonų
- prisidėkite prie geriausių AI diegimo praktikų kūrimo
- darykite įtaką būsimų AI + AZD funkcijų kūrimui

### Prisidėjimas prie kurso
Laukiame jūsų indėlio! Daugiau informacijos rasite mūsų [Prisidėjimo vadove](CONTRIBUTING.md) apie šias sritis:
- **Turinio tobulinimas**: Patobulinkite esamus skyrius ir pavyzdžius
- **Nauji pavyzdžiai**: Pridėkite realaus pasaulio scenarijų ir šablonų  
- **Vertimas**: Padėkite palaikyti daugiakalbystę
- **Pranešimai apie klaidas**: Padėkite pagerinti tikslumą ir aiškumą
- **Bendruomenės standartai**: Laikykitės mūsų įtraukios bendruomenės gairių

---

## 📄 Informacija apie kursą

### Licencija
Šis projektas licencijuojamas pagal MIT licenciją – daugiau informacijos rasite faile [LICENSE](../../LICENSE) .

### Susiję Microsoft mokymosi ištekliai

Mūsų komanda rengia ir kitus išsamius mokymo kursus:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pradedantiesiems](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pradedantiesiems](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pradedantiesiems](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentai
[![AZD pradedantiesiems](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pradedantiesiems](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pradedantiesiems](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agentai pradedantiesiems](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatyvinio AI serija
[![Generatyvinis AI pradedantiesiems](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pagrindiniai mokymosi kursai
[![Mašininis mokymasis pradedantiesiems](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Duomenų mokslas pradedantiesiems](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pradedantiesiems](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetinis saugumas pradedantiesiems](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Žiniatinklio kūrimas pradedantiesiems](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Daiktų internetas pradedantiesiems](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR kūrimas pradedantiesiems](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot serija
[![Copilot poriniam programavimui su AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot, skirtas C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Nuotykiai su Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurso navigacija

**🚀 Pasiruošę pradėti mokytis?**

**Pradedantieji**: Pradėkite nuo [1 skyriaus: pagrindai ir greita pradžia](#-chapter-1-foundation--quick-start)  
**AI kūrėjai**: Pereikite prie [2 skyriaus: į AI orientuotas kūrimas](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Patyrę kūrėjai**: Pradėkite nuo [3 skyriaus: konfigūravimas ir autentifikavimas](#️-chapter-3-configuration--authentication)

**Tolesni žingsniai**: [Pradėkite 1 skyrių – AZD pagrindai](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->