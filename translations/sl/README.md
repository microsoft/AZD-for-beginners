# AZD za začetnike: strukturirana učna pot

![AZD za začetnike](../../translated_images/sl/azdbeginners.5527441dd9f74068.webp) 

[![Opazovalci na GitHubu](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Razcepi na GitHubu](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Zvezdice na GitHubu](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Samodejni prevodi (Vedno posodobljeno)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabščina](../ar/README.md) | [Bengalščina](../bn/README.md) | [Bolgarščina](../bg/README.md) | [Burmanščina (Mjanmar)](../my/README.md) | [Kitajščina (Poenostavljena)](../zh-CN/README.md) | [Kitajščina (Tradicionalna, Hongkong)](../zh-HK/README.md) | [Kitajščina (Tradicionalna, Makav)](../zh-MO/README.md) | [Kitajščina (Tradicionalna, Tajvan)](../zh-TW/README.md) | [Hrvaščina](../hr/README.md) | [Češčina](../cs/README.md) | [Danščina](../da/README.md) | [Nizozemščina](../nl/README.md) | [Estonščina](../et/README.md) | [Finščina](../fi/README.md) | [Francoščina](../fr/README.md) | [Nemščina](../de/README.md) | [Grščina](../el/README.md) | [Hebrejščina](../he/README.md) | [Hindijščina](../hi/README.md) | [Madžarščina](../hu/README.md) | [Indonezijščina](../id/README.md) | [Italijanščina](../it/README.md) | [Japonščina](../ja/README.md) | [Kanadščina](../kn/README.md) | [Kmerščina](../km/README.md) | [Korejščina](../ko/README.md) | [Litovščina](../lt/README.md) | [Malajščina](../ms/README.md) | [Malajalamščina](../ml/README.md) | [Maratščina](../mr/README.md) | [Nepalščina](../ne/README.md) | [Nigerijska pidžinščina](../pcm/README.md) | [Norveščina](../no/README.md) | [Perzijščina (Farsi)](../fa/README.md) | [Poljščina](../pl/README.md) | [Portugalščina (Brazilija)](../pt-BR/README.md) | [Portugalščina (Portugalska)](../pt-PT/README.md) | [Pandžabščina (Gurmuki)](../pa/README.md) | [Romunščina](../ro/README.md) | [Ruščina](../ru/README.md) | [Srbščina (Cirilica)](../sr/README.md) | [Slovaščina](../sk/README.md) | [Slovenščina](./README.md) | [Španščina](../es/README.md) | [Svahilščina](../sw/README.md) | [Švedščina](../sv/README.md) | [Tagaloščina (Filipinščina)](../tl/README.md) | [Tamilščina](../ta/README.md) | [Telugu](../te/README.md) | [Tajščina](../th/README.md) | [Turščina](../tr/README.md) | [Ukrajinščina](../uk/README.md) | [Urdujščina](../ur/README.md) | [Vietnamščina](../vi/README.md)

> **Raje klonirate lokalno?**
>
> To skladišče vključuje več kot 50 jezikovnih prevodov, kar znatno poveča velikost prenosa. Če želite klonirati brez prevodov, uporabite delni prevzem:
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
> Tako dobite vse, kar potrebujete za dokončanje tečaja, prenos pa je precej hitrejši.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novosti v azd danes

> **Osnovni podatki o preverjanju vzorcev (2026-12-10):** Najnovejša stabilna osrednja izdaja je
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Ta izdaja spremeni zamenjavo okolij tako, da ohrani narekovaje, poševnice nazaj
> in prelome vrstic v Bicep/in parametrih Terraform. Obstoječe cevovode je treba znova zagnati
> `azd pipeline config` in pregledati ustvarjene spremembe. Nova podpora za
> `azd infra generate` ponudnike razširitev ostaja v **predogledu**.
> Oglejte si [zapis o preverjanju vzorcev](examples/VALIDATION.md) za podatke o tem, kaj je bilo dejansko
> preverjeno; pregled izdaje ni dokaz uspešne uvedbe v oblak.

### Kaj za vaše učenje pomenijo decembrska preverjanja vzorcev

Začnite s [štirimi lokalnimi vzorci aplikacij](examples/README.md), za katere obstajajo
datirani dokazi preverjanja v Azure. Preizkusi maloprodajnega inventarja in klicev za vdelave
so bili prav tako uspešni, vendar je celotna maloprodajna uvedba v več regij še vedno blokirana;
njeni vsebniki so označbe mesta, ne delujoča aplikacija z več agenti.

Celotna slika Bookworm [vsebnika za razvoj](docs/chapter-01-foundation/dev-containers.md)
se zgradi. Privzeti korak po ustvarjanju ni uspel zaradi napak TLS javnega PyPI v omrežju za preverjanje;
izrecna zrcalna kopija s preverjanjem potrdila je dokončala nastavitev. Med desetimi pripetimi
zunanjimi skladišči je bilo uspešno opravljenih 11 od 20 preverjanj gradnje/komponent, devet pa jih
ostaja blokiranih. Ti rezultati ne potrjujejo uvedb v zunanje storitve Azure.
Za [učni priročnik](resources/study-guide.md) uporabite pot za vajo, za točne dokaze in omejitve pa
[zapis o preverjanju](examples/VALIDATION.md) .

> 📌 **Posodobitev splošne razpoložljivosti Foundry (2026-11-09):** Paket **`microsoft.foundry` 1.0 je splošno razpoložljiv**, je bila objavljena [5. novembra 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Uporabite **`azd >= 1.37.0`** in ga namestite z `azd ext install microsoft.foundry`. Za nastavitev, lokalno testiranje in uvedbo sledite [vodniku za gostujočega agenta](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) . Ta posodobitev temelji na objavljenih navodilih, ne na aktivni uvedbi v Azure; splošna razpoložljivost paketa ne pomeni, da so vse izbirne funkcije, razširitve ali SDK-ji splošno razpoložljivi.

Azure Developer CLI podpira številne vrste aplikacij, vključno s spletnimi aplikacijami, API-ji in agenti umetne inteligence, prek podprtih gostiteljev, predlog in razširitev.

Kaj to pomeni za vas:

- **Paket za razvoj Foundry s splošno razpoložljivostjo.** `microsoft.foundry` namesti sedem osnovnih razširitev, med njimi Agents, Projects in Agent Inspector. Koda agentov in nastavitve uvajanja ostanejo skupaj v `azure.yaml`.
- **Najprej testirajte lokalno, nato uvedite svojo kodo.** Uporabite `azd ai agent init --deploy-mode code`, `azd provision`, in `azd ai agent run` za pregled lokalnih zahtev in odgovorov. Nato uporabite `azd deploy` za oddaljeno gradnjo v Foundry, brez lokalne gradnje vsebnika.
- **Kakovost merite ločeno.** Namestite **`azure.ai.evaluations`** za `azd ai eval generate`, `init`, in `run start`; ni vključen v paket. Pregledane nabore podatkov in merila ocenjevanja hranite skupaj s kodo. Pri starejših projektih upoštevajte [vodnik za prehod na vrednotenje in optimizacijo](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Znova uporabite konfiguracijo v CI/in CD.** Po uspešnem `azd up`nastavite cevovod z uporabo `azd pipeline config`. Namestite paket v izvajalno okolje in ohranite ustvarjene nastavitve za preverjanje pristnosti in okolje.
- **Preprostejša vsakodnevna opravila.** Nedavne izdaje so poskrbele, da so ukazi `azd init` idempotentni (in jih je varno znova zagnati), omogočile `azd auth login` samodejno odstranjevanje zastarelih žetonov ter dodale prijazen `azd tool` poziv za prvo nastavitev.
- **Osnovni potek dela se ni spremenil.** Ukazi so enaki ne glede na to, ali uvajate aplikacijo za opravila, mikrostoritev ali rešitev umetne inteligence z več agenti.

> **Opomba za uporabnike Aspire:** Microsoft izdelek zdaj imenuje preprosto **Aspire** (prej » .NET Aspire «). Podpora za Aspire v azd ostaja nespremenjena – spremenilo se je samo ime.

Če ste azd že uporabljali, je podpora za umetno inteligenco naravna nadgradnja – ne ločeno orodje ali napredna učna pot. Če začenjate na novo, se boste naučili enega poteka dela, ki deluje za vse.

---

## 🚀 Kaj je Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** je razvijalcem prijazno orodje ukazne vrstice, ki poenostavi uvajanje aplikacij v Azure. Namesto ročnega ustvarjanja in povezovanja več deset virov Azure lahko celotne aplikacije uvedete z enim samim ukazom.

### Čarobnost ukaza `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Predloga zagotovi aplikacijo in konfiguracijo infrastrukture. Za uspešno uvedbo so še vedno potrebne podprte storitve,/modeli, zadostna kvota in dovoljenja, pravilni vnosi ter preverjanje uvedene aplikacije. `azd up` ne zagotavlja samodejno, da je predloga varna, skladna s predpisi ali pripravljena za produkcijo.

---

## ❓ Azure Developer CLI in Azure CLI: v čem se razlikujeta?

To je najpogostejše vprašanje, ki ga zastavljajo začetniki. Preprost odgovor je:

| Funkcija | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Namen** | Upravljanje posameznih virov Azure | Uvajanje celotnih aplikacij |
| **Pristop** | Osredotočenost na infrastrukturo | Osredotočenost na aplikacije |
| **Primer** | `az webapp create --name myapp...` | `azd up` |
| **Učna krivulja** | Poznati morate storitve Azure | Poznati morate samo svojo aplikacijo |
| **Najprimernejše za** | DevOps, infrastrukturo | Razvijalce, izdelavo prototipov |

### Preprosta primerjava

- **Azure CLI** je kot komplet orodij za gradnjo hiše – kladiva, žage in žeblji. Z njim lahko zgradite karkoli, vendar morate poznati gradnjo.
- **Azure Developer CLI** je kot najem izvajalca – opišete, kaj želite, on pa poskrbi za gradnjo.

### Kdaj uporabiti posamezno orodje

| Primer | Uporabite |
|----------|----------|
| »Svojo spletno aplikacijo želim hitro uvesti« | `azd up` |
| »Ustvariti moram samo račun za shranjevanje« | `az storage account create` |
| »Gradim celotno aplikacijo umetne inteligence« | `azd init --template azure-search-openai-demo` |
| »Odpraviti moram napako v določenem viru Azure« | `az resource show` |
| »Uvesti želim aplikacijo v svoje konfigurirano produkcijsko okolje« | Pred uporabo preglejte konfiguracijo, dostop, stroške in operativne omejitve `azd up --environment production` |

### Delujeta skupaj!

AZD in Azure CLI imata ločeni nastavitvi preverjanja pristnosti in konfiguracije. Za AZD uporabite `azd auth login` za AZD, za Azure CLI pa `az login` kadar kavelj ali diagnostični ukaz izrecno zahteva Azure CLI. Uporabite lahko obe orodji:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Poiščite predloge v zbirki Awesome AZD

Ne začenjajte od začetka! **Awesome AZD** je skupnostna zbirka predlog, pripravljenih za uvedbo:

| Vir | Opis |
|----------|-------------|
| 🔗 [**Galerija Awesome AZD**](https://azure.github.io/awesome-azd/) | Prebrskajte več kot 200 predlog in jih uvedite z enim klikom |
| 🔗 [**Predložite predlogo**](https://github.com/Azure/awesome-azd/issues) | Prispevajte svojo predlogo skupnosti |
| 🔗 [**Skladišče GitHub**](https://github.com/Azure/awesome-azd) | Označite z zvezdico in raziščite izvorno kodo |

### Priljubljene predloge umetne inteligence iz zbirke Awesome AZD

Izberite eno predlogo in jo uporabite v njeni lastni prazni mapi; spodnji ukazi so alternativne možnosti. Končni `.` ustvari to mapo.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Začnite v treh korakih

Pred začetkom preverite, ali je vaš računalnik pripravljen za predlogo, ki jo želite uvesti:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Če katero od zahtevanih preverjanj ne uspe, to najprej odpravite, nato pa nadaljujte s hitrim začetkom.

### 1. korak: Namestite AZD (2 minuti)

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

### 2. korak: Prijavite se za AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Če niste prepričani, katero možnost potrebujete, sledite celotnemu postopku nastavitve v razdelku [Namestitev in nastavitev](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. korak: uvedite svojo prvo aplikacijo

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Pričakovano: HTTP 200 z `"status": "healthy"`. Sporočilo o dokončanem uvajanju
samo po sebi ni dokaz, da aplikacija deluje. Starejša predloga `todo-nodejs-mongo`
je arhivirana; za ta hitri začetek uporabite vzdrževani lokalni primer.

### Čiščenje (Ne pozabite!)

```bash
# Review the resources before confirming their removal
azd down
```

Čiščenje zaženite iz imenika izbranega vzorca in pred potrditvijo preverite točno okolje
in skupino virov. Odstranitev preverite v Azure; oddana zahteva za
brisanje še ne pomeni, da je brisanje dokončano. Ponovno uporabljeni viri Foundry in uvedbe ARM za maloprodajo
zahtevajo lasten [pregled čiščenja](examples/README.md#cleanup).
Poverilnice, zasebne identifikatorje računa/virov in izpise okolja
hranite zunaj objav, prijav težav in zahtev za spajanje.

---

## 📚 Kako uporabljati ta tečaj

Ta tečaj je zasnovan za **postopno učenje** – začnite tam, kjer vam ustreza, in nadaljujte po korakih:

| Vaše izkušnje | Začnite tukaj |
|-----------------|------------|
| **Azure vam je povsem nov** | [Poglavje 1: Osnove](#-chapter-1-foundation--quick-start) |
| **Poznate Azure, AZD pa ne** | [Poglavje 1: Osnove](#-chapter-1-foundation--quick-start) |
| **Želite uvajati aplikacije z UI** | [Poglavje 2: Razvoj z UI v ospredju](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Želite praktično vadbo** | [🎓 Interaktivna delavnica](workshop/README.md) – vodena laboratorijska vaja, 3–4 ure |
| **Potrebujete vzorce za produkcijo** | [Poglavje 8: Produkcija in podjetja](#-chapter-8-production--enterprise-patterns) |

### Hitra nastavitev

1. **Razvejite to skladišče**: [![razvejitve GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonirajte ga**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Poiščite pomoč**: [Skupnost Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Raje klonirate lokalno??**

> To skladišče vključuje več kot 50 jezikovnih prevodov, kar znatno poveča velikost prenosa. Če želite klonirati brez prevodov, uporabite delni checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Tako boste dobili vse, kar potrebujete za dokončanje tečaja, prenos pa bo precej hitrejši.


## Pregled tečaja

Obvladajte Azure Developer CLI (azd) skozi strukturirana poglavja, zasnovana za postopno učenje. **Poseben poudarek je na uvajanju aplikacij z UI in integraciji Microsoft Foundry.**

### Zakaj je ta tečaj bistven za sodobne razvijalce

Razvijalci, ki uvajajo delovne obremenitve z UI, pogosto potrebujejo smernice za:
- kompleksne večstoritvene arhitekture UI
- najboljše prakse za produkcijsko uvajanje UI  
- integracijo in konfiguracijo storitev Azure UI
- optimizacijo stroškov za delovne obremenitve z UI
- odpravljanje težav, značilnih za uvajanje UI

### Cilji učenja

Po zaključku tega strukturiranega tečaja boste znali:
- **Obvladati osnove AZD**: osnovne koncepte, namestitev in konfiguracijo
- **Uvajati aplikacije z UI**: uporabljati AZD s storitvami Microsoft Foundry
- **Uvesti infrastrukturo kot kodo**: upravljati vire Azure s predlogami Bicep
- **Odpravljati težave pri uvajanju**: reševati pogoste težave in odpravljati napake
- **Optimizirati za produkcijo**: varnost, prilagajanje obsega, spremljanje in upravljanje stroškov
- **Ustvarjati rešitve z več agenti**: uvajati kompleksne arhitekture UI

## Preden začnete: računi, dostop in predpostavke

Preden začnete 1. poglavje, poskrbite, da imate pripravljeno naslednje. Koraki namestitve v nadaljevanju tega vodnika predpostavljajo, da so te osnovne zahteve že izpolnjene.

- **Naročnina Azure**: Uporabite lahko obstoječo službeno ali osebno naročnino oziroma ustvarite [brezplačno preskusno naročnino](https://aka.ms/azurefreetrial) za začetek.
- **Dovoljenje za ustvarjanje virov Azure**: Za večino vaj potrebujete vsaj dostop z vlogo **Contributor** v ciljni naročnini ali skupini virov. V nekaterih poglavjih se lahko predpostavlja tudi, da lahko ustvarjate skupine virov, upravljane identitete in dodelitve RBAC.
- [**Račun GitHub**](https://github.com): Uporaben je za razvejanje skladišča, spremljanje lastnih sprememb in uporabo GitHub Codespaces za delavnico.
- **Predpogoji za izvajanje predlog**: Nekatere predloge zahtevajo lokalna orodja, kot so Node.js, Python, Java ali Docker. Pred začetkom zaženite preverjevalnik nastavitev, da pravočasno odkrijete manjkajoča orodja.
- **Osnovno poznavanje terminala**: Ni vam treba biti strokovnjak, vendar morate znati izvajati ukaze, kot sta `git clone`, `azd auth login`, in `azd up`.

> **Delo v naročnini podjetja?**
> Če okolje Azure upravlja skrbnik, vnaprej preverite, ali lahko uvajate vire v naročnino ali skupino virov, ki jo nameravate uporabiti. Če ne, pred začetkom zaprosite za preskusno naročnino ali dostop z vlogo Contributor.

> **Ste novi v Azure??**
> Začnite z lastno preskusno naročnino Azure ali naročnino s plačilom po porabi na https://aka.ms/azurefreetrial tako boste lahko dokončali vaje od začetka do konca, ne da bi čakali na odobritve na ravni najemnika.

## 🗺️ Zemljevid tečaja: hitra navigacija po poglavjih

Vsako poglavje ima namensko datoteko README s cilji učenja, hitrimi začetki in vajami:

| Poglavje | Tema | Lekcije | Trajanje | Zahtevnost |
|---------|-------|---------|----------|------------|
| **[Pogl. 1: Osnove](docs/chapter-01-foundation/README.md)** | Uvod | [Osnove AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Namestitev](docs/chapter-01-foundation/installation.md) &#124; [Prvi projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Pogl. 2: Razvoj UI](docs/chapter-02-ai-development/README.md)** | Aplikacije z UI v ospredju | [Integracija Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenti UI](docs/chapter-02-ai-development/agents.md) &#124; [Uvajanje modelov](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Delavnica](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 uri | ⭐⭐ |
| **[Pogl. 3: Konfiguracija](docs/chapter-03-configuration/README.md)** | Preverjanje pristnosti in varnost | [Konfiguracija](docs/chapter-03-configuration/configuration.md) &#124; [Preverjanje pristnosti in varnost](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Pogl. 4: Infrastruktura](docs/chapter-04-infrastructure/README.md)** | IaC in uvajanje | [Vodnik za uvajanje](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Zagotavljanje virov](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 ure | ⭐⭐⭐ |
| **[Pogl. 5: Več agentov](docs/chapter-05-multi-agent/README.md)** | Rešitve z agenti UI | [Maloprodajni scenarij](examples/retail-scenario.md) &#124; [Vzorci usklajevanja](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 ure | ⭐⭐⭐⭐ |
| **[Pogl. 6: Pred uvajanjem](docs/chapter-06-pre-deployment/README.md)** | Načrtovanje in preverjanje | [Predhodna preverjanja](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Načrtovanje zmogljivosti](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Izbira SKU-ja](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 ura | ⭐⭐ |
| **[Pogl. 7: Odpravljanje težav](docs/chapter-07-troubleshooting/README.md)** | Odpravljanje napak in popravki | [Pogoste težave](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Odpravljanje napak](docs/chapter-07-troubleshooting/debugging.md) &#124; [Težave z UI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 ure | ⭐⭐ |
| **[Pogl. 8: Produkcija](docs/chapter-08-production/README.md)** | Vzorci za podjetja | [Prakse za produkcijo](docs/chapter-08-production/production-ai-practices.md) | 2–3 ure | ⭐⭐⭐⭐ |
| **[🎓 Delavnica](workshop/README.md)** | Praktična laboratorijska vaja | [Uvod](workshop/docs/instructions/0-Introduction.md) &#124; [Izbira](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Preverjanje](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Razčlenitev](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguracija](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Prilagoditev](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Odstranitev](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Zaključek](workshop/docs/instructions/7-Wrap-up.md) | 3–4 ure | ⭐⭐ |

**Skupno trajanje tečaja:** ~10–14 ur | **Napredovanje v znanju:** Od začetnika do pripravljenosti za produkcijo

---

## 📚 Učna poglavja

*Učno pot izberite glede na izkušnje in cilje*

### 🚀 Poglavje 1: Osnove in hitri začetek
**Predpogoji**: Naročnina Azure, osnovno poznavanje ukazne vrstice  
**Trajanje**: 30–45 minut  
**Zahtevnost**: ⭐

#### Kaj se boste naučili
- Razumeti osnove Azure Developer CLI
- Namestiti AZD na svoji platformi
- Uspešno izvesti prvo uvajanje

#### Učni viri
- **🎯 Začnite tukaj**: [Kaj je Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorija**: [Osnove AZD](docs/chapter-01-foundation/azd-basics.md) – osnovni koncepti in terminologija
- **⚙️ Nastavitev**: [Namestitev in nastavitev](docs/chapter-01-foundation/installation.md) – vodniki za posamezne platforme
- **🛠️ Praktično delo**: [Vaš prvi projekt](docs/chapter-01-foundation/first-project.md) – vadnica po korakih
- **📋 Hitri priročnik**: [Pregled ukazov](resources/cheat-sheet.md)

#### Praktične vaje
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Rezultat poglavja**: Uspešno uvedite preprosto spletno aplikacijo v Azure z uporabo AZD

**✅ Preverjanje uspešnosti:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Vloženi čas:** 30–45 minut  
**📈 Raven znanja po zaključku:** Zna samostojno uvajati osnovne aplikacije

---

### 🤖 Poglavje 2: Razvoj z UI v ospredju (Priporočeno za razvijalce UI)
**Predpogoji**: Zaključeno 1. poglavje  
**Trajanje**: 1–2 uri  
**Zahtevnost**: ⭐⭐

#### Kaj se boste naučili
- Integracija Microsoft Foundry z AZD
- Uvajanje aplikacij, ki jih poganja UI
- Razumevanje konfiguracij storitev UI

#### Učni viri
- **🎯 Začnite tukaj**: [Integracija Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenti UI**: [Vodnik za agente UI](docs/chapter-02-ai-development/agents.md) – uvajanje inteligentnih agentov z AZD
- **📖 Vzorci**: [Uvajanje modelov UI](docs/chapter-02-ai-development/ai-model-deployment.md) – uvajanje in upravljanje modelov UI
- **🛠️ Delavnica**: [Laboratorijska vaja za UI](docs/chapter-02-ai-development/ai-workshop-lab.md) – pripravite rešitve UI za AZD
- **🎥 Interaktivni vodnik**: [Gradivo za delavnico](workshop/README.md) – učenje v brskalniku z MkDocs * Okolje DevContainer
- **📋 Predloge**: [Predloge Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Primeri**: [Primeri uvajanja z AZD](examples/README.md)

#### Praktične vaje
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Rezultat poglavja**: Uvedite in konfigurirajte aplikacijo za klepet, ki jo poganja UI in podpira zmožnosti RAG

**✅ Preverjanje uspešnosti:**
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

**📊 Vloženi čas:** 1–2 uri  
**📈 Raven znanja po zaključku:** Zna uvajati aplikacije za učenje z UI in prepoznati dodatne zahteve za pripravljenost na produkcijo
**💰 Upoštevanje stroškov:** Razumite $80-150/stroške razvoja na mesec, $300-3500/stroške produkcije na mesec

#### 💰 Stroški uvajanja UI

**Razvojno okolje (Ocenjeno $80-150/mesec):**
- Modeli Microsoft Foundry (Plačilo po porabi): $0-50/mesec (glede na porabo žetonov)
- AI Search (Osnovna raven): $75/mesec
- Container Apps (Poraba): $0-20/mesec
- Shramba (Standardna): $1-5/mesec

**Produkcijsko okolje (Ocenjeno $300-3,500+/mesec):**
- Modeli Microsoft Foundry (PTU za dosledno zmogljivost): $3,000+/mesec ALI plačilo po porabi ob veliki količini
- AI Search (Raven Standard): $250/mesec
- Container Apps (Namenski): $50-100/mesec
- Application Insights: $5-50/mesec
- Shramba (Premium): $10-50/mesec

**💡 Nasveti za optimizacijo stroškov:**
- Preverite cene izvajanja modelov in dobropise za svoj račun; Azure OpenAI ne vključuje univerzalnega brezplačnega mesečnega dodatka 50.000 žetonov
- Zaženite `azd down` za brisanje virov, ko jih ne potrebujete več, potem ko pregledate izbrano okolje
- Začnite z obračunavanjem glede na porabo; na PTU preidite le za produkcijo
- Uporabite `azd provision --preview` za pregled načrtovane infrastrukture, nato pa cene nastalih virov preverite v kalkulatorju cen Azure
- Omogočite samodejno prilagajanje obsega: plačajte samo za dejansko porabo

**Spremljanje stroškov:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Poglavje 3: Konfiguracija in preverjanje pristnosti
**Predpogoji**: Zaključeno 1. poglavje  
**Trajanje**: 45–60 minut  
**Zahtevnost**: ⭐⭐

#### Kaj se boste naučili
- Konfiguriranje in upravljanje okolij
- Najboljše prakse za preverjanje pristnosti in varnost
- Poimenovanje in organizacija virov

#### Učni viri
- **📖 Konfiguracija**: [Vodnik za konfiguracijo](docs/chapter-03-configuration/configuration.md) - Nastavitev okolja
- **🔐 Varnost**: [Vzorci preverjanja pristnosti in upravljana identiteta](docs/chapter-03-configuration/authsecurity.md) - Vzorci preverjanja pristnosti
- **📝 Primeri**: [Primer aplikacije z zbirko podatkov](examples/database-app/README.md) - Primeri AZD z zbirkami podatkov

#### Praktične vaje
- Konfigurirajte več okolij (razvojno, pripravljalno, produkcijsko)
- Nastavite preverjanje pristnosti z upravljano identiteto
- Uvedite konfiguracije za posamezna okolja

**💡 Cilj poglavja**: Upravljajte več okolij z ustreznim preverjanjem pristnosti in varnostjo

---

### 🏗️ 4. poglavje: Infrastruktura kot koda in uvajanje
**Pogoji**: Dokončana poglavja 1–3  
**Trajanje**: 1–1,5 ure  
**Zahtevnost**: ⭐⭐⭐

#### Kaj se boste naučili
- Napredni vzorci uvajanja
- Infrastruktura kot koda z Bicep
- Strategije zagotavljanja virov

#### Učni viri
- **📖 Uvajanje**: [Vodnik za uvajanje](docs/chapter-04-infrastructure/deployment-guide.md) - Celotni poteki dela
- **🏗Zagotavljanje virov**: [Zagotavljanje virov](docs/chapter-04-infrastructure/provisioning.md) - Upravljanje virov Azure
- **📝 Primeri**: [Primer aplikacije Container App](../../examples/container-app) - Uvajanje vsebnikov

#### Praktične vaje
- Ustvarite predloge Bicep po meri
- Uvedite aplikacije z več storitvami
- Uvedite strategije uvajanja blue-green

**💡 Cilj poglavja**: Uvajajte zapletene aplikacije z več storitvami s predlogami infrastrukture po meri

---

### 🎯 5. poglavje: Rešitve z več agenti umetne inteligence (Napredno)
**Pogoji**: Dokončani poglavji 1–2  
**Trajanje**: 2–3 ure  
**Zahtevnost**: ⭐⭐⭐⭐

#### Kaj se boste naučili
- Vzorci arhitektur z več agenti
- Orkestracija in usklajevanje agentov
- Produkcijsko pripravljene uvedbe umetne inteligence

#### Učni viri
- **🤖 Predstavljena zasnova**: [Rešitev za trgovino z več agenti](examples/retail-scenario.md) - Arhitekturni načrt, ne celotna aplikacija
- **🛠Predloge ARM**: [Paket predlog ARM](../../examples/retail-multiagent-arm-template) - Ogrodje infrastrukture; preverite predpogoje in manjkajoče komponente aplikacije
- **📖 Arhitektura**: [Vzorci usklajevanja več agentov](docs/chapter-06-pre-deployment/coordination-patterns.md) - Vzorci

#### Praktične vaje
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Cilj poglavja**: Razumite zasnovo rešitev z več agenti ter prepoznajte potrebna dela za implementacijo, preverjanje in delovanje, ki presegajo ogrodje infrastrukture

---

### 🔍 6. poglavje: Preverjanje pred uvajanjem in načrtovanje
**Pogoji**: Dokončano 4. poglavje  
**Trajanje**: 1 ura  
**Zahtevnost**: ⭐⭐

#### Kaj se boste naučili
- Načrtovanje zmogljivosti in preverjanje virov
- Strategije izbire SKU-jev
- Preverjanja pred zagonom in avtomatizacija

#### Učni viri
- **📊 Načrtovanje**: [Načrtovanje zmogljivosti](docs/chapter-06-pre-deployment/capacity-planning.md) - Preverjanje virov
- **💰 Izbira**: [Izbira SKU-jev](docs/chapter-06-pre-deployment/sku-selection.md) - Cenovno učinkovite izbire
- **✅ Preverjanje**: [Preverjanja pred zagonom](docs/chapter-06-pre-deployment/preflight-checks.md) - Avtomatizirani skripti

#### Praktične vaje
- Zaženite skripte za preverjanje zmogljivosti
- Optimizirajte izbiro SKU-jev glede na stroške
- Uvedite avtomatizirana preverjanja pred uvajanjem

**💡 Cilj poglavja**: Preverite in optimizirajte uvedbe pred izvedbo

---

### 🚨 7. poglavje: Odpravljanje težav in razhroščevanje
**Pogoji**: Dokončano poljubno poglavje o uvajanju  
**Trajanje**: 1–1,5 ure  
**Zahtevnost**: ⭐⭐

#### Kaj se boste naučili
- Sistematični pristopi k razhroščevanju
- Pogoste težave in rešitve
- Odpravljanje težav, povezanih z umetno inteligenco

#### Učni viri
- **🔧 Pogoste težave**: [Pogoste težave](docs/chapter-07-troubleshooting/common-issues.md) - Pogosta vprašanja in rešitve
- **🕵Razhroščevanje**: [Vodnik za razhroščevanje](docs/chapter-07-troubleshooting/debugging.md) - Strategije po korakih
- **🤖 Težave z umetno inteligenco**: [Odpravljanje težav, povezanih z umetno inteligenco](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Težave s storitvami umetne inteligence

#### Praktične vaje
- Diagnosticirajte napake pri uvajanju
- Odpravite težave s preverjanjem pristnosti
- Odpravljajte težave s povezljivostjo storitev umetne inteligence

**💡 Cilj poglavja**: Samostojno diagnosticirajte in odpravite pogoste težave pri uvajanju

---

### 🏢 8. poglavje: Produkcijski vzorci in vzorci za podjetja
**Pogoji**: Dokončana poglavja 1–4  
**Trajanje**: 2–3 ure  
**Zahtevnost**: ⭐⭐⭐⭐

#### Kaj se boste naučili
- Strategije produkcijskega uvajanja
- Varnostni vzorci za podjetja
- Spremljanje in optimizacija stroškov

#### Učni viri
- **🏭 Produkcija**: [Najboljše prakse za produkcijsko umetno inteligenco](docs/chapter-08-production/production-ai-practices.md) - Vzorci za podjetja
- **📝 Primeri**: [Primer mikrostoritev](../../examples/microservices) - Zapletene arhitekture
- **📊 Spremljanje**: [Integracija Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Spremljanje

#### Praktične vaje
- Uvedite varnostne vzorce za podjetja
- Nastavite celovito spremljanje
- Uvedite aplikacijo v produkcijsko okolje z ustreznim upravljanjem

**💡 Cilj poglavja**: Uvajajte aplikacije, pripravljene za podjetja, z vsemi zmogljivostmi produkcijskega okolja

---

## 🎓 Pregled delavnice: Praktična učna izkušnja

> **⚠STANJE DELAVNICE: Aktivni razvoj**  
> Gradivo za delavnico se trenutno razvija in izpopolnjuje. Osnovni moduli delujejo, nekateri napredni razdelki pa še niso dokončani. Aktivno si prizadevamo dokončati vso vsebino. [Spremljajte napredek →](workshop/README.md)

### Interaktivno gradivo za delavnico
**Celovito praktično učenje z orodji v brskalniku in vodenimi vajami**

Naše gradivo za delavnico ponuja strukturirano, interaktivno učno izkušnjo, ki dopolnjuje zgornji učni načrt po poglavjih. Delavnica je namenjena tako samostojnemu učenju kot učenju pod vodstvom inštruktorja.

#### 🛠️ Značilnosti delavnice
- **Vmesnik v brskalniku**: Celotna delavnica, ki temelji na MkDocs, z iskanjem, kopiranjem in možnostmi teme
- **Integracija z GitHub Codespaces**: Nastavitev razvojnega okolja z enim klikom
- **Strukturirana učna pot**: Vodene vaje v 8 modulih (Skupaj 3–4 ure)
- **Postopna metodologija**: Uvod → Izbira → Preverjanje → Razčlenitev → Konfiguracija → Prilagajanje → Odstranitev → Zaključek
- **Interaktivno okolje DevContainer**: Vnaprej konfigurirana orodja in odvisnosti

#### 📚 Struktura modulov delavnice
Delavnica sledi **postopni metodologiji z 8 moduli** ki vas vodi od raziskovanja do obvladovanja uvajanja:

| Modul | Tema | Kaj boste počeli | Trajanje |
|--------|-------|----------------|----------|
| **0. Uvod** | Pregled delavnice | Spoznajte učne cilje, predpogoje in strukturo delavnice | 15 min |
| **1. Izbira** | Iskanje predlog | Raziščite predloge AZD in izberite ustrezno predlogo umetne inteligence za svoj scenarij | 20 min |
| **2. Preverjanje** | Uvedba in preverjanje | Uvedite predlogo z `azd up` in preverite, ali infrastruktura deluje | 30 min |
| **3. Razčlenitev** | Razumevanje strukture | Z orodjem GitHub Copilot raziščite arhitekturo predloge, datoteke Bicep in organizacijo kode | 30 min |
| **4. Konfiguracija** | Poglobljen pregled datoteke azure.yaml | Obvladajte `azure.yaml` konfiguracijo, kavlje življenjskega cikla in spremenljivke okolja | 30 min |
| **5. Prilagajanje** | Prilagodite po svoje | Omogočite iskanje z umetno inteligenco, sledenje in vrednotenje ter prilagodite rešitev svojemu scenariju | 45 min |
| **6. Odstranitev** | Čiščenje | Varno odstranite vire z `azd down --purge` | 15 min |
| **7. Zaključek** | Naslednji koraki | Preglejte dosežke in ključne koncepte ter nadaljujte učno pot | 15 min |

**Potek delavnice:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Začetek delavnice
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Učni izidi delavnice
Udeleženci bodo po končani delavnici znali:
- **Uvajati produkcijske aplikacije umetne inteligence**: Uporabljati AZD s storitvami Microsoft Foundry
- **Obvladati arhitekture z več agenti**: Implementirati usklajene rešitve z agenti umetne inteligence
- **Uvesti najboljše varnostne prakse**: Konfigurirati preverjanje pristnosti in nadzor dostopa
- **Optimizirati za večje skaliranje**: Načrtovati stroškovno učinkovite in zmogljive uvedbe
- **Odpravljati težave pri uvajanju**: Samostojno odpravljati pogoste težave

#### 📖 Viri delavnice
- **🎥 Interaktivni vodnik**: [Gradivo za delavnico](workshop/README.md) - Učno okolje v brskalniku
- **📋 Navodila za posamezne module**:
  - [0. Uvod](workshop/docs/instructions/0-Introduction.md) - Pregled in cilji delavnice
  - [1. Izbira](workshop/docs/instructions/1-Select-AI-Template.md) - Poiščite in izberite predloge za umetno inteligenco
  - [2. Preverjanje](workshop/docs/instructions/2-Validate-AI-Template.md) - Uvedite predloge in preverite njihovo delovanje
  - [3. Razčlenitev](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Raziščite arhitekturo predloge
  - [4. Konfiguracija](workshop/docs/instructions/4-Configure-AI-Template.md) - Obvladajte azure.yaml
  - [5. Prilagajanje](workshop/docs/instructions/5-Customize-AI-Template.md) - Prilagodite svojemu scenariju
  - [6. Odstranitev](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Počistite vire
  - [7. Zaključek](workshop/docs/instructions/7-Wrap-up.md) - Pregled in naslednji koraki
- **🛠Laboratorij za delavnico umetne inteligence**: [Laboratorij za delavnico umetne inteligence](docs/chapter-02-ai-development/ai-workshop-lab.md) - Vaje, osredotočene na umetno inteligenco
- **💡 Hitri začetek**: [Vodnik za nastavitev delavnice](workshop/README.md#browser-based-guide) - Konfiguracija okolja

**Primerno za**: Usposabljanje v podjetjih, univerzitetne predmete, samostojno učenje in intenzivne tečaje za razvijalce.

---

## 📖 Poglobljen pregled: Zmogljivosti AZD

Poleg osnovnih funkcij AZD ponuja zmogljive možnosti za produkcijske uvedbe:

- **Uvajanje na podlagi predlog** - Uporabite vnaprej pripravljene predloge za pogoste vzorce aplikacij
- **Infrastruktura kot koda** - Upravljajte vire Azure z uporabo Bicep ali Terraform  
- **Integrirani poteki dela** - Nemoteno zagotavljajte vire, uvajajte in spremljajte aplikacije
- **Prijazno razvijalcem** - Optimizirano za produktivnost in izkušnjo razvijalcev

### **AZD + Microsoft Foundry: odlična izbira za uvajanje umetne inteligence**

**Zakaj AZD za rešitve umetne inteligence?** AZD rešuje največje izzive, s katerimi se srečujejo razvijalci umetne inteligence:

- **Predloge, pripravljene za umetno inteligenco** - Vnaprej konfigurirane predloge za modele Microsoft Foundry, storitve Azure AI in delovne obremenitve strojnega učenja
- **Varno uvajanje umetne inteligence** - Vgrajeni varnostni vzorci za storitve umetne inteligence, ključe API in končne točke modelov  
- **Produkcijski vzorci za umetno inteligenco** - Najboljše prakse za razširljivo in stroškovno učinkovito uvajanje aplikacij umetne inteligence
- **Celoviti poteki dela umetne inteligence** - Od razvoja modela do produkcijske uvedbe z ustreznim spremljanjem
- **Optimizacija stroškov** - Pametna razporeditev virov in strategije skaliranja za delovne obremenitve umetne inteligence
- **Integracija z Microsoft Foundry** - Nemotena povezava s katalogom modelov in končnimi točkami Microsoft Foundry

---

## 🎯 Knjižnica predlog in primerov

### Izpostavljeno: Predloge Microsoft Foundry
**Začnite tukaj, če uvajate aplikacije umetne inteligence!**

> **Opomba:** Te predloge prikazujejo različne vzorce umetne inteligence. Nekatere so zunanji primeri Azure Samples, druge pa lokalne implementacije.

| Predloga | Poglavje | Zahtevnost | Storitve | Vrsta |
|----------|---------|------------|----------|------|
| [**Začnite z uporabo klepeta z umetno inteligenco**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 2. poglavje | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Zunanja |
| [**Začnite z uporabo agentov umetne inteligence**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2. poglavje | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Zunanja |
| [**Predstavitev Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2. poglavje | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (privzeto) + Storage | Zunanja |
| [**Hiter začetek za aplikacijo OpenAI Chat**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2. poglavje | ⭐ | AzureOpenAI + Container Apps + Application Insights | Zunanja |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5. poglavje | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Zunanja |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 8. poglavje | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Zunanja |
| [**Rešitev za trgovino z več agenti**](examples/retail-scenario.md) | 5. poglavje | ⭐⭐⭐⭐ | Predlagana arhitektura in ogrodje infrastrukture; potrebna je implementacija aplikacije | **Lokalni načrt** |

### Izpostavljeno: Celoviti učni scenariji
**Učne predloge, povezane s poglavji; preverite stanje vsakega izvornega projekta**

Repozitorija `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, in `contoso-chat` sta bila **arhivirana**
ob preverjanju 10. decembra 2026. Spodnje povezave so zgodovinske reference,
ne vzdrževana priporočila za uvajanje. Uporabite
[lokalne aplikacije](examples/README.md) ali aktivno predlogo, katere predpogoje
ste preverili. Nobena zunanja predloga tukaj ni potrjena kot pripravljena za produkcijo.

| Predloga | Učno poglavje | Zahtevnost | Ključna učna vsebina |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2. poglavje | ⭐ | Osnovni vzorci uvajanja umetne inteligence |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2. poglavje | ⭐⭐ | Izvedba RAG z Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2. poglavje | ⭐⭐ | Klepet, ki ga podpirajo agenti, in preizkusi vrednotenja za posamezne primere |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5. poglavje | ⭐⭐⭐ | Ogrodje agentov in klicanje funkcij |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 8. poglavje | ⭐⭐⭐ | Orkestracija umetne inteligence v podjetjih |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 5. poglavje | ⭐⭐⭐⭐ | Arhitektura z več agenti za agenta za stranke in agenta za zaloge |

### Učenje na primerih

> **📌 Lokalni in zunanji primeri:**  
> **Lokalni primeri** (v tem repozitoriju) = V datoteki README primera preverite stanje izvedbe in predpogoje
> **Zunanji primeri** (Azure Samples) = Klonirajte iz povezanih repozitorijev

#### Lokalni primeri (Pripravljeno za uporabo)
- [**Večagentna rešitev za maloprodajo**](examples/retail-scenario.md) - Načrt arhitekture z ogrodjem infrastrukture ARM
  - Predlagani vlogi agenta za stranke in agenta za zaloge
  - Nadzor, vrednotenje in kodo aplikacije je treba izvesti in preveriti
  - Samo zagotavljanje virov ne ustvari delujoče maloprodajne aplikacije

#### Lokalni primeri – vsebniške aplikacije (2.–5. poglavje)
**Obsežni primeri uvajanja vsebnikov v tem repozitoriju:**
- [**Primeri aplikacij vsebnikov**](examples/container-app/README.md) - Celovit vodnik za uvajanje aplikacij v vsebnikih
  - [Preprost API Flask](../../examples/container-app/simple-flask-api) - Osnovni API REST s samodejnim skaliranjem na nič
  - [Arhitektura mikrostoritev](../../examples/container-app/microservices) - Učni primer z dvema storitvama; za uporabo v produkciji je potrebna dodatna utrditev
  - Vzorci za hitri začetek, produkcijo in napredno uvajanje
  - Navodila za nadzor, varnost in optimizacijo stroškov

#### Zunanji primeri – preproste aplikacije (1.–2. poglavje)
**Zgodovinski sklici in aktiven primer vsebniške aplikacije (pred uporabo preverite stanje):**
- [Preprosta spletna aplikacija – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Osnovni vzorci uvajanja
- [Statično spletno mesto – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Uvajanje statične vsebine
- [Vsebniška aplikacija – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Uvajanje API-ja REST

#### Zunanji primeri – integracija zbirk podatkov (3.–4. poglavje)  
- [Aplikacija zbirke podatkov – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Vzorci povezljivosti z zbirkami podatkov
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Brezstrežniški podatkovni potek dela

#### Zunanji primeri – napredni vzorci (4.–8. poglavje)
- [Mikrostoritve Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arhitekture z več storitvami
- [Opravila aplikacij vsebnikov](https://github.com/Azure-Samples/container-apps-jobs) - Obdelava v ozadju  
- [Podjetniški cevovod ML](https://github.com/Azure/mlops-v2) - Referenčni vzorci MLOps; ne gre za predlogo AZD, pripravljeno za neposredno uporabo

### Zbirke zunanjih predlog
- [**Uradna galerija predlog AZD**](https://azure.github.io/awesome-azd/) - Izbrana zbirka uradnih predlog in predlog skupnosti
- [**Predloge Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentacija predlog v storitvi Microsoft Learn
- [**Imenik primerov**](examples/README.md) - Lokalni učni primeri s podrobnimi razlagami

---

## 📚 Učni viri in reference

### Hitri referenčni viri
- [**Plonk listek ukazov**](resources/cheat-sheet.md) - Osnovni ukazi azd, razvrščeni po poglavjih
- [**Glosar**](resources/glossary.md) - Terminologija za Azure in azd  
- [**Pogosta vprašanja**](resources/faq.md) - Pogosta vprašanja, razvrščena po učnih poglavjih
- [**Učni priročnik**](resources/study-guide.md) - Obsežne praktične vaje

### Praktične delavnice
- [**Laboratorij za delavnico o umetni inteligenci**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Omogočite uvajanje rešitev umetne inteligence z AZD (2–3 ure)
- [**Interaktivna delavnica**](workshop/README.md) - Vodene vaje v 8 modulih z MkDocs in GitHub Codespaces
  - Potek: Uvod → Izbira → Preverjanje veljavnosti → Razčlenitev → Konfiguracija → Prilagajanje → Odstranitev → Zaključek

### Zunanji učni viri
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Center za arhitekturo Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulator cen Azure](https://azure.microsoft.com/pricing/calculator/)
- [Stanje Azure](https://status.azure.com/)

### Znanja agentov umetne inteligence za vaš urejevalnik
- [**Znanja za Microsoft Azure na skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 odprtih znanj agentov za Azure AI, Foundry, uvajanje, diagnostiko, optimizacijo stroškov in še več. Namestite jih v GitHub Copilot, Cursor, Claude Code ali katerega koli podprtega agenta:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Kratki vodnik za odpravljanje težav

**Pogoste težave začetnikov in takojšnje rešitve:**

<details>
<summary><strong>❌ »ukaz azd ni najden«</strong></summary>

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
<summary><strong>❌ »Naročnina ni najdena« ali »Naročnina ni nastavljena«</strong></summary>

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
<summary><strong>❌ »InsufficientQuota« ali »Kvota je presežena«</strong></summary>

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
<summary><strong>❌ Ukaz »azd up« se na polovici ne izvede uspešno</strong></summary>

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
<summary><strong>❌ »Preverjanje pristnosti ni uspelo« ali »Žeton je potekel«</strong></summary>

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
<summary><strong>❌ »Vir že obstaja« ali spori pri poimenovanju</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Uvajanje predloge traja predolgo</strong></summary>

**Običajni časi čakanja:**
- Preprosta spletna aplikacija: 5–10 minut
- Aplikacija z zbirko podatkov: 10–15 minut
- Aplikacije umetne inteligence: 15–25 minut (Zagotavljanje virov OpenAI poteka počasi)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ »Dostop zavrnjen« ali »Prepovedano«</strong></summary>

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
<summary><strong>❌ URL-ja uvedene aplikacije ni mogoče najti</strong></summary>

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

### 📚 Celoviti viri za odpravljanje težav

- **Vodnik za pogoste težave:** [Podrobne rešitve](docs/chapter-07-troubleshooting/common-issues.md)
- **Težave, značilne za umetno inteligenco:** [Odpravljanje težav z umetno inteligenco](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Vodnik za odpravljanje napak:** [Odpravljanje napak po korakih](docs/chapter-07-troubleshooting/debugging.md)
- **Poiščite pomoč:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Zaključek tečaja in pridobitev potrdila

### Spremljanje napredka
Spremljajte učni napredek skozi posamezna poglavja:

- [ ] **1. poglavje**: Osnove in hitri začetek ✅
- [ ] **2. poglavje**: Razvoj z umetno inteligenco na prvem mestu ✅  
- [ ] **3. poglavje**: Konfiguracija in preverjanje pristnosti ✅
- [ ] **4. poglavje**: Infrastruktura kot koda in uvajanje ✅
- [ ] **5. poglavje**: Rešitve umetne inteligence z več agenti ✅
- [ ] **6. poglavje**: Preverjanje pred uvajanjem in načrtovanje ✅
- [ ] **7. poglavje**: Odpravljanje težav in napak ✅
- [ ] **8. poglavje**: Vzorci za produkcijo in podjetja ✅

### Preverjanje znanja
Po zaključku vsakega poglavja preverite svoje znanje tako, da:
1. **Praktična vaja**: Izvedete praktično uvajanje iz poglavja
2. **Preverjanje znanja**: Pregledate razdelek s pogostimi vprašanji za svoje poglavje
3. **Razprava v skupnosti**: Delite svoje izkušnje v Azure Discord
4. **Naslednje poglavje**: Preidete na naslednjo stopnjo zahtevnosti

### Prednosti zaključka tečaja
Po zaključku vseh poglavij boste pridobili:
- **Izkušnje s produkcijo**: Uvedli boste prave aplikacije umetne inteligence v Azure
- **Strokovna znanja**: Zmogljivosti uvajanja, pripravljene za podjetja  
- **Priznanje skupnosti**: Postali boste aktiven član skupnosti razvijalcev Azure
- **Napredovanje v karieri**: Iskano strokovno znanje za AZD in uvajanje umetne inteligence

---

## 🤝 Skupnost in podpora

### Pomoč in podpora
- **Tehnične težave**: [Prijavite napake in predlagajte funkcije](https://github.com/microsoft/azd-for-beginners/issues)
- **Vprašanja o učenju**: [Skupnost Microsoft Azure Discord](https://discord.gg/microsoft-azure) in [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pomoč za umetno inteligenco**: Pridružite se strežniku [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentacija**: [Uradna dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Vpogledi v skupnost Microsoft Foundry Discord

**Teme, o katerih razpravlja skupnost:**
- Uvajanje več storitev, upravljanje poverilnic in pripravljenost za produkcijo
- Predloge, značilne za umetno inteligenco, vodniki za odpravljanje težav in najboljše prakse

**Pridružite se naši skupnosti in:**
- delite svoje izkušnje z AZD in umetno inteligenco ter poiščite pomoč
- pridobite zgodnji dostop do predoglednih različic novih predlog za umetno inteligenco
- prispevajte k najboljšim praksam za uvajanje umetne inteligence
- vplivajte na prihodnji razvoj funkcij umetne inteligence in AZD

### Prispevanje k tečaju
Veseli bomo vaših prispevkov! Preberite naš [Vodnik za prispevanje](CONTRIBUTING.md) za podrobnosti o:
- **Izboljšave vsebine**: Izboljšajte obstoječa poglavja in primere
- **Novi primeri**: Dodajte primere iz resničnega sveta in predloge  
- **Prevajanje**: Pomagajte vzdrževati večjezično podporo
- **Prijave napak**: Izboljšajte točnost in jasnost
- **Standardi skupnosti**: Upoštevajte naša vključujoča pravila skupnosti

---

## 📄 Informacije o tečaju

### Licenca
Ta projekt je licenciran pod licenco MIT – podrobnosti najdete v datoteki [LICENSE](../../LICENSE) .

### Sorodni učni viri Microsoft

Naša ekipa pripravlja tudi druge celovite učne tečaje:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za začetnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za začetnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za začetnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za začetnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI za začetnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za začetnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti umetne inteligence za začetnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativni umetni inteligenci
[![Generativna umetna inteligenca za začetnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Osrednje učenje
[![Strojno učenje za začetnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Podatkovna znanost za začetnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umetna inteligenca za začetnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetska varnost za začetnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Spletni razvoj za začetnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Internet stvari za začetnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR za začetnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o Copilotu
[![Copilot za programiranje s pomočjo umetne inteligence](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Krmarjenje po tečaju

**🚀 Ste pripravljeni začeti z učenjem?**

**Začetniki**: Začnite z [Poglavje 1: Osnove in hitri začetek](#-chapter-1-foundation--quick-start)  
**Razvijalci umetne inteligence**: Skočite na [Poglavje 2: Razvoj, ki najprej upošteva umetno inteligenco](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Izkušeni razvijalci**: Začnite s [Poglavje 3: Konfiguracija in preverjanje pristnosti](#️-chapter-3-configuration--authentication)

**Naslednji koraki**: [Začnite s poglavjem 1 – osnove AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->