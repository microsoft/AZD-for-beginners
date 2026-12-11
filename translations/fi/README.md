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
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerianpidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [punjabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakki](../sk/README.md) | [sloveeni](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Kloonaa mieluummin paikallisesti?**
>
> Tässä repositoriossa on käännöksiä yli 50 kielelle, mikä kasvattaa ladattavan sisällön kokoa huomattavasti. Jos haluat kloonata ilman käännöksiä, käytä sparse checkoutia:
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

## 🆕 Mitä uutta azd:ssä tänään

> 📌 **Foundryn yleisesti saataville tulon päivitys (2026-11-09):** Versio **`microsoft.foundry` 1.0-paketti on yleisesti saatavilla**, julkistettiin [5. marraskuuta 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Käytä **`azd >= 1.37.0`** ja asenna se komennolla `azd ext install microsoft.foundry`. Seuraa [isännöidyn agentin esittelyä](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) määritystä, paikallista testausta ja käyttöönottoa varten. Tämä päivitys perustuu julkaistuihin ohjeisiin, ei käynnissä olevaan Azure-käyttöönottoon; paketin yleisesti saataville tulo ei tarkoita, että kaikki valinnaiset ominaisuudet, laajennukset tai SDK:t olisivat yleisesti saatavilla.

Azure Developer CLI tukee monenlaisia sovelluksia, kuten verkkosovelluksia, rajapintoja ja tekoälyagentteja, tuettujen isäntien, mallien ja laajennusten avulla.

Mitä tämä tarkoittaa sinulle:

- **Foundry-kehitykseen tarkoitettu yleisesti saatavilla oleva paketti.** `microsoft.foundry` asentaa seitsemän keskeistä laajennusta, kuten agentit, projektit ja Agent Inspectorin. Agenttikoodi ja käyttöönottoasetukset pysyvät yhdessä tiedostossa `azure.yaml`.
- **Testaa paikallisesti ja ota sitten koodisi käyttöön.** Käytä `azd ai agent init --deploy-mode code`, `azd provision`, ja `azd ai agent run` paikallisten pyyntöjen ja vastausten tarkasteluun. Käytä sitten `azd deploy` etärakennukseen Foundryssä ilman paikallista säilön koontia.
- **Mittaa laatua erikseen.** Asenna **`azure.ai.evaluations`** kohteelle `azd ai eval generate`, `init`, sekä `run start`; se ei sisälly pakettiin. Säilytä tarkistetut aineistot ja arviointiperusteet koodisi yhteydessä. Vanhemmissa projekteissa noudata [arvioinnin ja optimoinnin siirto-opasta](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Käytä määrityksiä uudelleen CI/CD:ssä/-.** Kun `azd up`on onnistunut, määritä putki komennolla `azd pipeline config`. Asenna paketti suorittimelle ja säilytä luodut todennus- ja ympäristöasetukset.
- **Sujuvammat päivittäiset perustoiminnot.** Viimeaikaisissa julkaisuissa tehtiin komennoista `azd init` idempotentteja (turvallisesti uudelleen suoritettavia), tehtiin `azd auth login` vanhojen tunnusten tyhjentämisestä automaattista ja lisättiin helppokäyttöinen `azd tool` ensimmäisen käyttökerran määrityskehote.
- **Keskeinen työnkulku ei ole muuttunut.** Otitpa käyttöön todo-sovelluksen, mikropalvelun tai usean agentin tekoälyratkaisun, komennot ovat samat.

> **Huomautus Aspire-käyttäjille:** Microsoft kutsuu tuotetta nyt yksinkertaisesti nimellä **Aspire** (aiemmin ”.NET Aspire”). azd:n Aspire-tuki ei ole muuttunut – vain nimi päivitettiin.

Jos olet käyttänyt azd:tä aiemmin, tekoälytuki on luonteva lisäys – ei erillinen työkalu tai edistynyt opintopolku. Jos aloitat alusta, opit yhden työnkulun, joka toimii kaikkeen.

---

## 🚀 Mikä Azure Developer CLI on (azd)?

**Azure Developer CLI (azd)** on kehittäjäystävällinen komentorivityökalu, jonka avulla sovellusten käyttöönotto Azureen on helppoa. Sen sijaan, että loisit ja yhdistäisit kymmeniä Azure-resursseja manuaalisesti, voit ottaa kokonaisia sovelluksia käyttöön yhdellä komennolla.

### Komennon taika `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Malli sisältää sovelluksen ja infrastruktuurin määritykset. Onnistunut käyttöönotto edellyttää silti tuettuja palveluita,/malleja, riittävää kiintiötä ja käyttöoikeuksia, oikeita syötteitä sekä käyttöönotetun sovelluksen tarkistamista. `azd up` ei automaattisesti tee mallista turvallista, vaatimustenmukaista tai tuotantokelpoista.

---

## ❓ Azure Developer CLI ja Azure CLI: mikä niiden ero on?

Tämä on yleisin aloittelijoiden esittämä kysymys. Tässä yksinkertainen vastaus:

| Ominaisuus | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Käyttötarkoitus** | Yksittäisten Azure-resurssien hallinta | Kokonaisten sovellusten käyttöönotto |
| **Lähestymistapa** | Infrastruktuurikeskeinen | Sovelluskeskeinen |
| **Esimerkki** | `az webapp create --name myapp...` | `azd up` |
| **Oppimiskäyrä** | Azure-palvelut on tunnettava | Riittää, että tunnet sovelluksesi |
| **Sopii parhaiten** | DevOps, infrastruktuuri | Kehittäjät, prototypointi |

### Yksinkertainen vertaus

- **Azure CLI** on kuin omistaisit kaikki talon rakentamiseen tarvittavat työkalut – vasarat, sahat ja naulat. Voit rakentaa mitä tahansa, mutta sinun on tunnettava rakentaminen.
- **Azure Developer CLI** on kuin palkkaisit urakoitsijan: kerrot, mitä haluat, ja hän hoitaa rakentamisen.

### Milloin kumpaakin kannattaa käyttää

| Tilanne | Käytä tätä |
|----------|----------|
| ”Haluan ottaa verkkosovellukseni nopeasti käyttöön” | `azd up` |
| ”Tarvitsen vain tallennustilin luomiseen” | `az storage account create` |
| ”Rakennan kokonaisen tekoälysovelluksen” | `azd init --template azure-search-openai-demo` |
| ”Minun on selvitettävä tietyn Azure-resurssin ongelma” | `az resource show` |
| ”Haluan ottaa sovelluksen käyttöön määrittämässäni tuotantoympäristössä” | Tarkista määritykset, käyttöoikeudet, kustannukset ja operatiiviset hyväksyntävaiheet ennen käyttöönottoa `azd up --environment production` |

### Ne toimivat yhdessä!

AZD:llä ja Azure CLI:llä on erilliset todennus- ja määritysasetukset. Käytä `azd auth login` AZD:tä varten ja `az login` kun hook tai diagnostiikkakomento tarvitsee nimenomaisesti Azure CLI:tä. Voit käyttää molempia:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Etsi malleja Awesome AZD:stä

Älä aloita alusta! **Awesome AZD** on yhteisön kokoelma käyttövalmiita malleja:

| Resurssi | Kuvaus |
|----------|-------------|
| 🔗 [**Awesome AZD -malligalleria**](https://azure.github.io/awesome-azd/) | Selaa yli 200 mallia ja ota ne käyttöön yhdellä napsautuksella |
| 🔗 [**Lähetä malli**](https://github.com/Azure/awesome-azd/issues) | Osallistu yhteisöön omalla mallillasi |
| 🔗 [**GitHub-repositorio**](https://github.com/Azure/awesome-azd) | Anna tähteä ja tutustu lähdekoodiin |

### Suosittuja tekoälymalleja Awesome AZD:stä

Valitse yksi malli omaan tyhjään hakemistoonsa; alla olevat komennot ovat vaihtoehtoja. Lopussa oleva `.` alustaa kyseisen hakemiston.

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

Varmista ennen aloittamista, että tietokoneesi on valmis käyttöön otettavaa mallia varten:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jos jokin pakollinen tarkistus epäonnistuu, korjaa ongelma ennen pika-aloituksen jatkamista.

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
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Siinä kaikki!** Sovelluksesi on nyt käytössä Azuressa.

### Siivoa jäljet (Älä unohda!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Kurssin käyttäminen

Tämä kurssi on suunniteltu **asteittain etenevää oppimista varten** – aloita sinulle sopivalta tasolta ja etene siitä:

| Kokemuksesi | Aloita tästä |
|-----------------|------------|
| **Azure on sinulle aivan uusi** | [Luku 1: Perusteet](#-chapter-1-foundation--quick-start) |
| **Tunnet Azuren, mutta AZD on uusi** | [Luku 1: Perusteet](#-chapter-1-foundation--quick-start) |
| **Haluat ottaa tekoälysovelluksia käyttöön** | [Luku 2: Tekoäly edellä -kehitys](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Haluat käytännön harjoittelua** | [🎓 Vuorovaikutteinen työpaja](workshop/README.md) – 3–4 tunnin ohjattu laboratorioharjoitus |
| **Tarvitset tuotantokäytön toimintamalleja** | [Luku 8: Tuotanto ja yrityskäyttö](#-chapter-8-production--enterprise-patterns) |

### Nopea määritys

1. **Haarauta tämä repositorio**: [![GitHub-haarautukset](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Kloonaa se**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Pyydä apua**: [Azure Discord -yhteisö](https://discord.com/invite/ByRwuEEgH4)

> **Haluatko mieluummin kloonata paikallisesti?**

> Tämä repositorio sisältää yli 50 kielikäännöstä, mikä kasvattaa latauskokoa huomattavasti. Jos haluat kloonata repositorion ilman käännöksiä, käytä harvaa uloskuittausta:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Näin saat kaiken kurssin suorittamiseen tarvittavan huomattavasti nopeammalla latauksella.


## Kurssin yleiskatsaus

Ota Azure Developer CLI haltuun (azd) etenevään oppimiseen suunniteltujen jäsenneltyjen lukujen avulla. **Erityispainotus tekoälysovellusten käyttöönotossa Microsoft Foundry -integraatiolla.**

### Miksi tämä kurssi on välttämätön nykyaikaisille kehittäjille

Tekoälykuormia käyttöön ottavat kehittäjät tarvitsevat usein ohjeita seuraaviin asioihin:
- Monimutkaiset usean palvelun tekoälyarkkitehtuurit
- Tekoälyn tuotantokäyttöönoton parhaat käytännöt  
- Azure AI -palveluiden integrointi ja määritys
- Tekoälykuormien kustannusten optimointi
- Tekoälyn käyttöönottoon liittyvien ongelmien vianmääritys

### Oppimistavoitteet

Suorittamalla tämän jäsennellyn kurssin:
- **Hallitset AZD:n perusteet**: Keskeiset käsitteet, asennus ja määritys
- **Otat tekoälysovelluksia käyttöön**: Käytät AZD:tä Microsoft Foundry -palveluiden kanssa
- **Toteutat infrastruktuurin koodina**: Hallitset Azure-resursseja Bicep-mallien avulla
- **Selvität käyttöönoton ongelmia**: Ratkaiset yleisiä ongelmia ja virheitä
- **Optimoit tuotantokäyttöä varten**: Tietoturva, skaalautuvuus, valvonta ja kustannusten hallinta
- **Rakennat usean agentin ratkaisuja**: Otat käyttöön monimutkaisia tekoälyarkkitehtuureja

## Ennen aloittamista: tilit, käyttöoikeudet ja oletukset

Varmista ennen luvun 1 aloittamista, että seuraavat asiat ovat kunnossa. Tämän oppaan myöhemmissä asennusohjeissa oletetaan, että nämä perusasiat on jo hoidettu.

- **Azure-tilaus**: Voit käyttää olemassa olevaa työtilaus- tai henkilökohtaista tiliä tai luoda [maksuttoman kokeilutilin](https://aka.ms/azurefreetrial) aloittamista varten.
- **Oikeus luoda Azure-resursseja**: Useimpiin harjoituksiin tarvitset vähintään **Contributor-roolin** käyttöoikeuden kohdetilaukseen tai resurssiryhmään. Joissakin luvuissa voidaan olettaa myös, että pystyt luomaan resurssiryhmiä ja hallittuja identiteettejä sekä määrittämään RBAC-käyttöoikeuksia.
- [**GitHub-tili**](https://github.com): Tästä on hyötyä repositorion haarauttamisessa, omien muutosten seuraamisessa ja GitHub Codespacesin käyttämisessä työpajassa.
- **Mallien suoritusympäristön edellytykset**: Jotkin mallit edellyttävät paikallisia työkaluja, kuten Node.js:ää, Pythonia, Javaa tai Dockeria. Tarkista määritykset ennen aloittamista, jotta huomaat puuttuvat työkalut ajoissa.
- **Komentorivin perusteiden tuntemus**: Sinun ei tarvitse olla asiantuntija, mutta sinun pitäisi osata suorittaa komentoja, kuten `git clone`, `azd auth login`, ja `azd up`.

> **Yritystilausten käyttäminen?**
> Jos Azure-ympäristöäsi hallinnoi järjestelmänvalvoja, varmista etukäteen, että voit ottaa resursseja käyttöön tilauksessa tai resurssiryhmässä, jota aiot käyttää. Jos et voi, pyydä testiympäristön tilausta tai Contributor-käyttöoikeutta ennen aloittamista.

> **Oletko uusi Azure-käyttäjä??**
> Aloita omalla Azure-kokeilu- tai käytön mukaan laskutettavalla tilauksellasi osoitteessa https://aka.ms/azurefreetrial niin voit suorittaa harjoitukset alusta loppuun odottamatta vuokraajatason hyväksyntöjä.

## 🗺️ Kurssikartta: lukujen pikaopas

Jokaisella luvulla on oma README-tiedosto, jossa on oppimistavoitteet, pika-aloitusohjeet ja harjoitukset:

| Luku | Aihe | Oppitunnit | Kesto | Vaativuus |
|---------|-------|---------|----------|------------|
| **[Luku 1: Perusteet](docs/chapter-01-foundation/README.md)** | Aloittaminen | [AZD:n perusteet](docs/chapter-01-foundation/azd-basics.md) &#124; [Asennus](docs/chapter-01-foundation/installation.md) &#124; [Ensimmäinen projekti](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Luku 2: Tekoälyn kehittäminen](docs/chapter-02-ai-development/README.md)** | Tekoäly ensin -sovellukset | [Foundry-integraatio](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Tekoälyagentit](docs/chapter-02-ai-development/agents.md) &#124; [Mallin käyttöönotto](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Työpaja](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 tuntia | ⭐⭐ |
| **[Luku 3: Määritys](docs/chapter-03-configuration/README.md)** | Todennus ja tietoturva | [Määritys](docs/chapter-03-configuration/configuration.md) &#124; [Todennus ja tietoturva](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Luku 4: Infrastruktuuri](docs/chapter-04-infrastructure/README.md)** | IaC ja käyttöönotto | [Käyttöönotto-opas](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Resurssien valmistelu](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 tuntia | ⭐⭐⭐ |
| **[Luku 5: Useita agentteja](docs/chapter-05-multi-agent/README.md)** | Tekoälyagenttiratkaisut | [Vähittäiskaupan esimerkki](examples/retail-scenario.md) &#124; [Koordinointimallit](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 tuntia | ⭐⭐⭐⭐ |
| **[Luku 6: Käyttöönottoa edeltävät valmistelut](docs/chapter-06-pre-deployment/README.md)** | Suunnittelu ja validointi | [Ennakkotarkistukset](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapasiteetin suunnittelu](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU-valinta](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 tunti | ⭐⭐ |
| **[Luku 7: Vianmääritys](docs/chapter-07-troubleshooting/README.md)** | Virheiden selvitys ja korjaus | [Yleiset ongelmat](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Virheiden selvitys](docs/chapter-07-troubleshooting/debugging.md) &#124; [Tekoälyyn liittyvät ongelmat](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 tuntia | ⭐⭐ |
| **[Luku 8: Tuotantokäyttö](docs/chapter-08-production/README.md)** | Yrityskäytön mallit | [Tuotantokäytännöt](docs/chapter-08-production/production-ai-practices.md) | 2–3 tuntia | ⭐⭐⭐⭐ |
| **[🎓 Työpaja](workshop/README.md)** | Käytännön harjoitus | [Johdanto](workshop/docs/instructions/0-Introduction.md) &#124; [Valinta](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validointi](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Purku](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Määritys](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Mukauttaminen](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Resurssien poistaminen](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Yhteenveto](workshop/docs/instructions/7-Wrap-up.md) | 3–4 tuntia | ⭐⭐ |

**Kurssin kokonaiskesto:** ~10–14 tuntia | **Taitojen kehittyminen:** Aloittelijasta tuotantovalmiiksi

---

## 📚 Oppimisluvut

*Valitse oppimispolkusi kokemustasosi ja tavoitteidesi mukaan*

### 🚀 Luku 1: Perusteet ja pika-aloitus
**Edellytykset**: Azure-tilaus, komentorivin perusteiden tuntemus  
**Kesto**: 30–45 minuuttia  
**Vaativuus**: ⭐

#### Mitä opit
- Azure Developer CLI:n perusteiden ymmärtäminen
- AZD:n asentaminen omalle alustallesi
- Ensimmäinen onnistunut käyttöönotto

#### Oppimisresurssit
- **🎯 Aloita tästä**: [Mikä on Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoria**: [AZD:n perusteet](docs/chapter-01-foundation/azd-basics.md) - Keskeiset käsitteet ja terminologia
- **⚙️ Määritys**: [Asennus ja määritys](docs/chapter-01-foundation/installation.md) - Alustakohtaiset oppaat
- **🛠️ Käytännön harjoittelu**: [Ensimmäinen projektisi](docs/chapter-01-foundation/first-project.md) - Vaiheittainen opas
- **📋 Pikaopas**: [Komentojen pikaopas](resources/cheat-sheet.md)

#### Käytännön harjoitukset
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Luvun tulos**: Otat yksinkertaisen verkkosovelluksen onnistuneesti käyttöön Azuressa AZD:n avulla

**✅ Onnistumisen validointi:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Ajankäyttö:** 30–45 minuuttia  
**📈 Taitotaso luvun jälkeen:** Pystyt ottamaan perussovelluksia käyttöön itsenäisesti

---

### 🤖 Luku 2: Tekoäly ensin -kehittäminen (Suositellaan tekoälykehittäjille)
**Edellytykset**: Luku 1 suoritettu  
**Kesto**: 1–2 tuntia  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Microsoft Foundry -integraatio AZD:hen
- Tekoälypohjaisten sovellusten käyttöönotto
- Tekoälypalveluiden määritysten ymmärtäminen

#### Oppimisresurssit
- **🎯 Aloita tästä**: [Microsoft Foundry -integraatio](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Tekoälyagentit**: [Tekoälyagenttien opas](docs/chapter-02-ai-development/agents.md) - Ota älykkäitä agentteja käyttöön AZD:n avulla
- **📖 Mallit**: [Tekoälymallien käyttöönotto](docs/chapter-02-ai-development/ai-model-deployment.md) - Ota tekoälymalleja käyttöön ja hallitse niitä
- **🛠️ Työpaja**: [Tekoälyn työpajaharjoitus](docs/chapter-02-ai-development/ai-workshop-lab.md) - Valmistele tekoälyratkaisusi AZD-käyttöä varten
- **🎥 Vuorovaikutteinen opas**: [Työpajan materiaalit](workshop/README.md) - Selainpohjaista oppimista MkDocsin avulla * DevContainer-ympäristö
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

**💡 Luvun tulos**: Otat käyttöön ja määrität tekoälypohjaisen chat-sovelluksen, jossa on RAG-toimintoja

**✅ Onnistumisen validointi:**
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
**📈 Taitotaso luvun jälkeen:** Pystyt ottamaan käyttöön tekoälypohjaisia oppimissovelluksia ja tunnistamaan niiden tuotantovalmiuden lisävaatimukset
**💰 Kustannustietoisuus:** Ymmärrä $80-150/kuukauden kehityskustannukset, $300-3500/kuukauden tuotantokustannukset

#### 💰 Tekoälyn käyttöönoton kustannukset

**Kehitysympäristö (Arvioitu $80-150/kuukaudessa):**
- Microsoft Foundry -mallit (Käytön mukaan laskutettava): $0-50/kuukaudessa (tokenien käytön mukaan)
- AI Search (Perustaso): $75/kuukaudessa
- Container Apps (Kulutuspohjainen): $0-20/kuukaudessa
- Tallennustila (Vakio): $1-5/kuukaudessa

**Tuotantoympäristö (Arvioitu $300-3,500+/kuukaudessa):**
- Microsoft Foundry -mallit (PTU tasaisen suorituskyvyn varmistamiseksi): $3,000+/kuukaudessa TAI käytön mukaan laskutettava, kun käyttö on runsasta
- AI Search (Vakiotaso): $250/kuukaudessa
- Container Apps (Dedikoitu): $50-100/kuukaudessa
- Application Insights: $5-50/kuukaudessa
- Tallennustila (Premium): $10-50/kuukaudessa

**💡 Vinkkejä kustannusten optimointiin:**
- Tarkista mallien päättelyhinnoittelu ja tilikohtaiset hyvitykset; Azure OpenAI ei sisällä kaikille yhteistä 50 000 tokenin kuukausittaista maksutonta käyttömäärää
- Suorita `azd down` resurssien poistamiseksi, kun niitä ei enää tarvita, tarkistettuasi ensin valitun ympäristön
- Aloita käytön mukaan laskutettavalla mallilla ja siirry PTU-malliin vasta tuotantokäytössä
- Käytä `azd provision --preview` suunnitellun infrastruktuurin tarkasteluun ja hinnoittele sitten syntyvät resurssit Azure-hinnoittelulaskurilla
- Ota automaattinen skaalaus käyttöön: maksat vain todellisesta käytöstä

**Kustannusten valvonta:**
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
- Resurssien nimeäminen ja organisointi

#### Oppimisresurssit
- **📖 Määritys**: [Määritysopas](docs/chapter-03-configuration/configuration.md) - Ympäristön määritys
- **🔐 Tietoturva**: [Todennusmallit ja hallittu identiteetti](docs/chapter-03-configuration/authsecurity.md) - Todennusmallit
- **📝 Esimerkit**: [Tietokantasovellusesimerkki](examples/database-app/README.md) - AZD-tietokantaesimerkit

#### Käytännön harjoitukset
- Useiden ympäristöjen määrittäminen (kehitys, testaus, tuotanto)
- Hallittuun identiteettiin perustuvan todennuksen määrittäminen
- Ympäristökohtaisten määritysten toteuttaminen

**💡 Luvun tulos**: Hallitset useita ympäristöjä asianmukaisella todennuksella ja tietoturvalla

---

### 🏗️ Luku 4: Infrastruktuuri koodina ja käyttöönotto
**Edellytykset**: Luvut 1–3 suoritettu  
**Kesto**: 1–1,5 tuntia  
**Vaativuus**: ⭐⭐⭐

#### Mitä opit
- Kehittyneet käyttöönottomallit
- Infrastruktuuri koodina Bicepin avulla
- Resurssien valmistelustrategiat

#### Oppimisresurssit
- **📖 Käyttöönotto**: [Käyttöönotto-opas](docs/chapter-04-infrastructure/deployment-guide.md) - Kattavat työnkulut
- **🏗️ Resurssien valmistelu**: [Resurssien valmistelu](docs/chapter-04-infrastructure/provisioning.md) - Azure-resurssien hallinta
- **📝 Esimerkit**: [Container App -esimerkki](../../examples/container-app) - Kontitettujen sovellusten käyttöönotot

#### Käytännön harjoitukset
- Mukautettujen Bicep-mallien luominen
- Usean palvelun sovellusten käyttöönotto
- Sinivihreiden käyttöönottostrategioiden toteuttaminen

**💡 Luvun tulos**: Otat käyttöön monimutkaisia usean palvelun sovelluksia mukautetuilla infrastruktuurimalleilla

---

### 🎯 Luku 5: Usean agentin tekoälyratkaisut (Edistynyt)
**Edellytykset**: Luvut 1–2 suoritettu  
**Kesto**: 2–3 tuntia  
**Vaativuus**: ⭐⭐⭐⭐

#### Mitä opit
- Usean agentin arkkitehtuurimallit
- Agenttien orkestrointi ja koordinointi
- Tuotantovalmiit tekoälyn käyttöönotot

#### Oppimisresurssit
- **🤖 Suositeltu suunnitteluratkaisu**: [Retail Multi-Agent Solution](examples/retail-scenario.md) - Arkkitehtuurin pohjapiirros, ei valmis sovellus
- **🛠ARM-mallit**: [ARM Template Package](../../examples/retail-multiagent-arm-template) - Infrastruktuurin runko; tarkista edellytykset ja puuttuvat sovelluskomponentit
- **📖 Arkkitehtuuri**: [Moniagenttikoordinoinnin mallit](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mallit

#### Käytännön harjoitukset
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Luvun tavoite**: Ymmärrä moniagenttisuunnittelu ja tunnista infrastruktuurin rungon lisäksi tarvittavat toteutus-, validointi- ja käyttöönottotyöt

---

### 🔍 Luku 6: Käyttöönottoa edeltävä validointi ja suunnittelu
**Edellytykset**: Luku 4 suoritettu  
**Kesto**: 1 tunti  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Kapasiteetin suunnittelu ja resurssien validointi
- SKU-valintastrategiat
- Käyttöönottoa edeltävät tarkistukset ja automatisointi

#### Oppimateriaalit
- **📊 Suunnittelu**: [Kapasiteetin suunnittelu](docs/chapter-06-pre-deployment/capacity-planning.md) - Resurssien validointi
- **💰 Valinta**: [SKU-valinta](docs/chapter-06-pre-deployment/sku-selection.md) - Kustannustehokkaat valinnat
- **✅ Validointi**: [Käyttöönottoa edeltävät tarkistukset](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatisoidut komentosarjat

#### Käytännön harjoitukset
- Suorita kapasiteetin validointikomentosarjat
- Optimoi SKU-valinnat kustannusten perusteella
- Toteuta automatisoidut käyttöönottoa edeltävät tarkistukset

**💡 Luvun tavoite**: Validoi ja optimoi käyttöönotot ennen niiden suorittamista

---

### 🚨 Luku 7: Vianmääritys ja virheenkorjaus
**Edellytykset**: Mikä tahansa käyttöönottoluku suoritettu  
**Kesto**: 1–1,5 tuntia  
**Vaativuus**: ⭐⭐

#### Mitä opit
- Järjestelmälliset vianmääritysmenetelmät
- Yleiset ongelmat ja ratkaisut
- Tekoälyyn liittyvien ongelmien vianmääritys

#### Oppimateriaalit
- **🔧 Yleiset ongelmat**: [Yleiset ongelmat](docs/chapter-07-troubleshooting/common-issues.md) - Usein kysytyt kysymykset ja ratkaisut
- **🕵Vianmääritys**: [Vianmääritysopas](docs/chapter-07-troubleshooting/debugging.md) - Vaiheittaiset strategiat
- **🤖 Tekoälyongelmat**: [Tekoälyyn liittyvien ongelmien vianmääritys](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Tekoälypalvelujen ongelmat

#### Käytännön harjoitukset
- Diagnosoi käyttöönottojen virheet
- Ratkaise todennukseen liittyvät ongelmat
- Selvitä tekoälypalvelujen yhteysongelmat

**💡 Luvun tavoite**: Diagnosoi ja ratkaise yleisiä käyttöönotto-ongelmia itsenäisesti

---

### 🏢 Luku 8: Tuotanto- ja yritysympäristöjen mallit
**Edellytykset**: Luvut 1–4 suoritettu  
**Kesto**: 2–3 tuntia  
**Vaativuus**: ⭐⭐⭐⭐

#### Mitä opit
- Tuotantokäyttöönoton strategiat
- Yritysympäristöjen tietoturvamallit
- Valvonta ja kustannusten optimointi

#### Oppimateriaalit
- **🏭 Tuotanto**: [Tekoälyn tuotantokäytön parhaat käytännöt](docs/chapter-08-production/production-ai-practices.md) - Yritysympäristöjen mallit
- **📝 Esimerkit**: [Mikropalveluesimerkki](../../examples/microservices) - Monimutkaiset arkkitehtuurit
- **📊 Valvonta**: [Application Insights -integrointi](docs/chapter-06-pre-deployment/application-insights.md) - Valvonta

#### Käytännön harjoitukset
- Toteuta yritysympäristöjen tietoturvamallit
- Ota käyttöön kattava valvonta
- Ota sovellus käyttöön tuotannossa asianmukaisen hallinnan kanssa

**💡 Luvun tavoite**: Ota käyttöön yrityskäyttöön valmiita sovelluksia, joissa on kattavat tuotantovalmiudet

---

## 🎓 Työpajan yleiskatsaus: Käytännönläheinen oppimiskokemus

> **⚠Työpajan tila: Aktiivinen kehitystyö**  
> Työpajan materiaaleja kehitetään ja viimeistellään parhaillaan. Keskeiset moduulit toimivat, mutta osa edistyneistä osuuksista on keskeneräisiä. Työskentelemme aktiivisesti kaiken sisällön täydentämiseksi. [Seuraa edistymistä →](workshop/README.md)

### Interaktiiviset työpajamateriaalit
**Kattavaa käytännön oppimista selainpohjaisilla työkaluilla ja ohjatuilla harjoituksilla**

Työpajamateriaalimme tarjoavat jäsennellyn ja vuorovaikutteisen oppimiskokemuksen, joka täydentää yllä olevaa lukuihin perustuvaa opetuskokonaisuutta. Työpaja sopii sekä omaan tahtiin opiskeluun että opettajan ohjaamiin oppitunteihin.

#### 🛠️ Työpajan ominaisuudet
- **Selainpohjainen käyttöliittymä**: Täydellinen MkDocs-pohjainen työpaja, jossa on haku-, kopiointi- ja teematoiminnot
- **GitHub Codespaces -integrointi**: Kehitysympäristön määritys yhdellä napsautuksella
- **Jäsennelty oppimispolku**: 8 moduulin ohjatut harjoitukset (Yhteensä 3–4 tuntia)
- **Vaiheittainen menetelmä**: Johdanto → Valinta → Validointi → Rakenteen purkaminen → Määritys → Mukauttaminen → Resurssien purkaminen → Yhteenveto
- **Vuorovaikutteinen DevContainer-ympäristö**: Valmiiksi määritetyt työkalut ja riippuvuudet

#### 📚 Työpajan moduulirakenne
Työpajassa noudatetaan **8 moduulin vaiheittaista menetelmää** joka johdattaa tutustumisesta käyttöönoton hallintaan:

| Moduuli | Aihe | Mitä teet | Kesto |
|--------|-------|----------------|----------|
| **0. Johdanto** | Työpajan yleiskatsaus | Tutustu oppimistavoitteisiin, edellytyksiin ja työpajan rakenteeseen | 15 min |
| **1. Valinta** | Mallien etsiminen | Tutustu AZD-malleihin ja valitse tilanteeseesi sopiva tekoälymalli | 20 min |
| **2. Validointi** | Käyttöönotto ja tarkistus | Ota malli käyttöön komennolla `azd up` ja varmista, että infrastruktuuri toimii | 30 min |
| **3. Rakenteen purkaminen** | Tutustu rakenteeseen | Tutki GitHub Copilotin avulla mallin arkkitehtuuria, Bicep-tiedostoja ja koodin organisointia | 30 min |
| **4. Määritys** | azure.yaml perusteellisesti | Hallitse `azure.yaml` määritykset, elinkaarikoukut ja ympäristömuuttujat | 30 min |
| **5. Mukauttaminen** | Tee siitä omasi | Ota käyttöön AI Search, jäljitys ja arviointi sekä mukauta kokonaisuus tilanteeseesi | 45 min |
| **6. Resurssien purkaminen** | Siivoaminen | Poista resurssit turvallisesti käytöstä komennolla `azd down --purge` | 15 min |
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
- **Hallita moniagenttiarkkitehtuureja**: Toteuttaa koordinoituja tekoälyagenttiratkaisuja
- **Toteuttaa tietoturvan parhaat käytännöt**: Määrittää todennuksen ja käyttöoikeuksien hallinnan
- **Optimoida skaalautuvuutta varten**: Suunnitella kustannustehokkaita ja suorituskykyisiä käyttöönottoja
- **Selvittää käyttöönottojen ongelmia**: Ratkaista yleisiä ongelmia itsenäisesti

#### 📖 Työpajan materiaalit
- **🎥 Interaktiivinen opas**: [Työpajamateriaalit](workshop/README.md) - Selainpohjainen oppimisympäristö
- **📋 Moduulikohtaiset ohjeet**:
  - [0. Johdanto](workshop/docs/instructions/0-Introduction.md) - Työpajan yleiskatsaus ja tavoitteet
  - [1. Valinta](workshop/docs/instructions/1-Select-AI-Template.md) - Etsi ja valitse tekoälymalleja
  - [2. Validointi](workshop/docs/instructions/2-Validate-AI-Template.md) - Ota mallit käyttöön ja tarkista ne
  - [3. Rakenteen purkaminen](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Tutki mallien arkkitehtuuria
  - [4. Määritys](workshop/docs/instructions/4-Configure-AI-Template.md) - Hallitse azure.yaml
  - [5. Mukauttaminen](workshop/docs/instructions/5-Customize-AI-Template.md) - Mukauta kokonaisuus tilanteeseesi
  - [6. Resurssien purkaminen](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Siivoa resurssit
  - [7. Yhteenveto](workshop/docs/instructions/7-Wrap-up.md) - Kertaus ja seuraavat vaiheet
- **🛠Tekoälytyöpajan laboratorio**: [Tekoälytyöpajan laboratorio](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tekoälypainotteiset harjoitukset
- **💡 Pika-aloitus**: [Työpajan määritysopas](workshop/README.md#browser-based-guide) - Ympäristön määritys

**Sopii erinomaisesti**: Yrityskoulutukseen, yliopistokursseille, omaan tahtiin opiskeluun ja kehittäjien intensiivikoulutuksiin.

---

## 📖 Syväsukellus: AZD:n ominaisuudet

Perustoimintojen lisäksi AZD tarjoaa tehokkaita ominaisuuksia tuotantokäyttöönottoihin:

- **Malleihin perustuvat käyttöönotot** - Käytä valmiita malleja yleisiin sovellusmalleihin
- **Infrastruktuuri koodina** - Hallitse Azure-resursseja Bicepin tai Terraformin avulla  
- **Integroidut työnkulut** - Valmistele, ota käyttöön ja valvo sovelluksia saumattomasti
- **Kehittäjäystävällinen** - Optimoitu kehittäjien tuottavuutta ja käyttökokemusta varten

### **AZD + Microsoft Foundry: täydellinen yhdistelmä tekoälyn käyttöönottoihin**

**Miksi valita AZD tekoälyratkaisuihin?** AZD ratkaisee tekoälykehittäjien yleisimmät haasteet:

- **Tekoälyvalmiit mallit** - Valmiiksi määritetyt mallit Microsoft Foundry Models-, Azure AI Services- ja ML-työkuormille
- **Suojatut tekoälyn käyttöönotot** - Sisäänrakennetut tietoturvamallit tekoälypalveluille, API-avaimille ja mallien päätepisteille  
- **Tekoälyn tuotantokäytön mallit** - Skaalautuvien ja kustannustehokkaiden tekoälysovellusten käyttöönoton parhaat käytännöt
- **Kattavat tekoälyn työnkulut** - Mallien kehittämisestä tuotantokäyttöönottoon asianmukaisella valvonnalla
- **Kustannusten optimointi** - Tekoälytyökuormien älykäs resurssien kohdentaminen ja skaalausstrategiat
- **Microsoft Foundry -integrointi** - Saumaton yhteys Microsoft Foundryn malliluetteloon ja päätepisteisiin

---

## 🎯 Malli- ja esimerkkikirjasto

### Suositus: Microsoft Foundry -mallit
**Aloita tästä, jos otat käyttöön tekoälysovelluksia!**

> **Huomautus:** Nämä mallit havainnollistavat erilaisia tekoälymalleja. Osa on ulkoisia Azure Samples -esimerkkejä, osa paikallisia toteutuksia.

| Malli | Luku | Vaativuus | Palvelut | Tyyppi |
|----------|---------|------------|----------|------|
| [**Aloita tekoälychatin käyttö**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Luku 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Ulkoinen |
| [**Aloita tekoälyagenttien käyttö**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Luku 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Ulkoinen |
| [**Azure Search + OpenAI -demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Luku 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (oletusarvoinen) + Storage | Ulkoinen |
| [**OpenAI-chat-sovelluksen pika-aloitus**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Luku 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Ulkoinen |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Luku 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Ulkoinen |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Luku 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Ulkoinen |
| [**Retail Multi-Agent Solution**](examples/retail-scenario.md) | Luku 5 | ⭐⭐⭐⭐ | Ehdotettu arkkitehtuuri ja infrastruktuurin runko; sovellus on toteutettava erikseen | **Paikallinen pohjapiirros** |

### Suositus: kattavat oppimisskenaariot
**Tuotantovalmiit sovellusmallit, jotka on yhdistetty oppimislukuihin**

| Malli | Oppimisluku | Vaativuus | Keskeinen oppi |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Luku 2 | ⭐ | Tekoälyn käyttöönoton perusmallit |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Luku 2 | ⭐⭐ | RAG-toteutus Azure AI Searchin avulla |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Luku 2 | ⭐⭐ | Agenttipohjainen chat ja esimerkkikohtaiset arviointitestit |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Luku 5 | ⭐⭐⭐ | Agenttikehys ja funktiokutsut |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Luku 8 | ⭐⭐⭐ | Yritystason tekoälyn orkestrointi |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Luku 5 | ⭐⭐⭐⭐ | Moniagenttiarkkitehtuuri, jossa on Customer- ja Inventory-agentit |

### Esimerkkien tyyppi oppimisen tukena

> **📌 Paikalliset ja ulkoiset esimerkit:**  
> **Paikalliset esimerkit** (tässä repositoriossa) = Tarkista esimerkin README-tiedostosta toteutuksen tila ja edellytykset
> **Ulkoiset esimerkit** (Azure Samples) = Kloonaa linkitetyistä repositorioista

#### Paikalliset esimerkit (Valmiina käyttöön)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Arkkitehtuurin pohjapiirros, jossa on ARM-infrastruktuurin runko
  - Ehdotetut Customer- ja Inventory-agenttien roolit
  - Valvonta, arviointi ja sovelluskoodi on toteutettava ja tarkistettava
  - Pelkkä resurssien käyttöönotto ei tuota toimivaa vähittäiskaupan sovellusta

#### Paikalliset esimerkit – säilösovellukset (Luvut 2–5)
**Kattavia säilöihin perustuvia käyttöönott esimerkkejä tässä repositoriossa:**
- [**Container App -esimerkit**](examples/container-app/README.md) - Kattava opas säilöihin perustuvaan käyttöönottoon
  - [Yksinkertainen Flask API](../../examples/container-app/simple-flask-api) - REST API:n perusteet skaalauksella nollaan
  - [Mikropalveluarkkitehtuuri](../../examples/container-app/microservices) - Kahden palvelun oppimisesimerkki; tuotantokäyttöön valmistelu vaatii lisätyötä
  - Pika-aloituksen, tuotannon ja edistyneen tason käyttöönottomallit
  - Ohjeita valvontaan, tietoturvaan ja kustannusten optimointiin

#### Ulkoiset esimerkit – yksinkertaiset sovellukset (Luvut 1–2)
**Aloita kloonaamalla nämä Azure Samples -repositoriot:**
- [Yksinkertainen verkkosovellus – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Käyttöönoton perusmallit
- [Staattinen verkkosivusto – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Staattisen sisällön käyttöönotto
- [Konttisovellus – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API:n käyttöönotto

#### Ulkoiset esimerkit – tietokantaintegraatio (Luvut 3–4)  
- [Tietokantasovellus – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Tietokantayhteyksien mallit
- [Funktiot + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Palvelimeton tietotyönkulku

#### Ulkoiset esimerkit – edistyneet mallit (Luvut 4–8)
- [Java-mikropalvelut](https://github.com/Azure-Samples/java-microservices-aca-lab) - Usean palvelun arkkitehtuurit
- [Container Apps -työt](https://github.com/Azure-Samples/container-apps-jobs) - Taustakäsittely  
- [Yritystason ML-putki](https://github.com/Azure/mlops-v2) - MLOps-viitemallit; ei suoraan käyttöön otettava AZD-malli

### Ulkoiset mallikokoelmat
- [**Virallinen AZD-malligalleria**](https://azure.github.io/awesome-azd/) - Kuratoitu kokoelma virallisia ja yhteisön malleja
- [**Azure Developer CLI -mallit**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learnin mallidokumentaatio
- [**Esimerkkihakemisto**](examples/README.md) - Paikallisia oppimisesimerkkejä yksityiskohtaisine selityksineen

---

## 📚 Oppimisresurssit ja lähteet

### Pikaoppaat
- [**Komentojen pikaopas**](resources/cheat-sheet.md) - Olennaiset azd-komennot luvuittain järjestettyinä
- [**Sanasto**](resources/glossary.md) - Azure- ja azd-termit  
- [**Usein kysytyt kysymykset**](resources/faq.md) - Yleiset kysymykset oppimisluvuittain järjestettyinä
- [**Opinto-opas**](resources/study-guide.md) - Kattavat harjoitustehtävät

### Käytännön työpajat
- [**Tekoälytyöpajan laboratorio**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tee tekoälyratkaisuistasi AZD:llä käyttöönotettavia (2–3 tuntia)
- [**Vuorovaikutteinen työpaja**](workshop/README.md) - Kahdeksan ohjattua moduuliharjoitusta MkDocsin ja GitHub Codespacesin avulla
  - Etenee näin: Johdanto → Valinta → Validointi → Purkaminen → Määritys → Mukauttaminen → Purkaminen → Yhteenveto

### Ulkoiset oppimisresurssit
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-hinnoittelulaskuri](https://azure.microsoft.com/pricing/calculator/)
- [Azure-palvelun tila](https://status.azure.com/)

### Tekoälyagenttien taidot editoriasi varten
- [**Microsoft Azure -taidot skills.sh-sivustolla**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 avointa agenttitaitoa Azure AI:lle, Foundrylle, käyttöönottoon, diagnostiikkaan, kustannusten optimointiin ja muuhun. Asenna ne GitHub Copilotiin, Cursoriin, Claude Codeen tai mihin tahansa tuettuun agenttiin:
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
<summary><strong>❌ ”azd up” epäonnistuu kesken</strong></summary>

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
<summary><strong>❌ ”Resource already exists” tai nimiristiriitoja</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Mallin käyttöönotto kestää liian kauan</strong></summary>

**Tavanomaiset odotusajat:**
- Yksinkertainen verkkosovellus: 5–10 minuuttia
- Sovellus, jossa on tietokanta: 10–15 minuuttia
- Tekoälysovellukset: 15–25 minuuttia (OpenAI-resurssien käyttöönotto on hidasta)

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
- **Tekoälyyn liittyvät ongelmat:** [Tekoälyn vianmääritys](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Virheenkorjausopas:** [Vaiheittainen virheenkorjaus](docs/chapter-07-troubleshooting/debugging.md)
- **Pyydä apua:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kurssin suorittaminen ja sertifiointi

### Edistymisen seuranta
Seuraa oppimisesi edistymistä jokaisessa luvussa:

- [ ] **Luku 1**: Perusteet ja pika-aloitus ✅
- [ ] **Luku 2**: Tekoälylähtöinen kehitys ✅  
- [ ] **Luku 3**: Määritys ja todennus ✅
- [ ] **Luku 4**: Infrastruktuuri koodina ja käyttöönotto ✅
- [ ] **Luku 5**: Usean agentin tekoälyratkaisut ✅
- [ ] **Luku 6**: Käyttöönottoa edeltävä validointi ja suunnittelu ✅
- [ ] **Luku 7**: Vianmääritys ja virheenkorjaus ✅
- [ ] **Luku 8**: Tuotanto- ja yritystason mallit ✅

### Oppimisen varmistaminen
Varmista osaamisesi kunkin luvun suorittamisen jälkeen seuraavasti:
1. **Käytännön harjoitus**: Suorita luvun käytännön käyttöönottotehtävä
2. **Osaamisen tarkistus**: Kertaa lukua koskeva usein kysyttyjen kysymysten osio
3. **Yhteisökeskustelu**: Jaa kokemuksesi Azure Discordissa
4. **Seuraava luku**: Siirry seuraavalle vaikeustasolle

### Kurssin suorittamisen hyödyt
Kun olet suorittanut kaikki luvut, sinulla on:
- **Tuotantokokemusta**: Käyttöönotettuja todellisia tekoälysovelluksia Azuressa
- **Ammatillista osaamista**: Yrityskäyttöön valmiita käyttöönottovalmiuksia  
- **Yhteisön tunnustus**: Aktiivinen jäsenyys Azuren kehittäjäyhteisössä
- **Uramahdollisuuksien edistäminen**: Kysytyt AZD- ja tekoälyn käyttöönottotaidot

---

## 🤝 Yhteisö ja tuki

### Apua ja tukea
- **Tekniset ongelmat**: [Ilmoita virheistä ja pyydä ominaisuuksia](https://github.com/microsoft/azd-for-beginners/issues)
- **Oppimiseen liittyvät kysymykset**: [Microsoft Azure Discord -yhteisö](https://discord.gg/microsoft-azure) ja [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Tekoälyyn liittyvä apu**: Liity palvelimelle [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentaatio**: [Virallinen Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord -yhteisön keskusteluaiheita

**Yhteisön keskusteluaiheita:**
- Usean palvelun käyttöönotot, tunnistetietojen hallinta ja tuotantovalmius
- Tekoälykohtaiset mallit, vianmääritysoppaat ja parhaat käytännöt

**Liity yhteisöömme, niin voit:**
- Jakaa AZD- ja tekoälykokemuksiasi ja saada apua
- Saada varhaisen pääsyn uusien tekoälymallien esiversioihin
- Edistää tekoälyn käyttöönoton parhaita käytäntöjä
- Vaikuttaa tekoälyn ja AZD:n tulevien ominaisuuksien kehittämiseen

### Kurssille osallistuminen
Otamme mielellämme vastaan osallistumisia! Lue [Osallistumisoppaamme](CONTRIBUTING.md) lisätietoja seuraavista aiheista:
- **Sisällön parantaminen**: Paranna olemassa olevia lukuja ja esimerkkejä
- **Uudet esimerkit**: Lisää tosielämän käyttötapauksia ja malleja  
- **Kääntäminen**: Auta ylläpitämään monikielistä tukea
- **Virheraportit**: Paranna tarkkuutta ja selkeyttä
- **Yhteisön säännöt**: Noudata yhteisömme osallistavia ohjeita

---

## 📄 Kurssin tiedot

### Käyttöoikeus
Tämä projekti on lisensoitu MIT-lisenssillä. Katso lisätietoja tiedostosta [LICENSE](../../LICENSE) .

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
[![Edge-tekoäly aloittelijoille](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP aloittelijoille](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoälyagentit aloittelijoille](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivisen tekoälyn sarja
[![Generatiivinen tekoäly aloittelijoille](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Keskeiset oppimiskokonaisuudet
[![Koneoppiminen aloittelijoille](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datatiede aloittelijoille](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoäly aloittelijoille](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kyberturvallisuus aloittelijoille](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Verkkokehitys aloittelijoille](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Esineiden internet aloittelijoille](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-kehitys aloittelijoille](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sarja
[![Copilot tekoälyavusteiseen pariohjelmointiin](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-seikkailu](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurssin navigointi

**🚀 Valmis aloittamaan oppimisen?**

**Aloittelijat**: Aloita kurssilla [Luku 1: Perusteet ja pika-aloitus](#-chapter-1-foundation--quick-start)  
**Tekoälykehittäjät**: Siirry suoraan kurssille [Luku 2: Tekoälylähtöinen kehitys](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Kokeneet kehittäjät**: Aloita kurssilla [Luku 3: Määritys ja todennus](#️-chapter-3-configuration--authentication)

**Seuraavat vaiheet**: [Aloita luku 1 – AZD:n perusteet](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->