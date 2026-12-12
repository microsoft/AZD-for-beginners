# AZD aloittelijoille: jäsennelty oppimispolku

![AZD aloittelijoille](../../translated_images/fi/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-seuraajat](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-haarautukset](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-tähdet](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automaattiset käännökset (Aina ajan tasalla)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabia](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Kiina (yksinkertaistettu)](../zh-CN/README.md) | [Kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [Kiina (perinteinen, Macao)](../zh-MO/README.md) | [Kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [Kroatia](../hr/README.md) | [Tšekki](../cs/README.md) | [Tanska](../da/README.md) | [Hollanti](../nl/README.md) | [Viro](../et/README.md) | [Suomi](./README.md) | [Ranska](../fr/README.md) | [Saksa](../de/README.md) | [Kreikka](../el/README.md) | [Heprea](../he/README.md) | [Hindi](../hi/README.md) | [Unkari](../hu/README.md) | [Indonesia](../id/README.md) | [Italia](../it/README.md) | [Japani](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Liettua](../lt/README.md) | [Malaiji](../ms/README.md) | [Malajalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian pidgin](../pcm/README.md) | [Norja](../no/README.md) | [Persia (Farsi)](../fa/README.md) | [Puola](../pl/README.md) | [Portugali (Brasilia)](../pt-BR/README.md) | [Portugali (Portugali)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romania](../ro/README.md) | [Venäjä](../ru/README.md) | [Serbia (kyrillinen)](../sr/README.md) | [Slovakia](../sk/README.md) | [Slovenia](../sl/README.md) | [Espanja](../es/README.md) | [Swahili](../sw/README.md) | [Ruotsi](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamili](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkki](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Kloonaa mieluummin paikallisesti?**
>
> Tämä tietovarasto sisältää yli 50 kielikäännöstä, mikä kasvattaa latauskokoa huomattavasti. Voit kloonata sen ilman käännöksiä käyttämällä sparse checkoutia:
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
> Näin saat kaiken kurssin suorittamiseen tarvittavan huomattavasti nopeammalla latauksella.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Uutta azd:ssä tänään

> **Esimerkkien validoinnin lähtötaso (2026-12-10):** Uusin vakaa ydinversio on
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Tässä versiossa ympäristömuuttujien korvaus säilyttää lainausmerkit, kenoviivat
> ja rivinvaihdot Bicepissä/Terraform-parametreissa. Olemassa olevat putket kannattaa suorittaa uudelleen
> `azd pipeline config` ja tarkistaa luodut muutokset. Uusi
> `azd infra generate` laajennuspalveluntarjoajien tuki on edelleen **esiversiossa**.
> Katso [esimerkkien validointitiedoista](examples/VALIDATION.md) mitä on todella
> tarkistettu; julkaisun tarkastelu ei todista, että pilveen käyttöönotto onnistui.

### Mitä joulukuun esimerkkien tarkistukset tarkoittavat oppimisesi kannalta

Aloita [neljästä paikallisesta sovellusesimerkistä](examples/README.md), joista on
päivättyä Azure-pohjaista vahvistusaineistoa. Myös vähittäiskaupan varasto- ja upotuskutsut
menivät läpi, mutta koko monialueinen vähittäiskaupan käyttöönotto on yhä estynyt;
sen säilöt ovat paikkamerkkejä, eivät toimiva moniagenttisovellus.

Koko Bookwormin [kehityssäilökuva](docs/chapter-01-foundation/dev-containers.md)
rakentuu. Oletusarvoinen luontivaiheen jälkeinen toiminto epäonnistui julkisen PyPI:n TLS-ongelmien vuoksi validointiverkossa;
nimenomaisesti määritetty, varmenteen tarkistava peili sai asetukset valmiiksi. Kymmenessä kiinnitetyssä
ulkoisessa tietovarastossa 20 komponentin koontitarkistuksesta 11/valmistui ja yhdeksän
on edelleen estynyt. Nämä tulokset eivät vahvista ulkoisia Azure-käyttöönottoja.
Käytä [opinto-opasta](resources/study-guide.md) harjoittelupolkuna ja
[validointitietoja](examples/VALIDATION.md) tarkkojen todisteiden ja rajoitusten selvittämiseen.

> 📌 **Foundryn GA-päivitys (2026-11-09):** Ilmoituksen mukaan **`microsoft.foundry` 1.0-paketti on yleisesti saatavilla**, päivänä [5. marraskuuta 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Käytä **`azd >= 1.37.0`** ja asenna se komennolla `azd ext install microsoft.foundry`. Seuraa [isännöidyn agentin vaiheittaista ohjetta](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) asetusten tekemiseen, paikalliseen testaukseen ja käyttöönottoon. Tämä päivitys perustuu julkaistuihin ohjeisiin, ei käynnissä olevaan Azure-käyttöönottoon; paketin GA-julkaisu ei tarkoita, että jokainen valinnainen ominaisuus, laajennus tai SDK olisi yleisesti saatavilla.

Azure Developer CLI tukee monia sovellustyyppejä, kuten verkkosovelluksia, rajapintoja ja tekoälyagentteja, tuettujen isäntien, mallien ja laajennusten kautta.

Tämä tarkoittaa seuraavaa:

- **GA-paketti Foundry-kehitykseen.** `microsoft.foundry` asentaa seitsemän keskeistä laajennusta, kuten agentit, projektit ja Agent Inspectorin. Agentin koodi ja käyttöönottoasetukset pysyvät yhdessä `azure.yaml`.
- **Testaa paikallisesti ja ota sitten koodisi käyttöön.** Käytä `azd ai agent init --deploy-mode code`, `azd provision`, sekä `azd ai agent run` paikallisten pyyntöjen ja vastausten tarkasteluun. Käytä sitten `azd deploy` etäkoontiin Foundryssa ilman paikallista säilökoontia.
- **Arvioi laatua erikseen.** Asenna **`azure.ai.evaluations`** toimintoa varten `azd ai eval generate`, `init`, ja `run start`; se ei sisälly pakettiin. Pidä tarkistetut tietojoukot ja arviointikriteerit koodisi yhteydessä. Vanhemmissa projekteissa kannattaa noudattaa [arvioinnin ja optimoinnin siirto-opasta](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Käytä asetuksia uudelleen CI/CD-putkissa.** Onnistuneen `azd up`jälkeen määritä putki komennolla `azd pipeline config`. Asenna paketti suorittimelle ja säilytä luodut todennus- ja ympäristöasetukset.
- **Sujuvampaa päivittäistä käyttöä.** Viimeaikaiset julkaisut tekivät komennoista `azd init` idempotentteja (eli turvallisia suorittaa uudelleen), tyhjensivät `azd auth login` vanhentuneet tunnukset automaattisesti ja lisäsivät käyttäjäystävällisen `azd tool` ensimmäisen käyttökerran määrityskehotteen.
- **Ydintyönkulku ei ole muuttunut.** Olitpa ottamassa käyttöön tehtävälistasovellusta, mikropalvelua tai moniagenttista tekoälyratkaisua, komennot ovat samat.

> **Huomautus Aspire-käyttäjille:** Microsoft kutsuu tuotetta nykyään yksinkertaisesti nimellä **Aspire** (aiemmin ”.NET Aspire”). azd:n Aspire-tuki ei ole muuttunut – vain nimi on päivitetty.

Jos olet käyttänyt azd:tä aiemmin, tekoälytuki on luonteva laajennus, ei erillinen työkalu tai edistynyt opintopolku. Jos olet vasta aloittamassa, opit yhden työnkulun, joka sopii kaikkeen.

---

## 🚀 Mikä Azure Developer CLI on (azd)?

**Azure Developer CLI (azd)** on kehittäjäystävällinen komentorivityökalu, jonka avulla sovellusten käyttöönotto Azureen on helppoa. Sen sijaan, että loisit ja yhdistäisit manuaalisesti kymmeniä Azure-resursseja, voit ottaa kokonaisia sovelluksia käyttöön yhdellä komennolla.

### Miten `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Malli sisältää sovelluksen ja infrastruktuurin määritykset. Onnistunut käyttöönotto edellyttää silti tuettuja palveluita,/malleja, riittävää kiintiötä ja käyttöoikeuksia, oikeita syötteitä sekä käyttöönotetun sovelluksen tarkistamista. `azd up` ei automaattisesti tee mallista turvallista, vaatimustenmukaista tai tuotantokäyttöön valmista.

---

## ❓ Azure Developer CLI ja Azure CLI: mitä eroa niillä on?

Tämä on aloittelijoiden yleisin kysymys. Tässä yksinkertainen vastaus:

| Ominaisuus | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Käyttötarkoitus** | Yksittäisten Azure-resurssien hallinta | Kokonaisten sovellusten käyttöönotto |
| **Näkökulma** | Infrastruktuurikeskeinen | Sovelluskeskeinen |
| **Esimerkki** | `az webapp create --name myapp...` | `azd up` |
| **Oppimiskäyrä** | Azure-palvelut on tunnettava | Riittää, että tunnet sovelluksesi |
| **Sopii parhaiten** | DevOps, infrastruktuuri | Kehittäjät, prototypointi |

### Yksinkertainen vertaus

- **Azure CLI** on kuin talon rakentamiseen tarvittavien työkalujen omistaminen – vasarat, sahat ja naulat. Voit rakentaa mitä tahansa, mutta sinun on tunnettava rakentaminen.
- **Azure Developer CLI** on kuin palkkaisit urakoitsijan – kerrot, mitä haluat, ja hän hoitaa rakentamisen.

### Milloin kumpaakin kannattaa käyttää

| Tilanne | Käytä tätä |
|----------|----------|
| ”Haluan ottaa verkkosovellukseni nopeasti käyttöön” | `azd up` |
| ”Haluan luoda vain tallennustilin” | `az storage account create` |
| ”Rakennan kokonaista tekoälysovellusta” | `azd init --template azure-search-openai-demo` |
| ”Minun täytyy selvittää tietyn Azure-resurssin vikaa” | `az resource show` |
| ”Haluan ottaa sovelluksen käyttöön määritetyssä tuotantoympäristössäni” | Tarkista määritykset, käyttöoikeudet, kustannukset ja operatiiviset hyväksyntäehdot ennen `azd up --environment production` |

### Ne toimivat yhdessä!

AZD:llä ja Azure CLI:llä on erilliset todennus- ja määritysasetukset. Käytä `azd auth login` AZD:tä varten ja `az login` silloin, kun koukku tai diagnostiikkakomento tarvitsee nimenomaisesti Azure CLI:tä. Voit käyttää molempia:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Etsi malleja Awesome AZD:stä

Älä aloita tyhjästä! **Awesome AZD** on yhteisön kokoelma käyttövalmiita malleja:

| Resurssi | Kuvaus |
|----------|-------------|
| 🔗 [**Awesome AZD -malligalleria**](https://azure.github.io/awesome-azd/) | Selaa yli 200 mallia ja ota niitä käyttöön yhdellä napsautuksella |
| 🔗 [**Lähetä malli**](https://github.com/Azure/awesome-azd/issues) | Osallistu yhteisöön omalla mallillasi |
| 🔗 [**GitHub-tietovarasto**](https://github.com/Azure/awesome-azd) | Anna tähti ja tutustu lähdekoodiin |

### Suosittuja tekoälymalleja Awesome AZD:stä

Valitse yhdelle mallille oma tyhjä hakemisto; alla olevat komennot ovat vaihtoehtoisia. Lopussa oleva `.` alustaa kyseisen hakemiston.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Aloita kolmessa vaiheessa

Varmista ennen aloittamista, että tietokoneesi on valmis käyttöönotettavaa mallia varten:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jos jokin vaadittu tarkistus epäonnistuu, korjaa ongelma ensin ja jatka sitten pika-aloitukseen.

### Vaihe 1: Asenna AZD (2 minuuttia)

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

### Vaihe 2: Todenna AZD:tä varten

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Jos et ole varma, kumpaa tarvitset, seuraa täydellistä määritysohjetta kohdassa [Asennus ja määritys](docs/chapter-01-foundation/installation.md#authentication-setup).

### Vaihe 3: Ota ensimmäinen sovelluksesi käyttöön

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Odotettu tulos: HTTP 200 ja `"status": "healthy"`käyttöönoton valmistumisilmoitus
ei yksinään todista, että sovellus toimii. Vanhempi `todo-nodejs-mongo`
mallipohja on arkistoitu; käytä tätä pika-aloitusta varten ylläpidettyä paikallista esimerkkiä.

### Siivoaminen (Muista!)

```bash
# Review the resources before confirming their removal
azd down
```

Suorita siivous valitun esimerkkihakemiston kautta ja tarkista tarkka ympäristö
ja resurssiryhmä ennen vahvistamista. Varmista poistaminen Azuren kautta; lähetetty
poistopyyntö ei tarkoita, että poisto olisi valmis. Uudelleenkäytetyillä Foundry-resursseilla ja Retail ARM -
käyttöönotolla on oma [siivouksen tarkistus](examples/README.md#cleanup).
Pidä tunnistetiedot, yksityisen tilin/resurssitunnisteet ja ympäristötulosteet
poissa commit-merkinnöistä, ongelmaraporteista ja pull requesteista.

---

## 📚 Näin käytät tätä kurssia

Tämä kurssi on suunniteltu **asteittaiseen oppimiseen** – aloita itsellesi sopivalta tasolta ja etene siitä eteenpäin:

| Kokemuksesi | Aloita tästä |
|-----------------|------------|
| **Azure on sinulle aivan uusi** | [Luku 1: Perusteet](#-chapter-1-foundation--quick-start) |
| **Tunnet Azuren, mutta AZD on uusi** | [Luku 1: Perusteet](#-chapter-1-foundation--quick-start) |
| **Haluat ottaa käyttöön tekoälysovelluksia** | [Luku 2: Tekoäly edellä -kehitys](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Haluat käytännön harjoituksia** | [🎓 Vuorovaikutteinen työpaja](workshop/README.md) – 3–4 tunnin ohjattu harjoitus |
| **Tarvitset tuotantokäytön malleja** | [Luku 8: Tuotanto ja yrityskäyttö](#-chapter-8-production--enterprise-patterns) |

### Nopea käyttöönotto

1. **Tee tästä repositoriosta oma fork**: [![GitHub-forkit](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Kloonaa se**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Pyydä apua**: [Azure Discord -yhteisö](https://discord.com/invite/ByRwuEEgH4)

> **Haluatko kloonata paikallisesti?**

> Tämä repositorio sisältää yli 50 käännöstä eri kielille, mikä kasvattaa latauskokoa huomattavasti. Voit kloonata ilman käännöksiä käyttämällä sparse checkoutia:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Näin saat kaiken kurssin suorittamiseen tarvittavan huomattavasti nopeammalla latauksella.


## Kurssin yleiskatsaus

Ota Azure Developer CLI (azd) haltuun jäsenneltyjen lukujen avulla, jotka on suunniteltu asteittaiseen oppimiseen. **Erityispainotus tekoälysovellusten käyttöönotossa Microsoft Foundry -integraation avulla.**

### Miksi tämä kurssi on tärkeä nykyaikaisille kehittäjille

Tekoälykuormia käyttöön ottavat kehittäjät tarvitsevat usein ohjeita seuraaviin aiheisiin:
- Monimutkaiset usean palvelun tekoälyarkkitehtuurit
- Tekoälyn tuotantokäytön parhaat käytännöt  
- Azure AI -palveluiden integrointi ja määritys
- Tekoälykuormien kustannusten optimointi
- Tekoälyn käyttöönottoon liittyvien ongelmien vianmääritys

### Oppimistavoitteet

Kun olet suorittanut tämän jäsennellyn kurssin, osaat:
- **Hallitse AZD:n perusteet**: Keskeiset käsitteet, asennus ja määritys
- **Ota tekoälysovelluksia käyttöön**: Käytä AZD:tä Microsoft Foundry -palveluiden kanssa
- **Toteuta infrastruktuuri koodina**: Hallitse Azure-resursseja Bicep-mallien avulla
- **Selvitä käyttöönottojen ongelmat**: Ratkaise yleisiä ongelmia ja tee vianmääritystä
- **Optimoi tuotantokäyttöä varten**: Tietoturva, skaalautuvuus, valvonta ja kustannusten hallinta
- **Rakenna usean agentin ratkaisuja**: Ota monimutkaisia tekoälyarkkitehtuureja käyttöön

## Ennen aloittamista: tilit, käyttöoikeudet ja oletukset

Varmista ennen luvun 1 aloittamista, että seuraavat asiat ovat kunnossa. Tämän oppaan myöhemmissä asennusvaiheissa oletetaan, että nämä perusasiat on jo hoidettu.

- **Azure-tilaus**: Voit käyttää olemassa olevaa työtiliäsi tai omaa tiliäsi, tai luoda [maksuttoman kokeilutilauksen](https://aka.ms/azurefreetrial) aloittamista varten.
- **Oikeus luoda Azure-resursseja**: Useimmissa harjoituksissa tarvitset vähintään **Contributor-roolin** käyttöoikeuden kohdetilauksessa tai resurssiryhmässä. Joissakin luvuissa voidaan myös olettaa, että voit luoda resurssiryhmiä, hallittuja identiteettejä ja RBAC-määrityksiä.
- [**GitHub-tili**](https://github.com): Se on hyödyllinen repositorion forkaamiseen, omien muutosten seuraamiseen ja GitHub Codespacesin käyttämiseen työpajassa.
- **Mallien ajonaikaiset edellytykset**: Jotkin mallit edellyttävät paikallisia työkaluja, kuten Node.js:ää, Pythonia, Javaa tai Dockeria. Suorita asennuksen tarkistin ennen aloittamista, jotta huomaat puuttuvat työkalut ajoissa.
- **Terminaalin peruskäyttö**: Sinun ei tarvitse olla asiantuntija, mutta sinun tulisi osata suorittaa komentoja `git clone`, `azd auth login`ja `azd up`.

> **Yritystilaustyöskentely?**
> Jos Azure-ympäristöäsi hallinnoi järjestelmänvalvoja, varmista etukäteen, että voit ottaa resursseja käyttöön tilaustilassa tai resurssiryhmässä, jota aiot käyttää. Jos et voi, pyydä testiympäristön tilausta tai Contributor-käyttöoikeutta ennen aloittamista.

> **Uusi Azuressa?**
> Aloita omalla Azure-kokeilu- tai käyttöperusteisella tilauksellasi osoitteessa https://aka.ms/azurefreetrial jotta voit suorittaa harjoitukset alusta loppuun odottamatta vuokratason hyväksyntöjä.

## 🗺️ Kurssikartta: lukujen pikaopas

Jokaisella luvulla on oma README-tiedostonsa, jossa on oppimistavoitteet, pika-aloitukset ja harjoitukset:

| Luku | Aihe | Oppitunnit | Kesto | Vaativuus |
|---------|-------|---------|----------|------------|
| **[Luku 1: Perusteet](docs/chapter-01-foundation/README.md)** | Aloittaminen | [AZD:n perusteet](docs/chapter-01-foundation/azd-basics.md) &#124; [Asennus](docs/chapter-01-foundation/installation.md) &#124; [Ensimmäinen projekti](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Luku 2: Tekoälyn kehitys](docs/chapter-02-ai-development/README.md)** | Tekoäly edellä -sovellukset | [Foundry-integraatio](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Tekoälyagentit](docs/chapter-02-ai-development/agents.md) &#124; [Mallin käyttöönotto](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Työpaja](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 h | ⭐⭐ |
| **[Luku 3: Määritys](docs/chapter-03-configuration/README.md)** | Todennus ja tietoturva | [Määritys](docs/chapter-03-configuration/configuration.md) &#124; [Todennus ja tietoturva](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Luku 4: Infrastruktuuri](docs/chapter-04-infrastructure/README.md)** | IaC ja käyttöönotto | [Käyttöönotto-opas](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Resurssien luonti](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 h | ⭐⭐⭐ |
| **[Luku 5: Usean agentin ratkaisut](docs/chapter-05-multi-agent/README.md)** | Tekoälyagenttiratkaisut | [Vähittäiskaupan käyttötapaus](examples/retail-scenario.md) &#124; [Koordinointimallit](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 h | ⭐⭐⭐⭐ |
| **[Luku 6: Ennen käyttöönottoa](docs/chapter-06-pre-deployment/README.md)** | Suunnittelu ja validointi | [Ennakkotarkistukset](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapasiteetin suunnittelu](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU:n valinta](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 h | ⭐⭐ |
| **[Luku 7: Vianmääritys](docs/chapter-07-troubleshooting/README.md)** | Virheenkorjaus ja korjaaminen | [Yleiset ongelmat](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Virheenkorjaus](docs/chapter-07-troubleshooting/debugging.md) &#124; [Tekoälyongelmat](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 h | ⭐⭐ |
| **[Luku 8: Tuotanto](docs/chapter-08-production/README.md)** | Yrityskäytön mallit | [Tuotantokäytännöt](docs/chapter-08-production/production-ai-practices.md) | 2–3 h | ⭐⭐⭐⭐ |
| **[🎓 Työpaja](workshop/README.md)** | Käytännön harjoitus | [Johdanto](workshop/docs/instructions/0-Introduction.md) &#124; [Valinta](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validointi](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Purkaminen](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Määritys](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Mukauttaminen](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Resurssien poisto](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Yhteenveto](workshop/docs/instructions/7-Wrap-up.md) | 3–4 h | ⭐⭐ |

**Kurssin kokonaiskesto:** ~10–14 tuntia | **Osaamisen kehittyminen:** Aloittelijasta tuotantovalmiiksi

---

## 📚 Oppimisluvut

*Valitse oppimispolkusi kokemuksesi ja tavoitteidesi perusteella*

### 🚀 Luku 1: Perusteet ja pika-aloitus
**Edellytykset**: Azure-tilaus, komentorivin perusteiden tuntemus  
**Kesto**: 30–45 minuuttia  
**Vaativuus**: ⭐

#### Mitä opit
- Azure Developer CLI:n perusteiden ymmärtäminen
- AZD:n asentaminen omalle alustallesi
- Ensimmäinen onnistunut käyttöönotto

#### Oppimateriaalit
- **🎯 Aloita tästä**: [Mikä on Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoria**: [AZD:n perusteet](docs/chapter-01-foundation/azd-basics.md) – Keskeiset käsitteet ja terminologia
- **⚙️ Asennus**: [Asennus ja määritys](docs/chapter-01-foundation/installation.md) – Alustakohtaiset oppaat
- **🛠️ Käytännön harjoitus**: [Ensimmäinen projektisi](docs/chapter-01-foundation/first-project.md) – Vaiheittainen opastus
- **📋 Pikaopas**: [Komentojen pikaopas](resources/cheat-sheet.md)

#### Käytännön harjoitukset
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Luvun lopputulos**: Ota yksinkertainen verkkosovellus onnistuneesti käyttöön Azuressa AZD:n avulla

**✅ Onnistumisen tarkistus:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Ajankäyttö:** 30–45 minuuttia  
**📈 Osaamistaso luvun jälkeen:** Osaat ottaa itsenäisesti käyttöön perussovelluksia

---

### 🤖 Luku 2: Tekoäly edellä -kehitys (Suositellaan tekoälykehittäjille)
**Edellytykset**: Luku 1 suoritettu  
**Kesto**: 1–2 tuntia  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Microsoft Foundryn integrointi AZD:hen
- Tekoälypohjaisten sovellusten käyttöönotto
- Tekoälypalveluiden määritysten ymmärtäminen

#### Oppimateriaalit
- **🎯 Aloita tästä**: [Microsoft Foundry -integraatio](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Tekoälyagentit**: [Tekoälyagenttien opas](docs/chapter-02-ai-development/agents.md) – Ota älykkäitä agentteja käyttöön AZD:n avulla
- **📖 Mallit**: [Tekoälymallien käyttöönotto](docs/chapter-02-ai-development/ai-model-deployment.md) – Ota tekoälymalleja käyttöön ja hallitse niitä
- **🛠️ Työpaja**: [Tekoälytyöpajan harjoitus](docs/chapter-02-ai-development/ai-workshop-lab.md) – Valmistele tekoälyratkaisusi AZD-käyttöön
- **🎥 Vuorovaikutteinen opas**: [Työpajan materiaalit](workshop/README.md) – Selainpohjainen oppiminen MkDocsin avulla * DevContainer-ympäristö
- **📋 Mallit**: [Microsoft Foundry -mallit](#featured-microsoft-foundry-templates)
- **📝 Esimerkit**: [AZD-käyttöönott esimerkit](examples/README.md)

#### Käytännön harjoitukset
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Luvun lopputulos**: Ota käyttöön ja määritä tekoälypohjainen keskustelusovellus, jossa on RAG-ominaisuudet

**✅ Onnistumisen tarkistus:**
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

**📊 Ajankäyttö:** 1–2 tuntia  
**📈 Osaamistaso luvun jälkeen:** Osaat ottaa käyttöön tekoälypohjaisia oppimissovelluksia ja tunnistaa niiden muut tuotantovalmiuden vaatimukset
**💰 Kustannustietoisuus:** Ymmärrä $80-150/kehityskäytön kuukausikustannukset, $300-3500/tuotantokäytön kuukausikustannukset

#### 💰 Tekoälyn käyttöönottojen kustannukset

**Kehitysympäristö (Arvio $80-150/kuukaudessa):**
- Microsoft Foundry -mallit (Käyttöperusteinen hinnoittelu): $0-50/kuukaudessa (käytettyjen tokenien mukaan)
- AI Search (Perustaso): $75/kuukaudessa
- Container Apps (Kulutuksen mukaan): $0-20/kuukaudessa
- Tallennustila (Standard): $1-5/kuukaudessa

**Tuotantoympäristö (Arvio $300-3,500+/kuukaudessa):**
- Microsoft Foundry -mallit (PTU tasaisen suorituskyvyn varmistamiseksi): $3,000+/kuukaudessa TAI käyttöperusteisesti suurilla käyttömäärillä
- AI Search (Standard-taso): $250/kuukaudessa
- Container Apps (Dedicated): $50-100/kuukaudessa
- Application Insights: $5-50/kuukaudessa
- Tallennustila (Premium): $10-50/kuukaudessa

**💡 Vinkkejä kustannusten optimointiin:**
- Tarkista mallien päättelyhinnoittelu ja tilikohtaiset hyvitykset; Azure OpenAI ei sisällä kaikille yhteistä 50 000 tokenin kuukausittaista maksutonta käyttöoikeutta
- Suorita `azd down` resurssien poistamiseksi, kun niitä ei enää tarvita, kun olet ensin tarkistanut valitun ympäristön
- Aloita kulutukseen perustuvalla laskutuksella ja siirry PTU:hun vain tuotantokäytössä
- Käytä `azd provision --preview` suunnitellun infrastruktuurin tarkasteluun ja hinnoittele sen jälkeen muodostuneet resurssit Azure-hinnoittelulaskurilla
- Ota automaattinen skaalaus käyttöön: maksat vain todellisesta käytöstä

**Kustannusten seuranta:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Luku 3: Määritys ja todennus
**Edellytykset**: Luku 1 suoritettu  
**Kesto**: 45–60 minuuttia  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Ympäristöjen määritys ja hallinta
- Todennuksen ja tietoturvan parhaat käytännöt
- Resurssien nimeäminen ja järjestäminen

#### Oppimateriaalit
- **📖 Määritys**: [Määritysopas](docs/chapter-03-configuration/configuration.md) - Ympäristön käyttöönotto
- **🔐 Tietoturva**: [Todennusmallit ja hallittu identiteetti](docs/chapter-03-configuration/authsecurity.md) - Todennusmallit
- **📝 Esimerkit**: [Tietokantasovellusesimerkki](examples/database-app/README.md) - AZD-tietokantaesimerkit

#### Käytännön harjoitukset
- Määritä useita ympäristöjä (kehitys, staging, tuotanto)
- Ota käyttöön hallitun identiteetin todennus
- Toteuta ympäristökohtaiset määritykset

**💡 Luvun oppimistavoite**: Hallitse useita ympäristöjä asianmukaisella todennuksella ja tietoturvalla

---

### 🏗️ Luku 4: Infrastruktuuri koodina ja käyttöönotto
**Edellytykset**: Luvut 1–3 suoritettu  
**Kesto**: 1–1,5 tuntia  
**Vaativuus**: ⭐⭐⭐

#### Mitä opit
- Edistyneet käyttöönottomallit
- Infrastruktuuri koodina Bicepillä
- Resurssien provisiointistrategiat

#### Oppimateriaalit
- **📖 Käyttöönotto**: [Käyttöönotto-opas](docs/chapter-04-infrastructure/deployment-guide.md) - Täydelliset työnkulut
- **🏗Provisiointi**: [Resurssien provisiointi](docs/chapter-04-infrastructure/provisioning.md) - Azure-resurssien hallinta
- **📝 Esimerkit**: [Container App -esimerkki](../../examples/container-app) - Kontitettujen sovellusten käyttöönotot

#### Käytännön harjoitukset
- Luo mukautettuja Bicep-malleja
- Ota käyttöön usean palvelun sovelluksia
- Toteuta blue-green-käyttöönottostrategioita

**💡 Luvun oppimistavoite**: Ota käyttöön monimutkaisia usean palvelun sovelluksia mukautettujen infrastruktuurimallien avulla

---

### 🎯 Luku 5: Usean agentin tekoälyratkaisut (Edistynyt)
**Edellytykset**: Luvut 1–2 suoritettu  
**Kesto**: 2–3 tuntia  
**Vaativuus**: ⭐⭐⭐⭐

#### Mitä opit
- Usean agentin arkkitehtuurimallit
- Agenttien orkestrointi ja koordinointi
- Tuotantovalmiit tekoälyn käyttöönotot

#### Oppimateriaalit
- **🤖 Esittelyssä oleva suunnitelma**: [Vähittäiskaupan usean agentin ratkaisu](examples/retail-scenario.md) - Arkkitehtuurisuunnitelma, ei valmis sovellus
- **🛠ARM-mallit**: [ARM-mallipaketti](../../examples/retail-multiagent-arm-template) - Infrastruktuurin runko; tarkista edellytykset ja puuttuvat sovelluskomponentit
- **📖 Arkkitehtuuri**: [Usean agentin koordinointimallit](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mallit

#### Käytännön harjoitukset
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Luvun oppimistavoite**: Ymmärrä usean agentin suunnittelua ja tunnista infrastruktuurin rungon lisäksi tarvittava toteutus-, validointi- ja käyttötyö

---

### 🔍 Luku 6: Käyttöönottoa edeltävä validointi ja suunnittelu
**Edellytykset**: Luku 4 suoritettu  
**Kesto**: 1 tunti  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Kapasiteettisuunnittelu ja resurssien validointi
- SKU-valintastrategiat
- Käyttöönottoa edeltävät tarkistukset ja automaatio

#### Oppimateriaalit
- **📊 Suunnittelu**: [Kapasiteettisuunnittelu](docs/chapter-06-pre-deployment/capacity-planning.md) - Resurssien validointi
- **💰 Valinta**: [SKU-valinta](docs/chapter-06-pre-deployment/sku-selection.md) - Kustannustehokkaat valinnat
- **✅ Validointi**: [Käyttöönottoa edeltävät tarkistukset](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatisoidut komentosarjat

#### Käytännön harjoitukset
- Suorita kapasiteetin validointikomentosarjat
- Optimoi SKU-valinnat kustannusten mukaan
- Toteuta automatisoidut käyttöönottoa edeltävät tarkistukset

**💡 Luvun oppimistavoite**: Validoi ja optimoi käyttöönotot ennen niiden suorittamista

---

### 🚨 Luku 7: Vianmääritys ja virheenkorjaus
**Edellytykset**: Mikä tahansa käyttöönottoluku suoritettu  
**Kesto**: 1–1,5 tuntia  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Järjestelmälliset virheenkorjaustavat
- Yleiset ongelmat ja ratkaisut
- Tekoälykohtainen vianmääritys

#### Oppimateriaalit
- **🔧 Yleiset ongelmat**: [Yleiset ongelmat](docs/chapter-07-troubleshooting/common-issues.md) - Usein kysytyt kysymykset ja ratkaisut
- **🕵Virheenkorjaus**: [Virheenkorjausopas](docs/chapter-07-troubleshooting/debugging.md) - Vaiheittaiset strategiat
- **🤖 Tekoälyongelmat**: [Tekoälykohtainen vianmääritys](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Tekoälypalvelujen ongelmat

#### Käytännön harjoitukset
- Diagnosoi käyttöönoton epäonnistumiset
- Ratkaise todennusongelmat
- Selvitä tekoälypalvelujen yhteysongelmat

**💡 Luvun oppimistavoite**: Diagnosoi ja ratkaise yleiset käyttöönotto-ongelmat itsenäisesti

---

### 🏢 Luku 8: Tuotanto- ja yritysmallit
**Edellytykset**: Luvut 1–4 suoritettu  
**Kesto**: 2–3 tuntia  
**Vaativuus**: ⭐⭐⭐⭐

#### Mitä opit
- Tuotantokäyttöönoton strategiat
- Yritystason tietoturvamallit
- Valvonta ja kustannusten optimointi

#### Oppimateriaalit
- **🏭 Tuotanto**: [Tekoälyn tuotantokäytön parhaat käytännöt](docs/chapter-08-production/production-ai-practices.md) - Yritystason mallit
- **📝 Esimerkit**: [Mikropalveluesimerkki](../../examples/microservices) - Monimutkaiset arkkitehtuurit
- **📊 Valvonta**: [Application Insights -integrointi](docs/chapter-06-pre-deployment/application-insights.md) - Valvonta

#### Käytännön harjoitukset
- Toteuta yritystason tietoturvamalleja
- Ota käyttöön kattava valvonta
- Ota sovellus käyttöön tuotantoon asianmukaisella hallinnalla

**💡 Luvun oppimistavoite**: Ota käyttöön yrityskäyttöön valmiita sovelluksia, joissa on kattavat tuotantovalmiudet

---

## 🎓 Työpajan yleiskatsaus: Käytännönläheinen oppimiskokemus

> **⚠Työpajan tila: aktiivisessa kehityksessä**  
> Työpajan materiaaleja kehitetään ja hiotaan parhaillaan. Keskeiset moduulit toimivat, mutta jotkin edistyneet osiot ovat keskeneräisiä. Työskentelemme aktiivisesti kaiken sisällön viimeistelemiseksi. [Seuraa edistymistä →](workshop/README.md)

### Vuorovaikutteiset työpajamateriaalit
**Kattavaa käytännön oppimista selainpohjaisilla työkaluilla ja ohjatuilla harjoituksilla**

Työpajamateriaalimme tarjoavat jäsennellyn ja vuorovaikutteisen oppimiskokemuksen, joka täydentää yllä olevaa lukuihin perustuvaa opetussuunnitelmaa. Työpaja soveltuu sekä omaan tahtiin opiskeluun että ohjaajan johtamiin tilaisuuksiin.

#### 🛠️ Työpajan ominaisuudet
- **Selainpohjainen käyttöliittymä**: Täydellinen MkDocs-pohjainen työpaja, jossa on haku-, kopiointi- ja teematoiminnot
- **GitHub Codespaces -integrointi**: Kehitysympäristön käyttöönotto yhdellä napsautuksella
- **Jäsennelty oppimispolku**: Kahdeksan ohjattua harjoitusmoduulia (Yhteensä 3–4 tuntia)
- **Vaiheittainen menetelmä**: Johdanto → Valinta → Validointi → Rakenteen purkaminen → Määritys → Mukauttaminen → Purkaminen → Yhteenveto
- **Vuorovaikutteinen DevContainer-ympäristö**: Esimääritetyt työkalut ja riippuvuudet

#### 📚 Työpajan moduulirakenne
Työpajassa käytetään **kahdeksan moduulin vaiheittaista menetelmää** joka vie tutustumisesta käyttöönoton hallintaan:

| Moduuli | Aihe | Mitä teet | Kesto |
|--------|-------|----------------|----------|
| **0. Johdanto** | Työpajan yleiskatsaus | Ymmärrä oppimistavoitteet, edellytykset ja työpajan rakenne | 15 min |
| **1. Valinta** | Mallien etsiminen | Tutustu AZD-malleihin ja valitse tilanteeseesi sopiva tekoälymalli | 20 min |
| **2. Validointi** | Käyttöönotto ja tarkistus | Ota malli käyttöön komennolla `azd up` ja varmista infrastruktuurin toiminta | 30 min |
| **3. Rakenteen purkaminen** | Rakenteen ymmärtäminen | Tutki GitHub Copilotin avulla mallin arkkitehtuuria, Bicep-tiedostoja ja koodin järjestelyä | 30 min |
| **4. Määritys** | azure.yaml-tiedoston perusteellinen tarkastelu | Hallitse `azure.yaml` määritykset, elinkaarikoukut ja ympäristömuuttujat | 30 min |
| **5. Mukauttaminen** | Tee siitä omasi | Ota käyttöön AI Search, jäljitys ja arviointi sekä mukauta ratkaisua tilanteeseesi | 45 min |
| **6. Purkaminen** | Siivous | Poista resurssit turvallisesti käytöstä komennolla `azd down --purge` | 15 min |
| **7. Yhteenveto** | Seuraavat vaiheet | Kertaa saavutukset ja keskeiset käsitteet ja jatka oppimispolkuasi | 15 min |

**Työpajan kulku:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Työpajan aloittaminen
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Työpajan oppimistavoitteet
Työpajan suoritettuaan osallistujat osaavat:
- **Ottaa käyttöön tuotantokelpoisia tekoälysovelluksia**: Käyttää AZD:tä Microsoft Foundry -palvelujen kanssa
- **Hallita usean agentin arkkitehtuureja**: Toteuttaa koordinoituja tekoälyagenttiratkaisuja
- **Toteuttaa tietoturvan parhaat käytännöt**: Määrittää todennuksen ja käyttöoikeuksien hallinnan
- **Optimoida skaalautuvuutta varten**: Suunnitella kustannustehokkaita ja suorituskykyisiä käyttöönottoja
- **Selvittää käyttöönottojen ongelmia**: Ratkaista yleisiä ongelmia itsenäisesti

#### 📖 Työpajan resurssit
- **🎥 Vuorovaikutteinen opas**: [Työpajamateriaalit](workshop/README.md) - Selainpohjainen oppimisympäristö
- **📋 Moduulikohtaiset ohjeet**:
  - [0. Johdanto](workshop/docs/instructions/0-Introduction.md) - Työpajan yleiskatsaus ja tavoitteet
  - [1. Valinta](workshop/docs/instructions/1-Select-AI-Template.md) - Etsi ja valitse tekoälymalleja
  - [2. Validointi](workshop/docs/instructions/2-Validate-AI-Template.md) - Ota mallit käyttöön ja tarkista ne
  - [3. Rakenteen purkaminen](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Tutki mallien arkkitehtuuria
  - [4. Määritys](workshop/docs/instructions/4-Configure-AI-Template.md) - Opi azure.yaml hallintaan
  - [5. Mukauttaminen](workshop/docs/instructions/5-Customize-AI-Template.md) - Mukauta ratkaisu tilanteeseesi
  - [6. Purkaminen](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Siivoa resurssit
  - [7. Yhteenveto](workshop/docs/instructions/7-Wrap-up.md) - Kertaus ja seuraavat vaiheet
- **🛠Tekoälytyöpajan laboratorio**: [Tekoälytyöpajan laboratorio](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tekoälypainotteisia harjoituksia
- **💡 Pika-aloitus**: [Työpajan käyttöönotto-opas](workshop/README.md#browser-based-guide) - Ympäristön määritys

**Sopii erityisesti**: yritysten koulutuksiin, yliopistokursseille, omaan tahtiin opiskeluun ja kehittäjien intensiivikoulutuksiin.

---

## 📖 Syväsukellus: AZD:n ominaisuudet

Perusasioiden lisäksi AZD tarjoaa tehokkaita ominaisuuksia tuotantokäyttöönottoihin:

- **Malleihin perustuvat käyttöönotot** - Käytä valmiita malleja yleisiin sovellusmalleihin
- **Infrastruktuuri koodina** - Hallitse Azure-resursseja Bicepin tai Terraformin avulla  
- **Integroidut työnkulut** - Provisioi, ota käyttöön ja valvo sovelluksia saumattomasti
- **Kehittäjäystävällinen** - Optimoitu kehittäjien tuottavuuden ja käyttökokemuksen parantamiseen

### **AZD + Microsoft Foundry: täydellinen ratkaisu tekoälyn käyttöönottoihin**

**Miksi AZD tekoälyratkaisuihin?** AZD vastaa tekoälykehittäjien yleisimpiin haasteisiin:

- **Tekoälyvalmiit mallit** - Esimääritetyt mallit Microsoft Foundry Models-, Azure AI Services- ja ML-työkuormille
- **Suojatut tekoälyn käyttöönotot** - Sisäänrakennetut tietoturvamallit tekoälypalveluille, API-avaimille ja mallien päätepisteille  
- **Tekoälyn tuotantomallit** - Parhaat käytännöt skaalautuvien ja kustannustehokkaiden tekoälysovellusten käyttöönottoon
- **Tekoälyn päästä päähän ulottuvat työnkulut** - Mallien kehittämisestä tuotantokäyttöönottoon asianmukaisella valvonnalla
- **Kustannusten optimointi** - Tekoälytyökuormien älykäs resurssien kohdentaminen ja skaalausstrategiat
- **Microsoft Foundry -integrointi** - Saumaton yhteys Microsoft Foundryn malliluetteloon ja päätepisteisiin

---

## 🎯 Malli- ja esimerkkikirjasto

### Esittelyssä: Microsoft Foundry -mallit
**Aloita tästä, jos otat tekoälysovelluksia käyttöön!**

> **Huomautus:** Nämä mallit esittelevät erilaisia tekoälymalleja. Osa on ulkoisia Azure Samples -esimerkkejä, osa paikallisia toteutuksia.

| Malli | Luku | Vaativuus | Palvelut | Tyyppi |
|----------|---------|------------|----------|------|
| [**Aloita tekoälykeskustelun rakentaminen**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Luku 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Ulkoinen |
| [**Aloita tekoälyagenttien käyttö**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Luku 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Ulkoinen |
| [**Azure Search + OpenAI -esittely**](https://github.com/Azure-Samples/azure-search-openai-demo) | Luku 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (oletus) + Storage | Ulkoinen |
| [**OpenAI Chat App -pika-aloitus**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Luku 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Ulkoinen |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Luku 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Ulkoinen |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Luku 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Ulkoinen |
| [**Vähittäiskaupan usean agentin ratkaisu**](examples/retail-scenario.md) | Luku 5 | ⭐⭐⭐⭐ | Ehdotettu arkkitehtuuri ja infrastruktuurin runko; sovelluksen toteutus vaaditaan | **Paikallinen suunnitelma** |

### Esittelyssä: Täydelliset oppimisskenaariot
**Lukuihin yhdistetyt oppimismallit; tarkista kunkin lähdeprojektin tila**

Mallit `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, ja `contoso-chat` tietovarastot oli **arkistoitu**
10. joulukuuta 2026 tarkistettaessa. Alla olevat linkit ovat historiallisia viitteitä,
eivät ylläpidettyjä käyttöönoton suosituksia. Käytä
[paikallisia sovelluksia](examples/README.md) tai aktiivista mallia, jonka edellytykset
olet tarkistanut. Mitään ulkoista mallia ei tässä ole sertifioitu tuotantovalmiiksi.

| Malli | Oppimisluku | Vaativuus | Keskeinen oppi |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Luku 2 | ⭐ | Tekoälyn käyttöönoton perusmallit |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Luku 2 | ⭐⭐ | RAG-toteutus Azure AI Searchilla |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Luku 2 | ⭐⭐ | Agenttipohjainen keskustelu ja esimerkkikohtaiset arviointitestit |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Luku 5 | ⭐⭐⭐ | Agenttikehys ja funktiokutsut |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Luku 8 | ⭐⭐⭐ | Yritystason tekoälyorkestrointi |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Luku 5 | ⭐⭐⭐⭐ | Moniagenttiarkkitehtuuri, jossa on asiakas- ja varastoagentit |

### Esimerkkien tyyppi oppimista varten

> **📌 Paikalliset ja ulkoiset esimerkit:**  
> **Paikalliset esimerkit** (tässä repositoriossa) = Tarkista esimerkin README-tiedostosta toteutuksen tila ja edellytykset
> **Ulkoiset esimerkit** (Azure Samples) = Kloonaa linkitetyistä repositorioista

#### Paikalliset esimerkit (Käyttövalmis)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Arkkitehtuurisuunnitelma ja ARM-infrastruktuurirunko
  - Ehdotetut asiakas- ja varastoagenttien roolit
  - Valvonta, arviointi ja sovelluskoodi on toteutettava ja vahvistettava
  - Pelkkä resurssien käyttöönotto ei luo toimivaa vähittäiskaupan sovellusta

#### Paikalliset esimerkit – konttisovellukset (Luvut 2–5)
**Kattavia esimerkkejä konttien käyttöönotosta tässä repositoriossa:**
- [**Container App -esimerkit**](examples/container-app/README.md) - Täydellinen opas kontitettujen sovellusten käyttöönottoon
  - [Yksinkertainen Flask-API](../../examples/container-app/simple-flask-api) - REST-rajapinnan perusteet ja skaalautuminen nollaan
  - [Mikropalveluarkkitehtuuri](../../examples/container-app/microservices) - Kahden palvelun oppimisesimerkki; tuotantokäyttöön tarvitaan lisäsuojauksia
  - Pika-aloituksen, tuotannon ja edistyneen tason käyttöönottomallit
  - Valvonta-, tietoturva- ja kustannusten optimointiohjeet

#### Ulkoiset esimerkit – yksinkertaiset sovellukset (Luvut 1–2)
**Historiallisia viitteitä ja aktiivinen konttiesimerkki (tarkista tila ennen käyttöä):**
- [Yksinkertainen verkkosovellus – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Käyttöönoton perusmallit
- [Staattinen verkkosivusto – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Staattisen sisällön käyttöönotto
- [Container App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST-rajapinnan käyttöönotto

#### Ulkoiset esimerkit – tietokantaintegraatio (Luvut 3–4)  
- [Tietokantasovellus – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Tietokantayhteyksien mallit
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Palvelimeton tietotyönkulku

#### Ulkoiset esimerkit – edistyneet mallit (Luvut 4–8)
- [Java-mikropalvelut](https://github.com/Azure-Samples/java-microservices-aca-lab) - Usean palvelun arkkitehtuurit
- [Container Apps -työt](https://github.com/Azure-Samples/container-apps-jobs) - Taustakäsittely  
- [Yritystason ML-putki](https://github.com/Azure/mlops-v2) - MLOps-viitemallit; ei suoraan käyttöön otettava AZD-malli

### Ulkoisten mallien kokoelmat
- [**Virallinen AZD-malligalleria**](https://azure.github.io/awesome-azd/) - Valikoima virallisia ja yhteisön malleja
- [**Azure Developer CLI -mallit**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learnin mallidokumentaatio
- [**Esimerkkihakemisto**](examples/README.md) - Paikallisia oppimisesimerkkejä ja yksityiskohtaisia selityksiä

---

## 📚 Oppimisresurssit ja viitteet

### Pikaoppaat
- [**Komentojen pikaopas**](resources/cheat-sheet.md) - Keskeiset azd-komennot luvuittain
- [**Sanasto**](resources/glossary.md) - Azuren ja azd:n terminologia  
- [**UKK**](resources/faq.md) - Yleiset kysymykset oppimislukujen mukaan
- [**Opiskeluopas**](resources/study-guide.md) - Kattavia harjoitustehtäviä

### Käytännön työpajat
- [**Tekoälytyöpajan laboratorio**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tee tekoälyratkaisuistasi AZD:llä käyttöönotettavia (2–3 tuntia)
- [**Vuorovaikutteinen työpaja**](workshop/README.md) - Kahdeksan ohjattua moduulia MkDocsilla ja GitHub Codespacesilla
  - Etenee näin: Johdanto → Valinta → Vahvistus → Purkaminen → Määrittäminen → Mukauttaminen → Purkaminen → Yhteenveto

### Ulkoiset oppimisresurssit
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-hinnoittelulaskuri](https://azure.microsoft.com/pricing/calculator/)
- [Azure-palvelun tila](https://status.azure.com/)

### Tekoälyagenttien taidot editoriasi varten
- [**Microsoft Azure -taidot skills.sh-sivustolla**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 avointa agenttitaitoa Azure AI:lle, Foundrylle, käyttöönotolle, diagnostiikalle, kustannusten optimoinnille ja muuhun. Asenna ne GitHub Copilotiin, Cursoriin, Claude Codeen tai mihin tahansa tuettuun agenttiin:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Vianmäärityksen pikaopas

**Yleisiä aloittelijoiden kohtaamia ongelmia ja välittömiä ratkaisuja:**

<details>
<summary><strong>❌ ”azd: command not found”</strong></summary>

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
<summary><strong>❌ ”No subscription found” tai ”Subscription not set”</strong></summary>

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
<summary><strong>❌ ”InsufficientQuota” tai ”Quota exceeded”</strong></summary>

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
<summary><strong>❌ ”azd up” epäonnistuu puolivälissä</strong></summary>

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
<summary><strong>❌ ”Authentication failed” tai ”Token expired”</strong></summary>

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
<summary><strong>❌ ”Resource already exists” tai nimeämisristiriitoja</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Mallin käyttöönotto kestää liian kauan</strong></summary>

**Tavalliset odotusajat:**
- Yksinkertainen verkkosovellus: 5–10 minuuttia
- Sovellus ja tietokanta: 10–15 minuuttia
- Tekoälysovellukset: 15–25 minuuttia (OpenAI-resurssin käyttöönotto kestää kauan)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ ”Permission denied” tai ”Forbidden”</strong></summary>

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
<summary><strong>❌ Käyttöönotetun sovelluksen URL-osoitetta ei löydy</strong></summary>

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

### 📚 Kattavat vianmääritysresurssit

- **Yleisten ongelmien opas:** [Yksityiskohtaiset ratkaisut](docs/chapter-07-troubleshooting/common-issues.md)
- **Tekoälykohtaiset ongelmat:** [Tekoälyn vianmääritys](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Virheenkorjausopas:** [Vaiheittainen virheenkorjaus](docs/chapter-07-troubleshooting/debugging.md)
- **Pyydä apua:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kurssin suorittaminen ja sertifiointi

### Edistymisen seuranta
Seuraa oppimisesi edistymistä jokaisessa luvussa:

- [ ] **Luku 1**: Perusteet ja pika-aloitus ✅
- [ ] **Luku 2**: Tekoälylähtöinen kehitys ✅  
- [ ] **Luku 3**: Määritys ja todentaminen ✅
- [ ] **Luku 4**: Infrastruktuuri koodina ja käyttöönotto ✅
- [ ] **Luku 5**: Moniagenttiset tekoälyratkaisut ✅
- [ ] **Luku 6**: Käyttöönottoa edeltävä vahvistus ja suunnittelu ✅
- [ ] **Luku 7**: Vianmääritys ja virheenkorjaus ✅
- [ ] **Luku 8**: Tuotanto- ja yritystason mallit ✅

### Oppimisen varmistaminen
Varmista jokaisen luvun suorittamisen jälkeen osaamisesi seuraavasti:
1. **Käytännön harjoitus**: Toteuta luvun käytännön käyttöönottoharjoitus
2. **Osaamistesti**: Kertaa oman lukusi UKK-osio
3. **Yhteisökeskustelu**: Jaa kokemuksesi Azure Discordissa
4. **Seuraava luku**: Siirry seuraavalle vaativuustasolle

### Kurssin suorittamisen edut
Kun olet suorittanut kaikki luvut, olet:
- **Tuotantokokemus**: Ottanut käyttöön todellisia tekoälysovelluksia Azuressa
- **Ammatilliset taidot**: Hankkinut yrityskäyttöön soveltuvat käyttöönottotaidot  
- **Yhteisön tunnustus**: Aktiivinen Azuren kehittäjäyhteisön jäsen
- **Uralla eteneminen**: Hankkinut kysyttyä AZD- ja tekoälyn käyttöönottamisen osaamista

---

## 🤝 Yhteisö ja tuki

### Ohjeiden ja tuen saaminen
- **Tekniset ongelmat**: [Ilmoita virheistä ja pyydä ominaisuuksia](https://github.com/microsoft/azd-for-beginners/issues)
- **Oppimiseen liittyvät kysymykset**: [Microsoft Azure Discord -yhteisö](https://discord.gg/microsoft-azure) ja [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Tekoälyyn liittyvä apu**: Liity palvelimelle [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentaatio**: [Azure Developer CLI:n virallinen dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord -yhteisön näkemyksiä

**Yhteisössä käsiteltyjä aiheita:**
- Usean palvelun käyttöönotot, tunnistetietojen hallinta ja tuotantovalmius
- Tekoälykohtaiset mallit, vianmääritysoppaat ja parhaat käytännöt

**Liity yhteisöömme, niin voit:**
- Jakaa AZD- ja tekoälykokemuksiasi ja saada apua
- Saada varhaisia esikatseluversioita uusista tekoälymalleista
- Osallistua tekoälyn käyttöönoton parhaiden käytäntöjen kehittämiseen
- Vaikuttaa tekoälyn ja AZD:n tulevien ominaisuuksien kehitykseen

### Kurssiin osallistuminen
Otamme mielellämme vastaan osallistumisia! Lue [Osallistumisoppaamme](CONTRIBUTING.md) lisätietoja seuraavista aiheista:
- **Sisällön parannukset**: Paranna nykyisiä lukuja ja esimerkkejä
- **Uudet esimerkit**: Lisää tosielämän tilanteita ja malleja  
- **Käännös**: Auta ylläpitämään monikielistä tukea
- **Virheraportit**: Paranna paikkansapitävyyttä ja selkeyttä
- **Yhteisön pelisäännöt**: Noudata osallistavaa yhteisöohjeistustamme

---

## 📄 Kurssin tiedot

### Käyttöoikeus
Tämä projekti on lisensoitu MIT-lisenssillä – katso [LICENSE](../../LICENSE) tiedostosta lisätietoja.

### Muita Microsoftin oppimisresursseja

Tiimimme tuottaa myös muita kattavia oppimiskursseja:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j aloittelijoille](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js aloittelijoille](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain aloittelijoille](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentit
[![AZD aloittelijoille](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI aloittelijoille](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP aloittelijoille](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoälyagentit aloittelijoille](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivisen tekoälyn sarja
[![Generatiivinen tekoäly aloittelijoille](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Keskeiset oppimisaiheet
[![Koneoppiminen aloittelijoille](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datatiede aloittelijoille](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoäly aloittelijoille](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kyberturvallisuus aloittelijoille](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Verkkokehitys aloittelijoille](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT aloittelijoille](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-kehitys aloittelijoille](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sarja
[![Copilot tekoälyavusteiseen ohjelmointiin](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-seikkailu](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurssin navigointi

**🚀 Valmis aloittamaan oppimisen?**

**Aloittelijat**: Aloita osiosta [Luku 1: Perusteet ja pika-aloitus](#-chapter-1-foundation--quick-start)  
**Tekoälykehittäjät**: Siirry osioon [Luku 2: Tekoälylähtöinen kehitys](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Kokeneet kehittäjät**: Aloita osiosta [Luku 3: Määritys ja todennus](#️-chapter-3-configuration--authentication)

**Seuraavat vaiheet**: [Aloita luku 1 – AZD:n perusteet](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->