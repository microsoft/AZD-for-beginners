# AZD za početnike: strukturirano putovanje učenja

![AZD za početnike](../../translated_images/hr/azdbeginners.5527441dd9f74068.webp) 

[![Promatrači na GitHubu](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Račvanja na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Zvjezdice na GitHubu](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatski prijevodi (Uvijek ažurno)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bugarski](../bg/README.md) | [Burmanski (Mjanmar)](../my/README.md) | [Kineski (Pojednostavljeni)](../zh-CN/README.md) | [Kineski (Tradicionalni, Hong Kong)](../zh-HK/README.md) | [Kineski (Tradicionalni, Makao)](../zh-MO/README.md) | [Kineski (Tradicionalni, Tajvan)](../zh-TW/README.md) | [Hrvatski](./README.md) | [Češki](../cs/README.md) | [Danski](../da/README.md) | [Nizozemski](../nl/README.md) | [Estonski](../et/README.md) | [Finski](../fi/README.md) | [Francuski](../fr/README.md) | [Njemački](../de/README.md) | [Grčki](../el/README.md) | [Hebrejski](../he/README.md) | [Hindi](../hi/README.md) | [Mađarski](../hu/README.md) | [Indonezijski](../id/README.md) | [Talijanski](../it/README.md) | [Japanski](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerski](../km/README.md) | [Korejski](../ko/README.md) | [Litavski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalamski](../ml/README.md) | [Marati](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigerijski pidžin](../pcm/README.md) | [Norveški](../no/README.md) | [Perzijski (Farsi)](../fa/README.md) | [Poljski](../pl/README.md) | [Portugalski (Brazil)](../pt-BR/README.md) | [Portugalski (Portugal)](../pt-PT/README.md) | [Pandžapski (Gurmukhi)](../pa/README.md) | [Rumunjski](../ro/README.md) | [Ruski](../ru/README.md) | [Srpski (Ćirilica)](../sr/README.md) | [Slovački](../sk/README.md) | [Slovenski](../sl/README.md) | [Španjolski](../es/README.md) | [Svahili](../sw/README.md) | [Švedski](../sv/README.md) | [Tagalog (Filipinski)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajlandski](../th/README.md) | [Turski](../tr/README.md) | [Ukrajinski](../uk/README.md) | [Urdu](../ur/README.md) | [Vijetnamski](../vi/README.md)

> **Radije klonirate lokalno??**
>
> Ovo spremište sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Da biste klonirali spremište bez prijevoda, upotrijebite djelomično preuzimanje:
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
> Tako ćete dobiti sve što vam je potrebno za dovršetak tečaja, uz mnogo brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novosti u azd-u

> **Osnovna provjera uzoraka (2026-12-10):** Najnovije stabilno izdanje osnovnih komponenti je
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Ovo izdanje mijenja zamjenu varijabli okruženja kako bi se sačuvali navodnici, obrnute kose crte,
> i novi redovi u parametrima Bicep/i Terraform. Postojeći cjevovodi trebali bi se ponovno pokrenuti
> `azd pipeline config` i pregledati generirane promjene. Nova
> `azd infra generate` podrška za pružatelje proširenja i dalje je **u pretpregledu**.
> Pogledajte [zapis provjere uzoraka](examples/VALIDATION.md) da biste saznali što je doista
> provjereno; pregled izdanja nije dokaz uspješne implementacije u oblaku.

### Što prosinačke provjere uzoraka znače za vaše učenje

Započnite s [četiri uzorka lokalnih aplikacija](examples/README.md), za koje postoje
datirani dokazi provjere u Azureu. Prošli su i pozivi za maloprodajni inventar i ugrađivanja,
no potpuna maloprodajna implementacija u više regija i dalje je blokirana;
njezini su spremnici samo rezervna mjesta, a ne funkcionalna aplikacija s više agenata.

Potpuna slika Bookworma [dev-kontejnera](docs/chapter-01-foundation/dev-containers.md)
uspješno se izrađuje. Zadana obrada nakon stvaranja naišla je na pogreške TLS-a javnog PyPI-ja na mreži za provjeru;
izričito navedeno zrcalo s provjerom certifikata dovršilo je postavljanje. Među deset fiksiranih
vanjskih spremišta, prošlo je 11 od 20 provjera testiranja/izrade komponenti, a devet
ih je i dalje blokirano. Ovi rezultati ne potvrđuju vanjske implementacije u Azureu.
Upotrijebite [vodič za učenje](resources/study-guide.md) za plan vježbanja, a
[zapis provjere](examples/VALIDATION.md) za točne dokaze i ograničenja.

> 📌 **Novosti o općoj dostupnosti Foundryja (2026-11-09):** Paket **`microsoft.foundry` 1.0 općenito je dostupan**, objavljeno je [5. studenoga 2026.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Upotrijebite **`azd >= 1.37.0`** i instalirajte ga pomoću `azd ext install microsoft.foundry`. Slijedite [upute za korištenje hostiranog agenta](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) za postavljanje, lokalno testiranje i implementaciju. Ovo se ažuriranje temelji na objavljenim smjernicama, a ne na aktivnoj implementaciji u Azureu; opća dostupnost paketa ne znači da su sve neobavezne značajke, proširenja ili SDK-ovi općenito dostupni.

Azure Developer CLI podržava mnoge vrste aplikacija, uključujući web-aplikacije, API-je i AI agente, putem podržanih hostova, predložaka i proširenja.

Evo što to znači za vas:

- **Paket za razvoj u Foundryju općenito je dostupan.** `microsoft.foundry` instalira sedam osnovnih proširenja, uključujući agente, projekte i Agent Inspector. Kod agenta i postavke implementacije ostaju zajedno u `azure.yaml`.
- **Najprije testirajte lokalno, a zatim implementirajte svoj kod.** Upotrijebite `azd ai agent init --deploy-mode code`, `azd provision`i `azd ai agent run` za pregled lokalnih zahtjeva i odgovora. Zatim upotrijebite `azd deploy` za udaljenu izgradnju u Foundryju, bez lokalne izrade spremnika.
- **Zasebno mjerite kvalitetu.** Instalirajte **`azure.ai.evaluations`** za `azd ai eval generate`, `init`i `run start`; nije uključen u paket. Provjerene skupove podataka i rubrike držite uz svoj kod. Za starije projekte slijedite [vodič za migraciju evaluacije i optimizacije](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Ponovno upotrijebite konfiguraciju u CI//CD-u.** Nakon uspješnog `azd up`, konfigurirajte cjevovod pomoću `azd pipeline config`. Instalirajte paket na izvršitelju i zadržite generirane postavke provjere autentičnosti i okruženja.
- **Jednostavnije osnove za svakodnevni rad.** Nedavna izdanja učinila su `azd init` idempotentnim (i sigurnim za ponovno pokretanje), omogućila su da se `azd auth login` automatski uklone zastarjeli tokeni te dodala praktičan `azd tool` upit za prvo postavljanje.
- **Osnovni tijek rada nije se promijenio.** Bez obzira na to implementirate li aplikaciju za popis obveza, mikrouslugu ili AI rješenje s više agenata, naredbe su iste.

> **Napomena za korisnike Aspirea:** Microsoft sada proizvod naziva jednostavno **Aspire** (prije „.NET Aspire”). Podrška za Aspire u azd-u nije se promijenila — ažuriran je samo naziv.

Ako ste već koristili azd, podrška za AI prirodno ga nadopunjuje — nije riječ o zasebnom alatu ni naprednom programu. Ako tek počinjete, naučit ćete jedan tijek rada koji funkcionira za sve.

---

## 🚀 Što je Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** je alat naredbenog retka prilagođen razvojnim inženjerima koji olakšava implementaciju aplikacija u Azureu. Umjesto da ručno stvarate i povezujete desetke resursa Azurea, cijele aplikacije možete implementirati jednom naredbom.

### Čarolija naredbe `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Predložak sadržava aplikaciju i konfiguraciju infrastrukture. Za uspješnu implementaciju i dalje su potrebne podržane usluge/i modeli, dostatna kvota i dopuštenja, ispravni ulazni podaci te provjera implementirane aplikacije. `azd up` ne čini predložak automatski sigurnim, usklađenim s propisima ni spremnim za produkciju.

---

## ❓ Azure Developer CLI i Azure CLI: u čemu je razlika?

To je najčešće pitanje koje postavljaju početnici. Evo jednostavnog odgovora:

| Značajka | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Namjena** | Upravljanje pojedinačnim resursima Azurea | Implementacija cjelovitih aplikacija |
| **Pristup** | Usmjeren na infrastrukturu | Usmjeren na aplikacije |
| **Primjer** | `az webapp create --name myapp...` | `azd up` |
| **Krivulja učenja** | Potrebno je poznavati usluge Azurea | Dovoljno je poznavati svoju aplikaciju |
| **Najprikladnije za** | DevOps, infrastrukturu | Razvojne inženjere, izradu prototipova |

### Jednostavna usporedba

- **Azure CLI** je poput posjedovanja svih alata za gradnju kuće — čekića, pila i čavala. Možete izgraditi bilo što, ali morate poznavati graditeljstvo.
- **Azure Developer CLI** je poput angažiranja izvođača radova — opišete što želite, a on se pobrine za izgradnju.

### Kada što upotrijebiti

| Scenarij | Upotrijebite |
|----------|----------|
| „Želim brzo implementirati svoju web-aplikaciju” | `azd up` |
| „Trebam stvoriti samo račun za pohranu” | `az storage account create` |
| „Izrađujem cjelovitu AI aplikaciju” | `azd init --template azure-search-openai-demo` |
| „Trebam otkloniti pogrešku u određenom resursu Azurea” | `az resource show` |
| „Želim implementirati u svoje konfigurirano produkcijsko okruženje” | Prije toga pregledajte konfiguraciju, pristup, troškove i operativne kontrole `azd up --environment production` |

### Rade zajedno!

AZD i Azure CLI imaju zasebnu provjeru autentičnosti i konfiguraciju. Za AZD upotrijebite `azd auth login` , a `az login` kad su za određenu kuku ili dijagnostičku naredbu izričito potrebni Azure CLI. Možete upotrebljavati oba:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Pronađite predloške u Awesome AZD-u

Nemojte počinjati od nule! **Awesome AZD** zajednička je zbirka predložaka spremnih za implementaciju:

| Resurs | Opis |
|----------|-------------|
| 🔗 [**Galerija Awesome AZD**](https://azure.github.io/awesome-azd/) | Pregledajte više od 200 predložaka i implementirajte ih jednim klikom |
| 🔗 [**Pošaljite predložak**](https://github.com/Azure/awesome-azd/issues) | Doprinesite zajednici vlastitim predloškom |
| 🔗 [**GitHub spremište**](https://github.com/Azure/awesome-azd) | Označite zvjezdicom i istražite izvorni kod |

### Popularni AI predlošci iz Awesome AZD-a

Odaberite jedan predložak i smjestite ga u zaseban prazan direktorij; naredbe u nastavku predstavljaju alternative. Završni `.` inicijalizira taj direktorij.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Početak u 3 koraka

Prije početka provjerite je li vaše računalo spremno za predložak koji želite implementirati:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ako neka obavezna provjera ne prođe, najprije riješite problem, a zatim nastavite s brzim početkom.

### 1. korak: instalirajte AZD (2 minute)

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

### 2. korak: provjerite autentičnost za AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Ako niste sigurni koja vam je opcija potrebna, slijedite cijeli postupak postavljanja u odjeljku [Instalacija i postavljanje](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. korak: implementirajte svoju prvu aplikaciju

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Očekujte: HTTP 200 s `"status": "healthy"`. Poruka o dovršetku implementacije
sama po sebi nije dokaz da aplikacija radi. Stariji `todo-nodejs-mongo`
predložak je arhiviran; za ovaj brzi početak upotrijebite održavani lokalni primjer.

### Čišćenje resursa (Nemojte zaboraviti!)

```bash
# Review the resources before confirming their removal
azd down
```

Pokrenite čišćenje iz direktorija odabranog primjera i prije potvrde provjerite točno okruženje
i grupu resursa. Provjerite je li uklanjanje dovršeno u Azureu; slanje zahtjeva za
brisanje ne znači da je brisanje dovršeno. Ponovno upotrijebljeni resursi Foundryja i implementacije ARM-a za maloprodaju
zahtijevaju zaseban pregled [čišćenja](examples/README.md#cleanup).
Nemojte uključivati vjerodajnice, privatne identifikatore računa/i ispise okruženja
u commitove, probleme i zahtjeve za povlačenje.

---

## 📚 Kako se koristiti ovim tečajem

Ovaj je tečaj osmišljen za **postupno učenje** – počnite ondje gdje vam odgovara i napredujte vlastitim tempom:

| Vaše iskustvo | Počnite ovdje |
|-----------------|------------|
| **Potpuni ste početnik u Azureu** | [Poglavlje 1: Osnove](#-chapter-1-foundation--quick-start) |
| **Poznajete Azure, ali ste novi u AZD-u** | [Poglavlje 1: Osnove](#-chapter-1-foundation--quick-start) |
| **Želite implementirati aplikacije s umjetnom inteligencijom** | [Poglavlje 2: Razvoj s umjetnom inteligencijom na prvom mjestu](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Želite praktično iskustvo** | [🎓 Interaktivna radionica](workshop/README.md) – vođeni laboratorij od 3 do 4 sata |
| **Trebaju vam obrasci za produkciju** | [Poglavlje 8: Produkcija i poduzeća](#-chapter-8-production--enterprise-patterns) |

### Brzo postavljanje

1. **Izradite fork ovog repozitorija**: [![forkove na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonirajte ga**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Zatražite pomoć**: [Azure Discord zajednica](https://discord.com/invite/ByRwuEEgH4)

> **Radije biste klonirali lokalno??**

> Ovaj repozitorij sadrži više od 50 prijevoda na različite jezike, što znatno povećava veličinu preuzimanja. Da biste klonirali repozitorij bez prijevoda, upotrijebite sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Tako ćete dobiti sve što vam je potrebno za dovršetak tečaja, uz znatno brže preuzimanje.


## Pregled tečaja

Ovladati alatom Azure Developer CLI (azd) kroz strukturirana poglavlja osmišljena za postupno učenje. **Poseban naglasak na implementaciji aplikacija s umjetnom inteligencijom uz integraciju Microsoft Foundryja.**

### Zašto je ovaj tečaj ključan za suvremene programere

Programerima koji implementiraju radna opterećenja umjetne inteligencije često su potrebne upute o sljedećem:
- Složene arhitekture umjetne inteligencije s više servisa
- Najbolje prakse za implementaciju umjetne inteligencije u produkciju  
- Integracija i konfiguracija servisa Azure AI
- Optimizacija troškova za radna opterećenja umjetne inteligencije
- Rješavanje problema specifičnih za implementaciju umjetne inteligencije

### Ciljevi učenja

Po završetku ovog strukturiranog tečaja moći ćete:
- **Ovladati osnovama AZD-a**: Temeljni koncepti, instalacija i konfiguracija
- **Implementirati aplikacije s umjetnom inteligencijom**: Koristiti AZD sa servisima Microsoft Foundry
- **Implementirati infrastrukturu kao kod**: Upravljati resursima Azurea pomoću predložaka Bicep
- **Otklanjati poteškoće pri implementaciji**: Rješavati česte probleme i otklanjati pogreške
- **Optimizirati za produkciju**: Sigurnost, skaliranje, nadzor i upravljanje troškovima
- **Izrađivati rješenja s više agenata**: Implementirati složene arhitekture umjetne inteligencije

## Prije početka: računi, pristup i preduvjeti

Prije nego što započnete 1. poglavlje, pripremite sljedeće. Koraci instalacije u nastavku ovog vodiča pretpostavljaju da ste već riješili ove osnovne preduvjete.

- **Pretplata na Azure**: Možete upotrijebiti postojeću pretplatu s posla ili svoj osobni račun, odnosno izraditi [besplatnu probnu verziju](https://aka.ms/azurefreetrial) za početak.
- **Dozvola za stvaranje resursa Azurea**: Za većinu vježbi trebali biste imati barem razinu pristupa **Suradnik** u ciljanoj pretplati ili grupi resursa. U nekim se poglavljima može pretpostaviti i da možete stvarati grupe resursa, upravljane identitete i dodjele RBAC uloga.
- [**GitHub račun**](https://github.com): Koristan je za izradu forka repozitorija, praćenje vlastitih promjena i korištenje GitHub Codespacesa tijekom radionice.
- **Preduvjeti za izvršavanje predložaka**: Za neke su predloške potrebni lokalni alati kao što su Node.js, Python, Java ili Docker. Prije početka pokrenite provjeru valjanosti postavljanja kako biste na vrijeme uočili nedostajuće alate.
- **Osnovno poznavanje terminala**: Ne morate biti stručnjak, ali trebali biste se snalaziti u izvođenju naredbi kao što su `git clone`, `azd auth login`, i `azd up`.

> **Rad u poslovnoj pretplati?**
> Ako vaše okruženje Azureom upravlja administrator, unaprijed provjerite možete li implementirati resurse u pretplatu ili grupu resursa koju namjeravate koristiti. Ako ne možete, prije početka zatražite izoliranu pretplatu ili pristup s ulogom Suradnik.

> **Novi ste u Azureu??**
> Za početak upotrijebite vlastitu probnu pretplatu za Azure ili pretplatu s plaćanjem prema potrošnji na adresi https://aka.ms/azurefreetrial kako biste mogli dovršiti sve vježbe bez čekanja na odobrenja na razini klijenta.

## 🗺️ Pregled tečaja: brza navigacija po poglavljima

Svako poglavlje ima namjenski README s ciljevima učenja, brzim počecima i vježbama:

| Poglavlje | Tema | Lekcije | Trajanje | Složenost |
|---------|-------|---------|----------|------------|
| **[Pog. 1: Osnove](docs/chapter-01-foundation/README.md)** | Početak rada | [Osnove AZD-a](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalacija](docs/chapter-01-foundation/installation.md) &#124; [Prvi projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Pog. 2: Razvoj s umjetnom inteligencijom](docs/chapter-02-ai-development/README.md)** | Aplikacije s umjetnom inteligencijom na prvom mjestu | [Integracija Foundryja](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenti umjetne inteligencije](docs/chapter-02-ai-development/agents.md) &#124; [Implementacija modela](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Radionica](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 sata | ⭐⭐ |
| **[Pog. 3: Konfiguracija](docs/chapter-03-configuration/README.md)** | Provjera autentičnosti i sigurnost | [Konfiguracija](docs/chapter-03-configuration/configuration.md) &#124; [Provjera autentičnosti i sigurnost](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Pog. 4: Infrastruktura](docs/chapter-04-infrastructure/README.md)** | IaC i implementacija | [Vodič za implementaciju](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Omogućavanje resursa](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 h | ⭐⭐⭐ |
| **[Pog. 5: Više agenata](docs/chapter-05-multi-agent/README.md)** | Rješenja s agentima umjetne inteligencije | [Scenarij maloprodaje](examples/retail-scenario.md) &#124; [Obrasci koordinacije](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 sata | ⭐⭐⭐⭐ |
| **[Pog. 6: Prije implementacije](docs/chapter-06-pre-deployment/README.md)** | Planiranje i provjera valjanosti | [Prethodne provjere](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planiranje kapaciteta](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Odabir SKU-a](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 sat | ⭐⭐ |
| **[Pog. 7: Otklanjanje poteškoća](docs/chapter-07-troubleshooting/README.md)** | Otklanjanje pogrešaka i rješavanje problema | [Česti problemi](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Otklanjanje pogrešaka](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemi s umjetnom inteligencijom](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 h | ⭐⭐ |
| **[Pog. 8: Produkcija](docs/chapter-08-production/README.md)** | Obrasci za poduzeća | [Prakse za produkciju](docs/chapter-08-production/production-ai-practices.md) | 2–3 sata | ⭐⭐⭐⭐ |
| **[🎓 Radionica](workshop/README.md)** | Praktični laboratorij | [Uvod](workshop/docs/instructions/0-Introduction.md) &#124; [Odabir](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Provjera valjanosti](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Raščlamba](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguracija](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Prilagodba](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Uklanjanje](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Zaključak](workshop/docs/instructions/7-Wrap-up.md) | 3–4 sata | ⭐⭐ |

**Ukupno trajanje tečaja:** ~10–14 sati | **Napredak u vještinama:** Od početnika do spremnosti za produkciju

---

## 📚 Poglavlja za učenje

*Odaberite put učenja na temelju svojeg iskustva i ciljeva*

### 🚀 Poglavlje 1: Osnove i brzi početak
**Preduvjeti**: Pretplata na Azure, osnovno poznavanje naredbenog retka  
**Trajanje**: 30–45 minuta  
**Složenost**: ⭐

#### Što ćete naučiti
- Razumjeti osnove alata Azure Developer CLI
- Instalirati AZD na svojoj platformi
- Uspješno implementirati svoju prvu aplikaciju

#### Resursi za učenje
- **🎯 Počnite ovdje**: [Što je Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorija**: [Osnove AZD-a](docs/chapter-01-foundation/azd-basics.md) – temeljni koncepti i terminologija
- **⚙️ Postavljanje**: [Instalacija i postavljanje](docs/chapter-01-foundation/installation.md) – vodiči za pojedine platforme
- **🛠️ Praktični rad**: [Vaš prvi projekt](docs/chapter-01-foundation/first-project.md) – vodič korak po korak
- **📋 Brzi priručnik**: [Sažetak naredbi](resources/cheat-sheet.md)

#### Praktične vježbe
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Ishod poglavlja**: Uspješno implementirati jednostavnu web-aplikaciju na Azureu pomoću AZD-a

**✅ Provjera uspjeha:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Uloženo vrijeme:** 30–45 minuta  
**📈 Razina vještina nakon poglavlja:** Moći samostalno implementirati osnovne aplikacije

---

### 🤖 Poglavlje 2: Razvoj s umjetnom inteligencijom na prvom mjestu (Preporučuje se programerima koji rade s umjetnom inteligencijom)
**Preduvjeti**: Dovršeno 1. poglavlje  
**Trajanje**: 1–2 sata  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Integrirati Microsoft Foundry s AZD-om
- Implementirati aplikacije koje pokreće umjetna inteligencija
- Razumjeti konfiguracije servisa umjetne inteligencije

#### Resursi za učenje
- **🎯 Počnite ovdje**: [Integracija Microsoft Foundryja](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenti umjetne inteligencije**: [Vodič za agente umjetne inteligencije](docs/chapter-02-ai-development/agents.md) – implementirati inteligentne agente pomoću AZD-a
- **📖 Obrasci**: [Implementacija modela umjetne inteligencije](docs/chapter-02-ai-development/ai-model-deployment.md) – implementirati modele umjetne inteligencije i upravljati njima
- **🛠️ Radionica**: [Laboratorij radionice o umjetnoj inteligenciji](docs/chapter-02-ai-development/ai-workshop-lab.md) – pripremiti rješenja umjetne inteligencije za AZD
- **🎥 Interaktivni vodič**: [Materijali radionice](workshop/README.md) – učenje u pregledniku uz MkDocs * Okruženje DevContainer
- **📋 Predlošci**: [Predlošci Microsoft Foundryja](#featured-microsoft-foundry-templates)
- **📝 Primjeri**: [Primjeri implementacije pomoću AZD-a](examples/README.md)

#### Praktične vježbe
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Ishod poglavlja**: Implementirati i konfigurirati aplikaciju za čavrljanje koju pokreće umjetna inteligencija, s mogućnostima RAG-a

**✅ Provjera uspjeha:**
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

**📊 Uloženo vrijeme:** 1–2 sata  
**📈 Razina vještina nakon poglavlja:** Moći implementirati aplikacije umjetne inteligencije za učenje i prepoznati dodatne zahtjeve za spremnost za produkciju
**💰 Svijest o troškovima:** Razumjeti $80-150/mjesečne troškove razvoja, $300-3500/mjesečne troškove produkcije

#### 💰 Razmatranja troškova implementacije umjetne inteligencije

**Razvojno okruženje (Procijenjeno $80-150/mjesečno):**
- Modeli Microsoft Foundryja (Plaćanje prema potrošnji): $0-50/mjesečno (na temelju upotrebe tokena)
- AI Search (Osnovna razina): $75/mjesečno
- Container Apps (Potrošnja): $0-20/mjesečno
- Pohrana (Standardna): $1-5/mjesečno

**Produkcijsko okruženje (Procijenjeno $300-3,500+/mjesečno):**
- Modeli Microsoft Foundryja (PTU za dosljedne performanse): $3,000+/mjesečno ILI plaćanje prema potrošnji uz velik obujam
- AI Search (Standardna razina): $250/mjesečno
- Container Apps (Namjenski): $50-100/mjesečno
- Application Insights: $5-50/mjesečno
- Pohrana (Premium): $10-50/mjesečno

**💡 Savjeti za optimizaciju troškova:**
- Provjerite cijene izvođenja modela i kredite dostupne za vaš račun; Azure OpenAI ne uključuje univerzalnu besplatnu mjesečnu kvotu od 50 000 tokena
- Pokrenite `azd down` da biste izbrisali resurse kada vam više ne budu potrebni, nakon što provjerite odabrano okruženje
- Započnite s naplatom na temelju potrošnje, a na PTU prijeđite samo za produkciju
- Upotrijebite `azd provision --preview` za pregled planirane infrastrukture, a zatim izračunajte cijenu dobivenih resursa pomoću kalkulatora cijena Azurea
- Omogućite automatsko skaliranje: plaćajte samo stvarnu upotrebu

**Praćenje troškova:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Poglavlje 3: Konfiguracija i provjera autentičnosti
**Preduvjeti**: Dovršeno 1. poglavlje  
**Trajanje**: 45–60 minuta  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Konfiguriranje i upravljanje okruženjima
- Najbolje prakse za provjeru autentičnosti i sigurnost
- Imenovanje i organizacija resursa

#### Materijali za učenje
- **📖 Konfiguracija**: [Vodič za konfiguraciju](docs/chapter-03-configuration/configuration.md) - Postavljanje okruženja
- **🔐 Sigurnost**: [Obrasci provjere autentičnosti i upravljani identitet](docs/chapter-03-configuration/authsecurity.md) - Obrasci provjere autentičnosti
- **📝 Primjeri**: [Primjer aplikacije za bazu podataka](examples/database-app/README.md) - Primjeri AZD-a za baze podataka

#### Praktične vježbe
- Konfigurirajte više okruženja (razvojno, testno, produkcijsko)
- Postavite provjeru autentičnosti pomoću upravljanog identiteta
- Implementirajte konfiguracije specifične za okruženje

**💡 Ishod poglavlja**: Upravljajte višestrukim okruženjima uz odgovarajuću provjeru autentičnosti i sigurnost

---

### 🏗️ Poglavlje 4: Infrastruktura kao kod i implementacija
**Preduvjeti**: Dovršena poglavlja 1–3  
**Trajanje**: 1–1,5 sati  
**Složenost**: ⭐⭐⭐

#### Što ćete naučiti
- Napredni obrasci implementacije
- Infrastruktura kao kod uz Bicep
- Strategije dodjele resursa

#### Materijali za učenje
- **📖 Implementacija**: [Vodič za implementaciju](docs/chapter-04-infrastructure/deployment-guide.md) - Cjeloviti tijekovi rada
- **🏗️ Dodjela resursa**: [Dodjela resursa](docs/chapter-04-infrastructure/provisioning.md) - Upravljanje resursima Azurea
- **📝 Primjeri**: [Primjer aplikacije u spremniku](../../examples/container-app) - Implementacije u spremnicima

#### Praktične vježbe
- Izradite prilagođene predloške Bicep
- Implementirajte aplikacije s više usluga
- Implementirajte strategije implementacije blue-green

**💡 Ishod poglavlja**: Implementirajte složene aplikacije s više usluga pomoću prilagođenih predložaka infrastrukture

---

### 🎯 Poglavlje 5: Rješenja umjetne inteligencije s više agenata (Napredno)
**Preduvjeti**: Dovršena poglavlja 1–2  
**Trajanje**: 2–3 sata  
**Složenost**: ⭐⭐⭐⭐

#### Što ćete naučiti
- Arhitekturni obrasci za više agenata
- Orkestracija i koordinacija agenata
- Implementacije umjetne inteligencije spremne za produkciju

#### Materijali za učenje
- **🤖 Istaknuti dizajn**: [Rješenje za maloprodaju s više agenata](examples/retail-scenario.md) - Arhitekturni nacrt, a ne cjelovita aplikacija
- **🛠️ Predlošci ARM**: [Paket predložaka ARM](../../examples/retail-multiagent-arm-template) - Osnova infrastrukture; provjerite preduvjete i nedostajuće komponente aplikacije
- **📖 Arhitektura**: [Obrasci koordinacije više agenata](docs/chapter-06-pre-deployment/coordination-patterns.md) - Obrasci

#### Praktične vježbe
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Ishod poglavlja**: Razumijte dizajn sustava s više agenata i prepoznajte implementaciju, provjeru valjanosti i operativni rad potreban povrh osnove infrastrukture

---

### 🔍 Poglavlje 6: Provjera valjanosti i planiranje prije implementacije
**Preduvjeti**: Dovršeno poglavlje 4  
**Trajanje**: 1 sat  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Planiranje kapaciteta i provjera resursa
- Strategije odabira SKU-ova
- Provjere prije pokretanja i automatizacija

#### Materijali za učenje
- **📊 Planiranje**: [Planiranje kapaciteta](docs/chapter-06-pre-deployment/capacity-planning.md) - Provjera resursa
- **💰 Odabir**: [Odabir SKU-ova](docs/chapter-06-pre-deployment/sku-selection.md) - Isplativi odabiri
- **✅ Provjera valjanosti**: [Provjere prije pokretanja](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatizirane skripte

#### Praktične vježbe
- Pokrenite skripte za provjeru kapaciteta
- Optimizirajte odabir SKU-ova radi smanjenja troškova
- Implementirajte automatizirane provjere prije implementacije

**💡 Ishod poglavlja**: Provjerite valjanost i optimizirajte implementacije prije njihova pokretanja

---

### 🚨 Poglavlje 7: Otklanjanje poteškoća i ispravljanje pogrešaka
**Preduvjeti**: Dovršeno bilo koje poglavlje o implementaciji  
**Trajanje**: 1–1,5 sati  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Sustavni pristupi ispravljanju pogrešaka
- Uobičajeni problemi i rješenja
- Otklanjanje poteškoća specifičnih za umjetnu inteligenciju

#### Materijali za učenje
- **🔧 Uobičajeni problemi**: [Uobičajeni problemi](docs/chapter-07-troubleshooting/common-issues.md) - Česta pitanja i rješenja
- **🕵️ Ispravljanje pogrešaka**: [Vodič za ispravljanje pogrešaka](docs/chapter-07-troubleshooting/debugging.md) - Strategije korak po korak
- **🤖 Problemi s umjetnom inteligencijom**: [Otklanjanje poteškoća specifičnih za umjetnu inteligenciju](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemi s uslugama umjetne inteligencije

#### Praktične vježbe
- Dijagnosticirajte neuspjele implementacije
- Riješite probleme s provjerom autentičnosti
- Otklonite poteškoće s povezivanjem usluga umjetne inteligencije

**💡 Ishod poglavlja**: Samostalno dijagnosticirajte i riješite uobičajene probleme implementacije

---

### 🏢 Poglavlje 8: Obrasci za produkciju i velika poduzeća
**Preduvjeti**: Dovršena poglavlja 1–4  
**Trajanje**: 2–3 sata  
**Složenost**: ⭐⭐⭐⭐

#### Što ćete naučiti
- Strategije implementacije u produkciju
- Sigurnosni obrasci za velika poduzeća
- Nadzor i optimizacija troškova

#### Materijali za učenje
- **🏭 Produkcija**: [Najbolje prakse za produkcijsku umjetnu inteligenciju](docs/chapter-08-production/production-ai-practices.md) - Obrasci za velika poduzeća
- **📝 Primjeri**: [Primjer mik usluga](../../examples/microservices) - Složene arhitekture
- **📊 Nadzor**: [Integracija usluge Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Nadzor

#### Praktične vježbe
- Implementirajte sigurnosne obrasce za velika poduzeća
- Postavite sveobuhvatan nadzor
- Implementirajte u produkciju uz odgovarajuće upravljanje

**💡 Ishod poglavlja**: Implementirajte aplikacije spremne za velika poduzeća sa svim mogućnostima produkcijskog okruženja

---

## 🎓 Pregled radionice: praktično iskustvo učenja

> **⚠️ STATUS RADIONICE: Aktivno se razvija**  
> Materijali radionice trenutačno se razvijaju i dorađuju. Osnovni moduli funkcioniraju, no neki napredni odjeljci nisu dovršeni. Aktivno radimo na dovršetku cjelokupnog sadržaja. [Pratite napredak →](workshop/README.md)

### Interaktivni materijali radionice
**Sveobuhvatno praktično učenje uz alate u pregledniku i vođene vježbe**

Materijali naše radionice nude strukturirano, interaktivno iskustvo učenja koje nadopunjuje kurikulum po poglavljima iznad. Radionica je osmišljena za samostalno učenje i poduku koju vodi instruktor.

#### 🛠️ Značajke radionice
- **Sučelje u pregledniku**: Cjelovita radionica temeljena na MkDocs-u s pretraživanjem, kopiranjem i temama
- **Integracija s GitHub Codespaces**: Postavljanje razvojnog okruženja jednim klikom
- **Strukturirani put učenja**: Vježbe vođene kroz 8 modula (Ukupno 3–4 sata)
- **Postupna metodologija**: Uvod → Odabir → Provjera valjanosti → Rastavljanje → Konfiguracija → Prilagodba → Uklanjanje → Zaključak
- **Interaktivno okruženje DevContainer**: Unaprijed konfigurirani alati i ovisnosti

#### 📚 Struktura modula radionice
Radionica slijedi **postupnu metodologiju od 8 modula** koja vas vodi od istraživanja do ovladavanja implementacijom:

| Modul | Tema | Što ćete raditi | Trajanje |
|--------|-------|----------------|----------|
| **0. Uvod** | Pregled radionice | Upoznajte ciljeve učenja, preduvjete i strukturu radionice | 15 min |
| **1. Odabir** | Otkrivanje predložaka | Istražite predloške AZD-a i odaberite odgovarajući predložak za umjetnu inteligenciju za svoj scenarij | 20 min |
| **2. Provjera valjanosti** | Implementacija i provjera | Implementirajte predložak pomoću `azd up` i provjerite funkcionira li infrastruktura | 30 min |
| **3. Rastavljanje** | Razumijevanje strukture | Upotrijebite GitHub Copilot za istraživanje arhitekture predloška, datoteka Bicep i organizacije koda | 30 min |
| **4. Konfiguracija** | Detaljan pregled azure.yaml | Ovladavanje `azure.yaml` konfiguracijom, kukama životnog ciklusa i varijablama okruženja | 30 min |
| **5. Prilagodba** | Prilagodite svojim potrebama | Omogućite AI Search, praćenje i evaluaciju te prilagodite rješenje svom scenariju | 45 min |
| **6. Uklanjanje** | Očistite resurse | Sigurno uklonite resurse pomoću `azd down --purge` | 15 min |
| **7. Zaključak** | Sljedeći koraci | Pregledajte postignuća i ključne koncepte te nastavite svoje učenje | 15 min |

**Tijek radionice:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Početak rada s radionicom
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Ishodi učenja radionice
Po završetku radionice sudionici će moći:
- **Implementirati produkcijske aplikacije umjetne inteligencije**: Koristiti AZD s uslugama Microsoft Foundry
- **Ovladati arhitekturama s više agenata**: Implementirati koordinirana rješenja agenata umjetne inteligencije
- **Implementirati najbolje sigurnosne prakse**: Konfigurirati provjeru autentičnosti i kontrolu pristupa
- **Optimizirati za skaliranje**: Osmisliti isplative implementacije visokih performansi
- **Otklanjati poteškoće s implementacijama**: Samostalno riješiti uobičajene probleme

#### 📖 Resursi radionice
- **🎥 Interaktivni vodič**: [Materijali radionice](workshop/README.md) - Okruženje za učenje u pregledniku
- **📋 Upute za svaki modul**:
  - [0. Uvod](workshop/docs/instructions/0-Introduction.md) - Pregled i ciljevi radionice
  - [1. Odabir](workshop/docs/instructions/1-Select-AI-Template.md) - Pronađite i odaberite predloške za umjetnu inteligenciju
  - [2. Provjera valjanosti](workshop/docs/instructions/2-Validate-AI-Template.md) - Implementirajte predloške i provjerite ih
  - [3. Rastavljanje](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Istražite arhitekturu predložaka
  - [4. Konfiguracija](workshop/docs/instructions/4-Configure-AI-Template.md) - Ovladavanje datotekom azure.yaml
  - [5. Prilagodba](workshop/docs/instructions/5-Customize-AI-Template.md) - Prilagodite rješenje svom scenariju
  - [6. Uklanjanje](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Očistite resurse
  - [7. Zaključak](workshop/docs/instructions/7-Wrap-up.md) - Pregled i sljedeći koraci
- **🛠️ Laboratorij za umjetnu inteligenciju**: [Laboratorij za umjetnu inteligenciju](docs/chapter-02-ai-development/ai-workshop-lab.md) - Vježbe usmjerene na umjetnu inteligenciju
- **💡 Brzi početak**: [Vodič za postavljanje radionice](workshop/README.md#browser-based-guide) - Konfiguracija okruženja

**Idealno za**: korporativne edukacije, sveučilišne kolegije, samostalno učenje i intenzivne tečajeve za razvojne inženjere.

---

## 📖 Detaljniji pregled: mogućnosti AZD-a

Osim osnovnih značajki, AZD nudi napredne mogućnosti za produkcijske implementacije:

- **Implementacije temeljene na predlošcima** - Upotrijebite unaprijed izrađene predloške za uobičajene obrasce aplikacija
- **Infrastruktura kao kod** - Upravljajte resursima Azurea pomoću Bicepa ili Terraforma  
- **Integrirani tijekovi rada** - Jednostavno dodjeljujte resurse aplikacijama, implementirajte ih i nadzirite
- **Prilagođeno razvojnim inženjerima** - Optimizirano za produktivnost i iskustvo razvojnih inženjera

### **AZD + Microsoft Foundry: idealno za implementacije umjetne inteligencije**

**Zašto AZD za rješenja umjetne inteligencije?** AZD rješava glavne izazove s kojima se suočavaju razvojni inženjeri umjetne inteligencije:

- **Predlošci spremni za umjetnu inteligenciju** - Unaprijed konfigurirani predlošci za modele Microsoft Foundry, Azure AI Services i radna opterećenja strojnog učenja
- **Sigurne implementacije umjetne inteligencije** - Ugrađeni sigurnosni obrasci za usluge umjetne inteligencije, API ključeve i krajnje točke modela  
- **Produkcijski obrasci za umjetnu inteligenciju** - Najbolje prakse za skalabilne i isplative implementacije aplikacija umjetne inteligencije
- **Cjeloviti tijekovi rada za umjetnu inteligenciju** - Od razvoja modela do implementacije u produkciju uz odgovarajući nadzor
- **Optimizacija troškova** - Pametna dodjela resursa i strategije skaliranja za radna opterećenja umjetne inteligencije
- **Integracija s Microsoft Foundry** - Jednostavno povezivanje s katalogom modela i krajnjim točkama Microsoft Foundry

---

## 🎯 Biblioteka predložaka i primjera

### Istaknuto: predlošci za Microsoft Foundry
**Započnite ovdje ako implementirate aplikacije umjetne inteligencije!**

> **Napomena:** Ovi predlošci prikazuju različite obrasce umjetne inteligencije. Neki su vanjski Azure Samples, a drugi su lokalne implementacije.

| Predložak | Poglavlje | Složenost | Usluge | Vrsta |
|----------|---------|------------|----------|------|
| [**Početak rada s čavrljanjem uz umjetnu inteligenciju**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Poglavlje 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Vanjski |
| [**Početak rada s agentima umjetne inteligencije**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Poglavlje 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Vanjski |
| [**Demonstracija Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Poglavlje 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (zadano) + Storage | Vanjski |
| [**Brzi početak aplikacije OpenAI Chat**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Poglavlje 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Vanjski |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Poglavlje 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Vanjski |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Poglavlje 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Vanjski |
| [**Rješenje za maloprodaju s više agenata**](examples/retail-scenario.md) | Poglavlje 5 | ⭐⭐⭐⭐ | Predložena arhitektura i osnova infrastrukture; potrebna je implementacija aplikacije | **Lokalni nacrt** |

### Istaknuto: cjeloviti scenariji učenja
**Predlošci za učenje povezani s poglavljima; provjerite status svakog izvornog projekta**

Repozitoriji `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`i `contoso-chat` su bili **arhivirani**
prilikom provjere 10. prosinca 2026. Njihove su poveznice u nastavku povijesne reference,
a ne preporuke za implementaciju koje se održavaju. Upotrijebite
[lokalne aplikacije](examples/README.md) ili aktivni predložak čije ste preduvjete
provjerili. Ovdje nijedan vanjski predložak nije certificiran kao spreman za produkciju.

| Predložak | Poglavlje za učenje | Složenost | Ključna pouka |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Poglavlje 2 | ⭐ | Osnovni obrasci implementacije umjetne inteligencije |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Poglavlje 2 | ⭐⭐ | Implementacija RAG-a uz Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Poglavlje 2 | ⭐⭐ | Razgovor podržan agentom i testovi evaluacije specifični za primjer |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Poglavlje 5 | ⭐⭐⭐ | Okvir agenta i pozivanje funkcija |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Poglavlje 8 | ⭐⭐⭐ | Orkestracija umjetne inteligencije za poduzeća |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Poglavlje 5 | ⭐⭐⭐⭐ | Arhitektura s više agenata, s agentima za korisnike i zalihe |

### Vrsta primjera za učenje

> **📌 Lokalni nasuprot vanjskim primjerima:**  
> **Lokalni primjeri** (u ovom repozitoriju) = Pregledajte README primjera radi statusa implementacije i preduvjeta
> **Vanjski primjeri** (Azure Samples) = Klonirajte iz povezanih repozitorija

#### Lokalni primjeri (Spremno za upotrebu)
- [**Rješenje za maloprodaju s više agenata**](examples/retail-scenario.md) - Nacrt arhitekture s infrastrukturnim kosturom ARM-a
  - Predložene uloge agenata za korisnike i zalihe
  - Nadzor, evaluaciju i kod aplikacije potrebno je implementirati i provjeriti
  - Samo dodjela resursa ne stvara funkcionalnu maloprodajnu aplikaciju

#### Lokalni primjeri - aplikacije u spremnicima (Poglavlja 2–5)
**Sveobuhvatni primjeri implementacije u spremnicima u ovom repozitoriju:**
- [**Primjeri Container App**](examples/container-app/README.md) - Cjelovit vodič za implementacije u spremnicima
  - [Jednostavni Flask API](../../examples/container-app/simple-flask-api) - Osnovni REST API sa skaliranjem na nulu
  - [Arhitektura mikrousluga](../../examples/container-app/microservices) - Primjer za učenje s dvije usluge; dodatno je potrebno ojačati ga za produkciju
  - Obrasci brze, produkcijske i napredne implementacije
  - Smjernice za nadzor, sigurnost i optimizaciju troškova

#### Vanjski primjeri - jednostavne aplikacije (Poglavlja 1–2)
**Povijesne reference i aktivni primjer aplikacije u spremniku (prije upotrebe provjerite status):**
- [Jednostavna web-aplikacija - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Osnovni obrasci implementacije
- [Statična web-stranica - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementacija statičnog sadržaja
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Implementacija REST API-ja

#### Vanjski primjeri - integracija s bazom podataka (Poglavlja 3–4)  
- [Aplikacija baze podataka - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Obrasci povezivanja s bazom podataka
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Radni tijek podataka bez poslužitelja

#### Vanjski primjeri - napredni obrasci (Poglavlja 4–8)
- [Mikrousluge u Javi](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arhitekture s više usluga
- [Poslovi aplikacije Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Obrada u pozadini  
- [Poduzetnički ML cjevovod](https://github.com/Azure/mlops-v2) - Referentni obrasci MLOpsa; nije predložak AZD-a spreman za neposrednu upotrebu

### Zbirke vanjskih predložaka
- [**Službena galerija predložaka AZD**](https://azure.github.io/awesome-azd/) - Odabrana zbirka službenih predložaka i predložaka zajednice
- [**Predlošci Azure Developer CLI-ja**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentacija predložaka za Microsoft Learn
- [**Direktorij primjera**](examples/README.md) - Lokalni primjeri za učenje s detaljnim objašnjenjima

---

## 📚 Resursi i reference za učenje

### Brzi podsjetnici
- [**Vodič za naredbe**](resources/cheat-sheet.md) - Osnovne naredbe azd-a organizirane po poglavljima
- [**Pojmovnik**](resources/glossary.md) - Terminologija za Azure i azd  
- [**Česta pitanja**](resources/faq.md) - Česta pitanja organizirana prema poglavljima učenja
- [**Vodič za učenje**](resources/study-guide.md) - Sveobuhvatne praktične vježbe

### Radionice s praktičnim vježbama
- [**Radionica za AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Omogućite implementaciju svojih AI rješenja pomoću AZD-a (2–3 sata)
- [**Interaktivna radionica**](workshop/README.md) - Vođene vježbe u 8 modula uz MkDocs i GitHub Codespaces
  - Slijedi: Uvod → Odabir → Provjera valjanosti → Rastavljanje → Konfiguracija → Prilagodba → Uklanjanje → Zaključak

### Vanjski resursi za učenje
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centar za arhitekturu Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure kalkulator cijena](https://azure.microsoft.com/pricing/calculator/)
- [Status Azurea](https://status.azure.com/)

### Vještine AI agenata za vaš uređivač
- [**Microsoft Azure Skills na skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 otvorenih vještina agenata za Azure AI, Foundry, implementaciju, dijagnostiku, optimizaciju troškova i drugo. Instalirajte ih u GitHub Copilot, Cursor, Claude Code ili bilo kojeg podržanog agenta:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Vodič za brzo otklanjanje poteškoća

**Uobičajeni problemi s kojima se susreću početnici i neposredna rješenja:**

<details>
<summary><strong>❌ „azd: command not found”</strong></summary>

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
<summary><strong>❌ „No subscription found” ili „Subscription not set”</strong></summary>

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
<summary><strong>❌ „InsufficientQuota” ili „Quota exceeded”</strong></summary>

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
<summary><strong>❌ „azd up” ne uspijeva dovršiti postupak</strong></summary>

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
<summary><strong>❌ „Authentication failed” ili „Token expired”</strong></summary>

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
<summary><strong>❌ „Resource already exists” ili sukobi naziva</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Implementacija predloška traje predugo</strong></summary>

**Uobičajena vremena čekanja:**
- Jednostavna web-aplikacija: 5–10 minuta
- Aplikacija s bazom podataka: 10–15 minuta
- AI aplikacije: 15–25 minuta (Dodjela resursa OpenAI-ja traje dugo)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Permission denied” ili „Forbidden”</strong></summary>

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
<summary><strong>❌ Ne mogu pronaći URL implementirane aplikacije</strong></summary>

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

### 📚 Cjeloviti resursi za otklanjanje poteškoća

- **Vodič za uobičajene probleme:** [Detaljna rješenja](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemi specifični za AI:** [Otklanjanje poteškoća s AI-jem](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Vodič za uklanjanje pogrešaka:** [Uklanjanje pogrešaka korak po korak](docs/chapter-07-troubleshooting/debugging.md)
- **Zatražite pomoć:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Završetak tečaja i certifikacija

### Praćenje napretka
Pratite napredak u učenju kroz svako poglavlje:

- [ ] **Poglavlje 1**: Temelji i brzi početak ✅
- [ ] **Poglavlje 2**: Razvoj s naglaskom na AI ✅  
- [ ] **Poglavlje 3**: Konfiguracija i provjera autentičnosti ✅
- [ ] **Poglavlje 4**: Infrastruktura kao kod i implementacija ✅
- [ ] **Poglavlje 5**: AI rješenja s više agenata ✅
- [ ] **Poglavlje 6**: Provjera valjanosti i planiranje prije implementacije ✅
- [ ] **Poglavlje 7**: Otklanjanje poteškoća i uklanjanje pogrešaka ✅
- [ ] **Poglavlje 8**: Produkcijski obrasci i obrasci za poduzeća ✅

### Provjera znanja
Nakon dovršetka svakog poglavlja provjerite svoje znanje tako da:
1. **Praktična vježba**: Dovršite praktičnu implementaciju iz poglavlja
2. **Provjera znanja**: Pregledajte odjeljak s čestim pitanjima za svoje poglavlje
3. **Rasprava u zajednici**: Podijelite svoje iskustvo na Azure Discordu
4. **Sljedeće poglavlje**: Prijeđite na sljedeću razinu složenosti

### Prednosti dovršetka tečaja
Nakon dovršetka svih poglavlja imat ćete:
- **Produkcijsko iskustvo**: Implementirane stvarne AI aplikacije na Azureu
- **Profesionalne vještine**: Mogućnosti implementacije spremne za poduzeća  
- **Priznanje zajednice**: Aktivan član zajednice razvojnih inženjera za Azure
- **Napredovanje u karijeri**: Traženo stručno znanje o AZD-u i implementaciji AI-ja

---

## 🤝 Zajednica i podrška

### Zatražite pomoć i podršku
- **Tehnički problemi**: [Prijavite pogreške i zatražite značajke](https://github.com/microsoft/azd-for-beginners/issues)
- **Pitanja o učenju**: [Zajednica Microsoft Azure na Discordu](https://discord.gg/microsoft-azure) i [![Microsoft Foundry na Discordu](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pomoć specifična za AI**: Pridružite se poslužitelju [![Microsoft Foundry na Discordu](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentacija**: [Službena dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Uvidi zajednice s poslužitelja Microsoft Foundry na Discordu

**Teme o kojima raspravlja zajednica:**
- Implementacije s više usluga, upravljanje vjerodajnicama i spremnost za produkciju
- Predlošci specifični za AI, vodiči za otklanjanje poteškoća i najbolje prakse

**Pridružite se našoj zajednici kako biste:**
- Podijelili svoja iskustva s AZD-om i AI-jem te dobili pomoć
- Pristupili ranim pretpregledima novih AI predložaka
- Doprinijeli najboljim praksama za implementaciju AI-ja
- Utjecali na budući razvoj značajki AI-ja i AZD-a

### Doprinos tečaju
Dobrodošli su vaši doprinosi! Pročitajte naš [Vodič za doprinos](CONTRIBUTING.md) za pojedinosti o:
- **Poboljšanja sadržaja**: Unaprijedite postojeća poglavlja i primjere
- **Novi primjeri**: Dodajte scenarije iz stvarnog svijeta i predloške  
- **Prijevod**: Pomozite u održavanju višejezične podrške
- **Prijave pogrešaka**: Poboljšajte točnost i jasnoću
- **Standardi zajednice**: Pridržavajte se naših smjernica za uključivu zajednicu

---

## 📄 Informacije o tečaju

### Licenca
Ovaj je projekt licenciran pod licencom MIT — pojedinosti potražite u datoteci [LICENSE](../../LICENSE) .

### Povezani Microsoftovi resursi za učenje

Naš tim izrađuje i druge sveobuhvatne tečajeve za učenje:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za početnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za početnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za početnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za početnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Rubni AI za početnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za početnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agenti za početnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativnoj umjetnoj inteligenciji
[![Generativna umjetna inteligencija za početnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Osnove učenja
[![Strojno učenje za početnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Znanost o podacima za početnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umjetna inteligencija za početnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetička sigurnost za početnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Izrada weba za početnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT za početnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR-a za početnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o Copilotu
[![Copilot za programiranje uz AI asistenciju](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigacija tečajem

**🚀 Spremni za početak učenja?**

**Početnici**: Započnite s [Poglavlje 1: Temelji i brzi početak](#-chapter-1-foundation--quick-start)  
**AI developeri**: Skočite na [Poglavlje 2: Razvoj uz pristup AI-first](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Iskusni programeri**: Počnite s [Poglavlje 3: Konfiguracija i autentifikacija](#️-chapter-3-configuration--authentication)

**Sljedeći koraci**: [Započnite 1. poglavlje – Osnove AZD-a](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->