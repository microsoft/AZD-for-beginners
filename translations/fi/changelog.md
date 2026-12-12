# Muutosloki – AZD For Beginners

## Johdanto

Tässä muutoslokissa dokumentoidaan AZD For Beginners -tietovaraston kaikki merkittävät muutokset, päivitykset ja parannukset. Noudatamme semanttisen versioinnin periaatteita ja ylläpidämme tätä lokia, jotta käyttäjät ymmärtävät, mitä versioiden välillä on muuttunut.

## Oppimistavoitteet

Tämän muutoslokin avulla voit:
- pysyä ajan tasalla uusista ominaisuuksista ja lisätystä sisällöstä
- ymmärtää olemassa olevaan dokumentaatioon tehdyt parannukset
- seurata virheenkorjauksia ja täsmennyksiä tietojen oikeellisuuden varmistamiseksi
- seurata oppimateriaalien kehittymistä ajan mittaan

## Oppimistulokset

Muutoslokimerkintöjen lukemisen jälkeen osaat:
- tunnistaa oppimiseen saatavilla olevan uuden sisällön ja uudet resurssit
- ymmärtää, mitä osioita on päivitetty tai parannettu
- suunnitella oppimispolkusi ajantasaisimpien materiaalien perusteella
- antaa palautetta ja ehdotuksia tulevia parannuksia varten

## Versiohistoria

### [Unreleased] - 2026-12-10

#### Esimerkkien modernisointi ja varmennus
- Kirjattiin azd:n **1.40.2**, nykyiset paikallisten sovellusten riippuvuudet sekä nykyisen ydijulkaisun ja Foundry-paketin vähimmäisversion välinen ero.
- Modernisoitiin neljä paikallista sovellusta ja varmennettiin niiden dokumentoitu Azure-pohjainen toiminta: Flask CRUD, yhdyskäytävä/tuotepyynnöt ja niihin liittyvä telemetria, SQL-pysyvyys oikealla hallitulla identiteetillä sekä salasanaton keskustelusovellus keskusteluhistorialla.
- Korjattiin vähittäiskaupan mallin/version/SKU-oletusarvot ja lisättiin synteettinen Entra-pohjainen päättelytarkistin, jossa on valmistuneen vastauksen, täsmällisen vastauksen, upotusmuodon, uudelleenohjausten ja yksityisten virheiden suojaukset. Yksitoista vähittäiskaupan regressiotestiä suoritetaan ilman Azure-tunnistetietoja dokumentaation CI:ssä.
- Koottiin täydellinen Bookworm-kehityssäilön ominaisuuskuva ja korjattiin Docker-ominaisuuteen, valinnaisen Node-paketin asennukseen ja Azure CLI:n paketointiin liittyvät ongelmat.
- Kiinnitettiin kymmenen ulkoisen tietovaraston versiot ja dokumentoitiin kaikkien 20 komponentin tulokset: neljä kuvaa, kaksi C# API-käännöstä ja viisi Java-moduulin koonti/testitarkistusta valmis; yhdeksän yksikköä on edelleen estynyt.

#### Dokumentaatio ja oppimispolku
- Linkitettiin [esimerkin varmennustietue](examples/VALIDATION.md) kurssin ja lukujen aloitussivuilta, pitäen aiemmat lukujen katselmoinnit erillään äskettäin suoritetuista esimerkkitarkistuksista.
- Päivitettiin [opas](resources/study-guide.md) ja aloittelijoiden pikaoppaat käyttämään ylläpidettyä Flask-esimerkkiä arkistoitujen todo-mallipohjien sijaan.
- Eroteltiin suoritettavat paikalliset sovellukset, vähittäiskaupan paikkamerkit, ulkoisten lähdekoodien koonnit, mallien päättely ja tuotantovalmiuteen liittyvä työ.
- Dokumentoitiin viisi erillistä ulkoista käyttöönottosuunnitelmaa, vain synteettiset syötteet, salasanaton todennus ja nimenomainen vastuu siivouksesta.

#### Rajoitukset ja tietosuoja
- Vähittäiskaupan täydellinen monialueellinen käyttöönotto on edelleen estynyt palvelukapasiteetin ja palvelun puoleisen käyttöönottoa koskevan rajoituksen vuoksi. Onnistunut varaston/upotuspäättely ei todista koko vähittäiskaupan sovellusta toimivaksi.
- Kehityssäilön oletusarvoinen post-create-vaihe törmäsi julkisen PyPI:n TLS-virheisiin; nimenomainen, varmenteen varmennusta käyttävä peilipolku onnistui. Etuoikeutettua Docker-in-Docker-ajonaikaista ympäristöä ja Codespacesin vuorovaikutteista käynnistystä ei testattu.
- Ulkoisten koontien tarkistuksissa käytettiin puhdasta julkista lähdekoodia, ja vaihtoehtoiset julkiset pakettien siirtotavat merkittiin nimenomaisesti; ulkoisia pilvikäyttöönottoja, yksityisiä tietoja, tallennettuja API-avaimia tai salasanoja ei käytetty.
- Julkisista tietueista on jätetty pois yksityiset tili- ja/resurssitunnisteet, päätepisteiden arvot, ympäristötulosteet, tunnukset, mallien tulosteet ja vektorit. Arkistoidut viitteet ja vanhemmat muutoslokimerkinnät ovat historiallisia, eivät nykyisiä käyttöönottoa koskevia suosituksia.
- Erikseen hyväksytty vähittäiskaupan resurssien siivous on valmis, ja resurssiryhmän puuttuminen on nimenomaisesti varmennettu. Erillinen chatin Foundry-ryhmä on yhä olemassa ja säilytetty; alkuperäiset väliaikaiset ryhmät ja käyttämätön vararyhmä puuttuvat. Poistopyyntöä ei lähetetty uudelleen, eikä muita asiaankuulumattomia resursseja poistettu tai pehmeästi poistettuja resursseja tyhjennetty.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry -laajennus 1.0 on nyt yleisesti saatavilla

Paketin `microsoft.foundry` 1.0 versio on **julkaistu ja yleisesti saatavilla**, kuten ilmoitettiin [5. marraskuuta 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurssilla opetetaan nyt julkaistua GA-työnkulkua, ei tulevaa julkaisua. Aloita AZD-versiolla **1.37.0 tai uudemmalla** ja `azd ext install microsoft.foundry`.

#### Saatavilla tässä kurssipäivityksessä
- Englanninkielisessä ohjeistuksessa GA-paketti on oletusarvoinen asennustapa, ja siinä selitetään sen seitsemän itsenäisesti versioitavaa ydilaajennusta.
- A [isännöidyn agentin opastus](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käsittelee alkuperäistä Python Agent Framework Responses API -esimerkkiä, nykyistä uv:tä, Python 3.13+:aa, uuden/tai olemassa olevan projektin valintaa, mallin uudelleenkäyttöä ja `azure.yaml`.
- Paikallisesta pilveen etenevä työnkulku kattaa Agent Inspectorilla testaamisen, Azure-pohjaisten mallikutsujen kustannukset, etäkoodin koonnit, käyttöönotetun sovelluksen kutsumisen, pilven jäljitystiedot, käyttöönoton esikatselun, lokit ja diagnostiikan.
- Erillisissä arviointiohjeissa käsitellään tietojoukkojen luomista ja tarkistamista/arviointiperusteita, nimetyn arvioinnin määrittämistä, resurssien rekisteröintiä ja tulosten tarkastelua. Vanhemmat arvioinnin/optimointiohjeet ovat edelleen siirtymähistoriaa, eivät nykyisen julkaisun perustaso.
- Foundry CI/CD-ohjeet kattavat suorittimen laajennuksen asennuksen, todennetun käyttöönoton, arviointiresurssien/käyttöoikeudet ja nimenomaisen laatukynnyksen.
- Siivousohjeissa erotellaan uudet ja uudelleenkäytetyt Foundry-projektit. Työpaja linkittää erilliseen GA-harjoitukseen korvaamatta esimerkkikohtaisia testejään.
- Kurssin navigointi, oppimistavoitteet, asennuksen ennakkovaatimukset, lunttilappu, usein kysytyt kysymykset ja opas vastaavat GA-työnkulkua. Luotuja käännöksiä ei muokata käsin.

#### Katselmoinnin laajuus
- Perustuu GA-ilmoitukseen, linkitettyihin Microsoft Learn -ohjeisiin ja alkuperäisen esimerkin määrityksiin. Azure-resursseja ei otettu käyttöön, sovelluksia ei käyttöönotettu, malleja ei kutsuttu eikä arviointeja suoritettu.
- Paketin GA-julkaisu ei tarkoita, että kaikki valinnaiset ominaisuudet, erilliset laajennukset tai SDK:t olisivat GA-tilassa, eikä se todista esimerkkejä tuotantokelpoisiksi.

### [v3.24.0]- 2026-11-04

#### Korjattu
- Korjattiin englanninkielisen kurssin navigointi, siirrettyjen sivujen polut, puuttuvat ankkurit ja vanhentuneet ulkoiset viittaukset, mukaan lukien luvun 2 linkki tuotannon tekoälyoppaaseen.
- Tarkistettiin nykyiset ohjeet julkaistuja AZD 1.37.2-, agents 1.0.0-beta.23- ja evaluations 1.0.0-beta.2-versioita vasten. Dokumentoitiin erillinen `azd ai eval` työnkulun ja optimointimäärityksen siirtymä.
- Korjattiin CLI:n tukemattomat liput, todennuksen rajat, ympäristömuuttujien tekstimuotoisia/salaisuuksia koskevat ohjeet, infrastruktuuripäivitykset, mallimääritykset ja tuhoavat palautusesimerkit.
- Työpaja päivitettiin vastaamaan nykyistä AI Agents -esimerkkiä, mukaan lukien todelliset koukut, määrityksen syötteet, arviointitestit, red teaming -aloituskohdat ja havainnoitavuus.
- Korjattiin esimerkkien toteutusta koskevat väitteet ja niihin liittyvät sovelluksen/infrastruktuurin/määritysongelmat. Vähittäiskaupan arkkitehtuurimateriaali erotetaan nimenomaisesti täydellisestä toimivasta sovelluksesta.
- Palautettiin CodeQL:n kielimatriisi, valittiin kehityssäilölle tuettu Node.js 24 ja varmistettiin, että asennuksen tarkistimet ilmoittavat epäonnistuneista versiokomennoista.

#### Lisättiin
- vain englanninkielinen, offline-tilassa toimiva linkkien/ankkurien tarkistin, regressiotestit ja dokumentaation työnkulku, joka kokoaa myös työpajan tiukassa tilassa. Luodut käännökset ja käännetyt kuvat jätetään pois.

#### Validoinnin laajuus
- Lähdekoodin, syntaksin, määritysten, paikallisen toiminnan ja verkkolinkkien tarkistukset eivät osoita, että Azure-käyttöönotto onnistuisi käytännössä, eikä niillä varmisteta kiintiöitä, RBAC-oikeuksia, alueellista mallien saatavuutta, laskutusta, tietoturvavaatimusten noudattamista tai tuotantovalmiutta.
- Alla olevat vanhemmat merkinnät ovat historiallisia tietoja, eivät nykyisiä komento- tai julkaisuohjeita.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 -päivitys: versiotietojen päivitys
**Tässä versiossa kurssi tarkistetaan uudelleen suhteessa `azd` `1.27.1` (heinäkuun 2026 uusimpaan vakaaseen julkaisuun) ja nykyiseen esikatseluvaiheen AI-agenttilaajennukseen `azure.ai.agents` `1.0.0-beta.5`, ja jokainen ”validated against” -banneri päivitetään 1.26.0-, 1.27.0- ja 1.27.1-julkaisujen jälkeen.**

#### Muutettu
- **✅ Validoinnin perustaso päivitettiin** ajankohdasta `azd 1.25.6` (kesäkuu 2026) ajankohtaan `azd 1.27.1` (heinäkuu 2026) juuren README-tiedostossa, kaikkien lukujen README-tiedostoissa, luvun 1 kehityssäilöoppitunnissa (mukaan lukien kiinnitettyjen versioiden esimerkit), luvun 4 mukautettujen mallipohjien oppitunnissa, luvun 5 moniagenttioppitunnissa ja työpajan dokumentaatiossa
- **🤖 Luvun 2 perustaso päivitettiin** ajankohdasta `azd 1.23.12` (maaliskuu 2026) ajankohtaan `azd 1.27.1` kaikkialla `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, ja `microsoft-foundry-integration.md`validointihuomautusten päivämäärät päivitettiin muotoon 2026-07-13
- **🧩 AI-agenttilaajennus päivitettiin** versiosta `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` nykyiseen `1.0.0-beta.5` julkaisuun luvun 2 README-tiedostossa ja `agents.md`
- **🧪 Työpajan validointiesimerkin** (`azd version` tuloste) päivitettiin versioon `1.27.1`

#### Huomautuksia olennaisista azd-julkaisuista (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions -tuki Flex Consumptionissa, `azd config sub-filter` tilaajakohtaiset suodattimet, itsenäiset laajennuspaketit (`azd x pack --bundle`)ja `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry -projektien ja/agenttien mallintaminen suoraan `azure.yaml` (ilman Bicepiä/ilman Terraformia alustettaessa), App Servicen konttikäyttöönoton tuki (`host: appservice` + `language: docker`), suora `-s/--source` komentoja varten `azd extension` ja `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` lippu varten `azd extension install`, vanhentuneet mallit jätetään luettelosta pois/kiintiökehotteista oletusarvoisesti, sekä useita virheenkorjauksia

#### Päivitetyt tiedostot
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

#### Aloittelijoiden tietoaukkojen täydentäminen #2: Mallipohjien luonti, kehityssäilöt, Pulumi, Azure DevOps, palvelun pään objektit ja muuta
**Tämä versio täyttää azd-coverage-analyysissä havaitut jäljellä olevat keskitason tietoaukot: omien mallipohjien luominen ja julkaiseminen, toistettavat kehityssäilö- ja/Codespaces-ympäristöt, Pulumi-infrastruktuurin tarjoaja, Azure DevOpsin CI-/CD-opastus, palvelun pään objektin todennus, isäntävaihtoehtojen valintaohjeet (AKS:ää ja/Spring Appsia koskevat), `azd restore`/`azd package` selitykset, koukkujen virheenkäsittely ja tiimien/jaettujen ympäristöjen käytännöt.**

#### Lisätty
- **🧱 Uusi luvun 4 oppitunti** `docs/chapter-04-infrastructure/custom-templates.md` — oman azd-mallipohjan luominen: pakollinen rakenne (`azure.yaml`, `infra/`, `src/`), `metadata.template` kenttä, infrastruktuurin parametrien määrittäminen `uniqueString()` resurssitunnisteella ja `azd-env-name` tunnisteella, paikallinen testaus komennolla `azd init --template <local-path>`, julkaiseminen GitHubiin ja ehdotuksen lähettäminen Awesome AZD -valikoimaan
- **📦 Uusi luvun 1 oppitunti** `docs/chapter-01-foundation/dev-containers.md` — toistettavat azd-ympäristöt kehityssäilöillä ja GitHub Codespacesilla: minimaalinen `.devcontainer/devcontainer.json` virallista `ghcr.io/azure/azure-dev/azd` ominaisuutta käyttäen, kielikohtaiset ominaisuudet, `docker-in-docker` kontti-isännille ja `azd auth login --use-device-code` etäkirjautumiseen
- **🧩 Pulumi azd:n kanssa** -osio kohdassa `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi-kansiorakenne, azd-ympäristöihin yhdistetyt pinot ja pakolliset tulosteet/tunnisteiden määritys ja identtinen `azd up` / `azd down` työnkulku
- **🎯 Isäntävaihtoehtojen valintaohjeet** kohdassa `docs/chapter-04-infrastructure/provisioning.md` — aloittelijaystävällinen vertailu seuraavista: `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ja `springapp`, sekä ohjeita siitä, milloin kannattaa valita AKS tai Azure Spring Apps
- **🛠️ Azure DevOpsin CI-/CD-opastus** kohdassa `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, työkuorman identiteettien federaatiota käyttävä palveluyhteys ((OIDC)), luotu `azure-dev.yml`ja muuttujaryhmän määritys
- **🔑 Palvelun pään objektit (– malli 4)** lisättiin kohtaan `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, vuorovaikutuksettomat `azd auth login` asiakassalaisetta tai federoitua/OIDC-tunnistetietoa käyttävät kirjautumiset, niiden käyttötilanteet ja tunnistetietojen turvallinen tallennus
- **🪝 Koukkujen virheenkäsittely** alaosio kohdassa `docs/chapter-04-infrastructure/deployment-guide.md` — poistumiskoodit ja `set -e`, `continueOnError`, koukkujen erillistestaus komennolla `azd hooks run`, käyttöjärjestelmäkohtaiset komentotulkit ja `--debug`
- **👥 Tiimien / jaetut ympäristöt** -osio kohdassa `docs/chapter-03-configuration/configuration.md` — mitä tallennetaan kohteeseen `.azure/`, mitä gitignore-tiedostoon merkitään, kehittäjäkohtaiset ympäristöt, `azd env list`/`select`, ja ympäristöarvojen antaminen CI-/CD:ssä
- **🧰 `azd restore` ja laajennetut `azd package`** selitykset tiedostossa `resources/cheat-sheet.md` — riippuvuuksien palauttaminen ja käyttöönotettavan artefaktin rakentaminen ilman käyttöönottoa

#### Muutettu
- **🧭 Luvun 4 oppituntitaulukko** päivitetty sisältämään uuden oppitunnin ”Oman mallin luominen” (Oppitunti 3)
- **🧭 Luvun 1 oppituntitaulukko** päivitetty sisältämään uuden oppitunnin ”Dev Containers ja Codespaces” (Oppitunti 5); navigoinnin alatunnisteet on linkitetty oppituntien `bring-your-own-app.md` ja `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Aukkojen paikkaaminen aloittelijoille: käytännön monen agentin oppitunti, ”Tuo oma sovelluksesi”, Terraform ja CI/CD-opastus
**Tämä versio paikkaa aloittelijoille tarkoitetun kattavan oppaan suurimmat puutteet lisäämällä kaksi uutta käytännön oppituntia (käyttöönotettavan monen agentin opastuksen ja azd:n lisäämisen olemassa olevaan sovellukseen), aloittelijoille sopivan koukut-esittelyn, Terraform ja azd -osion, vaiheittaisen GitHub Actions -putken opastuksen, uuden esikatselulaajennuksen selityksen sekä selkeän käyttöönoton tarkistuslistan.**

#### Lisätty
- **🤝 Uusi luvun 5 oppitunti** `docs/chapter-05-multi-agent/multi-agent-basics.md` — täysin käytännönläheinen ja käyttöönotettava kahden agentin opastus (orkestroija + asiantuntijat) oikeaa mallia käyttäen (`contoso-creative-writer`), jossa käsitellään, milloin monen agentin ratkaisua kannattaa käyttää, `azd up` työnkulku, käyttöönotettujen resurssien ymmärtäminen, agenttien välinen jäljitys, mukauttaminen ja siivous
- **📦 Uusi luvun 1 oppitunti** `docs/chapter-01-foundation/bring-your-own-app.md` — miten azd lisätään olemassa olevaan projektiin käyttämällä vaihtoehtoa `azd init` (”käytä nykyisen hakemiston koodia”)ymmärtäminen `azure.yaml` ja `infra/`, `azd infra generate`, isännän tunnistus sekä käyttöönotto komennolla `azd up`
- **🌐 Terraform ja azd** osio lisätty tiedostoon `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` määritykset, `.tf` kansiorakenne, pakolliset `AZURE_*` tulosteet ja `azd-env-name` tunnisteiden lisääminen sekä samanlainen `azd up` / `azd down` työnkulku (paikkaa aukon, jossa Terraform-tuen väitettiin olevan olemassa mutta esiteltiin vain Bicep)
- **⚙️ GitHub Actionsin vaiheittainen opastus** osiossa `docs/chapter-08-production/production-ai-practices.md` — GitHub-reposta automatisoituihin käyttöönottoihin: `azd pipeline config`, OIDC:n yhdistetyt tunnistetiedot (ei tallennettuja salaisuuksia), luotu `azure-dev.yml`sekä salaisuuksia ja muuttujia koskevat ohjeet
- **🪝 Aloittelijoille tarkoitettu ”Tutustutko koukkuihin?” -esittely** osiossa `docs/chapter-04-infrastructure/deployment-guide.md` — mikä koukku on, koukkuvaiheiden taulukko, yksinkertainen ensimmäinen koukku ja koukkujen manuaalinen suorittaminen komennolla `azd hooks run`
- **✅ "Tarkista käyttöönotto” -tarkistuslista** lisätty vaiheen 5 osioon `docs/chapter-01-foundation/first-project.md` — savutesti, terveystarkistuspisteen tarkistus ja selkeät onnistumiskriteerit
- **🧩 Uusien esikatselulaajennusten selitys** `azure.ai.skills` ja `azure.ai.connections` (mitä ne ovat ja milloin niitä kannattaa käyttää) osiossa `docs/chapter-08-production/production-ai-practices.md`

#### Muutettu
- **🧭 Luvun 5 oppituntitaulukko** korjattu: `multi-agent-basics.md` on nyt oppitunti 1 (ainoa täysin käytännönläheinen oppitunti), ja rehellisesti on merkitty, että oppitunti 2 on luvussa 6 ja Retail-skenaario on arkkitehtuurin suunnitelma, ei yhdellä komennolla käyttöönotettava malli
- **🧭 Luvun 1 oppituntitaulukko** sisältää nyt uuden ”Tuo oma sovelluksesi” -oppitunnin (Oppitunti 4)
- **🔗 Navigoinnin alatunnisteet** päivitetty: `first-project.md` linkittää nyt eteenpäin kohtaan `bring-your-own-app.md`

#### Korjattu
- **🧱 Terraformia koskeva ”luvattu mutta puuttuva” aukko on paikattu** — kurssilla viitattiin aiemmin Terraform-tukeen esittelemättä sitä
- **🔀 Luvun 5 harhaanjohtavat ristilinkit on korjattu** ne antoivat ymmärtää, että käytössä oli täysi monen agentin toteutus, vaikka kyseessä oli vain arkkitehtuurin suunnitelma

#### Päivitetyt tiedostot
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(uusi)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(uusi)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 -päivitys, agentin koko elinkaaren komennot ja Aspire-brändiuudistus
**Tässä versiossa kurssin vastaavuus tarkistetaan uudelleen versiota vasten `azd` `1.25.6` (kesäkuu 2026) sekä `azure.ai.agents` `0.1.40-preview` laajennusta, ja tekoälyohjeet kattavat nyt koko agentin elinkaaren pelkän ”agentin rungon luomisen” sijaan (testaus → arviointi → optimointi → tarkastus → poisto), esitellään uusi `azure.ai.skills` ja `azure.ai.connections` esikatselulaajennukset ja mainitaan tuotenimen muutos ”.NET Aspire” → ”Aspire”.**

#### Lisätty
- **🔁 Agentin koko elinkaaren kattava ohjeistus** aloittelijoille ja tekoälyinsinööreille dokumentaatiossa:
  - `docs/chapter-01-foundation/azd-basics.md` — elinkaaritaulukko (rungon luominen → testaus → mittaus → parantaminen → tarkastus → siivous) lisätty Laajennukset ja tekoälykomennot -osioon
  - `docs/chapter-08-production/production-ai-practices.md` — uusi ”Agentin elinkaaren hallinta” -osio, jossa käsitellään `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ja `delete --force`
  - `resources/cheat-sheet.md` — tekoälyagentin komentoja täydennetty kohdilla `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ja `delete --force`
- **🧩 Uudet esikatselulaajennukset** dokumentoitu: `azure.ai.skills` (uudelleenkäytettävät agenttitaidot) ja `azure.ai.connections` (Foundry-yhteydet) lisätty laajennustaulukkoon ja lunttilappuun
- **⏱️ Vastausajan ohjeistus** — `azd ai agent invoke` esimerkeissä mainitaan nyt, että tulosteessa näkyvät kokonaisviive ja aika ensimmäiseen tavuun
- **📌 Versiobanneri** juuren README-tiedostossa ohjaa oppijat kohtaan `azd version` ja `azd upgrade`

#### Muutettu
- **✅ Validoinnin perustaso päivitetty** ajankohdasta `azd 1.23.12` (maaliskuu 2026) ajankohtaan `azd 1.25.6` (kesäkuu 2026) kaikkien lukujen README-tiedostoissa ja työpajan dokumentaatiossa
- **🤖 Luvun 2 laajennushuomautus** päivitetty ajankohdasta `azure.ai.agents` `0.1.18-preview` ajankohtaan `0.1.40-preview`
- **🧪 Työpajan validointiesimerkin** (`azd version` tuloste) päivitetty vastaamaan `1.25.6`
- **🧭 README-tiedoston ”Mitä uutta azd:ssä tänään?” -osiota"** päivitetty nostamaan esiin agentin koko elinkaaren alusta loppuun, uudet tekoälylaajennukset ja viimeaikaiset käytettävyyttä parantavat korjaukset (`azd init` idempotenssi, `azd auth login` vanhentuneiden tunnisteiden tyhjennys, `azd tool` ensimmäisen käynnistyksen kehote)
- **📖 Luvun 2 agents.md-tiedosto (Vaihtoehto 4)** ohjaa nyt oppijat käyttöönoton jälkeisiin elinkaarikomentoihin eikä pysähdy kohtaan `azd up`

#### Korjattu
- **🏷️ Tuotenimitys** — lisätty huomautus Aspire-brändiuudistuksesta (”.NET Aspire” on nyt yksinkertaisesti ”Aspire”); azd:n Aspire-tuki ei ole muuttunut
- **🔎 Julkaisun reaaliaikainen validointi** vahvistettu Azure Developer CLI:n julkaisutietosyötteestä: vakaa CLI-versio `1.25.6` (2026-06-12) ja `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Päivitetyt tiedostot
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

#### Aloittelijoiden perehdytyksen selkeytys, asennuksen validointi ja AZD-komentojen viimeistely
**Tässä versiossa jatketaan AZD 1.23:n validointikierrosta aloittelijoille suunnatulla dokumentaation päivityksellä: AZD:n ensisijainen todennusohje selkeytetään, paikallisen asennuksen validointiskriptit lisätään, tärkeät komennot tarkistetaan käytössä olevan AZD CLI:n avulla ja viimeiset vanhentuneet englanninkielisen lähteen komentoviittaukset poistetaan muualta kuin muutoslokista.**

#### Lisätty
- **🧪 Aloittelijoiden asennuksen validointiskriptit** komentojen `validate-setup.ps1` ja `validate-setup.sh` avulla oppijat voivat varmistaa tarvittavien työkalujen olemassaolon ennen luvun 1 aloittamista
- **✅ Asennuksen validointivaiheet heti alussa** juuren README-tiedostoon ja luvun 1 README-tiedostoon, jotta puuttuvat edellytykset havaitaan ennen `azd up`

#### Muutettu
- **🔐 Aloittelijoiden todennusohjeet** ohjaavat nyt johdonmukaisesti käyttämään `azd auth login` AZD-työnkuluissa ensisijaisena tapana, ja `az login` mainitaan valinnaisena, ellei Azure CLI -komentoja suoriteta suoraan
- **📚 Luvun 1 perehdytyspolku** ohjaa nyt tarkistamaan paikallisen asennuksen ennen asennus-, todennus- ja ensimmäisen käyttöönoton vaiheita
- **🛠️ Validaattorin viestit** erottelevat nyt selkeästi AZD:tä käyttävien aloittelijoiden polun pakolliset vaatimukset valinnaisista Azure CLI:tä koskevista varoituksista
- **📖 Määritys-, vianmääritys- ja esimerkkidokumentaatio** erottelee nyt AZD:n pakollisen todennuksen Azure CLI:n valinnaisesta kirjautumisesta silloin, kun aiemmin molemmat esitettiin ilman asiayhteyttä

#### Korjattu
- **📋 Jäljellä olevat englanninkielisen lähteen komentoviittaukset** päivitetty vastaamaan nykyisiä AZD-muotoja, mukaan lukien `azd config show` lunttilapussa ja `azd monitor --overview` kun ohjeena oli Azure-portaalin yleiskatsauksen tarkastelu
- **🧭 Luvun 1 aloittelijoille suunnattuja väitteitä** lievennetty, jotta ei anneta liian varmaa lupausta virheettömyydestä tai palautustoiminnosta kaikissa malleissa ja Azure-resursseissa
- **🔎 CLI:n reaaliaikainen validointi** vahvisti nykyisen tuen seuraaville: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, ja `azd down --force --purge`

#### Päivitetyt tiedostot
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

#### AZD 1.23.12:n validointi, työpajaympäristöjen laajennus ja tekoälymallien päivitys
**Tässä versiossa dokumentaation toimivuus tarkistetaan versiota vasten `azd` `1.23.12`, vanhentuneet AZD-komentoesimerkit päivitetään, tekoälymallien ohjeet saatetaan ajan tasalle vastaamaan nykyisiä oletusarvoja ja työpajan ohjeita laajennetaan GitHub Codespacesin lisäksi kehityssäilöihin ja paikallisiin klooneihin.**

#### Lisätty
- **✅ Validointihuomautukset keskeisiin lukuihin ja työpajan dokumentaatioon** jotta uudemman tai vanhemman CLI-version käyttäjät tietävät, mitä AZD:n versiota on testattu
- **⏱️ Käyttöönoton aikakatkaisua koskevat ohjeet** pitkäkestoisille tekoälysovellusten käyttöönotoille, joissa käytetään komentoa `azd deploy --timeout 1800`
- **🔎 Laajennusten tarkastusvaiheet** komennolla `azd extension show azure.ai.agents` tekoälyn työnkulkudokumentaatiossa
- **🌐 Laajemmat työpajaympäristöjen ohjeet** GitHub Codespacesista, kehityssäilöistä ja paikallisista klooneista sekä MkDocsista

#### Muutettu
- **📚 Lukujen johdantojen README-tiedostot** mainitsevat nyt johdonmukaisesti, että validointi on tehty versiota vasten `azd 1.23.12` perusteiden, määritysten, infrastruktuurin, monen agentin ratkaisujen, käyttöönottoa edeltävien vaiheiden, vianmäärityksen ja tuotanto-osioiden osalta
- **🛠️ AZD-komentoviittaukset** päivitetty vastaamaan nykyisiä muotoja kautta dokumentaation:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` tai `azd env get-value(s)` asiayhteydestä riippuen
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` kun ohjeena oli Application Insightsin yleiskatsauksen tarkastelu
- **🧪 Esimerkkejä esikatselun käyttöönotosta** yksinkertaistettu vastaamaan nykyisiä tuettuja käyttötapoja, kuten `azd provision --preview` ja `azd provision --preview -e production`
- **🧭 Työpajan kulku** päivitetty niin, että oppijat voivat suorittaa harjoitukset Codespacesissa, kehityssäilössä tai paikallisessa kloonissa sen sijaan, että oletetaan käytettävän vain Codespacesia
- **🔐 Todennusohjeissa** suositellaan nyt ensisijaisesti komentoa `azd auth login` AZD-työnkuluissa, ja `az login` esitetään valinnaisena, kun Azure CLI -komentoja suoritetaan suoraan

#### Korjattu
- **🪟 Windowsin asennuskomennot** yhtenäistetty vastaamaan nykyistä `winget` paketin kirjainkokoa asennusoppaassa
- **🐧 Linuxin asennusohjeet** korjattu siten, ettei niissä käytetä jakelukohtaisia, tukemattomia `azd` paketinhallintaohjeita, vaan viitataan tarvittaessa julkaisuosiin
- **📦 Tekoälymalliesimerkit** päivitetty vanhoista oletusarvoista, kuten `gpt-35-turbo` ja `text-embedding-ada-002` nykyisiin esimerkkeihin, kuten `gpt-4.1-mini`, `gpt-4.1`, ja `text-embedding-3-large`
- **📋 Käyttöönotto- ja diagnostiikkaesimerkit** korjattu käyttämään nykyisiä ympäristö- ja tilakomentoja lokeissa, skripteissä ja vianmääritysohjeissa
- **⚙️ GitHub Actions -ohjeistus** päivitetty kohteesta `Azure/setup-azd@v1.0.0` kohteeseen `Azure/setup-azd@v2`
- **🤖 MCP:n/Copilotin suostumusohjeistus** päivitetty kohteesta `azd mcp consent` kohteeseen `azd copilot consent list`

#### Parannettu
- **🧠 tekoälylukua koskeva ohjeistus** selittää nyt paremmin esikatselusta riippuvaista `azd ai` toimintaa, vuokralaiskohtaista kirjautumista, nykyistä laajennusten käyttöä ja päivitettyjä mallien käyttöönottoa koskevia suosituksia
- **🧪 Työpajaohjeet** käyttävät nyt realistisempia versioesimerkkejä ja selkeämpiä ympäristön määritysohjeita käytännön harjoituksiin
- **📈 Tuotanto- ja vianmääritysdokumentaatio** vastaa nyt paremmin nykyisiä valvonta-, varamalli- ja kustannustasoesimerkkejä

#### Päivitetyt tiedostot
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

#### AZD AI CLI -komennot, sisällön validointi ja mallien laajentaminen
**Tässä versiossa lisätään `azd ai`, `azd extension`, ja `azd mcp` komentojen kattavuus kaikissa tekoälyä käsittelevissä luvuissa, korjataan rikkinäiset linkit ja vanhentunut koodi tiedostossa agents.md, päivitetään pikaopas ja uudistetaan Esimerkkimallit-osio vahvistetuilla kuvauksilla ja uusilla Azure AI AZD -malleilla.**

#### Lisätty
- **🤖 AZD AI CLI -komentojen kattavuus** 7 tiedostoon (aiemmin vain luvussa 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Uusi ”Laajennukset ja tekoälykomennot” -osio, jossa esitellään `azd extension`, `azd ai agent init`, ja `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Vaihtoehto 4: `azd ai agent init` vertailutaulukolla (malli- ja manifestipohjainen lähestymistapa)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — ”AZD-laajennukset Foundrylle” ja ”Agenttilähtöinen käyttöönotto” -alaosiot
  - `docs/chapter-05-multi-agent/README.md` — Pika-aloitus näyttää nyt sekä malli- että manifestipohjaiset käyttöönottotavat
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Käyttöönotto-osio sisältää nyt `azd ai agent init` vaihtoehdon
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — ”AZD AI -laajennuskomennot diagnostiikkaan” -alaosio
  - `resources/cheat-sheet.md` — Uusi ”Tekoäly- ja laajennuskomennot” -osio, jossa on `azd extension`, `azd ai agent init`, `azd mcp`, ja `azd infra generate`
- **📦 Uudet AZD AI -esimerkkimallit** kansiossa `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG -keskustelusovellus, jossa on Blazor WebAssembly, Semantic Kernel ja puhekeskustelutuki
  - **azure-search-openai-demo-java** — Java RAG -keskustelusovellus Langchain4J:llä ja ACA:lla/AKS-käyttöönottovaihtoehdot
  - **contoso-creative-writer** — Moniagenttinen luovan kirjoittamisen sovellus, jossa käytetään Azure AI Agent Serviceä, Bing Groundingia ja Promptyä
  - **serverless-chat-langchainjs** — Palvelimeton RAG, jossa käytetään Azure Functionsia, LangChain.js:ää ja Cosmos DB:tä sekä tuetaan Ollama-paikalliskehitystä
  - **chat-with-your-data-solution-accelerator** — Yrityskäyttöön tarkoitettu RAG-kiihdytin, jossa on hallintaportaali, Teams-integraatio ja PostgreSQL/Cosmos DB -vaihtoehdot
  - **azure-ai-travel-agents** — Moniagenttisen MCP-orkestroinnin viitesovellus, jonka palvelimet on toteutettu .NETillä, Pythonilla, Javalla ja TypeScriptillä
  - **azd-ai-starter** — Minimaalinen Azure AI -infrastruktuurin Bicep-aloitusmalli
  - **🔗 Linkki Awesome AZD AI Galleryyn** — Viittaus kohteeseen [awesome-azd AI -galleria](https://azure.github.io/awesome-azd/?tags=ai) (yli 80 mallia)

#### Korjattu
- **🔗 agents.md-tiedoston navigointi**: Edellinen-/ja Seuraava-linkit vastaavat nyt luvun 2 README-oppituntien järjestystä (Microsoft Foundry -integraatio → Agentit → Tekoälymallin käyttöönotto)
- **🔗 agents.md-tiedoston rikkinäiset linkit**: `production-ai-practices.md` korjattu muotoon `../chapter-08-production/production-ai-practices.md` (3 esiintymää)
- **📦 agents.md-tiedoston vanhentunut koodi**: Korvattu `opencensus` seuraavalla: `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md-tiedoston virheellinen API**: Siirretty `max_tokens` kohteesta `create_agent()` kohteeseen `create_run()` muodossa `max_completion_tokens`
- **🔢 agents.md-tiedoston tokenien laskenta**: Karkea `len//4` arvio korvattu seuraavalla: `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Palvelut korjattu muotoon ”Cognitive Search + App Service” → ”Azure AI Search + Azure Container Apps” (oletusarvoinen isäntä vaihtui lokakuussa 2024)
- **contoso-chat**: Kuvaus päivitetty viittaamaan Azure AI Foundryyn ja Promptyyn, jotta se vastaa arkiston varsinaista nimeä ja teknologiapinoa

#### Poistettu
- **ai-document-processing**: Poistettu toimimaton malliviittaus (arkisto ei ole julkisesti saatavilla AZD-mallina)

#### Parannettu
- **📝 agents.md-harjoitukset**: Harjoituksessa 1 näytetään nyt odotettu tuloste ja `azd monitor` vaihe; harjoitus 2 sisältää koko `FunctionTool` rekisteröintikoodin; harjoituksessa 3 epämääräinen ohjeistus on korvattu konkreettisilla `prepdocs.py` komennoilla
- **📚 agents.md-resurssit**: Dokumentaatiolinkit päivitetty nykyisiin Azure AI Agent Service -dokumentteihin ja pika-aloitusohjeeseen
- **📋 agents.md-tiedoston Seuraavat vaiheet -taulukko**: Lisätty AI Workshop Lab -linkki kattamaan koko luku

#### Päivitetyt tiedostot
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Kurssin navigoinnin parannus
**Tässä versiossa parannetaan README.md-tiedoston lukujen navigointia uudistetulla taulukkomuodolla.**

#### Muutettu
- **Kurssikarttataulukko**: Parannettu suorilla oppituntilinkeillä, kestoarvioilla ja vaikeusluokituksilla
- **Kansioiden siivous**: Poistettu tarpeettomat vanhat kansiot (käyttöönotto/, käytön aloittaminen/, käyttöönottoa edeltävät vaiheet/, vianmääritys/)
- **Linkkien validointi**: Kaikki kurssikarttataulukon yli 21 sisäistä linkkiä tarkistettu

### [v3.16.0] - 2026-02-05

#### Tuotenimien päivitykset
**Tässä versiossa tuoteviittaukset päivitetään Microsoftin nykyisen brändäyksen mukaisiksi.**

#### Muutettu
- **Microsoft Foundry → Microsoft Foundry**: Kaikki viittaukset päivitetty muissa kuin käännöstiedostoissa
- **Azure AI Agent Service → Foundry Agents**: Palvelun nimi päivitetty nykyisen brändäyksen mukaiseksi

#### Päivitetyt tiedostot
- `README.md` - Kurssin pääaloitussivu
- `changelog.md` - Versiohistoria
- `course-outline.md` - Kurssin rakenne
- `docs/chapter-02-ai-development/agents.md` - Tekoälyagenttien opas
- `examples/README.md` - Esimerkkien dokumentaatio
- `workshop/README.md` - Työpajan aloitussivu
- `workshop/docs/index.md` - Työpajan hakemisto
- `workshop/docs/instructions/*.md` - Kaikki työpajan ohjetiedostot

---

### [v3.15.0] - 2026-02-05

#### Arkiston merkittävä uudelleenjärjestely: lukujen mukaiset kansioiden nimet
**Tässä versiossa dokumentaatio järjestetään uudelleen erillisiksi lukukansioiksi, jotta navigointi olisi selkeämpää.**

#### Kansioiden uudelleennimeäminen
Vanhat kansiot on korvattu luvunumeron sisältävillä kansioilla:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Lisätty uusi: `docs/chapter-05-multi-agent/`

#### Tiedostojen siirrot
| Tiedosto | Lähteestä | Kohteeseen |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Kaikki käyttöönottoa edeltävät tiedostot | pre-deployment/ | chapter-06-pre-deployment/ |
| Kaikki vianmääritystiedostot | troubleshooting/ | chapter-07-troubleshooting/ |

#### Lisätty
- **📚 Lukujen README-tiedostot**: Luotu README.md kuhunkin lukukansioon. Sisältö:
  - Oppimistavoitteet ja kesto
  - Oppituntitaulukko kuvauksineen
  - Pika-aloituskomennot
  - Navigointi muihin lukuihin

#### Muutettu
- **🔗 Päivitetty kaikki sisäiset linkit**: Yli 78 polkua päivitetty kaikissa dokumentaatiotiedostoissa
- **🗺️ README.md-päätiedosto**: Kurssikartta päivitetty uuden lukurakenteen mukaiseksi
- **📝 esimerkit/README.md**: Lukukansioiden väliset viittaukset päivitetty

#### Poistettu
- Vanha kansiorakenne (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Arkiston uudelleenjärjestely: lukujen navigointi
**Tässä versiossa lisättiin lukujen navigointiin tarkoitetut README-tiedostot (korvattu versiossa v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Uusi tekoälyagenttien opas
**Tässä versiossa lisätään kattava opas tekoälyagenttien käyttöönotosta Azure Developer CLI:n avulla.**

#### Lisätty
- **🤖 docs/microsoft-foundry/agents.md**: Kattava opas, joka käsittelee seuraavia aiheita:
  - Mitä tekoälyagentit ovat ja miten ne eroavat keskusteluboteista
  - Kolme agenttimallia pika-aloitukseen (Foundry Agents, Prompty, RAG)
  - Agenttien arkkitehtuurimallit (yksittäinen agentti, RAG, moniagenttijärjestelmä)
  - Työkalujen määritys ja mukauttaminen
  - Valvonta ja mittareiden seuranta
  - Kustannuksiin liittyvät näkökohdat ja optimointi
  - Yleiset vianmääritystilanteet
  - Kolme käytännön harjoitusta ja onnistumiskriteerit

#### Sisällön rakenne
- **Johdanto**: Agenttien perusteet aloittelijoille
- **Pika-aloitus**: Agenttien käyttöönotto komennolla `azd init --template get-started-with-ai-agents`
- **Arkkitehtuurimallit**: Agenttimallien visuaaliset kaaviot
- **Määritys**: Työkalujen käyttöönotto ja ympäristömuuttujat
- **Valvonta**: Application Insights -integraatio
- **Harjoitukset**: Vaiheittainen käytännön oppiminen (20–45 minuuttia kullekin)

---

### [v3.12.0] - 2026-02-05

#### DevContainer-ympäristön päivitys
**Tässä versiossa kehityssäilön kokoonpano päivitetään moderneilla työkaluilla ja paremmilla oletusasetuksilla AZD-oppimiskokemusta varten.**

#### Muutettu
- **🐳 Perusnäköistiedosto**: Päivitetty kohteesta `python:3.12-bullseye` kohteeseen `python:3.12-bookworm` (uusin Debianin vakaa versio)
- **📛 Säilön nimi**: Nimi vaihdettu selkeyden vuoksi ”Python 3” -nimestä muotoon ”AZD for Beginners”

#### Lisätty
- **🔧 Uudet kehityssäilön ominaisuudet**:
  - `azure-cli` Bicep-tuki käytössä
  - `node:20` (LTS-versio AZD-malleille)
  - `github-cli` mallien hallintaan
  - `docker-in-docker` säilösovellusten käyttöönottoon

- **🔌 Porttien välitys**: Yleiseen kehitykseen esimääritetyt portit:
  - 8000 (MkDocs-esikatselu)
  - 3000 (Verkkosovellukset)
  - 5000 (Python Flask)
  - 8080 (API:t)

- **🧩 Uudet VS Code -laajennukset**:
  - `ms-python.vscode-pylance` - Parannettu Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions -tuki
  - `ms-azuretools.vscode-docker` - Docker-tuki
  - `ms-azuretools.vscode-bicep` - Bicep-kielen tuki
  - `ms-azure-devtools.azure-resource-groups` - Azure-resurssien hallinta
  - `yzhang.markdown-all-in-one` - Markdown-muokkaus
  - `DavidAnson.vscode-markdownlint` - Markdown-linttaus
  - `bierner.markdown-mermaid` - Mermaid-kaavioiden tuki
  - `redhat.vscode-yaml` - YAML-tuki (azure.yaml-tiedostolle)
  - `eamodio.gitlens` - Git-visualisointi
  - `mhutchie.git-graph` - Git-historia

- **⚙️ VS Code -asetukset**: Python-tulkin oletusasetukset, muotoilu tallennuksen yhteydessä ja tyhjien merkkien poistaminen käytöstä

- **📦 Päivitetty requirements-dev.txt**:
  - Lisätty MkDocs-minify-laajennus
  - Lisätty pre-commit koodin laadun varmistamiseksi
  - Lisätty Azure SDK -paketteja (azure-identity, azure-mgmt-resource)

#### Korjattu
- **Luontikomennon jälkeinen komento**: Varmistaa nyt AZD:n ja Azure CLI:n asennuksen säilön käynnistyessä

---

### [v3.11.0] - 2026-02-05

#### Aloittelijaystävällinen README-uudistus
**Tämä versio parantaa README.md-tiedoston käytettävyyttä merkittävästi aloittelijoille ja lisää olennaisia resursseja tekoälykehittäjille.**

#### Lisätty
- **🆚 Azure CLI:n ja AZD:n vertailu**: Selkeä selitys siitä, milloin kumpaakin työkalua kannattaa käyttää, sekä käytännön esimerkkejä
- **🌟 Mahtavia AZD-linkkejä**: Suorat linkit yhteisön malligalleriaan ja osallistumisresursseihin:
  - [Mahtava AZD-galleria](https://azure.github.io/awesome-azd/) - Yli 200 käyttövalmista mallia
  - [Lähetä malli](https://github.com/Azure/awesome-azd/issues) - Yhteisön osallistuminen
- **🎯 Pika-aloitusopas**: Yksinkertaistettu kolmivaiheinen aloitusosio (Asenna → kirjaudu sisään → ota käyttöön)
- **📊 Kokemukseen perustuva navigointitaulukko**: Selkeät ohjeet aloituskohdasta kehittäjäkokemuksen mukaan

#### Muutettu
- **README-rakenne**: Järjestetty uudelleen vaiheittaista perehtymistä varten – tärkeimmät tiedot ensin
- **Johdanto-osio**: Kirjoitettu uudelleen selittämään "The Magic of `azd up`" täysin aloittelijoille
- **Päällekkäinen sisältö poistettu**: Vianmääritysosioiden päällekkäisyys poistettu
- **Vianmäärityskomennot**: Korjattu `azd logs` viittaus käyttämään kelvollista `azd monitor --logs`

#### Korjattu
- **🔐 Todennuskomennot**: Lisätty `azd auth login` ja `azd auth logout` tiedostoon cheat-sheet.md
- **Virheelliset komentoviittaukset**: Loput poistettu `azd logs` README-tiedoston vianmääritysosiosta

#### Huomautukset
- **Laajuus**: Muutokset tehtiin README.md-tiedostoon ja resursseihin/cheat-sheet.md
- **Kohdeyleisö**: Parannukset on suunnattu erityisesti AZD:n uusille käyttäjille

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI -komentojen tarkkuuspäivitys
**Tässä versiossa korjataan dokumentaatiosta AZD-komennot, joita ei ole olemassa, ja varmistetaan, että kaikissa koodiesimerkeissä käytetään kelvollista Azure Developer CLI -syntaksia.**

#### Korjattu
- **🔧 Poistettu AZD-komennot, joita ei ole olemassa**: Virheelliset komennot tarkastettiin ja korjattiin kattavasti:
  - `azd logs` (ei ole olemassa) → korvattu komennolla `azd monitor --logs` tai Azure CLI -vaihtoehdoilla
  - `azd service` alakomentoja (ei ole olemassa) → korvattu komennoilla `azd show` ja Azure CLI:llä
  - `azd infra import/export/validate` (ei ole olemassa) → poistettu tai korvattu kelvollisilla vaihtoehdoilla
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` valitsimia (ei ole olemassa) → poistettu
  - `azd provision --what-if/--rollback` valitsimia (ei ole olemassa) → päivitetty käyttämään komentoa `--preview`
  - `azd config validate` (ei ole olemassa) → korvattu komennolla `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ei ole olemassa) → poistettu

- **📚 Komentokorjauksilla päivitetyt tiedostot**:
  - `resources/cheat-sheet.md`: Komentoviitteet uudistettu perusteellisesti
  - `docs/deployment/deployment-guide.md`: Palautus- ja käyttöönottostrategiat korjattu
  - `docs/troubleshooting/debugging.md`: Lokianalyysiosiot korjattu
  - `docs/troubleshooting/common-issues.md`: Vianmäärityskomennot päivitetty
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD-virheenjäljitysosio korjattu
  - `docs/getting-started/azd-basics.md`: Valvontakomennot korjattu
  - `docs/getting-started/first-project.md`: Valvonta- ja virheenjäljitysesimerkit päivitetty
  - `docs/getting-started/installation.md`: Ohje- ja versiokomennot korjattu
  - `docs/pre-deployment/application-insights.md`: Lokien näyttämiseen käytettävät komennot korjattu
  - `docs/pre-deployment/coordination-patterns.md`: Agenttien virheenjäljityskomennot korjattu

- **📝 Versioviite päivitetty**: 
  - `docs/getting-started/installation.md`: Kovakoodattu `1.5.0` versio muutettu yleiseksi `1.x.x` ja linkki julkaisutietoihin lisätty

#### Muutettu
- **Palautusstrategiat**: Dokumentaatio päivitetty käyttämään Git-pohjaista palautusta (AZD:ssä ei ole natiivia palautustoimintoa)
- **Lokien näyttäminen**: Viittaukset korvattu `azd logs` viittauksilla komentoon `azd monitor --logs`, `azd monitor --live`, sekä Azure CLI -komennoilla
- **Suorituskykyosio**: Poistettu olematon rinnakkaisen/ja inkrementaalisen käyttöönoton valitsimet; tilalle annettu kelvolliset vaihtoehdot

#### Tekniset tiedot
- **Kelvolliset AZD-komennot**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Kelvolliset azd monitor -valitsimet**: `--live`, `--logs`, `--overview`
- **Poistetut ominaisuudet**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Huomautukset
- **Varmennus**: Komennot tarkistettu Azure Developer CLI v1.23.x:n mukaisesti

---

### [v3.9.0] - 2026-02-05

#### Työpajan valmistuminen ja dokumentaation laadun päivitys
**Tämä versio viimeistelee vuorovaikutteiset työpajamoduulit, korjaa kaikki rikkinäiset dokumentaatiolinkit ja parantaa Microsoft AZD:tä käyttävien tekoälykehittäjien sisällön yleistä laatua.**

#### Lisätty
- **📝 CONTRIBUTING.md**: Uusi osallistumisohjeasiakirja sisältää:
  - Selkeät ohjeet ongelmien ilmoittamiseen ja muutosehdotusten tekemiseen
  - Uuden sisällön dokumentointistandardit
  - Koodiesimerkkien ohjeet ja commit-viestien käytännöt
  - Yhteisöön osallistumista koskevat tiedot

#### Valmistunut
- **🎯 Työpajamoduuli 7 (Yhteenveto)**: Kokonaan viimeistelty yhteenveto-osio sisältää:
  - Kattavan yhteenvedon työpajan saavutuksista
  - Keskeisten opittujen käsitteiden osio, joka käsittelee AZD:tä, malleja ja Microsoft Foundrya
  - Suosituksia oppimispolun jatkamiseksi
  - Työpajan haastetehtävät vaikeustasoineen
  - Yhteisön palaute- ja tukilinkit

- **📚 Työpajamoduuli 3 (Rakenne)**: Oppimistavoitteet päivitetty sisältämään:
  - Ohjeet GitHub Copilotin aktivointiin MCP-palvelimilla
  - AZD-mallin kansiorakenteen ymmärtäminen
  - Infrastruktuuri koodina (Bicep) organisointimallit
  - Käytännön harjoitusten ohjeet

- **🔧 Työpajamoduuli 6 (Resurssien purkaminen)**: Viimeistelty, ja sisältää:
  - Resurssien siivouksen ja kustannusten hallinnan tavoitteet
  - `azd down` käyttö turvalliseen infrastruktuurin purkamiseen
  - Ohjeet pehmeästi poistettujen kognitiivisten palvelujen palauttamiseen
  - Bonustehtäviä GitHub Copilotin ja Azure Portalin tutkimiseen

#### Korjattu
- **🔗 Rikkinäisten linkkien korjaukset**: Yli 15 rikkinäistä dokumentaation sisäistä linkkiä korjattu:
  - `docs/ai-foundry/ai-model-deployment.md`: Polut tiedostoon microsoft-foundry-integration.md korjattu
  - `docs/troubleshooting/ai-troubleshooting.md`: Tiedostojen ai-model-deployment.md ja production-ai-practices.md polut korjattu
  - `docs/getting-started/first-project.md`: Olematon cicd-integration.md korvattu tiedostolla deployment-guide.md
  - `examples/retail-scenario.md`: FAQ- ja vianmääritysoppaiden polut korjattu
  - `examples/container-app/microservices/README.md`: Kurssin etusivun ja käyttöönotto-oppaan polut korjattu
  - `resources/faq.md` ja `resources/glossary.md`: Tekoälylukujen viittaukset päivitetty
  - `course-outline.md`: Ohjaajan oppaan ja tekoälytyöpajan harjoitusten viittaukset korjattu

- **📅 Työpajan tilailmoitus**: Päivitetty tilasta "Rakenteilla" aktiivisen työpajan tilaan ja lisätty helmikuun 2026 päivämäärä

- **🔗 Työpajan navigointi**: Korjattu rikkinäiset navigointilinkit työpajan README.md-tiedostossa, jotka osoittivat olemattomaan lab-1-azd-basics-kansioon

#### Muutettu
- **Työpajan esitys**: Poistettu "rakenteilla"-varoitus; työpaja on nyt valmis ja käytettävissä
- **Navigoinnin yhdenmukaisuus**: Varmistettu, että kaikissa työpajamoduuleissa on asianmukainen moduulien välinen navigointi
- **Oppimispolun viittaukset**: Lukujen väliset viittaukset päivitetty käyttämään oikeita microsoft-foundry-polkuja

#### Varmennettu
- ✅ Kaikkien englanninkielisten Markdown-tiedostojen sisäiset linkit ovat kelvollisia
- ✅ Työpajamoduulit 0–7 ovat valmiita ja sisältävät oppimistavoitteet
- ✅ Lukujen ja moduulien välinen navigointi toimii oikein
- ✅ Sisältö sopii Microsoft AZD:tä käyttäville tekoälykehittäjille
- ✅ Aloittelijaystävällinen kieli ja rakenne säilyvät koko sisällössä
- ✅ CONTRIBUTING.md sisältää selkeät ohjeet yhteisön osallistujille

#### Tekninen toteutus
- **Linkkien kelpoisuuden tarkistus**: Automaattinen PowerShell-komentosarja tarkisti kaikkien .md-tiedostojen sisäiset linkit
- **Sisällön tarkastus**: Työpajan valmiuden ja aloittelijoille sopivuuden manuaalinen arviointi
- **Navigointijärjestelmä**: Lukujen ja moduulien navigointiin sovellettu yhdenmukaisia käytäntöjä

#### Huomautukset
- **Laajuus**: Muutokset koskivat vain englanninkielistä dokumentaatiota
- **Käännökset**: Käännöskansioita ei päivitetty tässä versiossa (automaattinen käännös synkronoidaan myöhemmin)
- **Työpajan kesto**: Valmis työpaja tarjoaa nyt 3–4 tuntia käytännönläheistä oppimista

---

### [v3.8.0] - 2025-11-19

#### Edistynyt dokumentaatio: valvonta, tietoturva ja usean agentin mallit
**Tässä versiossa lisätään kattavia A-tason oppitunteja Application Insights -integraatiosta, todennusmalleista ja usean agentin koordinoinnista tuotantokäyttöönottoja varten.**

#### Lisätty
- **📊 Application Insights -integraation oppitunti**: kohteessa `docs/pre-deployment/application-insights.md`:
  - AZD-painotteinen käyttöönotto automaattisella käyttöönotolla
  - Täydelliset Bicep-mallit Application Insightsille ja Log Analyticsille
  - Toimivat Python-sovellukset mukautetulla telemetrialla (Yli 1 200 riviä)
  - tekoälyn/LLM-valvontamallit (Microsoft Foundry Models -mallien tokenien/kustannusseuranta)
  - 6 Mermaid-kaaviota (arkkitehtuuri, hajautettu jäljitys, telemetrian kulku)
  - 3 käytännön harjoitusta (hälytykset, koontinäytöt, tekoälyn valvonta)
  - Kusto-kyselyesimerkkejä ja kustannusten optimointistrategioita
  - Reaaliaikainen mittareiden suoratoisto ja virheenjäljitys
  - Oppimisaika 40–50 minuuttia, mukana tuotantovalmiita malleja

- **🔐 Todennus- ja tietoturvamallien oppitunti**: kohteessa `docs/getting-started/authsecurity.md`:
  - 3 todennusmallia (yhteysmerkkijonot, Key Vault, hallittu identiteetti)
  - Täydelliset Bicep-infrastruktuurimallit suojattuja käyttöönottoja varten
  - Node.js-sovelluskoodi Azure SDK -integraatiolla
  - 3 kokonaista harjoitusta (hallittujen identiteettien käyttöönotto, käyttäjälle määritetty identiteetti, Key Vaultin kierrätys)
  - Tietoturvan parhaat käytännöt ja RBAC-määritykset
  - Vianmääritysopas ja kustannusanalyysi
  - Tuotantovalmiit salasanattoman todennuksen mallit

- **🤖 Usean agentin koordinointimallien oppitunti**: kohteessa `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinointimallia (peräkkäinen, rinnakkainen, hierarkkinen, tapahtumaohjattu, konsensus)
  - Orkestrointipalvelun täydellinen toteutus (Python/Flask, yli 1 500 riviä)
  - 3 erikoistunutta agenttitoteutusta (Tutkija, kirjoittaja, toimittaja)
  - Service Bus -integraatio viestijonoja varten
  - Cosmos DB:n tilanhallinta hajautettuja järjestelmiä varten
  - 6 Mermaid-kaaviota agenttien vuorovaikutuksesta
  - 3 edistynyttä harjoitusta (aikakatkaisujen käsittely, uudelleenyrityslogiikka, piirikatkaisija)
  - Kustannuserittely ($240-565/kuukausi) sekä optimointistrategioita
  - Application Insights -integraatio valvontaa varten

#### Parannettu
- **Käyttöönottoa edeltävä luku**: Sisältää nyt kattavat valvonta- ja koordinointimallit
- **Aloitusluku**: Parannettu ammattimaisilla todennusmalleilla
- **Tuotantovalmius**: Kattava kokonaisuus tietoturvasta havainnoitavuuteen
- **Kurssin runko**: Päivitetty viittaamaan uusiin oppitunteihin luvuissa 3 ja 6

#### Muutettu
- **Oppimisen eteneminen**: Tietoturva ja valvonta nivoutuvat paremmin osaksi kurssia
- **Dokumentaation laatu**: Yhdenmukaiset A-tason standardit (95-97%) uusissa oppitunneissa
- **Tuotantomallit**: Kattava päästä päähän -sisältö yritystason käyttöönottoja varten

#### Parannettu
- **Kehittäjäkokemus**: Selkeä polku kehityksestä tuotantovalvontaan
- **Tietoturvastandardit**: Ammattimaiset todennuksen ja salaisuuksien hallinnan mallit
- **Havainnoitavuus**: Täydellinen Application Insights -integraatio AZD:n kanssa
- **Tekoälykuormat**: Microsoft Foundry Models -mallien ja usean agentin järjestelmien erikoistunut valvonta

#### Varmennettu
- ✅ Kaikki oppitunnit sisältävät täydellisen toimivan koodin (ei vain katkelmia)
- ✅ Mermaid-kaaviot visuaalista oppimista varten (yhteensä 19 kolmessa oppitunnissa)
- ✅ Käytännön harjoitukset ja tarkistusvaiheet (yhteensä 9)
- ✅ Tuotantovalmiit Bicep-mallit, jotka voidaan ottaa käyttöön komennolla `azd up`
- ✅ Kustannusanalyysi ja optimointistrategiat
- ✅ Vianmääritysoppaat ja parhaat käytännöt
- ✅ Osaamisen tarkistuspisteet varmennuskomentoineen

#### Dokumentaation arviointitulokset
- **docs/pre-deployment/application-insights.md**: - Kattava valvontaopas
- **docs/getting-started/authsecurity.md**: - Ammattimaiset tietoturvamallit
- **docs/pre-deployment/coordination-patterns.md**: - Edistyneet usean agentin arkkitehtuurit
- **Uutta sisältöä kaikkiaan**: - Yhtenäisen korkeat laatustandardit

#### Tekninen toteutus
- **Application Insights**: Log Analytics + mukautettu telemetria + hajautettu jäljitys
- **Todennus**: Hallittu identiteetti + Key Vault + RBAC-mallit
- **Moniagenttijärjestelmä**: Service Bus + Cosmos DB + Container Apps + orkestrointi
- **Valvonta**: Reaaliaikaiset mittarit + Kusto-kyselyt + hälytykset + koontinäytöt
- **Kustannusten hallinta**: Otantastrategiat, säilytyskäytännöt, budjettirajoitukset

### [v3.7.0] - 2025-11-19

#### Dokumentaation laadun parannukset ja uusi Microsoft Foundry -malliesimerkki
**Tämä versio parantaa dokumentaation laatua koko repositoriossa ja lisää kattavan Microsoft Foundry Models -käyttöönottiesimerkin, jossa on gpt-4.1-keskustelukäyttöliittymä.**

#### Lisätty
- **🤖 Microsoft Foundry Models -keskusteluesimerkki**: Täydellinen gpt-4.1-käyttöönotto toimivalla toteutuksella hakemistossa `examples/azure-openai-chat/`:
  - Täydellinen Microsoft Foundry Models -infrastruktuuri (gpt-4.1-mallin käyttöönotto)
  - Python-komentorivikeskustelukäyttöliittymä keskusteluhistorialla
  - Key Vault -integrointi API-avaimen turvalliseen tallennukseen
  - Tunnusten käytön seuranta ja kustannusarvio
  - Nopeusrajoitukset ja virheenkäsittely
  - Kattava README, jossa 35–45 minuutin käyttöönotto-opas
  - 11 tuotantovalmiita tiedostoa (Bicep-mallit, Python-sovellus, määritykset)
- **📚 Dokumentaation harjoitukset**: Määritysoppaaseen lisättiin käytännön harjoituksia:
  - Harjoitus 1: Usean ympäristön määritys (15 minuuttia)
  - Harjoitus 2: Salaisuuksien hallinnan harjoittelu (10 minuuttia)
  - Selkeät onnistumiskriteerit ja vahvistusvaiheet
- **✅ Käyttöönoton vahvistaminen**: Käyttöönotto-oppaaseen lisättiin vahvistusosio:
  - Kunnon tarkistusmenettelyt
  - Onnistumiskriteerien tarkistuslista
  - Kaikkien käyttöönottokomentojen odotetut tulosteet
  - Vianmäärityksen pikaopas

#### Parannettu
- **esimerkit/README.md**: Päivitetty A-tason laatua vastaavaksi (93%):
  - azure-openai-chat lisättiin kaikkiin olennaisiin osioihin
  - Paikallisten esimerkkien määrä päivitettiin kolmesta neljään
  - Lisätty tekoälysovellusten esimerkkitaulukkoon
  - Sisällytetty keskitason käyttäjien pika-aloitukseen
  - Lisätty Microsoft Foundry -mallien osioon
  - Vertailumatriisi ja teknologian valintaosiot päivitetty
- **Dokumentaation laatu**: Parannettu tasolta B+ (87%) → tasolle A- (92%) docs-kansiossa:
  - Kriittisiin komentoesimerkkeihin lisättiin odotetut tulosteet
  - Muutosten vahvistusvaiheet lisättiin määritysohjeisiin
  - Käytännön harjoituksilla parannettiin tekemällä oppimista

#### Muutettu
- **Oppimisen eteneminen**: Tekoälyesimerkit on integroitu paremmin keskitason oppijoille
- **Dokumentaation rakenne**: Käytännönläheisempiä harjoituksia, joilla on selkeät tulokset
- **Vahvistusprosessi**: Keskeisiin työnkulkuihin lisättiin selkeät onnistumiskriteerit

#### Parannettu
- **Kehittäjäkokemus**: Microsoft Foundry Models -käyttöönotto kestää nyt 35–45 minuuttia (verrattuna monimutkaisten vaihtoehtojen 60–90 minuuttiin)
- **Kustannusten läpinäkyvyys**: Selkeät kustannusarviot ($50-200/kuukausi) Microsoft Foundry Models -esimerkille
- **Oppimispolku**: Tekoälykehittäjille on nyt selkeä aloituskohta: azure-openai-chat
- **Dokumentaatiostandardit**: Yhtenäiset odotetut tulosteet ja vahvistusvaiheet

#### Vahvistettu
- ✅ Microsoft Foundry Models -esimerkki toimii kokonaisuudessaan ja sisältää `azd up`
- ✅ Kaikkien 11 toteutustiedoston syntaksi on oikein
- ✅ README-ohjeet vastaavat todellista käyttöönottokokemusta
- ✅ Dokumentaatiolinkit päivitetty yli kahdeksassa kohdassa
- ✅ Esimerkkihakemisto vastaa tarkasti neljää paikallista esimerkkiä
- ✅ Taulukoissa ei ole päällekkäisiä ulkoisia linkkejä
- ✅ Kaikki navigointiviittaukset ovat oikein

#### Tekninen toteutus
- **Microsoft Foundry Models -arkkitehtuuri**: gpt-4.1 + Key Vault + Container Apps -malli
- **Tietoturva**: Valmis hallittuun identiteettiin, salaisuudet Key Vaultissa
- **Valvonta**: Application Insights -integrointi
- **Kustannusten hallinta**: Tunnusten seuranta ja käytön optimointi
- **Käyttöönotto**: Yksi `azd up` komento koko määrityksen tekemiseen

### [v3.6.0] - 2025-11-19

#### Merkittävä päivitys: Container App -käyttöönottiesimerkit
**Tässä versiossa esitellään kattavat, tuotantovalmiit esimerkit konttisovellusten käyttöönotosta Azure Developer CLI:n avulla (AZD), sekä kattava dokumentaatio ja integrointi oppimispolkuun.**

#### Lisätty
- **🚀 Container App -esimerkit**: Uudet paikalliset esimerkit hakemistossa `examples/container-app/`:
  - [Pääopas](examples/container-app/README.md): Kattava yleiskatsaus konttikäyttöönottoihin, pika-aloitukseen, tuotantoon ja edistyneisiin malleihin
  - [Yksinkertainen Flask-API](../../examples/container-app/simple-flask-api): Aloittelijaystävällinen REST-API, jossa on skaalaus nollaan, kuntotarkistukset, valvonta ja vianmääritys
  - [Mikropalveluarkkitehtuuri](../../examples/container-app/microservices): Tuotantovalmis usean palvelun käyttöönotto (API-yhdyskäytävä, tuote, tilaus, käyttäjä, ilmoitus), asynkroninen viestintä, Service Bus, Cosmos DB, Azure SQL, hajautettu jäljitys, sinivihreä/kanariakäyttöönotto
- **Parhaat käytännöt**: Tietoturva, valvonta, kustannusten optimointi sekä CI/CD-ohjeet konttikuormille
- **Koodiesimerkit**: Täydelliset `azure.yaml`, Bicep-mallit ja usean ohjelmointikielen palvelutoteutukset (Python, Node.js, C#, Go)
- **Testaus ja vianmääritys**: Kokonaisvaltaiset testausskenaariot, valvontakomennot ja vianmääritysohjeet

#### Muutettu
- **README.md**: Päivitetty esittelemään uudet Container App -esimerkit ja linkittämään niihin kohdassa "Paikalliset esimerkit – konttisovellukset"
- **esimerkit/README.md**: Päivitetty korostamaan Container App -esimerkkejä, lisäämään vertailumatriisin rivejä ja päivittämään teknologia-/arkkitehtuuriviittaukset
- **Kurssin runko ja opinto-opas**: Päivitetty viittaamaan uusiin Container App -esimerkkeihin ja käyttöönottomalleihin asiaankuuluvissa luvuissa

#### Vahvistettu
- ✅ Kaikki uudet esimerkit voidaan ottaa käyttöön komennolla `azd up` ja ne noudattavat parhaita käytäntöjä
- ✅ Dokumentaation ristilinkit ja navigointi päivitetty
- ✅ Esimerkit kattavat aloittelijoista edistyneisiin ulottuvat tilanteet, mukaan lukien tuotannon mikropalvelut

#### Huomautukset
- **Laajuus**: Vain englanninkielinen dokumentaatio ja esimerkit
- **Seuraavat vaiheet**: Laajennetaan myöhemmissä julkaisuissa muihin edistyneisiin konttimalleihin ja CI/CD-automaatioon

### [v3.5.0] - 2025-11-19

#### Tuotemerkin uudistus: Microsoft Foundry
**Tässä versiossa tuotteen nimeksi muutetaan kattavasti "Microsoft Foundry" kaikessa englanninkielisessä dokumentaatiossa Microsoftin virallisen brändiuudistuksen mukaisesti.**

#### Muutettu
- **🔄 Tuotteen nimen päivitys**: Kattava brändiuudistus nimestä "Microsoft Foundry" nimeen "Microsoft Foundry"
  - Kaikki viittaukset englanninkielisessä dokumentaatiossa päivitetty hakemistossa `docs/` -kansio
  - Kansion nimi muutettu: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Tiedoston nimi muutettu: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Yhteensä 23 sisältöviittausta päivitetty seitsemässä dokumentaatiotiedostossa

- **📁 Kansiorakenteen muutokset**:
  - `docs/ai-foundry/` nimetty uudelleen muotoon `docs/microsoft-foundry/`
  - Kaikki ristiviittaukset päivitetty vastaamaan uutta kansiorakennetta
  - Navigointilinkit tarkistettu koko dokumentaatiossa

- **📄 Tiedostojen nimien muutokset**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kaikki sisäiset linkit päivitetty viittaamaan uuteen tiedostonimeen

#### Päivitetyt tiedostot
- **Lukujen dokumentaatio** (7 tiedostoa):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 navigointilinkkiä päivitetty
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 tuotteen nimiviittausta päivitetty
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Käyttää jo nimeä Microsoft Foundry (aiemmista päivityksistä)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 viittausta päivitetty (yleiskatsaus, yhteisön palaute, dokumentaatio)
  - `docs/getting-started/azd-basics.md` - 4 ristiviittauslinkkiä päivitetty
  - `docs/getting-started/first-project.md` - 2 luvun navigointilinkkiä päivitetty
  - `docs/getting-started/installation.md` - 2 seuraavan luvun linkkiä päivitetty
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 viittausta päivitetty (navigointi, Discord-yhteisö)
  - `docs/troubleshooting/common-issues.md` - 1 navigointilinkki päivitetty
  - `docs/troubleshooting/debugging.md` - 1 navigointilinkki päivitetty

- **Kurssin rakennetiedostot** (2 tiedostoa):
  - `README.md` - 17 viittausta päivitetty (kurssin yleiskatsaus, lukujen otsikot, malliosio, yhteisön näkemykset)
  - `course-outline.md` - 14 viittausta päivitetty (yleiskatsaus, oppimistavoitteet, kurssimateriaalit)

#### Vahvistettu
- ✅ Englanninkielisissä dokumenteissa ei ole jäljellä ai-foundry-kansion polkuviittauksia
- ✅ Englanninkielisissä dokumenteissa ei ole jäljellä Microsoft Foundry -tuotenimiviittauksia
- ✅ Kaikki navigointilinkit toimivat uuden kansiorakenteen kanssa
- ✅ Tiedostojen ja kansioiden nimet muutettu onnistuneesti
- ✅ Lukujen väliset ristiviittaukset tarkistettu

#### Huomautukset
- **Laajuus**: Muutokset koskevat englanninkielistä dokumentaatiota vain `docs/` -kansiossa
- **Käännökset**: Käännöskansioita (`translations/`) ei päivitetty tässä versiossa
- **Työpaja**: Työpajan materiaaleja (`workshop/`) ei päivitetty tässä versiossa
- **Esimerkit**: Esimerkkitiedostoissa saattaa edelleen olla vanhoja nimiviittauksia (jotka käsitellään tulevassa päivityksessä)
- **Ulkoiset linkit**: Ulkoiset URL-osoitteet ja GitHub-repositorioiden viittaukset pysyvät ennallaan

#### Siirtymisopas osallistujille
Jos paikallisissa haaroissasi tai dokumentaatiossasi viitataan vanhaan rakenteeseen:
1. Päivitä kansioviittaukset: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Päivitä tiedostoviittaukset: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Korvaa tuotteen nimi: "Microsoft Foundry" → "Microsoft Foundry"
4. Varmista, että kaikki dokumentaation sisäiset linkit toimivat edelleen

---

### [v3.4.0] - 2025-10-24

#### Infrastruktuurin esikatselun ja vahvistuksen parannukset
**Tässä versiossa lisätään kattava tuki uudelle Azure Developer CLI:n esikatseluominaisuudelle ja parannetaan työpajan käyttökokemusta.**

#### Lisätty
- **🧪 azd provision --preview -ominaisuuden dokumentaatio**: Uuden infrastruktuurin esikatseluominaisuuden kattava käsittely
  - Komentoviite ja käyttöesimerkkejä lunttilapussa
  - Yksityiskohtainen integrointi käyttöönotto-oppaaseen käyttötapauksineen ja hyötyineen
  - Esitarkistusten integrointi turvallisempaa käyttöönoton vahvistusta varten
  - Aloitusoppaan päivitykset, joissa korostetaan turvallisuuslähtöisiä käyttöönottokäytäntöjä
- **🚧 Työpajan tilabanneri**: Ammattimainen HTML-banneri, joka kertoo työpajan kehitystilasta
  - Liukuvärimuotoilu ja rakennustyömaata kuvaavat merkit selkeää käyttäjäviestintää varten
  - Viimeisimmän päivityksen aikaleima läpinäkyvyyden varmistamiseksi
  - Mobiiliystävällinen asettelu kaikille laitetyypeille

#### Parannettu
- **Infrastruktuurin turvallisuus**: Esikatselutoiminto integroitu koko käyttöönoton dokumentaatioon
- **Käyttöönottoa edeltävä vahvistus**: Automaattiset komentosarjat testaavat nyt infrastruktuurin esikatselun
- **Kehittäjän työnkulku**: Komentosarjat päivitetty siten, että esikatselu sisältyy parhaana käytäntönä
- **Työpajakokemus**: Käyttäjille on kerrottu selkeästi sisällön kehitystilasta

#### Muutettu
- **Käyttöönoton parhaat käytännöt**: Esikatseluun perustuva työnkulku on nyt suositeltu toimintatapa
- **Dokumentaation eteneminen**: Infrastruktuurin vahvistus siirretty oppimisprosessin alkuun
- **Työpajan esitystapa**: Ammattimainen tilaviestintä ja selkeä kehitysaikataulu

#### Parannettu
- **Turvallisuuslähtöinen toimintatapa**: Infrastruktuurin muutokset voidaan nyt vahvistaa ennen käyttöönottoa
- **Tiimityö**: Esikatselutulokset voidaan jakaa tarkistettaviksi ja hyväksyttäviksi
- **Kustannustietoisuus**: Resurssikustannukset ymmärretään paremmin ennen käyttöönottoa
- **Riskien lieventäminen**: Ennakkovahvistus vähentää epäonnistuneita käyttöönottoja

#### Tekninen toteutus
- **Integrointi useisiin dokumentteihin**: Esikatseluominaisuus dokumentoitu neljässä keskeisessä tiedostossa
- **Komentomallit**: Yhtenäinen syntaksi ja esimerkit koko dokumentaatiossa
- **Parhaiden käytäntöjen integrointi**: Esikatselu sisällytetty vahvistustyönkulkuihin ja komentosarjoihin
- **Visuaaliset merkit**: Selkeät UUSI-merkinnät ominaisuuden löytämisen helpottamiseksi

#### Työpajan infrastruktuuri
- **Tilaviestintä**: Ammattimainen HTML-banneri liukuvärityylillä
- **Käyttäjäkokemus**: Selkeä kehitystila ehkäisee sekaannuksia
- **Ammattimainen esitystapa**: Repositorion uskottavuus säilyy ja odotukset ovat selkeät
- **Aikataulun läpinäkyvyys**: Lokakuun 2025 viimeisen päivityksen aikaleima vastuullisuuden varmistamiseksi

### [v3.3.0] - 2025-09-24

#### Parannetut työpajamateriaalit ja vuorovaikutteinen oppimiskokemus
**Tässä versiossa esitellään kattavat työpajamateriaalit, joissa on selaimessa käytettäviä vuorovaikutteisia oppaita ja jäsennellyt oppimispolut.**

#### Lisätty
- **🎥 Vuorovaikutteinen työpajaopas**: Selaimessa käytettävä työpajakokemus, jossa on MkDocs-esikatseluominaisuus
- **📝 Jäsennellyt työpajaohjeet**: Seitsemänvaiheinen ohjattu oppimispolku löytämisestä mukauttamiseen
  - 0-Introduction: Työpajan yleiskatsaus ja käyttöönotto
  - 1-Select-AI-Template: Mallien etsiminen ja valintaprosessi
  - 2-Validate-AI-Template: Käyttöönotto- ja vahvistusmenettelyt
  - 3-Deconstruct-AI-Template: Mallin arkkitehtuurin ymmärtäminen
  - 4-Configure-AI-Template: Määritys ja mukauttaminen
  - 5-Customize-AI-Template: Edistyneet muutokset ja iteraatiot
  - 6-Teardown-Infrastructure: Siivous ja resurssien hallinta
  - 7-Wrap-up: Yhteenveto ja seuraavat vaiheet
- **🛠️ Työpajan työkalut**: MkDocs-määritys Material-teemalla oppimiskokemuksen parantamiseksi
- **🎯 Käytännönläheinen oppimispolku**: Kolmivaiheinen menetelmä (Löytäminen → käyttöönotto → mukauttaminen)
- **📱 GitHub Codespaces -integrointi**: Kehitysympäristön vaivaton käyttöönotto

#### Parannettu
- **Tekoälytyöpajalaboratorio**: Laajennettu kattavaksi 2–3 tunnin jäsennellyksi oppimiskokemukseksi
- **Työpajan dokumentaatio**: Ammattimainen esitystapa, navigointi ja visuaaliset apuvälineet
- **Oppimisen eteneminen**: Selkeät vaiheittaiset ohjeet mallin valinnasta tuotantokäyttöönottoon
- **Kehittäjäkokemus**: Integroitu työkalusto sujuvoittaa kehitystyönkulkuja

#### Parannettu
- **Helppokäyttöisyys**: Selainkäyttöliittymä, jossa on haku, kopiointitoiminto ja teeman vaihto
- **Omatahtinen oppiminen**: Joustava työpajarakenne, joka huomioi erilaiset oppimisnopeudet
- **Käytännön soveltaminen**: Tekoälymallien käyttöönoton tosielämän skenaariot
- **Yhteisöintegraatio**: Discord-integrointi työpajan tukea ja yhteistyötä varten

#### Työpajan ominaisuudet
- **Sisäänrakennettu haku**: Avainsanojen ja oppituntien nopea haku
- **Kopioi koodilohkot**: Kopioi kaikki koodiesimerkit osoittamalla niitä
- **Teeman vaihto**: Tumma/vaalean tilan tuki eri mieltymyksiä varten
- **Visuaaliset aineistot**: Näyttökuvia ja kaavioita ymmärtämisen tueksi
- **Ohjeintegraatio**: Suora Discord-yhteys yhteisön tukea varten

### [v3.2.0] - 2025-09-17

#### Merkittävä navigoinnin uudistus ja lukuihin perustuva oppimisjärjestelmä
**Tässä versiossa esitellään kattava lukuihin perustuva oppimisrakenne sekä parannettu navigointi koko repositoriossa.**

#### Lisätty
- **📚 Lukuihin perustuva oppimisjärjestelmä**: Koko kurssi järjestetty uudelleen kahdeksaksi eteneväksi oppimisluvuksi
  - Luku 1: Perusteet ja pika-aloitus (⭐ – 30–45 min)
  - Luku 2: Tekoäly edellä tapahtuva kehitys (⭐⭐ – 1–2 tuntia)
  - Luku 3: Määritys ja todennus (⭐⭐ – 45–60 min)
  - Luku 4: Infrastruktuuri koodina ja käyttöönotto (⭐⭐⭐ – 1–1,5 tuntia)
  - Luku 5: Moniagenttiset tekoälyratkaisut (⭐⭐⭐⭐ – 2–3 tuntia)
  - Luku 6: Käyttöönottoa edeltävä validointi ja suunnittelu (⭐⭐ – 1 tunti)
  - Luku 7: Vianmääritys ja virheenkorjaus (⭐⭐ – 1–1,5 tuntia)
  - Luku 8: Tuotanto- ja yritysmallit (⭐⭐⭐⭐ – 2–3 tuntia)
- **📚 Kattava navigointijärjestelmä**: Yhtenäiset navigointiotsakkeet ja alatunnisteet kaikessa dokumentaatiossa
- **🎯 Edistymisen seuranta**: Kurssin suorittamisen tarkistuslista ja oppimisen varmistusjärjestelmä
- **🗺️ Oppimispolun ohjaus**: Selkeät aloituskohdat eri kokemustasoille ja tavoitteille
- **🔗 Ristiviitenavigointi**: Aiheeseen liittyvät luvut ja esitietovaatimukset linkitetty selkeästi

#### Parannettu
- **README-rakenne**: Muutettu rakenteiseksi oppimisalustaksi, jossa sisältö on järjestetty lukuihin
- **Dokumentaation navigointi**: Jokainen sivu sisältää nyt lukukohtaisen kontekstin ja etenemisohjeet
- **Mallien järjestely**: Esimerkit ja mallit liitetty sopiviin oppimislukuihin
- **Resurssien integrointi**: Pikaoppaat, usein kysytyt kysymykset ja opiskeluoppaat yhdistetty aiheeseen liittyviin lukuihin
- **Työpajojen integrointi**: Käytännön harjoitukset yhdistetty useiden lukujen oppimistavoitteisiin

#### Muutettu
- **Oppimisen eteneminen**: Siirrytty lineaarisesta dokumentaatiosta joustavaan, lukuihin perustuvaan oppimiseen
- **Määrityksen sijoittelu**: Määritysopas siirretty luvuksi 3 oppimisen sujuvoittamiseksi
- **Tekoälysisällön integrointi**: Tekoälyyn liittyvä sisältö integroitu paremmin koko oppimispolkuun
- **Tuotantosisältö**: Edistyneet mallit koottu lukuun 8 yrityskäyttäjiä varten

#### Parannettu
- **Käyttökokemus**: Selkeät navigointipolut ja luvun etenemisen ilmaisimet
- **Käytettävyys**: Yhtenäiset navigointimallit helpottavat kurssin läpikäyntiä
- **Ammattimainen esitystapa**: Yliopistotason kurssirakenne soveltuu akateemiseen ja yritysten koulutukseen
- **Oppimisen tehokkuus**: Aiheeseen liittyvän sisällön löytämiseen kuluu vähemmän aikaa paremman jäsentelyn ansiosta

#### Tekninen toteutus
- **Navigointiotsakkeet**: Lukujen navigointi yhdenmukaistettu yli 40 dokumentaatiotiedostossa
- **Alatunnisteen navigointi**: Yhtenäiset etenemisohjeet ja luvun suorittamisen ilmaisimet
- **Ristilinkitys**: Kattava sisäinen linkitysjärjestelmä yhdistää aiheeseen liittyvät käsitteet
- **Lukujen kartoitus**: Mallit ja esimerkit yhdistetty selkeästi oppimistavoitteisiin

#### Opiskeluoppaan parannukset
- **📚 Kattavat oppimistavoitteet**: Opiskeluopas järjestetty uudelleen kahdeksan luvun järjestelmän mukaiseksi
- **🎯 Lukukohtainen arviointi**: Jokainen luku sisältää omat oppimistavoitteensa ja käytännön harjoituksensa
- **📋 Edistymisen seuranta**: Viikoittainen oppimisaikataulu, jossa on mitattavat tulokset ja suorittamisen tarkistuslistat
- **❓ Arviointikysymykset**: Jokaisen luvun osaamisen varmistuskysymykset ja ammatilliset tavoitteet
- **🛠️ Käytännön harjoitukset**: Käytännön tehtäviä, joissa on todellisia käyttöönottotilanteita ja vianmääritystä
- **📊 Taitojen kehittäminen**: Selkeä eteneminen peruskäsitteistä yritystason malleihin ja urakehityksen painotus
- **🎓 Sertifiointikehys**: Ammatillisen kehittymisen tulokset ja yhteisön tunnustusjärjestelmä
- **⏱️ Aikataulun hallinta**: Rakenteinen 10 viikon oppimissuunnitelma, johon sisältyy välitavoitteiden varmistus

### [v3.1.0] - 2025-09-17

#### Parannetut moniagenttiset tekoälyratkaisut
**Tässä versiossa vähittäiskaupan moniagenttista ratkaisua on parannettu selkeämmillä agenttien nimillä ja dokumentaatiolla.**

#### Muutettu
- **Moniagenttijärjestelmän terminologia**: Vähittäiskaupan moniagenttiratkaisussa korvattu "Cora agent" nimellä "Customer agent" selkeyden parantamiseksi
- **Agenttiarkkitehtuuri**: Kaikki dokumentaatio, ARM-mallit ja koodiesimerkit päivitetty käyttämään johdonmukaista "Customer agent" -nimeä
- **Määritysesimerkit**: Agenttien määritysmalleja uudistettu ja nimeämiskäytännöt päivitetty
- **Dokumentaation yhdenmukaisuus**: Varmistettu, että kaikissa viittauksissa käytetään ammattimaisia ja kuvaavia agenttien nimiä

#### Parannettu
- **ARM-mallipaketti**: Retail-multiagent-arm-template päivitetty sisältämään Customer agent -viittaukset
- **Arkkitehtuurikaaviot**: Mermaid-kaaviot päivitetty uusilla agenttien nimillä
- **Koodiesimerkit**: Python-luokissa ja toteutusesimerkeissä käytetään nyt nimeä CustomerAgent
- **Ympäristömuuttujat**: Kaikki käyttöönottoskriptit päivitetty käyttämään CUSTOMER_AGENT_NAME käytäntöjä

#### Parannettu
- **Kehittäjäkokemus**: Agenttien roolit ja vastuut kuvattu dokumentaatiossa selkeämmin
- **Tuotantovalmius**: Parempi yhdenmukaisuus yritysten nimeämiskäytäntöjen kanssa
- **Oppimateriaalit**: Havainnollisemmat agenttien nimet opetustarkoituksiin
- **Mallien käytettävyys**: Agenttien toimintojen ja käyttöönottomallien ymmärtäminen yksinkertaistettu

#### Tekniset tiedot
- Mermaid-arkkitehtuurikaaviot päivitetty CustomerAgent-viittauksilla
- Python-esimerkeissä CoraAgent-luokkien nimet korvattu nimellä CustomerAgent
- ARM-mallien JSON-määritykset muutettu käyttämään agenttityyppiä "customer"
- Ympäristömuuttujat päivitetty CORA_AGENT_* muotoon CUSTOMER_AGENT_* käytännöt
- Kaikki käyttöönottokomennot ja säilömääritykset päivitetty

### [v3.0.0] - 2025-09-12

#### Merkittävät muutokset – tekoälykehittäjiin keskittyminen ja Microsoft Foundry -integraatio
**Tässä versiossa repositoriosta tehdään kattava tekoälyyn keskittyvä oppimisresurssi, johon on integroitu Microsoft Foundry.**

#### Lisätty
- **🤖 Tekoäly edellä -oppimispolku**: Täydellinen uudelleenjärjestely, jossa etusijalla ovat tekoälykehittäjät ja -insinöörit
- **Microsoft Foundry -integraatio-opas**: Kattava dokumentaatio AZD:n yhdistämisestä Microsoft Foundry -palveluihin
- **Tekoälymallien käyttöönottomallit**: Yksityiskohtainen opas mallien valintaan, määritykseen ja tuotantokäyttöönottostrategioihin
- **Tekoälytyöpajan laboratorio**: 2–3 tunnin käytännön työpaja tekoälysovellusten muuntamisesta AZD:llä käyttöönotettaviksi ratkaisuiksi
- **Tekoälyn tuotantokäytön parhaat käytännöt**: Yrityskäyttöön valmiit mallit tekoälykuormien skaalaamiseen, valvontaan ja suojaamiseen
- **Tekoälykohtainen vianmääritysopas**: Kattava vianmääritys Microsoft Foundry Models-, Cognitive Services- ja tekoälyn käyttöönotto-ongelmiin
- **Tekoälymallien valikoima**: Valikoima Microsoft Foundry -malleja, joille on määritetty vaativuusluokitukset
- **Työpajan materiaalit**: Kattava työpajan rakenne, johon sisältyy käytännön laboratorioita ja viitemateriaaleja

#### Parannettu
- **README-rakenne**: Tekoälykehittäjiin keskittyvä rakenne, joka perustuu Microsoft Foundry Discordin 45 prosentin yhteisökiinnostukseen
- **Oppimispolut**: Tekoälykehittäjille oma oppimispolkunsa perinteisten opiskelijoiden ja DevOps-insinöörien polkujen rinnalla
- **Mallisuositukset**: Valikoidut tekoälymallit, kuten azure-search-openai-demo, contoso-chat ja openai-chat-app-quickstart
- **Yhteisöintegraatio**: Discord-yhteisön tukea parannettu tekoälyaiheisilla kanavilla ja keskusteluilla

#### Tietoturva ja tuotantopainotus
- **Hallittujen identiteettien mallit**: Tekoälykohtaiset todennus- ja tietoturvamääritykset
- **Kustannusten optimointi**: Tekoälykuormien tunnusten käytön seuranta ja budjettirajoitukset
- **Monialuekäyttöönotto**: Tekoälysovellusten maailmanlaajuisen käyttöönoton strategiat
- **Suorituskyvyn valvonta**: Tekoälykohtaiset mittarit ja Application Insights -integraatio

#### Dokumentaation laatu
- **Lineaarinen kurssirakenne**: Looginen eteneminen aloittelijasta edistyneisiin tekoälyn käyttöönottomalleihin
- **Vahvistetut URL-osoitteet**: Kaikki ulkoiset repositoriolinkit tarkistettu ja toimiviksi varmistettu
- **Täydelliset viitetiedot**: Kaikki dokumentaation sisäiset linkit tarkistettu ja toimiviksi varmistettu
- **Tuotantovalmis**: Yrityskäyttöönoton mallit ja käytännön esimerkit

### [v2.0.0] - 2025-09-09

#### Merkittävät muutokset – repositorion uudelleenjärjestely ja ammattimainen viimeistely
**Tässä versiossa repositorion rakenne ja sisällön esitystapa on uudistettu merkittävästi.**

#### Lisätty
- **Rakenteinen oppimiskehys**: Kaikilla dokumentaatiosivuilla on nyt osiot johdannolle, oppimistavoitteille ja oppimistuloksille
- **Navigointijärjestelmä**: Lisätty edellinen/Seuraavan oppitunnin linkit kaikkeen dokumentaatioon ohjaamaan oppimisen etenemistä
- **Opiskeluopas**: Kattava study-guide.md, joka sisältää oppimistavoitteita, harjoituksia ja arviointimateriaaleja
- **Ammattimainen esitystapa**: Kaikki emoji-kuvakkeet poistettu käytettävyyden ja ammattimaisen ulkoasun parantamiseksi
- **Parannettu sisältörakenne**: Oppimateriaalien järjestystä ja sujuvuutta parannettu

#### Muutettu
- **Dokumentaation muoto**: Kaikki dokumentaatio yhdenmukaistettu yhtenäiseen oppimiseen keskittyvään rakenteeseen
- **Navigoinnin eteneminen**: Kaikissa oppimateriaaleissa otettu käyttöön looginen etenemisjärjestys
- **Sisällön esitystapa**: Koriste-elementit poistettu ja korvattu selkeällä, ammattimaisella muotoilulla
- **Linkkirakenne**: Kaikki sisäiset linkit päivitetty tukemaan uutta navigointijärjestelmää

#### Parannettu
- **Käytettävyys**: Emoji-riippuvuudet poistettu näytönlukijoiden yhteensopivuuden parantamiseksi
- **Ammattimainen ulkoasu**: Selkeä, akateeminen esitystapa, joka soveltuu yritysten oppimiseen
- **Oppimiskokemus**: Rakenteinen lähestymistapa, jossa jokaisella oppitunnilla on selkeät tavoitteet ja tulokset
- **Sisällön järjestely**: Aiheiden välinen looginen eteneminen ja yhteys parantunut

### [v1.0.0] - 2025-09-09

#### Ensijulkaisu – kattava AZD-oppimisrepositorio

#### Lisätty
- **Dokumentaation perusrakenne**
  - Kattava aloitusopassarja
  - Kattava käyttöönotto- ja valmisteludokumentaatio
  - Yksityiskohtaiset vianmääritysresurssit ja virheenkorjausoppaat
  - Käyttöönottoa edeltävät validointityökalut ja -menettelyt

- **Aloitusmoduuli**
  - AZD:n perusteet: keskeiset käsitteet ja terminologia
  - Asennusopas: alustakohtaiset asennusohjeet
  - Määritysopas: ympäristön määritys ja todennus
  - Ensimmäisen projektin opastus: vaiheittainen käytännön oppiminen

- **Käyttöönotto- ja valmistelumoduuli**
  - Käyttöönotto-opas: kattava työnkulun dokumentaatio
  - Valmisteluopas: infrastruktuuri koodina Bicepillä
  - Tuotantokäyttöönoton parhaat käytännöt
  - Monipalveluarkkitehtuurin mallit

- **Käyttöönottoa edeltävä validointimoduuli**
  - Kapasiteettisuunnittelu: Azure-resurssien saatavuuden validointi
  - SKU-valinta: kattavat ohjeet palvelutasojen valintaan
  - Käynnistystä edeltävät tarkistukset: automatisoidut validointiskriptit (PowerShell ja Bash)
  - Kustannusarviointi- ja budjetointityökalut

- **Vianmääritysmoduuli**
  - Yleiset ongelmat: usein kohdatut ongelmat ja niiden ratkaisut
  - Virheenkorjausopas: järjestelmälliset vianmääritysmenetelmät
  - Edistyneet diagnostiikkatekniikat ja -työkalut
  - Suorituskyvyn valvonta ja optimointi

- **Resurssit ja viitteet**
  - Komentojen pikaopas: keskeisten komentojen pikaohje
  - Sanasto: kattavat termien ja lyhenteiden määritelmät
  - Usein kysytyt kysymykset: yksityiskohtaiset vastaukset yleisiin kysymyksiin
  - Linkit ulkoisiin resursseihin ja yhteydet yhteisöihin

- **Esimerkit ja mallit**
  - Yksinkertaisen verkkosovelluksen esimerkki
  - Staattisen verkkosivuston käyttöönottomalli
  - Säilösovelluksen määritys
  - Tietokannan integrointimallit
  - Mikropalveluarkkitehtuurin esimerkit
  - Palvelimettomien funktioiden toteutukset

#### Ominaisuudet
- **Monialustatuki**: Asennus- ja määritysoppaat Windowsille, macOS:lle ja Linuxille
- **Useita taitotasoja**: Sisältö on suunniteltu opiskelijoista ammattikehittäjiin
- **Käytännönläheisyys**: Käytännön esimerkkejä ja todellisia tilanteita
- **Kattava sisältö**: Peruskäsitteistä edistyneisiin yritystason malleihin
- **Tietoturva etusijalla**: Tietoturvan parhaat käytännöt sisällytetty kaikkialle
- **Kustannusten optimointi**: Ohjeita kustannustehokkaisiin käyttöönottoihin ja resurssien hallintaan

#### Dokumentaation laatu
- **Yksityiskohtaiset koodiesimerkit**: Käytännöllisiä, testattuja koodiesimerkkejä
- **Vaiheittaiset ohjeet**: Selkeät ja käytännönläheiset ohjeet
- **Kattava virheenkäsittely**: Yleisten ongelmien vianmääritys
- **Parhaiden käytäntöjen integrointi**: Alan standardit ja suositukset
- **Versioyhteensopivuus**: Ajantasainen uusimpien Azure-palveluiden ja azd-ominaisuuksien kanssa

## Suunnitellut tulevat parannukset

### Versio 3.1.0 (Suunnitteilla)
#### Tekoälyalustan laajentaminen
- **Tuki useille malleille**: Integrointimallit Hugging Facea, Azure Machine Learningia ja mukautettuja malleja varten
- **Tekoälyagenttikehykset**: Mallit LangChain-, Semantic Kernel- ja AutoGen-käyttöönottoihin
- **Edistyneet RAG-mallit**: Azure AI Searchin lisäksi tarjolla olevat vektoritietokantavaihtoehdot (Pinecone, Weaviate jne.)
- **Tekoälyn havainnoitavuus**: Parannettu mallien suorituskyvyn, tunnusten käytön ja vastausten laadun valvonta

#### Kehittäjäkokemus
- **VS Code -laajennus**: Integroitu AZD- ja Microsoft Foundry -kehityskokemus
- **GitHub Copilot -integraatio**: Tekoälyavusteinen AZD-mallien luonti
- **Vuorovaikutteiset opastukset**: Käytännön koodaus- ja harjoitustehtäviä, joissa tekoälyskenaariot validoidaan automaattisesti
- **Videosisältö**: Täydentäviä video-opastuksia visuaalisille oppijoille, painopisteenä tekoälyn käyttöönotot

### Versio 4.0.0 (Suunnitteilla)
#### Yritystason tekoälymallit
- **Hallintakehys**: Tekoälymallien hallinta, vaatimustenmukaisuus ja auditointijäljet
- **Moniasiakasympäristöjen tekoäly**: Mallit useiden asiakkaiden palvelemiseen eristetyillä tekoälypalveluilla
- **Tekoälyn käyttöönotto reunalla**: Integrointi Azure IoT Edgen ja säilöinstanssien kanssa
- **Hybridipilven tekoäly**: Monipilvi- ja hybridikäyttöönottomallit tekoälykuormille

#### Edistyneet ominaisuudet
- **Tekoälyputkien automatisointi**: MLOps-integrointi Azure Machine Learning -putkiin
- **Edistynyt tietoturva**: Nollaluottamusmallit, yksityiset päätepisteet ja edistynyt uhkien torjunta
- **Suorituskyvyn optimointi**: Edistyneet viritys- ja skaalausstrategiat suuren läpimenon tekoälysovelluksille
- **Maailmanlaajuinen jakelu**: Tekoälysovellusten sisällönjakelu- ja reunavälimuistimallit

### Versio 3.0.0 (Suunnitteilla) – korvattu nykyisellä julkaisulla
#### Ehdotetut lisäykset – toteutettu nyt versiossa v3.0.0
- ✅ **Tekoälyyn keskittyvä sisältö**: Kattava Microsoft Foundry -integraatio (Valmis)
- ✅ **Vuorovaikutteiset opastukset**: Käytännön tekoälytyöpajan laboratorio (Valmis)
- ✅ **Edistynyt tietoturvamoduuli**: Tekoälykohtaiset tietoturvamallit (Valmis)
- ✅ **Suorituskyvyn optimointi**: Tekoälykuormien viritysstrategiat (Valmis)

### Versio 2.1.0 (Suunniteltu) Osittain toteutettu versiossa v3.0.0
#### Pienet parannukset – osa valmistunut tässä julkaisussa
- ✅ **Lisäesimerkit**: Tekoälypainotteiset käyttöönoton skenaariot (Valmis)
- ✅ **Laajennettu usein kysyttyjen kysymysten osio**: Tekoälyyn liittyviä kysymyksiä ja vianmääritystä (Valmis)
- **Työkalujen integrointi**: Parannetut IDE- ja editori-integrointioppaat
- ✅ **Valvonnan laajentaminen**: Tekoälyyn liittyvät valvonta- ja hälytysmallit (Valmis)

#### Suunniteltu tulevaan julkaisuun
- **Mobiiliystävällinen dokumentaatio**: Mukautuva rakenne mobiililaitteilla opiskeluun
- **Offline-käyttö**: Ladattavat dokumentaatiopaketit
- **Parannettu IDE-integrointi**: VS Code -laajennus AZD- ja tekoälytyönkulkuihin
- **Yhteisön koontinäyttö**: Yhteisön reaaliaikaiset mittarit ja osallistumisen seuranta

## Muutoslokin päivittäminen

### Muutoksista ilmoittaminen
Kun teet muutoksia tähän tietovarastoon, varmista, että muutoslokimerkinnät sisältävät seuraavat tiedot:

1. **Versionumero**: Noudattaa semanttista versiointia (major.minor.patch)
2. **Päivämäärä**: Julkaisu- tai päivityspäivämäärä muodossa YYYY-MM-DD
3. **Luokka**: Lisätty, Muutettu, Vanhentunut, Poistettu, Korjattu, Tietoturva
4. **Selkeä kuvaus**: Lyhyt kuvaus tehdyistä muutoksista
5. **Vaikutusten arviointi**: Miten muutokset vaikuttavat nykyisiin käyttäjiin

### Muutostyypit

#### Lisätty
- Uudet ominaisuudet, dokumentaation osiot tai valmiudet
- Uudet esimerkit, mallit tai oppimateriaalit
- Lisätyt työkalut, komentosarjat tai apuohjelmat

#### Muutettu
- Olemassa olevien toimintojen tai dokumentaation muutokset
- Selkeyttä tai paikkansapitävyyttä parantavat päivitykset
- Sisällön tai rakenteen uudelleenjärjestely

#### Vanhentunut
- Ominaisuudet tai toimintatavat, joista ollaan luopumassa
- Dokumentaation osiot, joiden poistaminen on suunniteltu
- Menetelmät, joille on parempia vaihtoehtoja

#### Poistettu
- Ominaisuudet, dokumentaatio tai esimerkit, jotka eivät enää ole ajankohtaisia
- Vanhentuneet tiedot tai käytöstä poistuneet toimintatavat
- Päällekkäinen tai yhdistetty sisältö

#### Korjattu
- Dokumentaation tai koodin virheiden korjaukset
- Ilmoitettujen ongelmien ratkaisut
- Paikkansapitävyyden tai toimivuuden parannukset

#### Tietoturva
- Tietoturvaan liittyvät parannukset tai korjaukset
- Tietoturvan parhaiden käytäntöjen päivitykset
- Tietoturva-aukkojen korjaaminen

### Semanttisen versioinnin ohjeet

#### Pääversio (X.0.0)
- Taaksepäin yhteensopimattomat muutokset, jotka edellyttävät käyttäjältä toimenpiteitä
- Sisällön tai rakenteen merkittävä uudelleenjärjestely
- Muutokset, jotka muuttavat perustavanlaatuista lähestymistapaa tai menetelmää

#### Aliversio (X.Y.0)
- Uudet ominaisuudet tai lisätty sisältö
- Parannukset, jotka säilyttävät taaksepäin yhteensopivuuden
- Lisäesimerkit, työkalut tai resurssit

#### Korjausversio (X.Y.Z)
- Virheiden ja puutteiden korjaukset
- Pienet parannukset olemassa olevaan sisältöön
- Selvennykset ja pienet parannukset

## Yhteisön palaute ja ehdotukset

Kannustamme aktiivisesti yhteisöä antamaan palautetta tämän oppimisresurssin parantamiseksi:

### Palautteen antaminen
- **GitHub-ongelmat**: Ilmoita ongelmista tai ehdota parannuksia (Myös tekoälyyn liittyvistä ongelmista voi ilmoittaa)
- **Discord-keskustelut**: Jaa ideoita ja osallistu Microsoft Foundry -yhteisön toimintaan
- **Pull-pyynnöt**: Tee suoria parannuksia sisältöön, erityisesti tekoälymalleihin ja -oppaisiin
- **Microsoft Foundry Discord**: Osallistu #Azure-kanava AZD- ja tekoälykeskusteluille
- **Yhteisöfoorumit**: Osallistu laajempiin Azure-kehittäjien keskusteluihin

### Palauteluokat
- **Tekoälysisällön paikkansapitävyys**: Tekoälypalvelujen integrointi- ja käyttöönottotietojen korjaukset
- **Oppimiskokemus**: Ehdotuksia tekoälykehittäjien oppimispolun parantamiseksi
- **Puuttuva tekoälysisältö**: Pyyntöjä lisätä tekoälymalleja, toimintatapoja tai esimerkkejä
- **Helppokäyttöisyys**: Parannukset erilaisten oppimistarpeiden huomioimiseksi
- **Tekoälytyökalujen integrointi**: Ehdotuksia tekoälykehityksen työnkulun parempaan integrointiin
- **Tuotantokäytön tekoälymallit**: Pyyntöjä yritystason tekoälyn käyttöönottomalleista

### Vastaussitoumus
- **Ongelmiin vastaaminen**: Ilmoitettuihin ongelmiin vastataan 48 tunnin kuluessa
- **Ominaisuuspyynnöt**: Arviointi viikon kuluessa
- **Yhteisön osallistuminen**: Tarkastelu viikon kuluessa
- **Tietoturvaongelmat**: Käsitellään välittömänä prioriteettina ja nopeutetulla vasteajalla

## Ylläpitoaikataulu

### Säännölliset päivitykset
- **Kuukausittaiset tarkistukset**: Sisällön paikkansapitävyys ja linkkien toimivuuden tarkistus
- **Neljännesvuosittaiset päivitykset**: Merkittävät lisäykset ja parannukset sisältöön
- **Puolivuosittaiset tarkistukset**: Kattava uudelleenjärjestely ja parantaminen
- **Vuosittaiset julkaisut**: Pääversion päivitykset, joihin sisältyy merkittäviä parannuksia

### Valvonta ja laadunvarmistus
- **Automaattinen testaus**: Koodiesimerkkien ja linkkien säännöllinen tarkistus
- **Yhteisön palautteen huomioiminen**: Käyttäjien ehdotusten säännöllinen sisällyttäminen
- **Teknologiapäivitykset**: Yhteensopivuus uusimpien Azure-palveluiden ja azd-julkaisujen kanssa
- **Helppokäyttöisyyden auditoinnit**: Osallistavan suunnittelun periaatteiden säännöllinen tarkistus

## Versiotukikäytäntö

### Nykyisen version tuki
- **Uusin pääversio**: Täysi tuki ja säännölliset päivitykset
- **Edellinen pääversio**: Tietoturvapäivitykset ja kriittiset korjaukset 12 kuukauden ajan
- **Vanhat versiot**: Vain yhteisön tarjoama tuki, ei virallisia päivityksiä

### Siirtymisohjeet
Kun pääversio julkaistaan, tarjoamme seuraavat:
- **Siirtymisoppaat**: Vaiheittaiset siirtymisohjeet
- **Yhteensopivuushuomiot**: Tiedot taaksepäin yhteensopimattomista muutoksista
- **Työkalutuki**: Komentosarjat tai apuohjelmat, jotka helpottavat siirtymistä
- **Yhteisön tuki**: Erilliset foorumit siirtymistä koskeville kysymyksille

---

**Siirtyminen**
- **Edellinen oppitunti**: [Opas](resources/study-guide.md)
- **Seuraava oppitunti**: Palaa kohteeseen [Päätason README-tiedosto](README.md)

**Pysy ajan tasalla**: Seuraa tätä tietovarastoa saadaksesi ilmoituksia uusista julkaisuista ja oppimateriaalien tärkeistä päivityksistä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->