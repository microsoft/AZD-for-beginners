# AZD za početnike: strukturirani put učenja

![AZD-za-početnike](../../translated_images/hr/azdbeginners.5527441dd9f74068.webp) 

[![Pratitelji na GitHubu](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forkovi na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Zvjezdice na GitHubu](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatski prijevodi (Uvijek ažurno)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bugarski](../bg/README.md) | [Burmanski (Mjanmar)](../my/README.md) | [Kineski (Pojednostavljeni)](../zh-CN/README.md) | [Kineski (Tradicionalni, Hong Kong)](../zh-HK/README.md) | [Kineski (Tradicionalni, Makao)](../zh-MO/README.md) | [Kineski (Tradicionalni, Tajvan)](../zh-TW/README.md) | [Hrvatski](./README.md) | [Češki](../cs/README.md) | [Danski](../da/README.md) | [Nizozemski](../nl/README.md) | [Estonski](../et/README.md) | [Finski](../fi/README.md) | [Francuski](../fr/README.md) | [Njemački](../de/README.md) | [Grčki](../el/README.md) | [Hebrejski](../he/README.md) | [Hindski](../hi/README.md) | [Mađarski](../hu/README.md) | [Indonezijski](../id/README.md) | [Talijanski](../it/README.md) | [Japanski](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerski](../km/README.md) | [Korejski](../ko/README.md) | [Litavski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalamski](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigerijski pidžin](../pcm/README.md) | [Norveški](../no/README.md) | [Perzijski (Farsi)](../fa/README.md) | [Poljski](../pl/README.md) | [Portugalski (Brazil)](../pt-BR/README.md) | [Portugalski (Portugal)](../pt-PT/README.md) | [Pandžapski (Gurmukhi)](../pa/README.md) | [Rumunjski](../ro/README.md) | [Ruski](../ru/README.md) | [Srpski (Ćirilica)](../sr/README.md) | [Slovački](../sk/README.md) | [Slovenski](../sl/README.md) | [Španjolski](../es/README.md) | [Svahili](../sw/README.md) | [Švedski](../sv/README.md) | [Tagalog (Filipinski)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajlandski](../th/README.md) | [Turski](../tr/README.md) | [Ukrajinski](../uk/README.md) | [Urdu](../ur/README.md) | [Vijetnamski](../vi/README.md)

> **Radije klonirate lokalno?**
>
> Ovo spremište sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Da biste klonirali spremište bez prijevoda, upotrijebite djelomičnu odjavu:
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
> Tako ćete dobiti sve što vam je potrebno za završetak tečaja uz mnogo brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novosti u azd-u danas

> 📌 **Ažuriranje Foundry GA (2026-11-09):** Paket **`microsoft.foundry` verzije 1.0 općenito je dostupan**, najavljeno [5. studenoga 2026.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Upotrijebite **`azd >= 1.37.0`** i instalirajte ga pomoću `azd ext install microsoft.foundry`. Slijedite [vodič za korištenje hostiranog agenta](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) za postavljanje, lokalno testiranje i implementaciju. Ovo se ažuriranje temelji na objavljenim smjernicama, a ne na aktivnoj implementaciji u Azureu; opća dostupnost paketa ne znači da su sve neobavezne značajke, proširenja ili SDK-ovi općenito dostupni.

Azure Developer CLI podržava mnoge vrste aplikacija, uključujući web-aplikacije, API-je i agente umjetne inteligencije, putem podržanih okruženja za hostiranje, predložaka i proširenja.

Evo što to znači za vas:

- **Paket GA za razvoj uz Foundry.** `microsoft.foundry` instalira sedam osnovnih proširenja, uključujući agente, projekte i Agent Inspector. Kod agenta i postavke implementacije ostaju zajedno u `azure.yaml`.
- **Testirajte lokalno, a zatim implementirajte svoj kod.** Upotrijebite `azd ai agent init --deploy-mode code`, `azd provision`, a `azd ai agent run` za pregled lokalnih zahtjeva i odgovora. Zatim upotrijebite `azd deploy` za udaljenu međuverziju u Foundryju, bez lokalne međuverzije spremnika.
- **Zasebno mjerite kvalitetu.** Instalirajte **`azure.ai.evaluations`** za `azd ai eval generate`, `init`, i `run start`; nije uključen u paket. Držite pregledane skupove podataka i rubrike zajedno s kodom. Za starije projekte slijedite [vodič za migraciju procjene i optimizacije](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Ponovno upotrijebite konfiguraciju u CI/i CD-u.** Nakon uspješnog `azd up`konfigurirajte cjevovod pomoću `azd pipeline config`. Instalirajte paket na izvršitelju i zadržite generirane postavke provjere autentičnosti i okruženja.
- **Jednostavnije svakodnevne osnove.** Nedavna izdanja učinila su `azd init` idempotentnima (sigurnima za ponovno pokretanje), automatski su uklanjala `azd auth login` zastarjele tokene i dodala praktičan upit za `azd tool` početno postavljanje.
- **Osnovni tijek rada nije se promijenio.** Bilo da implementirate aplikaciju za popis zadataka, mikrouslugu ili rješenje umjetne inteligencije s više agenata, naredbe su iste.

> **Napomena za korisnike Aspirea:** Microsoft sada proizvod naziva jednostavno **Aspire** (ranije „.NET Aspire”). Podrška za Aspire u azd-u nije se promijenila — ažuriran je samo naziv.

Ako ste već koristili azd, podrška za umjetnu inteligenciju prirodno je proširenje, a ne zaseban alat ili napredni smjer. Ako tek počinjete, naučit ćete jedan tijek rada koji funkcionira za sve.

---

## 🚀 Što je Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** je alat naredbenog retka prilagođen programerima koji olakšava implementaciju aplikacija u Azure. Umjesto ručnog stvaranja i povezivanja desetaka Azure resursa, cijele aplikacije možete implementirati jednom naredbom.

### Čarolija alata `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Predložak sadrži konfiguraciju aplikacije i infrastrukture. Uspješna implementacija i dalje zahtijeva podržane usluge,/modele, dostatnu kvotu i dozvole, ispravne ulazne podatke te provjeru implementirane aplikacije. `azd up` ne čini predložak automatski sigurnim, usklađenim s propisima ni spremnim za produkciju.

---

## ❓ Azure Developer CLI i Azure CLI: u čemu je razlika?

To je najčešće pitanje početnika. Evo jednostavnog odgovora:

| Značajka | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Namjena** | Upravljanje pojedinačnim Azure resursima | Implementacija cjelovitih aplikacija |
| **Pristup** | Usmjeren na infrastrukturu | Usmjeren na aplikacije |
| **Primjer** | `az webapp create --name myapp...` | `azd up` |
| **Krivulja učenja** | Potrebno je poznavati Azureove usluge | Dovoljno je poznavati svoju aplikaciju |
| **Najprikladnije za** | DevOps, infrastrukturu | Programere, izradu prototipova |

### Jednostavna usporedba

- **Azure CLI** nalik je posjedovanju svih alata za gradnju kuće — čekića, pila i čavala. Možete izgraditi bilo što, ali morate poznavati gradnju.
- **Azure Developer CLI** nalik je angažiranju izvođača radova — opišete što želite, a on obavi gradnju.

### Kada upotrijebiti koji alat

| Scenarij | Upotrijebite |
|----------|----------|
| „Želim brzo implementirati svoju web-aplikaciju” | `azd up` |
| „Trebam stvoriti samo račun za pohranu” | `az storage account create` |
| „Izrađujem cjelovitu aplikaciju umjetne inteligencije” | `azd init --template azure-search-openai-demo` |
| „Trebam otkloniti pogreške u određenom Azure resursu” | `az resource show` |
| „Želim implementirati aplikaciju u konfigurirano produkcijsko okruženje” | Prije toga pregledajte konfiguraciju, pristup, troškove i operativne kontrolne točke `azd up --environment production` |

### Rade zajedno!

AZD i Azure CLI imaju zasebnu provjeru autentičnosti i konfiguraciju. Upotrijebite `azd auth login` za AZD, a `az login` kada zakačeni program ili naredba za dijagnostiku izričito zahtijeva Azure CLI. Možete upotrijebiti oba alata:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Pronađite predloške u zbirci Awesome AZD

Nemojte počinjati od nule! **Awesome AZD** zbirka je predložaka zajednice spremnih za implementaciju:

| Resurs | Opis |
|----------|-------------|
| 🔗 [**Galerija Awesome AZD**](https://azure.github.io/awesome-azd/) | Pregledajte više od 200 predložaka s implementacijom jednim klikom |
| 🔗 [**Pošaljite predložak**](https://github.com/Azure/awesome-azd/issues) | Doprinesite zajednici vlastitim predloškom |
| 🔗 [**GitHub spremište**](https://github.com/Azure/awesome-azd) | Označite zvjezdicom i istražite izvorni kod |

### Popularni predlošci umjetne inteligencije iz zbirke Awesome AZD

Odaberite jedan predložak u njegovu zasebnom praznom direktoriju; naredbe u nastavku predstavljaju alternative. Završni `.` inicijalizira taj direktorij.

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

Ako bilo koja obavezna provjera ne uspije, najprije riješite problem, a zatim nastavite s brzim početkom.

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

### 2. korak: prijavite se za AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Ako niste sigurni što vam je potrebno, slijedite cjelokupni postupak postavljanja u odjeljku [Instalacija i postavljanje](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. korak: implementirajte prvu aplikaciju

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 To je sve!** Vaša je aplikacija sada aktivna u Azureu.

### Čišćenje (Ne zaboravite!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Kako koristiti ovaj tečaj

Ovaj je tečaj osmišljen za **postupno učenje** — počnite ondje gdje vam odgovara i postupno napredujte:

| Vaše iskustvo | Počnite ovdje |
|-----------------|------------|
| **Potpuni ste početnik u Azureu** | [Poglavlje 1: Osnove](#-chapter-1-foundation--quick-start) |
| **Poznajete Azure, ali ne i AZD** | [Poglavlje 1: Osnove](#-chapter-1-foundation--quick-start) |
| **Želite implementirati aplikacije umjetne inteligencije** | [Poglavlje 2: Razvoj s naglaskom na umjetnu inteligenciju](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Želite praktično vježbati** | [🎓 Interaktivna radionica](workshop/README.md) — vođeni laboratorijski rad u trajanju od 3 do 4 sata |
| **Trebaju vam obrasci za produkciju** | [Poglavlje 8: Produkcija i poslovna okruženja](#-chapter-8-production--enterprise-patterns) |

### Brzo postavljanje

1. **Stvorite fork ovog spremišta**: [![Forkovi na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonirajte ga**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Zatražite pomoć**: [Zajednica Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Radije klonirate lokalno??**

> Ovo spremište sadrži više od 50 prijevoda na različite jezike, što znatno povećava veličinu preuzimanja. Da biste ga klonirali bez prijevoda, upotrijebite djelomičnu odjavu (sparse checkout):
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Tako ćete dobiti sve što vam je potrebno za dovršetak tečaja, uz mnogo brže preuzimanje.


## Pregled tečaja

Ovladavanje alatom Azure Developer CLI (azd) kroz strukturirana poglavlja osmišljena za postupno učenje. **Poseban naglasak na implementaciji AI aplikacija uz integraciju s Microsoft Foundryjem.**

### Zašto je ovaj tečaj ključan za moderne razvojne inženjere

Razvojni inženjeri koji implementiraju AI radna opterećenja obično trebaju smjernice za:
- Složene višeservisne AI arhitekture
- Najbolje prakse za implementaciju AI-ja u produkciji  
- Integraciju i konfiguraciju Azure AI servisa
- Optimizaciju troškova AI radnih opterećenja
- Otklanjanje poteškoća specifičnih za implementaciju AI-ja

### Ciljevi učenja

Po završetku ovog strukturiranog tečaja moći ćete:
- **Ovladati osnovama AZD-a**: Osnovni koncepti, instalacija i konfiguracija
- **Implementirati AI aplikacije**: Upotrebljavati AZD uz servise Microsoft Foundry
- **Implementirati infrastrukturu kao kod**: Upravljati Azure resursima pomoću predložaka Bicep
- **Otklanjati poteškoće pri implementaciji**: Rješavati česte probleme i otklanjati pogreške
- **Optimizirati za produkciju**: Sigurnost, skaliranje, nadzor i upravljanje troškovima
- **Izrađivati rješenja s više agenata**: Implementirati složene AI arhitekture

## Prije početka: računi, pristup i preduvjeti

Prije nego što započnete 1. poglavlje, provjerite jeste li pripremili sljedeće. Koraci instalacije opisani kasnije u ovom vodiču pretpostavljaju da su ove osnove već riješene.

- **Azure pretplata**: Možete upotrijebiti postojeću pretplatu s posla ili osobnog računa, ili izraditi [besplatnu probnu verziju](https://aka.ms/azurefreetrial) za početak.
- **Dozvola za stvaranje Azure resursa**: Za većinu vježbi trebali biste imati barem razinu pristupa **Contributor** na ciljnoj pretplati ili grupi resursa. U nekim se poglavljima može pretpostaviti i da možete stvarati grupe resursa, upravljane identitete i dodjeljivati uloge RBAC.
- [**GitHub račun**](https://github.com): Koristan je za stvaranje račvanja spremišta, praćenje vlastitih promjena i upotrebu GitHub Codespacesa za radionicu.
- **Preduvjeti za izvođenje predložaka**: Za neke su predloške potrebni lokalni alati kao što su Node.js, Python, Java ili Docker. Prije početka pokrenite alat za provjeru postavki kako biste na vrijeme otkrili nedostajuće alate.
- **Osnovno poznavanje terminala**: Ne morate biti stručnjak, ali trebali biste se snalaziti u pokretanju naredbi kao što su `git clone`, `azd auth login`i `azd up`.

> **Rad s poslovnom pretplatom?**
> Ako vašim Azure okruženjem upravlja administrator, unaprijed provjerite možete li implementirati resurse u pretplatu ili grupu resursa koju namjeravate koristiti. Ako ne možete, prije početka zatražite pretplatu za testno okruženje ili pristup Contributor.

> **Novi ste u Azureu??**
> Započnite s vlastitom Azure probnom pretplatom ili pretplatom s naplatom po potrošnji na https://aka.ms/azurefreetrial kako biste mogli proći sve vježbe od početka do kraja bez čekanja na odobrenja na razini klijenta.

## 🗺️ Pregled tečaja: brza navigacija po poglavljima

Svako poglavlje ima zasebnu datoteku README s ciljevima učenja, brzim počecima i vježbama:

| Poglavlje | Tema | Lekcije | Trajanje | Složenost |
|---------|-------|---------|----------|------------|
| **[Pogl. 1: Temelji](docs/chapter-01-foundation/README.md)** | Početak rada | [Osnove AZD-a](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalacija](docs/chapter-01-foundation/installation.md) &#124; [Prvi projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Pogl. 2: Razvoj AI-ja](docs/chapter-02-ai-development/README.md)** | Aplikacije usmjerene na AI | [Integracija s Foundryjem](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI agenti](docs/chapter-02-ai-development/agents.md) &#124; [Implementacija modela](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Radionica](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 sata | ⭐⭐ |
| **[Pogl. 3: Konfiguracija](docs/chapter-03-configuration/README.md)** | Provjera autentičnosti i sigurnost | [Konfiguracija](docs/chapter-03-configuration/configuration.md) &#124; [Provjera autentičnosti i sigurnost](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Pogl. 4: Infrastruktura](docs/chapter-04-infrastructure/README.md)** | IaC i implementacija | [Vodič za implementaciju](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Dodjela resursa](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 sati | ⭐⭐⭐ |
| **[Pogl. 5: Više agenata](docs/chapter-05-multi-agent/README.md)** | Rješenja s AI agentima | [Maloprodajni scenarij](examples/retail-scenario.md) &#124; [Obrasci koordinacije](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 sata | ⭐⭐⭐⭐ |
| **[Pogl. 6: Prije implementacije](docs/chapter-06-pre-deployment/README.md)** | Planiranje i provjera | [Provjere prije implementacije](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planiranje kapaciteta](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Odabir SKU-a](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 sat | ⭐⭐ |
| **[Pogl. 7: Otklanjanje poteškoća](docs/chapter-07-troubleshooting/README.md)** | Otklanjanje pogrešaka i rješavanje problema | [Česti problemi](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Otklanjanje pogrešaka](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemi s AI-jem](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 sati | ⭐⭐ |
| **[Pogl. 8: Produkcija](docs/chapter-08-production/README.md)** | Obrasci za poduzeća | [Prakse za produkciju](docs/chapter-08-production/production-ai-practices.md) | 2–3 sata | ⭐⭐⭐⭐ |
| **[🎓 Radionica](workshop/README.md)** | Praktična vježba | [Uvod](workshop/docs/instructions/0-Introduction.md) &#124; [Odabir](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Provjera](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Raščlamba](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguracija](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Prilagodba](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Uklanjanje](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Zaključak](workshop/docs/instructions/7-Wrap-up.md) | 3–4 sata | ⭐⭐ |

**Ukupno trajanje tečaja:** ~10–14 sati | **Napredovanje u vještinama:** Početnik → spreman za produkciju

---

## 📚 Poglavlja za učenje

*Odaberite put učenja prema svojem iskustvu i ciljevima*

### 🚀 Poglavlje 1: Temelji i brzi početak
**Preduvjeti**: Azure pretplata, osnovno poznavanje naredbenog retka  
**Trajanje**: 30–45 minuta  
**Složenost**: ⭐

#### Što ćete naučiti
- Razumjeti osnove alata Azure Developer CLI
- Instalirati AZD na svojoj platformi
- Uspješno provesti prvu implementaciju

#### Resursi za učenje
- **🎯 Započnite ovdje**: [Što je Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorija**: [Osnove AZD-a](docs/chapter-01-foundation/azd-basics.md) - Osnovni koncepti i terminologija
- **⚙️ Postavljanje**: [Instalacija i postavljanje](docs/chapter-01-foundation/installation.md) - Vodiči specifični za platformu
- **🛠️ Praktični rad**: [Vaš prvi projekt](docs/chapter-01-foundation/first-project.md) - Vodič korak po korak
- **📋 Brzi priručnik**: [Sažetak naredbi](resources/cheat-sheet.md)

#### Praktične vježbe
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Ishod poglavlja**: Uspješno implementirati jednostavnu web-aplikaciju na Azureu pomoću AZD-a

**✅ Provjera uspjeha:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Potrebno vrijeme:** 30–45 minuta  
**📈 Razina vještina nakon poglavlja:** Može samostalno implementirati osnovne aplikacije

---

### 🤖 Poglavlje 2: Razvoj usmjeren na AI (Preporučuje se razvojnim inženjerima za AI)
**Preduvjeti**: Dovršeno 1. poglavlje  
**Trajanje**: 1–2 sata  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Integraciju Microsoft Foundryja s AZD-om
- Implementirati aplikacije koje pokreće AI
- Razumjeti konfiguracije AI servisa

#### Resursi za učenje
- **🎯 Započnite ovdje**: [Integracija s Microsoft Foundryjem](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI agenti**: [Vodič za AI agente](docs/chapter-02-ai-development/agents.md) - Implementirati inteligentne agente pomoću AZD-a
- **📖 Obrasci**: [Implementacija AI modela](docs/chapter-02-ai-development/ai-model-deployment.md) - Implementirati AI modele i upravljati njima
- **🛠️ Radionica**: [Praktična vježba za AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Pripremiti AI rješenja za AZD
- **🎥 Interaktivni vodič**: [Materijali radionice](workshop/README.md) - Učenje u pregledniku uz MkDocs * Okruženje DevContainer
- **📋 Predlošci**: [Predlošci za Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Primjeri**: [Primjeri implementacije s AZD-om](examples/README.md)

#### Praktične vježbe
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Ishod poglavlja**: Implementirati i konfigurirati aplikaciju za čavrljanje koju pokreće AI, s mogućnostima RAG-a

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

**📊 Potrebno vrijeme:** 1–2 sata  
**📈 Razina vještina nakon poglavlja:** Može implementirati aplikacije za AI učenje i utvrditi dodatne zahtjeve za pripremu za produkciju
**💰 Svijest o troškovima:** Razumjeti $80-150/troškove razvoja mjesečno, $300-3500/troškove produkcije mjesečno

#### 💰 Razmatranja troškova pri implementaciji AI-ja

**Razvojno okruženje (Procijenjeno $80-150/mjesečno):**
- Modeli Microsoft Foundry (Plaćanje po potrošnji): $0-50/mjesečno (ovisno o upotrebi tokena)
- AI Search (Osnovna razina): $75/mjesečno
- Container Apps (Potrošnja): $0-20/mjesečno
- Pohrana (Standardna): $1-5/mjesečno

**Produkciono okruženje (Procijenjeno $300-3,500+/mjesečno):**
- Modeli Microsoft Foundry (PTU za dosljedne performanse): $3,000+/mjesečno ILI plaćanje po potrošnji uz velik opseg
- AI Search (Standardna razina): $250/mjesečno
- Container Apps (Namjenski): $50-100/mjesečno
- Application Insights: $5-50/mjesečno
- Pohrana (Premium): $10-50/mjesečno

**💡 Savjeti za optimizaciju troškova:**
- Provjerite cijene izvođenja modela i kredite specifične za račun; Azure OpenAI ne uključuje univerzalnu besplatnu mjesečnu kvotu od 50 000 tokena
- Pokrenite `azd down` za brisanje resursa kad vam više ne budu potrebni, nakon provjere odabranog okruženja
- Započnite s naplatom na temelju potrošnje, a na PTU prijeđite samo za produkciju
- Upotrijebite `azd provision --preview` za pregled planirane infrastrukture, a zatim izračunajte cijenu dobivenih resursa pomoću Azureova kalkulatora cijena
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
- Konfigurirati i upravljati okruženjima
- Najbolje prakse za provjeru autentičnosti i sigurnost
- Imenovati i organizirati resurse

#### Resursi za učenje
- **📖 Konfiguracija**: [Vodič za konfiguraciju](docs/chapter-03-configuration/configuration.md) - Postavljanje okruženja
- **🔐 Sigurnost**: [Obrasci provjere autentičnosti i upravljani identitet](docs/chapter-03-configuration/authsecurity.md) - Obrasci provjere autentičnosti
- **📝 Primjeri**: [Primjer aplikacije s bazom podataka](examples/database-app/README.md) - Primjeri AZD-a za baze podataka

#### Praktične vježbe
- Konfigurirati više okruženja (razvojno, testno, produkcijsko)
- Postaviti provjeru autentičnosti upravljanim identitetom
- Implementirati konfiguracije specifične za okruženje

**💡 Ishod poglavlja**: Upravljati većim brojem okruženja uz odgovarajuću provjeru autentičnosti i sigurnost

---

### 🏗️ Poglavlje 4: Infrastruktura kao kod i implementacija
**Preduvjeti**: Dovršena poglavlja 1–3  
**Trajanje**: 1–1,5 sati  
**Složenost**: ⭐⭐⭐

#### Što ćete naučiti
- Napredni obrasci implementacije
- Infrastrukturu kao kod pomoću Bicepa
- Strategije dodjele resursa

#### Resursi za učenje
- **📖 Implementacija**: [Vodič za implementaciju](docs/chapter-04-infrastructure/deployment-guide.md) - Cjeloviti tijekovi rada
- **🏗️ Dodjela resursa**: [Dodjela Azure resursa](docs/chapter-04-infrastructure/provisioning.md) - Upravljanje Azure resursima
- **📝 Primjeri**: [Primjer aplikacije Container App](../../examples/container-app) - Implementacije u kontejnerima

#### Praktične vježbe
- Izraditi prilagođene predloške Bicep
- Implementirati aplikacije s više servisa
- Implementirati strategije implementacije blue-green

**💡 Ishod poglavlja**: Implementirati složene aplikacije s više servisa pomoću prilagođenih predložaka infrastrukture

---

### 🎯 Poglavlje 5: AI rješenja s više agenata (Napredna razina)
**Preduvjeti**: Dovršena poglavlja 1–2  
**Trajanje**: 2–3 sata  
**Složenost**: ⭐⭐⭐⭐

#### Što ćete naučiti
- Obrasce arhitekture s više agenata
- Orkestraciju i koordinaciju agenata
- Implementacije AI-ja spremne za produkciju

#### Resursi za učenje
- **🤖 Izdvojeni dizajn**: [Rješenje za maloprodaju s više agenata](examples/retail-scenario.md) - Nacrt arhitekture, a ne cjelovita aplikacija
- **🛠ARM predlošci**: [Paket ARM predložaka](../../examples/retail-multiagent-arm-template) - Okvir infrastrukture; provjerite preduvjete i nedostajuće komponente aplikacije
- **📖 Arhitektura**: [Obrasci koordinacije više agenata](docs/chapter-06-pre-deployment/coordination-patterns.md) - Obrasci

#### Praktične vježbe
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Ishod poglavlja**: Razumjeti dizajn sustava s više agenata te prepoznati rad potreban za implementaciju, provjeru i rad povrh okvira infrastrukture

---

### 🔍 Poglavlje 6: Provjera i planiranje prije implementacije
**Preduvjeti**: Dovršeno poglavlje 4  
**Trajanje**: 1 sat  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Planiranje kapaciteta i provjera resursa
- Strategije odabira SKU-ova
- Provjere prije pokretanja i automatizacija

#### Resursi za učenje
- **📊 Planiranje**: [Planiranje kapaciteta](docs/chapter-06-pre-deployment/capacity-planning.md) - Provjera resursa
- **💰 Odabir**: [Odabir SKU-ova](docs/chapter-06-pre-deployment/sku-selection.md) - Isplativi odabiri
- **✅ Provjera**: [Provjere prije pokretanja](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatizirane skripte

#### Praktične vježbe
- Pokrenuti skripte za provjeru kapaciteta
- Optimizirati odabir SKU-ova radi smanjenja troškova
- Implementirati automatizirane provjere prije implementacije

**💡 Ishod poglavlja**: Provjeriti i optimizirati implementacije prije njihova pokretanja

---

### 🚨 Poglavlje 7: Otklanjanje poteškoća i ispravljanje pogrešaka
**Preduvjeti**: Dovršeno bilo koje poglavlje o implementaciji  
**Trajanje**: 1 – 1,5 sati  
**Složenost**: ⭐⭐

#### Što ćete naučiti
- Sustavni pristupi otklanjanju poteškoća
- Uobičajeni problemi i rješenja
- Otklanjanje poteškoća specifičnih za AI

#### Resursi za učenje
- **🔧 Uobičajeni problemi**: [Uobičajeni problemi](docs/chapter-07-troubleshooting/common-issues.md) - Česta pitanja i rješenja
- **🕵Otklanjanje pogrešaka**: [Vodič za otklanjanje pogrešaka](docs/chapter-07-troubleshooting/debugging.md) - Strategije korak po korak
- **🤖 Problemi s AI-jem**: [Otklanjanje poteškoća specifičnih za AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemi s AI uslugama

#### Praktične vježbe
- Dijagnosticirati neuspjele implementacije
- Riješiti probleme s provjerom autentičnosti
- Otkloniti poteškoće s povezivošću AI usluga

**💡 Ishod poglavlja**: Samostalno dijagnosticirati i riješiti uobičajene probleme s implementacijom

---

### 🏢 Poglavlje 8: Obrasci za produkciju i poduzeća
**Preduvjeti**: Dovršena poglavlja 1 – 4  
**Trajanje**: 2 – 3 sata  
**Složenost**: ⭐⭐⭐⭐

#### Što ćete naučiti
- Strategije implementacije u produkciju
- Sigurnosni obrasci za poduzeća
- Nadzor i optimizacija troškova

#### Resursi za učenje
- **🏭 Produkcija**: [Najbolji postupci za AI u produkciji](docs/chapter-08-production/production-ai-practices.md) - Obrasci za poduzeća
- **📝 Primjeri**: [Primjer mikrousluga](../../examples/microservices) - Složene arhitekture
- **📊 Nadzor**: [Integracija s uslugom Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Nadzor

#### Praktične vježbe
- Implementirati sigurnosne obrasce za poduzeća
- Postaviti sveobuhvatan nadzor
- Implementirati u produkciju uz odgovarajuće upravljanje

**💡 Ishod poglavlja**: Implementirati aplikacije spremne za poduzeća sa svim mogućnostima produkcijskog okruženja

---

## 🎓 Pregled radionice: praktično iskustvo učenja

> **⚠Stanje radionice: aktivni razvoj**  
> Materijali za radionicu trenutačno se izrađuju i dorađuju. Osnovni su moduli funkcionalni, no neki napredni odjeljci nisu dovršeni. Aktivno radimo na dovršetku cjelokupnog sadržaja. [Pratite napredak →](workshop/README.md)

### Interaktivni materijali radionice
**Sveobuhvatno praktično učenje s alatima u pregledniku i vođenim vježbama**

Materijali naše radionice pružaju strukturirano, interaktivno iskustvo učenja koje nadopunjuje prethodno navedeni kurikulum po poglavljima. Radionica je namijenjena samostalnom učenju i poduci koju vodi instruktor.

#### Značajke radionice
- **Sučelje u pregledniku**: Cjelovita radionica koju pokreće MkDocs, s pretraživanjem, kopiranjem i mogućnostima promjene teme
- **Integracija s GitHub Codespacesom**: Postavljanje razvojnog okruženja jednim klikom
- **Strukturirani put učenja**: Vježbe vođene kroz 8 modula (Ukupno 3 – 4 sata)
- **Postupna metodologija**: Uvod → Odabir → Provjera → Rastavljanje → Konfiguracija → Prilagodba → Uklanjanje → Zaključak
- **Interaktivno okruženje DevContainer**: Unaprijed konfigurirani alati i ovisnosti

#### Struktura modula radionice
Radionica prati **postupnu metodologiju od 8 modula** koja vas vodi od istraživanja do vještine implementacije:

| Modul | Tema | Što ćete raditi | Trajanje |
|--------|-------|----------------|----------|
| **0. Uvod** | Pregled radionice | Razumjeti ciljeve učenja, preduvjete i strukturu radionice | 15 min |
| **1. Odabir** | Otkrivanje predložaka | Istražiti AZD predloške i odabrati odgovarajući AI predložak za svoj scenarij | 20 min |
| **2. Provjera** | Implementacija i provjera | Implementirati predložak pomoću `azd up` i provjeriti funkcionira li infrastruktura | 30 min |
| **3. Rastavljanje** | Razumijevanje strukture | Istražiti arhitekturu predloška, datoteke Bicep i organizaciju koda pomoću GitHub Copilota | 30 min |
| **4. Konfiguracija** | Detaljan pregled datoteke azure.yaml | Usavršiti `azure.yaml` konfiguraciju, kuke životnog ciklusa i varijable okruženja | 30 min |
| **5. Prilagodba** | Prilagodite prema svojim potrebama | Omogućiti AI Search, praćenje i evaluaciju te prilagoditi rješenje svom scenariju | 45 min |
| **6. Uklanjanje** | Čišćenje | Sigurno ukloniti dodijeljene resurse pomoću `azd down --purge` | 15 min |
| **7. Zaključak** | Sljedeći koraci | Pregledati postignuća i ključne koncepte te nastaviti put učenja | 15 min |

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
Po završetku radionice polaznici će moći:
- **Implementirati produkcijske AI aplikacije**: Koristiti AZD s uslugama Microsoft Foundry
- **Ovladati arhitekturama s više agenata**: Implementirati koordinirana rješenja s AI agentima
- **Primjenjivati najbolje sigurnosne prakse**: Konfigurirati provjeru autentičnosti i kontrolu pristupa
- **Optimizirati za skaliranje**: Osmisliti isplative implementacije visokih performansi
- **Otklanjati poteškoće s implementacijama**: Samostalno rješavati uobičajene probleme

#### 📖 Resursi radionice
- **🎥 Interaktivni vodič**: [Materijali radionice](workshop/README.md) - Okruženje za učenje u pregledniku
- **📋 Upute za svaki modul**:
  - [0. Uvod](workshop/docs/instructions/0-Introduction.md) - Pregled i ciljevi radionice
  - [1. Odabir](workshop/docs/instructions/1-Select-AI-Template.md) - Pronalaženje i odabir AI predložaka
  - [2. Provjera](workshop/docs/instructions/2-Validate-AI-Template.md) - Implementacija i provjera predložaka
  - [3. Rastavljanje](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Istraživanje arhitekture predložaka
  - [4. Konfiguracija](workshop/docs/instructions/4-Configure-AI-Template.md) - Ovladavanje datotekom azure.yaml
  - [5. Prilagodba](workshop/docs/instructions/5-Customize-AI-Template.md) - Prilagodba prema vlastitom scenariju
  - [6. Uklanjanje](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Čišćenje resursa
  - [7. Zaključak](workshop/docs/instructions/7-Wrap-up.md) - Pregled i sljedeći koraci
- **🛠AI laboratorij radionice**: [AI laboratorij radionice](docs/chapter-02-ai-development/ai-workshop-lab.md) - Vježbe usmjerene na AI
- **💡 Brzi početak**: [Vodič za postavljanje radionice](workshop/README.md#browser-based-guide) - Konfiguracija okruženja

**Idealno za**: Korporativne edukacije, sveučilišne kolegije, samostalno učenje i intenzivne programe za razvojne inženjere.

---

## 📖 Detaljniji pregled: mogućnosti AZD-a

Osim osnovnih mogućnosti, AZD pruža napredne značajke za produkcijske implementacije:

- **Implementacije temeljene na predlošcima** - Koristite unaprijed izrađene predloške za uobičajene obrasce aplikacija
- **Infrastruktura kao kod** - Upravljajte resursima Azurea pomoću alata Bicep ili Terraform  
- **Integrirani tijekovi rada** - Jednostavno dodjeljujte resurse aplikacijama, implementirajte ih i nadzirite
- **Prilagođeno razvojnim inženjerima** - Optimizirano za produktivnost i iskustvo razvojnih inženjera

### **AZD + Microsoft Foundry: idealno za AI implementacije**

**Zašto odabrati AZD za AI rješenja?** AZD rješava najčešće izazove s kojima se suočavaju razvojni inženjeri u području AI-ja:

- **Predlošci spremni za AI** - Unaprijed konfigurirani predlošci za modele Microsoft Foundry, usluge Azure AI i radna opterećenja strojnog učenja
- **Sigurne AI implementacije** - Ugrađeni sigurnosni obrasci za AI usluge, API ključeve i krajnje točke modela  
- **Obrasci za produkcijski AI** - Najbolji postupci za skalabilne i isplative implementacije AI aplikacija
- **AI tijekovi rada od početka do kraja** - Od razvoja modela do implementacije u produkciju uz odgovarajući nadzor
- **Optimizacija troškova** - Pametna dodjela resursa i strategije skaliranja za AI radna opterećenja
- **Integracija s Microsoft Foundryjem** - Jednostavno povezivanje s katalogom modela i krajnjim točkama Microsoft Foundryja

---

## 🎯 Biblioteka predložaka i primjera

### Izdvojeno: predlošci za Microsoft Foundry
**Započnite ovdje ako implementirate AI aplikacije!**

> **Napomena:** Ovi predlošci prikazuju različite AI obrasce. Neki su vanjski Azure Samples, a drugi su lokalne implementacije.

| Predložak | Poglavlje | Složenost | Usluge | Vrsta |
|----------|---------|------------|----------|------|
| [**Početak rada s AI čavrljanjem**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Poglavlje 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Vanjski |
| [**Početak rada s AI agentima**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Poglavlje 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Vanjski |
| [**Demo aplikacija Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Poglavlje 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (zadano) + Storage | Vanjski |
| [**Brzi početak za aplikaciju OpenAI Chat**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Poglavlje 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Vanjski |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Poglavlje 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Vanjski |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Poglavlje 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Vanjski |
| [**Rješenje za maloprodaju s više agenata**](examples/retail-scenario.md) | Poglavlje 5 | ⭐⭐⭐⭐ | Predložena arhitektura i okvir infrastrukture; potrebna je implementacija aplikacije | **Lokalni nacrt** |

### Izdvojeno: cjeloviti scenariji učenja
**Predlošci aplikacija spremnih za produkciju povezani s poglavljima za učenje**

| Predložak | Poglavlje za učenje | Složenost | Ključna tema učenja |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Poglavlje 2 | ⭐ | Osnovni obrasci implementacije AI-ja |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Poglavlje 2 | ⭐⭐ | Implementacija RAG-a pomoću usluge Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Poglavlje 2 | ⭐⭐ | Čavrljanje uz agente i testovi evaluacije specifični za primjer |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Poglavlje 5 | ⭐⭐⭐ | Okvir za agente i pozivanje funkcija |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Poglavlje 8 | ⭐⭐⭐ | Orkestracija AI-ja za poduzeća |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Poglavlje 5 | ⭐⭐⭐⭐ | Arhitektura s više agenata: agenti za kupce i zalihe |

### Učenje prema vrsti primjera

> **📌 Lokalni i vanjski primjeri:**  
> **Lokalni primjeri** (u ovom repozitoriju) = U README-u primjera provjerite stanje implementacije i preduvjete
> **Vanjski primjeri** (Azure Samples) = Klonirajte iz povezanih repozitorija

#### Lokalni primjeri (Spremno za korištenje)
- [**Rješenje za maloprodaju s više agenata**](examples/retail-scenario.md) - Nacrt arhitekture s okvirom ARM infrastrukture
  - Predložene uloge agenata za kupce i zalihe
  - Potrebno je implementirati i provjeriti nadzor, evaluaciju i kod aplikacije
  - Samo dodjela resursa ne stvara funkcionalnu maloprodajnu aplikaciju

#### Lokalni primjeri – aplikacije u spremnicima (Poglavlja 2 – 5)
**Sveobuhvatni primjeri implementacije u spremnicima u ovom repozitoriju:**
- [**Primjeri aplikacija u spremnicima**](examples/container-app/README.md) - Cjelovit vodič za implementacije u spremnicima
  - [Jednostavan Flask API](../../examples/container-app/simple-flask-api) - Osnovni REST API sa skaliranjem na nulu
  - [Arhitektura mikrousluga](../../examples/container-app/microservices) - Primjer za učenje s dvije usluge; dodatno je potrebno ojačati ga za produkciju
  - Obrasci za brzi početak, produkciju i napredne implementacije
  - Smjernice za nadzor, sigurnost i optimizaciju troškova

#### Vanjski primjeri – jednostavne aplikacije (Poglavlja 1 – 2)
**Klonirajte ove repozitorije Azure Samples da biste započeli:**
- [Jednostavna web-aplikacija – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Osnovni obrasci implementacije
- [Statično web-mjesto – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementacija statičnog sadržaja
- [Aplikacija Container Apps - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - implementacija REST API-ja

#### Vanjski primjeri – integracija baza podataka (Poglavlja 3–4)  
- [Aplikacija baze podataka – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - obrasci povezivanja s bazama podataka
- [Funkcije + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - tijek rada s podacima bez poslužitelja

#### Vanjski primjeri – napredni obrasci (Poglavlja 4–8)
- [Mikroservisi u Javi](https://github.com/Azure-Samples/java-microservices-aca-lab) - arhitekture s više usluga
- [Poslovi u aplikacijama kontejnera](https://github.com/Azure-Samples/container-apps-jobs) - obrada u pozadini  
- [Cjevovod za strojno učenje u poduzeću](https://github.com/Azure/mlops-v2) - referentni obrasci za MLOps; nije predložak AZD-a spreman za izravnu upotrebu

### Zbirke vanjskih predložaka
- [**Službena galerija predložaka AZD**](https://azure.github.io/awesome-azd/) - odabrana zbirka službenih predložaka i predložaka zajednice
- [**Predlošci Azure Developer CLI-ja**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - dokumentacija predložaka na Microsoft Learn
- [**Direktorij s primjerima**](examples/README.md) - lokalni primjeri za učenje s detaljnim objašnjenjima

---

## 📚 Resursi i reference za učenje

### Brzi podsjetnici
- [**Sažetak naredbi**](resources/cheat-sheet.md) - osnovne naredbe azd organizirane po poglavljima
- [**Pojmovnik**](resources/glossary.md) - terminologija za Azure i azd  
- [**Česta pitanja**](resources/faq.md) - česta pitanja organizirana po poglavljima za učenje
- [**Vodič za učenje**](resources/study-guide.md) - sveobuhvatne praktične vježbe

### Praktične radionice
- [**Radionica AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - omogućite implementaciju svojih AI rješenja putem AZD-a (2–3 sata)
- [**Interaktivna radionica**](workshop/README.md) - vođene vježbe u 8 modula uz MkDocs i GitHub Codespaces
  - Slijedi: Uvod → Odabir → Provjera valjanosti → Razlaganje → Konfiguracija → Prilagodba → Uklanjanje → Završetak

### Vanjski resursi za učenje
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centar za arhitekturu Azurea](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azureov kalkulator cijena](https://azure.microsoft.com/pricing/calculator/)
- [Status Azurea](https://status.azure.com/)

### Vještine AI agenata za vaš uređivač
- [**Microsoftove vještine za Azure na skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 otvorenih vještina agenata za Azure AI, Foundry, implementaciju, dijagnostiku, optimizaciju troškova i drugo. Instalirajte ih u GitHub Copilot, Cursor, Claude Code ili bilo kojeg podržanog agenta:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Kratki vodič za otklanjanje poteškoća

**Uobičajeni problemi s kojima se susreću početnici i njihova neposredna rješenja:**

<details>
<summary><strong>❌ „azd: naredba nije pronađena”</strong></summary>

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
<summary><strong>❌ „Nije pronađena pretplata” ili „Pretplata nije postavljena”</strong></summary>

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
<summary><strong>❌ „azd up” ne uspijeva na pola postupka</strong></summary>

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
<summary><strong>❌ „Provjera autentičnosti nije uspjela” ili „Token je istekao”</strong></summary>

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
<summary><strong>❌ „Resurs već postoji” ili sukobi naziva</strong></summary>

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
<summary><strong>❌ „Pristup je odbijen” ili „Zabranjeno”</strong></summary>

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
<summary><strong>❌ Ne možete pronaći URL implementirane aplikacije</strong></summary>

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

### 📚 Potpuni resursi za otklanjanje poteškoća

- **Vodič za uobičajene probleme:** [Detaljna rješenja](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemi specifični za AI:** [Otklanjanje poteškoća s AI-jem](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Vodič za uklanjanje pogrešaka:** [Uklanjanje pogrešaka korak po korak](docs/chapter-07-troubleshooting/debugging.md)
- **Zatražite pomoć:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Završetak tečaja i certifikacija

### Praćenje napretka
Pratite svoj napredak u učenju kroz svako poglavlje:

- [ ] **Poglavlje 1**: Osnove i brzi početak ✅
- [ ] **Poglavlje 2**: Razvoj s AI-jem na prvom mjestu ✅  
- [ ] **Poglavlje 3**: Konfiguracija i provjera autentičnosti ✅
- [ ] **Poglavlje 4**: Infrastruktura kao kod i implementacija ✅
- [ ] **Poglavlje 5**: AI rješenja s više agenata ✅
- [ ] **Poglavlje 6**: Provjera valjanosti i planiranje prije implementacije ✅
- [ ] **Poglavlje 7**: Otklanjanje poteškoća i uklanjanje pogrešaka ✅
- [ ] **Poglavlje 8**: Obrasci za produkciju i poduzeća ✅

### Provjera znanja
Nakon završetka svakog poglavlja provjerite svoje znanje tako da:
1. **Praktična vježba**: dovršite praktičnu implementaciju iz poglavlja
2. **Provjera znanja**: pregledate odjeljak s čestim pitanjima za svoje poglavlje
3. **Rasprava u zajednici**: podijelite svoje iskustvo na Azure Discordu
4. **Sljedeće poglavlje**: prijeđete na sljedeću razinu složenosti

### Prednosti završetka tečaja
Nakon što završite sva poglavlja, imat ćete:
- **Iskustvo iz produkcije**: implementirane stvarne AI aplikacije na Azureu
- **Profesionalne vještine**: mogućnosti implementacije spremne za poduzeća  
- **Priznanje zajednice**: status aktivnog člana zajednice razvojnih inženjera za Azure
- **Napredovanje u karijeri**: traženo stručno znanje o AZD-u i implementaciji AI-ja

---

## 🤝 Zajednica i podrška

### Zatražite pomoć i podršku
- **Tehnički problemi**: [Prijavite pogreške i zatražite nove značajke](https://github.com/microsoft/azd-for-beginners/issues)
- **Pitanja o učenju**: [Zajednica Microsoft Azure na Discordu](https://discord.gg/microsoft-azure) i [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pomoć za pitanja specifična za AI**: Pridružite se poslužitelju [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentacija**: [Službena dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Uvidi zajednice sa servisa Microsoft Foundry Discord

**Teme o kojima raspravlja zajednica:**
- implementacije s više usluga, upravljanje vjerodajnicama i spremnost za produkciju
- predlošci specifični za AI, vodiči za otklanjanje poteškoća i najbolje prakse

**Pridružite se našoj zajednici kako biste:**
- podijelili svoja iskustva s AZD-om i AI-jem te zatražili pomoć
- dobili rani pristup pretpregledima novih AI predložaka
- doprinijeli najboljim praksama za implementaciju AI-ja
- utjecali na razvoj budućih značajki za AI i AZD

### Doprinos tečaju
Dobrodošli su vaši doprinosi! Pročitajte naš [Vodič za doprinos](CONTRIBUTING.md) za pojedinosti o sljedećem:
- **Poboljšanja sadržaja**: unaprijedite postojeća poglavlja i primjere
- **Novi primjeri**: dodajte scenarije i predloške iz stvarnog svijeta  
- **Prijevod**: pomozite održavati podršku za više jezika
- **Prijave pogrešaka**: poboljšajte točnost i jasnoću
- **Standardi zajednice**: slijedite naše smjernice za uključivu zajednicu

---

## 📄 Informacije o tečaju

### Licenca
Ovaj je projekt licenciran pod licencom MIT – pojedinosti potražite u datoteci [LICENSE](../../LICENSE) .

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
[![Edge AI za početnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za početnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agenti za početnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativnom AI-ju
[![Generativni AI za početnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativni AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativni AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativni AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Osnovni tečajevi
[![Strojno učenje za početnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Znanost o podacima za početnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI za početnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetička sigurnost za početnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web-razvoj za početnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT za početnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj za XR za početnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o Copilotu
[![Copilot za programiranje u paru uz AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigacija tečajem

**🚀 Spremni ste početi učiti?**

**Početnici**: Počnite s poglavljem [1. poglavlje: Osnove i brzi početak](#-chapter-1-foundation--quick-start)  
**Razvojni inženjeri za AI**: Skočite na poglavlje [2. poglavlje: Razvoj s AI-jem na prvom mjestu](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Iskusni razvojni inženjeri**: Započnite s poglavljem [3. poglavlje: Konfiguracija i provjera autentičnosti](#️-chapter-3-configuration--authentication)

**Sljedeći koraci**: [Započnite 1. poglavlje – osnove AZD-a](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->