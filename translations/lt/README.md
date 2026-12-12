# AZD pradedantiesiems: struktūruotas mokymosi kelias

![AZD pradedantiesiems](../../translated_images/lt/azdbeginners.5527441dd9f74068.webp) 

[![GitHub stebėtojai](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub šakos](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub žvaigždutės](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatiniai vertimai (Visada atnaujinama)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabų](../ar/README.md) | [Bengalų](../bn/README.md) | [Bulgarų](../bg/README.md) | [Birmiečių (Mianmaro)](../my/README.md) | [Kinų (Supaprastinta)](../zh-CN/README.md) | [Kinų (Tradicinė, Honkongas)](../zh-HK/README.md) | [Kinų (Tradicinė, Makao)](../zh-MO/README.md) | [Kinų (Tradicinė, Taivanas)](../zh-TW/README.md) | [Kroatų](../hr/README.md) | [Čekų](../cs/README.md) | [Danų](../da/README.md) | [Olandų](../nl/README.md) | [Estų](../et/README.md) | [Suomių](../fi/README.md) | [Prancūzų](../fr/README.md) | [Vokiečių](../de/README.md) | [Graikų](../el/README.md) | [Hebrajų](../he/README.md) | [Hindi](../hi/README.md) | [Vengrų](../hu/README.md) | [Indoneziečių](../id/README.md) | [Italų](../it/README.md) | [Japonų](../ja/README.md) | [Kanadų](../kn/README.md) | [Khmerų](../km/README.md) | [Korėjiečių](../ko/README.md) | [Lietuvių](./README.md) | [Malajų](../ms/README.md) | [Malajalių](../ml/README.md) | [Maratų](../mr/README.md) | [Nepaliečių](../ne/README.md) | [Nigerijos pidžinų](../pcm/README.md) | [Norvegų](../no/README.md) | [Persų (Farsi)](../fa/README.md) | [Lenkų](../pl/README.md) | [Portugalų (Brazilija)](../pt-BR/README.md) | [Portugalų (Portugalija)](../pt-PT/README.md) | [Pandžabų (Gurmukhi)](../pa/README.md) | [Rumunų](../ro/README.md) | [Rusų](../ru/README.md) | [Serbų (Kirilica)](../sr/README.md) | [Slovakų](../sk/README.md) | [Slovėnų](../sl/README.md) | [Ispanų](../es/README.md) | [Svahilių](../sw/README.md) | [Švedų](../sv/README.md) | [Tagalų (Filipiniečių)](../tl/README.md) | [Tamilų](../ta/README.md) | [Telugų](../te/README.md) | [Tajų](../th/README.md) | [Turkų](../tr/README.md) | [Ukrainiečių](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamiečių](../vi/README.md)

> **Geriau klonuoti tik reikiamus failus?**
>
> Šioje saugykloje yra daugiau nei 50 vertimų, todėl atsisiunčiamų duomenų dydis gerokai padidėja. Jei norite klonuoti be vertimų, naudokite dalinį išsiregistravimą:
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
> Taip gausite viską, ko reikia kursui užbaigti, ir atsisiuntimas bus gerokai greitesnis.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Kas naujo azd šiandien

> **Pavyzdžių patvirtinimo bazinė versija (2026-12-10):** Naujausia stabili pagrindinė versija yra
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Šioje versijoje aplinkos kintamųjų reikšmių įterpimas pakeistas taip, kad būtų išsaugomos kabutės, pasvirieji brūkšniai
> ir naujos eilutės Bicep/Terraform parametruose. Esamiems konvejeriams reikėtų iš naujo paleisti
> `azd pipeline config` ir peržiūrėti sugeneruotus pakeitimus. Naujas
> `azd infra generate` plėtinių teikėjų palaikymas tebėra **peržiūros versijos**.
> Žr. [pavyzdžio patvirtinimo įrašą](examples/VALIDATION.md) ir sužinokite, kas iš tikrųjų buvo
> patikrinta; leidimo peržiūra neįrodo, kad debesijos diegimas sėkmingas.

### Ką gruodžio mėnesio pavyzdžių patikros reiškia jūsų mokymuisi

Pradėkite nuo [keturių vietinių programų pavyzdžių](examples/README.md), kuriems pateikti
datomis pažymėti Azure pagrįsto patikrinimo įrodymai. Mažmeninės prekybos atsargų ir įterpinių užklausos
taip pat buvo sėkmingos, tačiau visas kelių regionų mažmeninės prekybos diegimas vis dar blokuojamas;
jo konteineriai yra tik vietos žymos, o ne veikianti kelių agentų programa.

Visas Bookworm [kūrimo konteinerio atvaizdas](docs/chapter-01-foundation/dev-containers.md)
sukuriamas. Numatytoji sąranka po sukūrimo validavimo tinkle susidūrė su viešo PyPI TLS klaidomis;
aiškiai nurodžius sertifikatu patikrintą veidrodinę saugyklą, sąranka buvo užbaigta. Iš dešimties prisegtų
išorinių saugyklų sėkmingai atlikta 11 iš 20 komponentų kūrimo/testų patikrų, o devynios
vis dar blokuojamos. Šie rezultatai nepatvirtina išorinių Azure diegimų.
Naudokite [mokymosi vadovą](resources/study-guide.md) praktikos planui, o
[patvirtinimo įrašą](examples/VALIDATION.md) tiksliems įrodymams ir apribojimams peržiūrėti.

> 📌 **Foundry GA naujiena (2026-11-09):** Apie **`microsoft.foundry` 1.0 rinkinį paskelbta, kad jis visuotinai prieinamas**, pranešta [2026 m. lapkričio 5 d.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Naudokite **`azd >= 1.37.0`** ir įdiekite jį naudodami `azd ext install microsoft.foundry`. Sąrankos, vietinio testavimo ir diegimo instrukcijas rasite [priglobto agento vadove](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) . Šis naujinimas pagrįstas paskelbta informacija, o ne tiesioginiu Azure diegimu; rinkinio GA statusas nereiškia, kad visuotinai prieinama kiekviena pasirenkama funkcija, plėtinys ar SDK.

Azure Developer CLI palaiko daugelį programų tipų, įskaitant žiniatinklio programas, API ir DI agentus, naudodamas palaikomas prieglobos aplinkas, šablonus ir plėtinius.

Štai ką tai reiškia jums:

- **GA rinkinys Foundry kūrimui.** `microsoft.foundry` įdiegia septynis pagrindinius plėtinius, įskaitant agentus, projektus ir Agent Inspector. Agento kodas ir diegimo parametrai lieka kartu `azure.yaml`.
- **Pirmiausia testuokite vietoje, tada diekite savo kodą.** Naudokite `azd ai agent init --deploy-mode code`, `azd provision`, ir `azd ai agent run` vietinėms užklausoms bei atsakymams tikrinti. Tada naudokite `azd deploy` nuotoliniam kūrimui Foundry aplinkoje, nereikalaujančiam vietoje kurti konteinerio.
- **Kokybę vertinkite atskirai.** Įdiekite **`azure.ai.evaluations`** skirtą `azd ai eval generate`, `init`, ir `run start`; jis į rinkinį neįtrauktas. Peržiūrėtus duomenų rinkinius ir vertinimo kriterijus laikykite kartu su savo kodu. Senesniems projektams vadovaukitės [perkėlimo į vertinimo ir optimizavimo įrankius vadovu](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Pakartotinai naudokite konfigūraciją CI/ir CD aplinkose.** Po sėkmingo `azd up`, sukonfigūruokite konvejerį naudodami `azd pipeline config`. Įdiekite rinkinį vykdyklėje ir išsaugokite sugeneruotus autentifikavimo bei aplinkos parametrus.
- **Kasdienis darbas tapo sklandesnis.** Naujausiose versijose `azd init` padaryta idempotentine (saugia pakartotiniam vykdymui), `azd auth login` automatiškai pašalina nebegaliojančius prieigos raktus ir pridėtas patogus `azd tool` pirmojo paleidimo sąrankos raginimas.
- **Pagrindinė darbo eiga nepasikeitė.** Nesvarbu, ar diegiate užduočių programą, mikropaslaugą, ar kelių agentų DI sprendimą – komandos tos pačios.

> **Pastaba Aspire naudotojams:** Dabar Microsoft produktą vadina tiesiog **Aspire** (anksčiau vadintu „.NET Aspire“). azd Aspire palaikymas nepasikeitė – atnaujintas tik pavadinimas.

Jei anksčiau naudojote azd, DI palaikymas yra natūralus plėtinys, o ne atskiras įrankis ar pažengusiųjų mokymosi kryptis. Jei pradedate nuo pradžių, išmoksite vieną darbo eigą, tinkančią viskam.

---

## 🚀 Kas yra Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** yra kūrėjams pritaikytas komandų eilutės įrankis, leidžiantis paprastai diegti programas į Azure. Užuot rankiniu būdu kūrę ir jungę dešimtis Azure išteklių, galite viena komanda įdiegti visas programas.

### Kaip tai veikia su `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Šablone pateikiama programos ir infrastruktūros konfigūracija. Sėkmingam diegimui vis tiek reikia palaikomų paslaugų,/modelių, pakankamų kvotų ir teisių, tinkamų įvesčių bei įdiegtos programos patikros. `azd up` automatiškai neužtikrina, kad šablonas būtų saugus, atitiktų reikalavimus ar būtų paruoštas naudoti gamyboje.

---

## ❓ Azure Developer CLI ir Azure CLI: kuo jie skiriasi?

Tai dažniausias pradedančiųjų klausimas. Štai paprastas atsakymas:

| Funkcija | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Paskirtis** | Atskirų Azure išteklių valdymas | Visų programų diegimas |
| **Požiūris** | Dėmesys infrastruktūrai | Dėmesys programai |
| **Pavyzdys** | `az webapp create --name myapp...` | `azd up` |
| **Mokymosi kreivė** | Reikia išmanyti Azure paslaugas | Pakanka išmanyti savo programą |
| **Geriausiai tinka** | „DevOps“ ir infrastruktūrai | Kūrėjams ir prototipams |

### Paprastas palyginimas

- **Azure CLI** panašus į visų namo statybos įrankių turėjimą – plaktukų, pjūklų, vinių. Galite pastatyti bet ką, bet turite išmanyti statybas.
- **Azure Developer CLI** panašus į rangovo samdymą – apibūdinate, ko norite, o jis pasirūpina statybomis.

### Kada kurį naudoti

| Scenarijus | Naudokite |
|----------|----------|
| „Noriu greitai įdiegti savo žiniatinklio programą“ | `azd up` |
| „Man reikia sukurti tik saugyklos paskyrą“ | `az storage account create` |
| „Kuriu visą DI programą“ | `azd init --template azure-search-openai-demo` |
| „Man reikia derinti konkretų Azure išteklių“ | `az resource show` |
| „Noriu diegti į sukonfigūruotą gamybinę aplinką“ | Prieš tai peržiūrėkite konfigūraciją, prieigą, išlaidas ir veiklos apribojimus `azd up --environment production` |

### Jie veikia kartu!

AZD ir Azure CLI turi atskirus autentifikavimo ir konfigūravimo mechanizmus. AZD naudokite `azd auth login` , o `az login` – kai kabliukui arba diagnostikos komandai aiškiai reikia Azure CLI. Galite naudoti abu įrankius:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Raskite šablonų „Awesome AZD“ rinkinyje

Nepradėkite nuo nulio! **Awesome AZD** yra bendruomenės paruoštų diegti šablonų rinkinys:

| Išteklius | Aprašas |
|----------|-------------|
| 🔗 [**Awesome AZD šablonų galerija**](https://azure.github.io/awesome-azd/) | Peržiūrėkite daugiau nei 200 šablonų ir įdiekite juos vienu spustelėjimu |
| 🔗 [**Pateikti šabloną**](https://github.com/Azure/awesome-azd/issues) | Prisidėkite prie bendruomenės ir pateikite savo šabloną |
| 🔗 [**GitHub saugykla**](https://github.com/Azure/awesome-azd) | Pažymėkite žvaigždute ir peržiūrėkite šaltinio kodą |

### Populiarūs DI šablonai iš „Awesome AZD“

Pasirinkite vieną šabloną ir naudokite jam atskirą tuščią katalogą; toliau pateiktos komandos yra alternatyvos. Pabaigoje esanti `.` inicializuoja tą katalogą.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Pradėkite atlikdami 3 veiksmus

Prieš pradėdami įsitikinkite, kad jūsų kompiuteris paruoštas norimam diegti šablonui:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jei kuri nors būtina patikra nepavyksta, pirmiausia išspręskite problemą ir tik tada tęskite greitąją pradžią.

### 1 veiksmas: įdiekite AZD (2 minutės)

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

### 2 veiksmas: autentifikuokite AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Jei nežinote, kurio varianto jums reikia, atlikite visą sąrankos procesą, aprašytą skiltyje [Diegimas ir sąranka](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3 žingsnis: įdiekite pirmąją programą

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Tikėtinas rezultatas: HTTP 200 su `"status": "healthy"`. Pranešimas apie diegimo užbaigimą
vienas pats neįrodo, kad programa veikia. Senesnis `todo-nodejs-mongo`
šablonas archyvuotas; šiam greitojo pasirengimo vadovui naudokite prižiūrimą vietinį pavyzdį.

### Išvalymas (Nepamirškite!)

```bash
# Review the resources before confirming their removal
azd down
```

Valymo veiksmus atlikite pasirinkto pavyzdžio kataloge ir prieš patvirtindami peržiūrėkite tikslią aplinką
ir išteklių grupę. Patikrinkite, ar ištekliai pašalinti iš Azure; pateikta
šalinimo užklausa dar nereiškia, kad ištekliai pašalinti. Pakartotinai naudojami Foundry ištekliai ir mažmeninės prekybos ARM
diegimams reikia atskiros [valymo peržiūros](examples/README.md#cleanup).
Neskelbkite kredencialų, privačių paskyrų/išteklių identifikatorių ir aplinkos išrašų
įrašuose, problemų aprašymuose ir užklausose atlikti pakeitimus.

---

## 📚 Kaip naudotis šiuo kursu

Šis kursas skirtas **laipsniškam mokymuisi** – pradėkite nuo jums patogaus lygio ir nuosekliai keliaukite pirmyn:

| Jūsų patirtis | Pradėkite čia |
|-----------------|------------|
| **Visiškai naujokas Azure** | [1 skyrius: pagrindai](#-chapter-1-foundation--quick-start) |
| **Pažįstate Azure, bet AZD dar ne** | [1 skyrius: pagrindai](#-chapter-1-foundation--quick-start) |
| **Norite diegti DI programas** | [2 skyrius: DI pagrįsta kūrimo praktika](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Norite praktinių užsiėmimų** | [🎓 Interaktyvios dirbtuvės](workshop/README.md) – 3–4 val. vedama praktinė laboratorija |
| **Reikia gamybinės aplinkos šablonų** | [8 skyrius: gamybinė aplinka ir įmonės](#-chapter-8-production--enterprise-patterns) |

### Greitasis parengimas

1. **Sukurkite šio saugyklos šakutę**: [![„GitHub“ šakutės](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonuokite saugyklą**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Gaukite pagalbos**: [„Azure Discord“ bendruomenė](https://discord.com/invite/ByRwuEEgH4)

> **Norite klonuoti vietoje?**

> Šioje saugykloje yra daugiau nei 50 kalbų vertimų, todėl jos atsisiuntimas gerokai didesnis. Jei norite klonuoti be vertimų, naudokite retąją išsiregistravimo funkciją:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Taip gausite viską, ko reikia kursui baigti, o atsisiuntimas bus gerokai spartesnis.


## Kurso apžvalga

Išmokite naudotis „Azure Developer CLI“ (azd) per struktūruotus skyrius, skirtus laipsniškam mokymuisi. **Ypatingas dėmesys skiriamas DI programų diegimui integruojant „Microsoft Foundry“..**

### Kodėl šis kursas būtinas šiuolaikiniams kūrėjams

DI darbo krūvius diegiantiems kūrėjams dažnai reikia patarimų šiomis temomis:
- Sudėtingos kelių tarnybų DI architektūros
- Geriausia DI diegimo gamybinėje aplinkoje praktika  
- „Azure AI“ tarnybų integravimas ir konfigūravimas
- DI darbo krūvių išlaidų optimizavimas
- DI diegimo problemų šalinimas

### Mokymosi tikslai

Baigę šį struktūruotą kursą, galėsite:
- **Įvaldyti AZD pagrindus**: Pagrindinės sąvokos, diegimas ir konfigūravimas
- **Diegti DI programas**: Naudoti AZD su „Microsoft Foundry“ tarnybomis
- **Taikyti infrastruktūrą kaip kodą**: Tvarkyti Azure išteklius naudojant Bicep šablonus
- **Šalinti diegimo triktis**: Spręsti dažniausias problemas ir derinti veikimą
- **Optimizuoti gamybinei aplinkai**: Sauga, mastelio keitimas, stebėsena ir išlaidų valdymas
- **Kurti kelių agentų sprendimus**: Diegti sudėtingas DI architektūras

## Prieš pradedant: paskyros, prieiga ir prielaidos

Prieš pradėdami 1 skyrių įsitikinkite, kad pasirūpinote toliau išvardytais dalykais. Vėliau šiame vadove pateiktuose diegimo nurodymuose daroma prielaida, kad šie pagrindai jau paruošti.

- **Azure prenumerata**: Galite naudoti esamą darbo ar asmeninę prenumeratą arba susikurti [nemokamą bandomąją prenumeratą](https://aka.ms/azurefreetrial) ir pradėti.
- **Leidimas kurti Azure išteklius**: Daugumoje pratimų jums reikės bent **Bendraautoriaus** prieigos prie tikslinės prenumeratos arba išteklių grupės. Kai kuriuose skyriuose taip pat gali būti daroma prielaida, kad galite kurti išteklių grupes, valdomas tapatybes ir RBAC priskyrimus.
- [**„GitHub“ paskyra**](https://github.com): ji pravers kuriant saugyklos šakutę, sekant savo pakeitimus ir naudojant „GitHub Codespaces“ dirbtuvėms.
- **Šablonų vykdymo aplinkos būtinosios sąlygos**: Kai kuriems šablonams reikia vietinių įrankių, pavyzdžiui, Node.js, Python, Java arba Docker. Prieš pradėdami paleiskite parengties tikrintuvą, kad iš anksto pastebėtumėte trūkstamus įrankius.
- **Pagrindiniai darbo terminale įgūdžiai**: Nebūtina būti ekspertu, tačiau turėtumėte mokėti vykdyti tokias komandas kaip `git clone`, `azd auth login`, ir `azd up`.

> **Darbas įmonės prenumeratoje?**
> Jei jūsų Azure aplinką tvarko administratorius, iš anksto įsitikinkite, kad galite diegti išteklius prenumeratoje arba išteklių grupėje, kurią ketinate naudoti. Jei negalite, prieš pradėdami paprašykite smėlio dėžės prenumeratos arba Bendraautoriaus prieigos.

> **Azure naujokams?**
> Pradėkite nuo asmeninės Azure bandomosios prenumeratos arba mokėjimo pagal naudojimą prenumeratos adresu https://aka.ms/azurefreetrial ir galėsite atlikti visus pratimus nuo pradžios iki pabaigos nelaukdami viso nuomotojo lygmens patvirtinimų.

## 🗺️ Kurso žemėlapis: greita skyrių navigacija

Kiekviename skyriuje yra atskiras README su mokymosi tikslais, greitojo parengimo instrukcijomis ir pratimais:

| Skyrius | Tema | Pamokos | Trukmė | Sudėtingumas |
|---------|-------|---------|----------|------------|
| **[1 sk.: pagrindai](docs/chapter-01-foundation/README.md)** | Darbo pradžia | [AZD pagrindai](docs/chapter-01-foundation/azd-basics.md) &#124; [Diegimas](docs/chapter-01-foundation/installation.md) &#124; [Pirmasis projektas](docs/chapter-01-foundation/first-project.md) | 30–45 min. | ⭐ |
| **[2 sk.: DI kūrimas](docs/chapter-02-ai-development/README.md)** | DI pagrįstos programos | [Foundry integravimas](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [DI agentai](docs/chapter-02-ai-development/agents.md) &#124; [Modelio diegimas](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Dirbtuvės](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 val. | ⭐⭐ |
| **[3 sk.: konfigūravimas](docs/chapter-03-configuration/README.md)** | Autentifikavimas ir sauga | [Konfigūravimas](docs/chapter-03-configuration/configuration.md) &#124; [Autentifikavimas ir sauga](docs/chapter-03-configuration/authsecurity.md) | 45–60 min. | ⭐⭐ |
| **[4 sk.: infrastruktūra](docs/chapter-04-infrastructure/README.md)** | IaC ir diegimas | [Diegimo vadovas](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Parengimas](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 val. | ⭐⭐⭐ |
| **[5 sk.: keli agentai](docs/chapter-05-multi-agent/README.md)** | DI agentų sprendimai | [Mažmeninės prekybos scenarijus](examples/retail-scenario.md) &#124; [Koordinavimo šablonai](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 val. | ⭐⭐⭐⭐ |
| **[6 sk.: pasirengimas diegti](docs/chapter-06-pre-deployment/README.md)** | Planavimas ir tikrinimas | [Parengties patikros](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Pajėgumo planavimas](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU pasirinkimas](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 val. | ⭐⭐ |
| **[7 sk.: trikčių šalinimas](docs/chapter-07-troubleshooting/README.md)** | Derinimas ir taisymas | [Dažniausios problemos](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Derinimas](docs/chapter-07-troubleshooting/debugging.md) &#124; [DI problemos](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 val. | ⭐⭐ |
| **[8 sk.: gamybinė aplinka](docs/chapter-08-production/README.md)** | Įmonės šablonai | [Gamybinės aplinkos praktika](docs/chapter-08-production/production-ai-practices.md) | 2–3 val. | ⭐⭐⭐⭐ |
| **[🎓 Dirbtuvės](workshop/README.md)** | Praktinė laboratorija | [Įvadas](workshop/docs/instructions/0-Introduction.md) &#124; [Pasirinkimas](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Tikrinimas](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Išskaidymas](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigūravimas](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Tinkinimas](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Išteklių pašalinimas](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Apibendrinimas](workshop/docs/instructions/7-Wrap-up.md) | 3–4 val. | ⭐⭐ |

**Bendra kurso trukmė:** ~10–14 valandų | **Įgūdžių raida:** Nuo pradedančiojo iki pasirengusio dirbti gamybinėje aplinkoje

---

## 📚 Mokymosi skyriai

*Pasirinkite mokymosi kelią pagal savo patirties lygį ir tikslus*

### 🚀 1 skyrius: pagrindai ir greitasis parengimas
**Būtinosios sąlygos**: Azure prenumerata, pagrindiniai darbo komandų eilutėje įgūdžiai  
**Trukmė**: 30–45 minutės  
**Sudėtingumas**: ⭐

#### Ko išmoksite
- Suprasti pagrindinius „Azure Developer CLI“ principus
- Įdiegti AZD savo platformoje
- Sėkmingai atlikti pirmąjį diegimą

#### Mokymosi ištekliai
- **🎯 Pradėkite čia**: [Kas yra „Azure Developer CLI“?](#-what-is-azure-developer-cli-azd)
- **📖 Teorija**: [AZD pagrindai](docs/chapter-01-foundation/azd-basics.md) – pagrindinės sąvokos ir terminija
- **⚙️ Parengimas**: [Diegimas ir parengimas](docs/chapter-01-foundation/installation.md) – konkrečioms platformoms skirti vadovai
- **🛠️ Praktika**: [Jūsų pirmasis projektas](docs/chapter-01-foundation/first-project.md) – nuosekli pamoka
- **📋 Trumpa atmintinė**: [Komandų atmintinė](resources/cheat-sheet.md)

#### Praktiniai pratimai
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Skyriaus rezultatas**: Sėkmingai įdiegti paprastą žiniatinklio programą į Azure naudojant AZD

**✅ Sėkmės patikra:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Laiko sąnaudos:** 30–45 minutės  
**📈 Įgūdžių lygis baigus:** Galės savarankiškai diegti paprastas programas

---

### 🤖 2 skyrius: DI pagrįsta kūrimo praktika (Rekomenduojama DI kūrėjams)
**Būtinosios sąlygos**: Baigtas 1 skyrius  
**Trukmė**: 1–2 valandos  
**Sudėtingumas**: ⭐⭐

#### Ko išmoksite
- „Microsoft Foundry“ integravimą su AZD
- DI pagrįstų programų diegimą
- Suprasti DI tarnybų konfigūracijas

#### Mokymosi ištekliai
- **🎯 Pradėkite čia**: [„Microsoft Foundry“ integravimas](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 DI agentai**: [DI agentų vadovas](docs/chapter-02-ai-development/agents.md) – diekite išmaniuosius agentus naudodami AZD
- **📖 Šablonai**: [DI modelio diegimas](docs/chapter-02-ai-development/ai-model-deployment.md) – diekite ir tvarkykite DI modelius
- **🛠️ Dirbtuvės**: [DI praktinė laboratorija](docs/chapter-02-ai-development/ai-workshop-lab.md) – paruoškite DI sprendimus naudoti su AZD
- **🎥 Interaktyvus vadovas**: [Dirbtuvių medžiaga](workshop/README.md) – mokymasis naršyklėje naudojant MkDocs * „DevContainer“ aplinka
- **📋 Šablonai**: [„Microsoft Foundry“ šablonai](#featured-microsoft-foundry-templates)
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

**💡 Skyriaus rezultatas**: Įdiegti ir sukonfigūruoti DI pagrįstą pokalbių programą su RAG galimybėmis

**✅ Sėkmės patikra:**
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

**📊 Laiko sąnaudos:** 1–2 valandos  
**📈 Įgūdžių lygis baigus:** Galės diegti DI mokymosi programas ir nustatyti papildomus pasirengimo gamybinei aplinkai reikalavimus
**💰 Išlaidų supratimas:** Suprasti $80-150/mėnesio kūrimo aplinkos išlaidas, $300-3500/mėnesio gamybinės aplinkos išlaidas

#### 💰 DI diegimo išlaidų įvertinimas

**Kūrimo aplinka (Numatoma $80-150/mėnesiui):**
- „Microsoft Foundry“ modeliai (Mokėjimas pagal naudojimą): $0-50/mėnesiui (priklauso nuo naudojamų žetonų kiekio)
- AI Search (Basic lygis): $75/mėnesiui
- Container Apps (Naudojimu pagrįstas): $0-20/mėnesiui
- Saugykla (Standard lygis): $1-5/mėnesiui

**Gamybinė aplinka (Numatoma $300-3,500+/mėnesiui):**
- „Microsoft Foundry“ modeliai (PTU nuosekliam našumui užtikrinti): $3,000+/mėnesiui ARBA mokėjimas pagal naudojimą esant dideliam naudojimui
- AI Search (Standard lygis): $250/mėnesiui
- Container Apps (Skirtieji ištekliai): $50-100/mėnesiui
- Application Insights: $5-50/mėnesiui
- Saugykla (Premium lygis): $10-50/mėnesiui

**💡 Išlaidų optimizavimo patarimai:**
- Patikrinkite modelių išvadų kainas ir konkrečiai paskyrai taikomus kreditus; „Azure OpenAI“ nesuteikia universalaus nemokamo 50 000 žetonų mėnesio limito
- Paleiskite `azd down` ir pašalinkite nebereikalingus išteklius, prieš tai peržiūrėję pasirinktą aplinką
- Pradėkite nuo naudojimu pagrįsto apmokestinimo; prie PTU pereikite tik gamybinėje aplinkoje
- Naudokite `azd provision --preview` planuojamai infrastruktūrai patikrinti, o tada apskaičiuokite jos išteklių kainą naudodami „Azure Pricing Calculator“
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
**Būtinosios sąlygos**: Baigtas 1 skyrius  
**Trukmė**: 45–60 minučių  
**Sudėtingumas**: ⭐⭐

#### Ko išmoksite
- Aplinkų konfigūravimas ir valdymas
- Geriausia autentifikavimo ir saugos praktika
- Išteklių pavadinimų suteikimas ir tvarkymas

#### Mokymosi ištekliai
- **📖 Konfigūravimas**: [Konfigūravimo vadovas](docs/chapter-03-configuration/configuration.md) – Aplinkos paruošimas
- **🔐 Sauga**: [Autentifikavimo šablonai ir valdoma tapatybė](docs/chapter-03-configuration/authsecurity.md) – Autentifikavimo šablonai
- **📝 Pavyzdžiai**: [Duomenų bazės programos pavyzdys](examples/database-app/README.md) – AZD duomenų bazės pavyzdžiai

#### Praktinės užduotys
- Sukonfigūruokite kelias aplinkas (dev, staging, prod)
- Nustatykite autentifikavimą naudojant valdomą tapatybę
- Įgyvendinkite aplinkai pritaikytas konfigūracijas

**💡 Skyriaus rezultatas**: Valdykite kelias aplinkas, užtikrindami tinkamą autentifikavimą ir saugą

---

### 🏗️ 4 skyrius: Infrastruktūra kaip kodas ir diegimas
**Būtinosios sąlygos**: Baigti 1–3 skyriai  
**Trukmė**: 1–1,5 valandos  
**Sudėtingumas**: ⭐⭐⭐

#### Ko išmoksite
- Pažangūs diegimo šablonai
- Infrastruktūra kaip kodas naudojant Bicep
- Išteklių parengimo strategijos

#### Mokymosi ištekliai
- **📖 Diegimas**: [Diegimo vadovas](docs/chapter-04-infrastructure/deployment-guide.md) – Išsamios darbo eigos
- **🏗️ Išteklių parengimas**: [Išteklių parengimas](docs/chapter-04-infrastructure/provisioning.md) – Azure išteklių valdymas
- **📝 Pavyzdžiai**: [Konteinerių programos pavyzdys](../../examples/container-app) – Diegimas konteineriuose

#### Praktinės užduotys
- Sukurkite tinkintus Bicep šablonus
- Įdiekite kelių paslaugų programas
- Įgyvendinkite „blue-green“ diegimo strategijas

**💡 Skyriaus rezultatas**: Diekite sudėtingas kelių paslaugų programas naudodami tinkintus infrastruktūros šablonus

---

### 🎯 5 skyrius: Kelių agentų DI sprendimai (Pažengusiems)
**Būtinosios sąlygos**: Baigti 1–2 skyriai  
**Trukmė**: 2–3 valandos  
**Sudėtingumas**: ⭐⭐⭐⭐

#### Ko išmoksite
- Kelių agentų architektūros šablonai
- Agentų orkestravimas ir koordinavimas
- DI diegimas gamybinėje aplinkoje

#### Mokymosi ištekliai
- **🤖 Rekomenduojamas sprendimo projektas**: [Mažmeninės prekybos kelių agentų sprendimas](examples/retail-scenario.md) – Architektūros projektas, o ne užbaigta programa
- **🛠️ ARM šablonai**: [ARM šablonų paketas](../../examples/retail-multiagent-arm-template) – Infrastruktūros karkasas; peržiūrėkite būtinas sąlygas ir trūkstamus programos komponentus
- **📖 Architektūra**: [Kelių agentų koordinavimo šablonai](docs/chapter-06-pre-deployment/coordination-patterns.md) – Šablonai

#### Praktinės užduotys
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Skyriaus rezultatas**: Supraskite kelių agentų projektavimą ir nustatykite, kokių įgyvendinimo, tikrinimo bei eksploatavimo darbų reikia papildomai, be infrastruktūros karkaso

---

### 🔍 6 skyrius: Tikrinimas ir planavimas prieš diegimą
**Būtinosios sąlygos**: Baigtas 4 skyrius  
**Trukmė**: 1 valanda  
**Sudėtingumas**: ⭐⭐

#### Ko išmoksite
- Pajėgumų planavimas ir išteklių tikrinimas
- SKU pasirinkimo strategijos
- Parengiamieji patikrinimai ir automatizavimas

#### Mokymosi ištekliai
- **📊 Planavimas**: [Pajėgumų planavimas](docs/chapter-06-pre-deployment/capacity-planning.md) – Išteklių tikrinimas
- **💰 Pasirinkimas**: [SKU pasirinkimas](docs/chapter-06-pre-deployment/sku-selection.md) – Ekonomiški pasirinkimai
- **✅ Tikrinimas**: [Parengiamieji patikrinimai](docs/chapter-06-pre-deployment/preflight-checks.md) – Automatizuoti scenarijai

#### Praktinės užduotys
- Paleiskite pajėgumų tikrinimo scenarijus
- Optimizuokite SKU pasirinkimus, kad sumažintumėte išlaidas
- Įgyvendinkite automatizuotus patikrinimus prieš diegimą

**💡 Skyriaus rezultatas**: Prieš vykdydami diegimą jį patikrinkite ir optimizuokite

---

### 🚨 7 skyrius: Trikčių šalinimas ir derinimas
**Būtinosios sąlygos**: Baigtas bet kuris diegimo skyrius  
**Trukmė**: 1–1,5 valandos  
**Sudėtingumas**: ⭐⭐

#### Ko išmoksite
- Sistemingi derinimo metodai
- Dažnos problemos ir jų sprendimai
- Su DI susijusių problemų šalinimas

#### Mokymosi ištekliai
- **🔧 Dažnos problemos**: [Dažnos problemos](docs/chapter-07-troubleshooting/common-issues.md) – DUK ir sprendimai
- **🕵️ Derinimas**: [Derinimo vadovas](docs/chapter-07-troubleshooting/debugging.md) – Nuoseklios strategijos
- **🤖 DI problemos**: [Su DI susijusių problemų šalinimas](docs/chapter-07-troubleshooting/ai-troubleshooting.md) – DI paslaugų problemos

#### Praktinės užduotys
- Diagnozuokite diegimo nesėkmes
- Išspręskite autentifikavimo problemas
- Derinkite DI paslaugų ryšio problemas

**💡 Skyriaus rezultatas**: Savarankiškai diagnozuokite ir spręskite dažnas diegimo problemas

---

### 🏢 8 skyrius: Gamybinės aplinkos ir įmonių šablonai
**Būtinosios sąlygos**: Baigti 1–4 skyriai  
**Trukmė**: 2–3 valandos  
**Sudėtingumas**: ⭐⭐⭐⭐

#### Ko išmoksite
- Diegimo gamybinėje aplinkoje strategijos
- Įmonių saugos šablonai
- Stebėsena ir išlaidų optimizavimas

#### Mokymosi ištekliai
- **🏭 Gamybinė aplinka**: [Geriausia DI sprendimų diegimo gamybinėje aplinkoje praktika](docs/chapter-08-production/production-ai-practices.md) – Įmonių šablonai
- **📝 Pavyzdžiai**: [Mikropaslaugų pavyzdys](../../examples/microservices) – Sudėtingos architektūros
- **📊 Stebėsena**: [Application Insights integravimas](docs/chapter-06-pre-deployment/application-insights.md) – Stebėsena

#### Praktinės užduotys
- Įgyvendinkite įmonių saugos šablonus
- Nustatykite išsamią stebėseną
- Diekite gamybinėje aplinkoje taikydami tinkamą valdymą

**💡 Skyriaus rezultatas**: Diekite įmonėms parengtas programas su visomis gamybinės aplinkos galimybėmis

---

## 🎓 Praktinio seminaro apžvalga: mokymasis atliekant praktines užduotis

> **⚠️ PRAKTINIO SEMINARO BŪSENA: aktyviai kuriamas**  
> Praktinio seminaro medžiaga šiuo metu kuriama ir tobulinama. Pagrindiniai moduliai veikia, tačiau kai kurios pažangesnės dalys dar nebaigtos. Aktyviai stengiamės užbaigti visą turinį. [Stebėkite pažangą →](workshop/README.md)

### Interaktyvi praktinio seminaro medžiaga
**Išsamus praktinis mokymasis naudojant naršyklės įrankius ir vedamus pratimus**

Mūsų praktinio seminaro medžiaga suteikia struktūruotą ir interaktyvią mokymosi patirtį, papildančią anksčiau pateiktą skyrių mokymo programą. Seminaras skirtas tiek savarankiškam mokymuisi, tiek užsiėmimams su dėstytoju.

#### 🛠️ Praktinio seminaro funkcijos
- **Naršyklėje veikianti sąsaja**: Išsamus „MkDocs“ pagrindu sukurtas praktinis seminaras su paieška, kopijavimo ir temų funkcijomis
- **„GitHub Codespaces“ integracija**: Kūrimo aplinką paruošite vienu spustelėjimu
- **Struktūruotas mokymosi kelias**: 8 modulių vedami pratimai (Iš viso 3–4 valandos)
- **Laipsniškai vykdoma metodika**: Įvadas → Pasirinkimas → Tikrinimas → Išskaidymas → Konfigūravimas → Tinkinimas → Išteklių šalinimas → Apibendrinimas
- **Interaktyvi „DevContainer“ aplinka**: Iš anksto sukonfigūruoti įrankiai ir priklausomybės

#### 📚 Praktinio seminaro modulių struktūra
Praktiniame seminare taikoma **8 modulių laipsniško mokymosi metodika** padedanti nuo atradimo pereiti prie meistriško diegimo:

| Modulis | Tema | Ką veiksite | Trukmė |
|--------|-------|----------------|----------|
| **0. Įvadas** | Praktinio seminaro apžvalga | Supraskite mokymosi tikslus, būtinas sąlygas ir seminaro struktūrą | 15 min. |
| **1. Pasirinkimas** | Šablonų paieška | Susipažinkite su AZD šablonais ir pasirinkite savo scenarijui tinkamą DI šabloną | 20 min. |
| **2. Tikrinimas** | Diegimas ir patikra | Įdiekite šabloną naudodami `azd up` ir patikrinkite, ar infrastruktūra veikia | 30 min. |
| **3. Išskaidymas** | Struktūros supratimas | Naudokite „GitHub Copilot“, kad susipažintumėte su šablono architektūra, Bicep failais ir kodo struktūra | 30 min. |
| **4. Konfigūravimas** | Išsami „azure.yaml“ apžvalga | Įvaldykite `azure.yaml` konfigūraciją, gyvavimo ciklo kablius ir aplinkos kintamuosius | 30 min. |
| **5. Tinkinimas** | Pritaikykite sau | Įjunkite DI paiešką, sekimą ir vertinimą, tada pritaikykite sprendimą savo scenarijui | 45 min. |
| **6. Išteklių šalinimas** | Išvalymas | Saugiai pašalinkite išteklius naudodami `azd down --purge` | 15 min. |
| **7. Apibendrinimas** | Tolesni veiksmai | Apžvelkite pasiekimus ir pagrindines sąvokas bei tęskite mokymosi kelią | 15 min. |

**Praktinio seminaro eiga:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Darbo su praktiniu seminaru pradžia
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Praktinio seminaro mokymosi rezultatai
Baigę praktinį seminarą dalyviai galės:
- **Diegti DI programas gamybinėje aplinkoje**: Naudoti AZD su „Microsoft Foundry“ paslaugomis
- **Įvaldyti kelių agentų architektūras**: Įgyvendinti koordinuotus DI agentų sprendimus
- **Taikyti geriausią saugos praktiką**: Konfigūruoti autentifikavimą ir prieigos valdymą
- **Optimizuoti mastelio didinimą**: Projektuoti ekonomiškus ir našius diegimus
- **Šalinti diegimo triktis**: Savarankiškai spręsti dažnas problemas

#### 📖 Praktinio seminaro ištekliai
- **🎥 Interaktyvus vadovas**: [Praktinio seminaro medžiaga](workshop/README.md) – Mokymosi aplinka naršyklėje
- **📋 Nuoseklios instrukcijos pagal modulius**:
  - [0. Įvadas](workshop/docs/instructions/0-Introduction.md) – Praktinio seminaro apžvalga ir tikslai
  - [1. Pasirinkimas](workshop/docs/instructions/1-Select-AI-Template.md) – Raskite ir pasirinkite DI šablonus
  - [2. Tikrinimas](workshop/docs/instructions/2-Validate-AI-Template.md) – Įdiekite ir patikrinkite šablonus
  - [3. Išskaidymas](workshop/docs/instructions/3-Deconstruct-AI-Template.md) – Susipažinkite su šablono architektūra
  - [4. Konfigūravimas](workshop/docs/instructions/4-Configure-AI-Template.md) – Įvaldykite „azure.yaml“
  - [5. Tinkinimas](workshop/docs/instructions/5-Customize-AI-Template.md) – Pritaikykite savo scenarijui
  - [6. Išteklių šalinimas](workshop/docs/instructions/6-Teardown-Infrastructure.md) – Pašalinkite išteklius
  - [7. Apibendrinimas](workshop/docs/instructions/7-Wrap-up.md) – Apžvalga ir tolesni veiksmai
- **🛠️ DI praktinio seminaro laboratorija**: [DI praktinio seminaro laboratorija](docs/chapter-02-ai-development/ai-workshop-lab.md) – DI skirtos užduotys
- **💡 Greita pradžia**: [Praktinio seminaro paruošimo vadovas](workshop/README.md#browser-based-guide) – Aplinkos konfigūravimas

**Puikiai tinka**: Įmonių mokymams, universitetiniams kursams, savarankiškam mokymuisi ir intensyvioms kūrėjų mokymo programoms.

---

## 📖 Išsamiau: AZD galimybės

Be pagrindinių funkcijų, AZD siūlo galingas galimybes diegti programas gamybinėje aplinkoje:

- **Diegimas pagal šablonus** – Naudokite iš anksto sukurtus dažniausiai pasitaikančių programų šablonus
- **Infrastruktūra kaip kodas** – Valdykite Azure išteklius naudodami Bicep arba Terraform  
- **Integruotos darbo eigos** – Sklandžiai parenkite, diekite ir stebėkite programas
- **Pritaikyta kūrėjams** – Optimizuota kūrėjų produktyvumui ir patirčiai

### **AZD ir „Microsoft Foundry“: puikus derinys DI diegimui**

**Kodėl DI sprendimams verta rinktis AZD?** AZD padeda spręsti pagrindines DI kūrėjų problemas:

- **DI parengti šablonai** – Iš anksto sukonfigūruoti „Microsoft Foundry Models“, „Azure AI Services“ ir ML užduočių šablonai
- **Saugus DI diegimas** – Įtaisytieji DI paslaugų, API raktų ir modelių galinių punktų saugos šablonai  
- **DI šablonai gamybinei aplinkai** – Geriausia praktika, kaip diegti keičiamo mastelio ir ekonomiškas DI programas
- **Išsamios DI darbo eigos** – Nuo modelio kūrimo iki diegimo gamybinėje aplinkoje, taikant tinkamą stebėseną
- **Išlaidų optimizavimas** – Išmanus išteklių paskirstymas ir DI užduočių mastelio keitimo strategijos
- **„Microsoft Foundry“ integracija** – Sklandus ryšys su „Microsoft Foundry“ modelių katalogu ir galiniais punktais

---

## 🎯 Šablonų ir pavyzdžių biblioteka

### Rekomenduojama: „Microsoft Foundry“ šablonai
**Pradėkite čia, jei diegiate DI programas!**

> **Pastaba:** Šie šablonai parodo įvairius DI šablonus. Kai kurie yra išoriniai „Azure Samples“ pavyzdžiai, kiti – vietiniai įgyvendinimai.

| Šablonas | Skyrius | Sudėtingumas | Paslaugos | Tipas |
|----------|---------|------------|----------|------|
| [**Pradėkite naudoti DI pokalbių funkciją**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 2 skyrius | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Išorinis |
| [**Pradėkite naudoti DI agentus**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2 skyrius | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Išorinis |
| [**„Azure Search“ ir „OpenAI“ demonstracija**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2 skyrius | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (numatytoji) + Storage | Išorinis |
| [**Greitoji „OpenAI Chat“ programos pradžia**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2 skyrius | ⭐ | AzureOpenAI + Container Apps + Application Insights | Išorinis |
| [**„Agent OpenAI Python Prompty“**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5 skyrius | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Išorinis |
| [**„Contoso Chat RAG“**](https://github.com/Azure-Samples/contoso-chat) | 8 skyrius | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Išorinis |
| [**Mažmeninės prekybos kelių agentų sprendimas**](examples/retail-scenario.md) | 5 skyrius | ⭐⭐⭐⭐ | Siūloma architektūra ir infrastruktūros karkasas; būtina įgyvendinti programą | **Vietinis projektas** |

### Rekomenduojama: išsamūs mokymosi scenarijai
**Mokymosi šablonai susieti su skyriais; patikrinkite kiekvieno pirminio projekto būseną**

Gruodžio 10 d. `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, ir `contoso-chat` buvo **archyvuoti**
patikrinimo metu, 2026 m. gruodžio 10 d. Toliau pateiktos jų nuorodos yra istorinės nuorodos,
Naudokite
[vietines programas](examples/README.md) arba aktyvų šabloną, kurio būtinas sąlygas
jūs peržiūrėjote. Čia nė vienas išorinis šablonas nėra patvirtintas kaip parengtas gamybinei aplinkai.

| Šablonas | Mokymosi skyrius | Sudėtingumas | Pagrindinė mokymosi tema |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2 skyrius | ⭐ | Pagrindiniai DI diegimo šablonai |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2 skyrius | ⭐⭐ | RAG įgyvendinimas naudojant Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2 skyrius | ⭐⭐ | Agentais pagrįstas pokalbis ir konkrečiam pavyzdžiui skirti vertinimo testai |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5 skyrius | ⭐⭐⭐ | Agentų sistema ir funkcijų iškvietimas |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 8 skyrius | ⭐⭐⭐ | Įmonės DI orkestravimas |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 5 skyrius | ⭐⭐⭐⭐ | Daugelio agentų architektūra su klientų ir atsargų agentais |

### Mokymosi pagal pavyzdžius tipas

> **📌 Vietiniai ir išoriniai pavyzdžiai:**  
> **Vietiniai pavyzdžiai** (šioje saugykloje) = Peržiūrėkite pavyzdžio README, kuriame aprašyta įgyvendinimo būsena ir būtinos sąlygos
> **Išoriniai pavyzdžiai** (Azure pavyzdžiai) = Klonuokite iš susietų saugyklų

#### Vietiniai pavyzdžiai (Paruošta naudoti)
- [**Mažmeninės prekybos kelių agentų sprendimas**](examples/retail-scenario.md) - Architektūros planas su ARM infrastruktūros karkasu
  - Siūlomi klientų ir atsargų agentų vaidmenys
  - Stebėjimą, vertinimą ir programos kodą reikia įgyvendinti ir patikrinti
  - Vien išteklių parengimas nesukuria veikiančios mažmeninės prekybos programos

#### Vietiniai pavyzdžiai – konteinerių programos (2–5 skyriai)
**Išsamūs konteinerių diegimo pavyzdžiai šioje saugykloje:**
- [**Konteinerių programų pavyzdžiai**](examples/container-app/README.md) - Išsamus konteinerinių diegimų vadovas
  - [Paprasta Flask API](../../examples/container-app/simple-flask-api) - Pagrindinė REST API su mastelio mažinimu iki nulio
  - [Mikroservisų architektūra](../../examples/container-app/microservices) - Mokomasis dviejų paslaugų pavyzdys; gamybinės aplinkos paruošimas reikalauja papildomų darbų
  - Greitojo paleidimo, gamybinės aplinkos ir išplėstiniai diegimo šablonai
  - Stebėjimo, saugumo ir išlaidų optimizavimo rekomendacijos

#### Išoriniai pavyzdžiai – paprastos programos (1–2 skyriai)
**Ankstesni pavyzdžiai ir aktyvus konteinerių pavyzdys (prieš naudodami patikrinkite būseną):**
- [Paprasta žiniatinklio programa – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Pagrindiniai diegimo šablonai
- [Statinė svetainė – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Statinio turinio diegimas
- [Konteinerių programa – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API diegimas

#### Išoriniai pavyzdžiai – integravimas su duomenų bazėmis (3–4 skyriai)  
- [Duomenų bazės programa – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Duomenų bazės ryšio šablonai
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverless duomenų darbo eiga

#### Išoriniai pavyzdžiai – išplėstiniai šablonai (4–8 skyriai)
- [Java mikroservisai](https://github.com/Azure-Samples/java-microservices-aca-lab) - Kelių paslaugų architektūros
- [Container Apps užduotys](https://github.com/Azure-Samples/container-apps-jobs) - Foninis apdorojimas  
- [Įmonės ML konvejeris](https://github.com/Azure/mlops-v2) - MLOps pavyzdiniai šablonai; tai nėra iškart naudoti paruoštas AZD šablonas

### Išorinių šablonų rinkiniai
- [**Oficiali AZD šablonų galerija**](https://azure.github.io/awesome-azd/) - Atrinktas oficialių ir bendruomenės šablonų rinkinys
- [**Azure Developer CLI šablonai**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn šablonų dokumentacija
- [**Pavyzdžių katalogas**](examples/README.md) - Vietiniai mokomieji pavyzdžiai su išsamiais paaiškinimais

---

## 📚 Mokymosi ištekliai ir nuorodos

### Trumpi žinynai
- [**Komandų atmintinė**](resources/cheat-sheet.md) - Pagrindinės azd komandos, suskirstytos pagal skyrius
- [**Terminų žodynėlis**](resources/glossary.md) - Azure ir azd terminija  
- [**DUK**](resources/faq.md) - Dažniausi klausimai, suskirstyti pagal mokymosi skyrius
- [**Mokymosi vadovas**](resources/study-guide.md) - Išsamios praktinės užduotys

### Praktiniai seminarai
- [**DI seminaro laboratorija**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Paruoškite DI sprendimus diegti naudojant AZD (2–3 valandos)
- [**Interaktyvus seminaras**](workshop/README.md) - 8 modulių vedamos užduotys su MkDocs ir GitHub Codespaces
  - Eiga: Įvadas → Pasirinkimas → Tikrinimas → Išskaidymas → Konfigūravimas → Tinkinimas → Išardymas → Apibendrinimas

### Išoriniai mokymosi ištekliai
- [Azure Developer CLI dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure architektūros centras](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure kainų skaičiuoklė](https://azure.microsoft.com/pricing/calculator/)
- [Azure paslaugų būsena](https://status.azure.com/)

### DI agentų įgūdžiai jūsų redaktoriui
- [**Microsoft Azure įgūdžiai svetainėje skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 atviri agentų įgūdžiai, skirti Azure DI, Foundry, diegimui, diagnostikai, išlaidų optimizavimui ir kt. Įdiekite juos į GitHub Copilot, Cursor, Claude Code ar bet kurį palaikomą agentą:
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
<summary><strong>❌ „Išteklius jau yra“ arba pavadinimų konfliktai</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Šablono diegimas trunka per ilgai</strong></summary>

**Įprasta laukimo trukmė:**
- Paprasta žiniatinklio programa: 5–10 minučių
- Programa su duomenų baze: 10–15 minučių
- DI programos: 15–25 minutės (OpenAI parengimas trunka ilgai)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Prieiga uždrausta“ arba „Draudžiama“</strong></summary>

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
- **Su DI susijusios problemos:** [DI trikčių šalinimas](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Derinimo vadovas:** [Derinimas žingsnis po žingsnio](docs/chapter-07-troubleshooting/debugging.md)
- **Gaukite pagalbos:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kurso baigimas ir sertifikavimas

### Pažangos stebėjimas
Stebėkite mokymosi pažangą kiekviename skyriuje:

- [ ] **1 skyrius**: Pagrindai ir greitasis paleidimas ✅
- [ ] **2 skyrius**: DI prioritetą teikiantis kūrimas ✅  
- [ ] **3 skyrius**: Konfigūravimas ir autentifikavimas ✅
- [ ] **4 skyrius**: Infrastruktūra kaip kodas ir diegimas ✅
- [ ] **5 skyrius**: DI sprendimai su keliais agentais ✅
- [ ] **6 skyrius**: Tikrinimas ir planavimas prieš diegimą ✅
- [ ] **7 skyrius**: Trikčių šalinimas ir derinimas ✅
- [ ] **8 skyrius**: Gamybinės aplinkos ir įmonės šablonai ✅

### Mokymosi patikrinimas
Baigę kiekvieną skyrių, patikrinkite žinias:
1. **Praktinė užduotis**: Atlikite skyriaus praktinį diegimą
2. **Žinių patikrinimas**: Peržiūrėkite savo skyriaus DUK skiltį
3. **Diskusija bendruomenėje**: Pasidalykite patirtimi Azure Discord bendruomenėje
4. **Kitas skyrius**: Pereikite prie kito sudėtingumo lygio

### Kurso baigimo nauda
Baigę visus skyrius, turėsite:
- **Gamybinės aplinkos patirties**: Įdiegę tikras DI programas į Azure
- **Profesinių įgūdžių**: Įmonės poreikiams pritaikytų diegimo gebėjimų  
- **Bendruomenės pripažinimo**: Aktyvaus Azure kūrėjų bendruomenės nario statusą
- **Karjeros galimybių**: Paklausių AZD ir DI diegimo žinių

---

## 🤝 Bendruomenė ir pagalba

### Gaukite pagalbos ir palaikymo
- **Techninės problemos**: [Praneškite apie klaidas ir siūlykite funkcijas](https://github.com/microsoft/azd-for-beginners/issues)
- **Mokymosi klausimai**: [Microsoft Azure Discord bendruomenė](https://discord.gg/microsoft-azure) ir [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pagalba DI klausimais**: Prisijunkite prie [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentacija**: [Oficiali Azure Developer CLI dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord bendruomenės įžvalgos

**Bendruomenės aptariamos temos:**
- Kelių paslaugų diegimas, kredencialų tvarkymas ir pasirengimas gamybinei aplinkai
- Su DI susiję šablonai, trikčių šalinimo vadovai ir geriausios praktikos

**Prisijunkite prie mūsų bendruomenės ir:**
- Dalinkitės AZD + DI patirtimi ir gaukite pagalbos
- Gaukite išankstinę prieigą prie naujų DI šablonų
- Prisidėkite prie geriausios DI diegimo praktikos
- Darykite įtaką būsimų DI + AZD funkcijų kūrimui

### Prisidėjimas prie kurso
Laukiame jūsų indėlio! Perskaitykite mūsų [Prisidėjimo vadovą](CONTRIBUTING.md) kuriame rasite informacijos apie:
- **Turinio tobulinimas**: Patobulinkite esamus skyrius ir pavyzdžius
- **Nauji pavyzdžiai**: Pridėkite realių scenarijų ir šablonų  
- **Vertimas**: Padėkite palaikyti kelių kalbų palaikymą
- **Pranešimai apie klaidas**: Pagerinkite tikslumą ir aiškumą
- **Bendruomenės standartai**: Laikykitės mūsų įtraukios bendruomenės gairių

---

## 📄 Informacija apie kursą

### Licencija
Šiam projektui taikoma MIT licencija – daugiau informacijos rasite faile [LICENSE](../../LICENSE) .

### Susiję Microsoft mokymosi ištekliai

Mūsų komanda rengia ir kitus išsamius mokymosi kursus:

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
[![DI agentai pradedantiesiems](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatyvinio DI serija
[![Generatyvinis DI pradedantiesiems](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis DI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis DI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis DI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pagrindiniai mokymosi kursai
[![Mašininis mokymasis pradedantiesiems](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Duomenų mokslas pradedantiesiems](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![DI pradedantiesiems](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetinis saugumas pradedantiesiems](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Žiniatinklio kūrimas pradedantiesiems](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Daiktų internetas pradedantiesiems](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR kūrimas pradedantiesiems](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot serija
[![Copilot programuojant su DI pagalba](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot, skirtas C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot nuotykis](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurso navigacija

**🚀 Pasiruošę pradėti mokytis?**

**Pradedantiesiems**: Pradėkite nuo [1 skyriaus: pagrindų ir greitos pradžios](#-chapter-1-foundation--quick-start)  
**DI kūrėjams**: Pereikite prie [2 skyriaus: DI pagrįsto kūrimo](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Patyrusiems kūrėjams**: Pradėkite nuo [3 skyriaus: konfigūravimo ir autentifikavimo](#️-chapter-3-configuration--authentication)

**Tolesni veiksmai**: [Pradėkite 1 skyrių – AZD pagrindai](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->