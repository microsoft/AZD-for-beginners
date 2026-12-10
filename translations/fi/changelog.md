# Muutosloki – AZD for Beginners

## Johdanto

Tässä muutoslokissa dokumentoidaan AZD for Beginners -repositoriossa tehdyt merkittävät muutokset, päivitykset ja parannukset. Noudatamme semanttisen versioinnin periaatteita ja ylläpidämme tätä lokia, jotta käyttäjät näkevät, mikä versioiden välillä on muuttunut.

## Oppimistavoitteet

Tutustumalla tähän muutoslokiin voit:
- pysyä ajan tasalla uusista ominaisuuksista ja sisällöstä
- ymmärtää olemassa olevaan dokumentaatioon tehdyt parannukset
- seurata virheenkorjauksia ja korjauksia tietojen paikkansapitävyyden varmistamiseksi
- seurata oppimateriaalien kehitystä ajan mittaan

## Oppimistulokset

Muutoslokimerkintöjen lukemisen jälkeen pystyt:
- tunnistamaan uudet oppimissisällöt ja -resurssit
- ymmärtämään, mitä osioita on päivitetty tai parannettu
- suunnittelemaan oppimispolkusi ajantasaisimpien materiaalien perusteella
- antamaan palautetta ja ehdotuksia tulevia parannuksia varten

## Versiohistoria

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry -laajennuksen versio 1.0 on nyt yleisesti saatavilla

Versio `microsoft.foundry` 1.0-paketti on **julkaistu ja yleisesti saatavilla**, kuten ilmoitettiin [5. marraskuuta 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurssilla opetetaan nyt julkaistua GA-työnkulkua tulevan julkaisun sijaan. Aloita AZD:n käytön opettelu **versiolla 1.37.0 tai uudemmalla** ja `azd ext install microsoft.foundry`.

#### Tämän kurssipäivityksen sisältö
- Englanninkielisissä ohjeissa GA-paketti on oletusarvoinen asennustapa, ja niissä esitellään sen seitsemän itsenäisesti versioitua ydinlaajennusta.
- Mukana on [isännöidyn agentin vaiheittainen opas](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) joka käsittelee Python Agent Frameworkin Responses API -esimerkkiä, nykyistä uv-versiota, Python 3.13:a tai uudempaa, uutta/aiemmin luodun projektin valintaa, mallin uudelleenkäyttöä ja `azure.yaml`.
- Paikallisesta pilveen etenevä työnkulku kattaa Agent Inspector -testauksen, Azure-pohjaisten mallikutsujen kustannukset, etänä tehtävät koodikoosteet, käyttöönotetun ratkaisun kutsumisen, pilvipohjaisen jäljityksen, käyttöönoton esikatselun, lokit ja diagnostiikan.
- Erillisissä arviointiohjeissa käsitellään tietojoukkojen luomista ja tarkastelua/arviointikriteeristöjä, nimetyn arvioinnin määrittämistä, resurssien rekisteröintiä ja tulosten tarkastelua. Vanhemmat arvioinnin/optimointiohjeet ovat edelleen migraatiohistoriaa, eivät nykyisen julkaisuversion perustaso.
- Foundryn CI/CD-ohjeistus kattaa suorittimen laajennuksen asennuksen, todennetun käyttöönoton, arviointiresurssien/käyttöoikeudet ja nimenomaisen laatutarkistuksen.
- Siivousohjeissa erotellaan vasta luodut ja uudelleenkäytetyt Foundry-projektit. Työpajan linkki vie erilliseen GA-harjoitukseen korvaamatta sen esimerkkikohtaisia testejä.
- Kurssin navigointi, oppimistavoitteet, asennuksen ennakkovaatimukset, lunttilappu, usein kysytyt kysymykset ja opiskeluopas vastaavat GA-työnkulkua. Automaattisesti luotuja käännöksiä ei muokata käsin.

#### Tarkastelun laajuus
- Perustuu GA-julkaisutiedotteeseen, linkitettyihin Microsoft Learn -ohjeisiin ja ylemmän tason esimerkkimäärityksiin. Azure-resurssien luontia, käyttöönottoa, mallin kutsumista tai arviointia ei tehty käytännössä.
- Paketti-GA ei tarkoita, että kaikki valinnaiset ominaisuudet, erilliset laajennukset tai SDK:t olisivat yleisesti saatavilla, eikä se takaa esimerkkien soveltuvuutta tuotantoon.

### [v3.24.0]- 2026-11-04

#### Korjattu
- Korjattiin englanninkielisen kurssin navigointi, siirrettyjen sivujen polut, puuttuvat ankkurit ja vanhentuneet ulkoiset viittaukset, mukaan lukien luvun 2 linkki tuotantokäytön tekoälyoppaaseen.
- Ohjeet tarkistettiin suhteessa julkaistuihin versioihin AZD 1.37.2, agents 1.0.0-beta.23 ja evaluations 1.0.0-beta.2. Erillinen `azd ai eval` työnkulku ja optimointimäärityksen migraatio dokumentoitiin.
- Korjattiin virheelliset CLI-liput, todennuksen rajat, selkokieliset ympäristömuuttujien/salaisuuksia koskevat ohjeet, infrastruktuuripäivitykset, mallimääritykset ja tuhoisat palautusesimerkit.
- Työpaja päivitettiin nykyisen AI Agents -esimerkin mukaiseksi. Päivitys kattaa todelliset hookit, määritysten syötteet, arviointitestit, red teaming -aloituskohdat ja havainnoitavuuden.
- Esimerkkien toteutusta koskevat väitteet korjattiin, ja niihin liittyvät sovelluksen/infrastruktuurin/määritysongelmat korjattiin. Vähittäiskaupan arkkitehtuurimateriaali erotetaan selvästi täydellisestä toimivasta sovelluksesta.
- CodeQL:n kielimatriisi palautettiin, kehityssäilöön valittiin tuettu Node.js 24, ja asennuksen tarkistustyökalut saatiin ilmoittamaan epäonnistuneista versiokomennoista.

#### Lisättiin
- vain englanninkielinen offline-linkkien/ankkuritarkistin, regressiotestit ja dokumentaation työnkulku, joka myös kokoaa työpajan tiukassa tilassa. Automaattisesti luodut käännökset ja käännetyt kuvat on rajattu pois.

#### Validoinnin laajuus
- Lähdekoodin, syntaksin, määritysten, paikallisen toiminnan ja verkkolinkkien tarkistukset eivät osoita, että Azure-käyttöönotto onnistuisi tai että kiintiöt, RBAC, alueellinen mallien saatavuus, laskutus, tietoturvan vaatimustenmukaisuus tai tuotantovalmius olisivat kunnossa.
- Alla olevat vanhemmat merkinnät ovat historiatietoja, eivät nykyisiä komento- tai julkaisuohjeita.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 -päivitys: versioiden ajantasaisuuden päivitys
**Tässä versiossa kurssi validoidaan uudelleen suhteessa versioon `azd` `1.27.1` (heinäkuu 2026, uusin vakaa julkaisu) ja nykyiseen esikatseluvaiheen AI agent -laajennukseen `azure.ai.agents` `1.0.0-beta.5`, jolloin kaikki ”validoitu suhteessa” -ilmoitukset päivitetään 1.26.0-, 1.27.0- ja 1.27.1-julkaisujen jälkeen.**

#### Muutettu
- **✅ Validoinnin perustaso päivitetty** ajankohdasta `azd 1.25.6` (kesäkuu 2026) ajankohtaan `azd 1.27.1` (heinäkuu 2026) päätason README-tiedostossa, kaikkien lukujen README-tiedostoissa, luvun 1 kehityssäilöä käsittelevässä oppitunnissa (mukaan lukien kiinnitettyjen versioiden esimerkit), luvun 4 mukautettujen mallipohjien oppitunnissa, luvun 5 moniagenttioppitunnissa ja työpajan dokumenteissa
- **🤖 Luvun 2 perustaso päivitetty** ajankohdasta `azd 1.23.12` (maaliskuu 2026) ajankohtaan `azd 1.27.1` kaikkialla `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, ja `microsoft-foundry-integration.md`validointihuomautusten päivämäärät päivitetty muotoon 2026-07-13
- **🧩 AI agent -laajennus päivitetty** versiosta `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` nykyiseen `1.0.0-beta.5` julkaisuun luvun 2 README-tiedostossa ja `agents.md`
- **🧪 Työpajan validointiesimerkin** (`azd version` tuloste) päivitetty vastaamaan versiota `1.27.1`

#### Huomioita olennaisista azd-julkaisuista (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functionsin tuki Flex Consumption -käyttömallissa, `azd config sub-filter` tilauskohtaiset suodattimet, itsenäiset laajennuspaketit (`azd x pack --bundle`)sekä `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry -projektien mallintaminen/agentit suoraan kohteessa `azure.yaml` (ilman Bicepiä/alustus ilman Terraformia), App Servicen säilöönottotuki (`host: appservice` + `language: docker`)suora `-s/--source` komennoille `azd extension` ja `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` lippu kohteelle `azd extension install`, vanhentuneet mallit rajattu oletusarvoisesti pois luettelosta/kiintiökehotteet oletusarvoisesti sekä useita virheenkorjauksia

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

#### Aloittelijoiden puutteiden paikkaaminen #2: mallien luonti, kehityssäilöt, Pulumi, Azure DevOps, palvelun pään käyttäjät ja muuta
**Tässä versiossa paikataan azd-coverage-analyysissä esiin tulleet jäljellä olevat keskitason puutteet: omien mallien luonti ja julkaiseminen, toistettavat kehityssäilö-/Codespaces-ympäristöt, Pulumi-infrastruktuurin tarjoaja, Azure DevOpsin CI-/CD-opastus, palvelun pään käyttäjän todennus ja isäntävalintaa koskevat ohjeet (AKS:stä/Spring Appsista), `azd restore`/`azd package` selitykset, hookien virheenkäsittely sekä tiimin/jaettujen ympäristöjen käytännöt.**

#### Lisätty
- **🧱 Uusi luvun 4 oppitunti** `docs/chapter-04-infrastructure/custom-templates.md` — oman azd-mallin luominen: vaadittu rakenne (`azure.yaml`, `infra/`, `src/`), `metadata.template` kenttä, infrastruktuurin parametrisointi käyttämällä `uniqueString()` resurssitunnusta ja `azd-env-name` tunnistetta, paikallinen testaus komennolla `azd init --template <local-path>`, julkaiseminen GitHubiin ja lähettäminen Awesome AZD -galleriaan
- **📦 Uusi luvun 1 oppitunti** `docs/chapter-01-foundation/dev-containers.md` — toistettavat azd-ympäristöt kehityssäilöjen ja GitHub Codespacesin avulla: minimaalinen `.devcontainer/devcontainer.json` käyttämällä virallista `ghcr.io/azure/azure-dev/azd` ominaisuutta, kielikohtaisia ominaisuuksia, `docker-in-docker` säilöisännille ja `azd auth login --use-device-code` etäkirjautumiseen
- **🧩 Pulumi ja azd** -osio kohteessa `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi-kansiorakenne, azd-ympäristöihin yhdistetyt pinot, pakolliset tulosteet/tunnisteiden käyttö ja sama `azd up` / `azd down` työnkulku
- **🎯 Isännän valintaohjeet** kohteessa `docs/chapter-04-infrastructure/provisioning.md` — aloittelijaystävällinen vertailu vaihtoehdoista `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ja `springapp`, sekä ohjeita siitä, milloin kannattaa valita AKS tai Azure Spring Apps
- **🛠️ Azure DevOpsin CI/CD-opastus** kohteessa `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, työyhteys workload identity federationin avulla (OIDC), luotu `azure-dev.yml`ja muuttujaryhmän määritys
- **🔑 Palvelun pään käyttäjät (kuvio 4)** lisätty kohteeseen `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, ei-vuorovaikutteinen `azd auth login` asiakassalaisuudella verrattuna federatiivisiin/OIDC-tunnistetietoihin, niiden käyttöajankohdat ja tunnistetietojen turvallinen tallennus
- **🪝 Hookien virheenkäsittely** aliosio kohteessa `docs/chapter-04-infrastructure/deployment-guide.md` — poistumiskoodit ja `set -e`, `continueOnError`, hookien erillistestaus käyttämällä `azd hooks run`, käyttöjärjestelmäkohtaiset komentotulkit ja `--debug`
- **👥 Tiimin / jaetut ympäristöt** -osio kohteessa `docs/chapter-03-configuration/configuration.md` — mitä kuuluu kohteeseen `.azure/`, mitä lisätään gitignoreen, kehittäjäkohtaiset ympäristöt, `azd env list`/`select`ja ympäristöarvojen välittäminen CI:ssä/CD:ssä
- **🧰 `azd restore` sekä laajennetut `azd package`** selitykset kohteessa `resources/cheat-sheet.md` — riippuvuuksien palauttaminen ja käyttöönotettavan artefaktin kokoaminen ilman käyttöönottoa

#### Muutettu
- **🧭 Luvun 4 oppituntitaulukko** päivitetty sisältämään uuden ”Oman mallin luominen” -oppitunnin (oppitunti 3)
- **🧭 Luvun 1 oppituntitaulukko** päivitetty sisältämään uuden ”Kehityssäilöt ja Codespaces” -oppitunnin (oppitunti 5); navigoinnin alatunnisteet linkitetty toisiinsa kohteiden `bring-your-own-app.md` ja `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Aloittelijoiden puutteiden paikkaaminen: käytännön moniagenttioppitunti, ”Tuo oma sovelluksesi”, Terraform ja CI/CD-opastus
**Tässä versiossa paikataan täydellisen aloittelijanoppaan suurimmat puutteet lisäämällä kaksi uutta käytännönläheistä oppituntia (käyttöönotettavan moniagenttiesimerkin opastus ja azd:n lisääminen olemassa olevaan sovellukseen), aloittelijaystävällinen johdanto hookeihin, Terraform ja azd -osio, vaiheittainen GitHub Actions -putken opastus, selitys uusille esikatselulaajennuksille ja selkeä käyttöönoton varmistuksen tarkistuslista.**

#### Lisätty
- **🤝 Uusi luvun 5 oppitunti** `docs/chapter-05-multi-agent/multi-agent-basics.md` — käytännönläheinen, käyttöönotettava kahden agentin opastus (orkestroija + erikoisagentit) käyttämällä todellista mallia (`contoso-creative-writer`), jossa käsitellään moniagenttijärjestelmän käyttötarkoituksia, `azd up` työnkulkua, käyttöönotettujen resurssien ymmärtämistä, agenttien välistä jäljitystä, mukauttamista ja siivousta
- **📦 Uusi luvun 1 oppitunti** `docs/chapter-01-foundation/bring-your-own-app.md` — azd:n lisääminen olemassa olevaan projektiin komennolla `azd init` (”käytä nykyisen hakemiston koodia”), kohteen ymmärtäminen `azure.yaml` ja `infra/`, `azd infra generate`, isännän tunnistus ja käyttöönotto komennolla `azd up`
- **🌐 Terraform ja azd** -osio lisätty kohteeseen `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` määritys, `.tf` kansiorakenne, pakolliset `AZURE_*` tulosteet ja `azd-env-name` tunnisteiden käyttö sekä sama `azd up` / `azd down` työnkulku (korjaa puutteen, jossa Terraform-tukea väitettiin olevan, mutta esimerkissä näytettiin vain Bicep)
- **⚙️ GitHub Actionsin vaiheittainen läpikäynti** kohdassa `docs/chapter-08-production/production-ai-practices.md` — GitHub-repositoriosta automatisoituihin käyttöönottoihin: `azd pipeline config`, OIDC-liitetyt tunnistetiedot (ei tallennettuja salaisuuksia), luotu `azure-dev.yml`, sekä salaisuuksia ja muuttujia koskevat ohjeet
- **🪝 Aloittelijoille suunnattu ”Uusi hookien parissa?” -johdanto** kohdassa `docs/chapter-04-infrastructure/deployment-guide.md` — mikä hook on, hook-vaiheiden taulukko, ensimmäinen yksinkertainen hook ja hookien manuaalinen suorittaminen komennolla `azd hooks run`
- **✅ "Käyttöönoton vahvistamisen tarkistuslista”** lisätty vaiheen 5 kohtaan `docs/chapter-01-foundation/first-project.md` — savutesti, terveystarkistuspisteen tarkistus ja selkeät onnistumiskriteerit
- **🧩 Uusien esikatselulaajennusten selitys** `azure.ai.skills` ja `azure.ai.connections` (mitä ne ovat ja milloin niitä kannattaa käyttää) kohdassa `docs/chapter-08-production/production-ai-practices.md`

#### Muutettu
- **🧭 Luvun 5 oppituntitaulukko** korjattu: `multi-agent-basics.md` on nyt oppitunti 1 (ainoa täysin käytännönläheinen oppitunti), ja samalla on selkeästi kerrottu, että oppitunti 2 on luvussa 6 ja Retail-skenaario on arkkitehtuurisuunnitelma, ei yhdellä komennolla käytettävä mallipohja
- **🧭 Luvun 1 oppituntitaulukkoon** on nyt lisätty uusi ”Tuo oma sovelluksesi” -oppitunti (oppitunti 4)
- **🔗 Navigoinnin alatunnisteet** päivitetty: `first-project.md` linkittää nyt eteenpäin kohtaan `bring-your-own-app.md`

#### Korjattu
- **🧱 Korjattu Terraform-tuen ”mainittu mutta puuttuva” aukko** — kurssilla viitattiin aiemmin Terraform-tukeen esittelemättä sitä
- **🔀 Korjattu harhaanjohtavat luvun 5 ristiviittaukset** joista sai virheellisen käsityksen, että käytettävissä olisi täysi moniagenttitoteutus, vaikka kyseessä oli vain arkkitehtuurisuunnitelma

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
**Tässä versiossa kurssi on tarkistettu vastaamaan versiota `azd` `1.25.6` (kesäkuun 2026) sekä `azure.ai.agents` `0.1.40-preview` laajennusta; tekoälyohjeistus kattaa nyt agentin luonnin sijaan agentin koko elinkaaren (testaa → arvioi → optimoi → tarkastele → poista), esittelee uuden `azure.ai.skills` ja `azure.ai.connections` esikatselulaajennukset sekä huomauttaa tuotenimen muutoksesta ”.NET Aspire” → ”Aspire”..**

#### Lisätty
- **🔁 Agentin koko elinkaaren kattava sisältö** aloittelijoille ja tekoälyinsinööreille eri puolille dokumentaatiota:
  - `docs/chapter-01-foundation/azd-basics.md` — elinkaaritaulukko (luo runko → testaa → mittaa → paranna → tarkastele → siivoa) lisätty Laajennukset ja tekoälykomennot -osioon
  - `docs/chapter-08-production/production-ai-practices.md` — uusi Agentin elinkaaren hallinta -osio, joka käsittelee aiheita `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, sekä `delete --force`
  - `resources/cheat-sheet.md` — laajennetut tekoälyagentin komennot, mukaan lukien `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, sekä `delete --force`
- **🧩 Uudet esikatselulaajennukset** dokumentoitu: `azure.ai.skills` (uudelleenkäytettävät agenttitaidot) ja `azure.ai.connections` (Foundry-yhteydet) lisätty laajennustaulukkoon ja pikaoppaaseen
- **⏱️ Vastausajan ohjeistus** — `azd ai agent invoke` esimerkeissä mainitaan nyt, että tuloste näyttää kokonaisviiveen ja ajan ensimmäiseen tavuun
- **📌 Versiobanneri** juurihakemiston README-tiedostossa ohjaa oppijoita tutustumaan kohteisiin `azd version` ja `azd upgrade`

#### Muutettu
- **✅ Vahvistuksen perustaso päivitetty** ajankohdasta `azd 1.23.12` (maaliskuu 2026) ajankohtaan `azd 1.25.6` (kesäkuu 2026) kaikissa lukujen README-tiedostoissa ja työpajadokumenteissa
- **🤖 Luvun 2 laajennushuomautus** päivitetty arvosta `azure.ai.agents` `0.1.18-preview` arvoon `0.1.40-preview`
- **🧪 Työpajan vahvistusesimerkin** (`azd version` tuloste) päivitetty muotoon `1.25.6`
- **🧭 README-tiedoston ”Mitä uutta azd:ssä tänään”"** päivitetty korostamaan agentin koko elinkaarta, uusia tekoälylaajennuksia ja viimeaikaisia käytettävyyttä parantavia korjauksia (`azd init` idempotenssi, `azd auth login` vanhentuneiden tunnisteiden tyhjennys, `azd tool` ensimmäisen käynnistyskerran kehote)
- **📖 Luvun 2 agents.md-tiedosto (Vaihtoehto 4)** ohjaa nyt oppijat käyttöönoton jälkeisiin elinkaarikomentoihin sen sijaan, että sisältö päättyisi kohtaan `azd up`

#### Korjattu
- **🏷️ Tuotenimitys** — lisätty huomautus Aspire-brändiuudistuksesta (”.NET Aspire” on nyt yksinkertaisesti ”Aspire”); azd:n Aspire-tuki ei ole muuttunut
- **🔎 Julkaisun reaaliaikainen vahvistus** vahvistettu Azure Developer CLI:n julkaisutietosyötteestä: vakaa CLI-versio `1.25.6` (2026-06-12) ja `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### Aloittelijoiden perehdytyksen selvennykset, asennuksen vahvistus ja AZD-komentojen viimeistely
**Tämä versio jatkaa AZD 1.23:n vahvistuskierrosta aloittelijoille suunnatulla dokumentaatiopäivityksellä: se selventää AZD-keskeisiä todennusohjeita, lisää paikallisen asennuksen vahvistuskomentosarjat, tarkistaa tärkeät komennot käytössä olevasta AZD CLI:stä ja poistaa viimeiset vanhentuneet englanninkielisen lähteen komentoviittaukset muualta kuin muutoslokista.**

#### Lisätty
- **🧪 Aloittelijoiden asennuksen vahvistuskomentosarjat** komentojen `validate-setup.ps1` ja `validate-setup.sh` avulla oppijat voivat tarkistaa tarvittavat työkalut ennen luvun 1 aloittamista
- **✅ Asennuksen ennakkotarkistusvaiheet** juurihakemiston README-tiedostoon ja luvun 1 README-tiedostoon, jotta puuttuvat edellytykset havaitaan ennen `azd up`

#### Muutettu
- **🔐 Aloittelijoiden todennusohjeistus** perustuu nyt johdonmukaisesti `azd auth login` AZD-työnkulkujen ensisijaisena tapana, ja `az login` mainitaan valinnaisena, paitsi jos Azure CLI -komentoja käytetään suoraan
- **📚 Luvun 1 perehdytyskulku** ohjaa nyt tarkistamaan paikallisen asennuksen ennen asennusta, todennusta ja ensimmäisen käyttöönoton vaiheita
- **🛠️ Tarkistustyökalun viestit** erottelevat nyt selkeästi estävät vaatimukset valinnaisista Azure CLI -varoituksista AZD:tä käyttävien aloittelijoiden polulla
- **📖 Määritys-, vianmääritys- ja esimerkkidokumentaatio** erottelee nyt pakollisen AZD-todennuksen ja valinnaisen Azure CLI -sisäänkirjautumisen tilanteissa, joissa niitä aiemmin esiteltiin ilman asiayhteyttä

#### Korjattu
- **📋 Jäljellä olleet englanninkielisen lähteen komentoviittaukset** päivitetty vastaamaan nykyisiä AZD-komentomuotoja, mukaan lukien `azd config show` pikaoppaassa ja `azd monitor --overview` kohdassa, jossa oli tarkoitus esitellä Azure-portaalin yleiskatsaus
- **🧭 Luvun 1 aloittelijoille suunnattuja väitteitä** lievennetty, jotta ei luvata virheettömyyttä tai palautustoimintaa kaikissa mallipohjissa ja Azure-resursseissa
- **🔎 CLI:n reaaliaikainen vahvistus** vahvisti nykyisen tuen seuraaville: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`sekä `azd down --force --purge`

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

#### AZD 1.23.12:n vahvistus, työpajaympäristöjen laajennus ja tekoälymallien päivitys
**Tässä versiossa dokumentaatio on tarkistettu versiota vasten `azd` `1.23.12`, vanhentuneet AZD-komentoesimerkit on päivitetty, tekoälymallien ohjeistus on mukautettu nykyisiin oletusarvoihin ja työpajan ohjeet on laajennettu GitHub Codespacesin lisäksi tukemaan kehityssäilöjä ja paikallisia klooneja.**

#### Lisätty
- **✅ Vahvistusta koskevat huomautukset keskeisiin lukuihin ja työpajadokumentteihin** jotta oppijat tietävät, millä AZD-perustasolla sisältö on testattu, ja voivat huomioida uudemmat tai vanhemmat CLI-versiot
- **⏱️ Käyttöönoton aikakatkaisua koskevat ohjeet** pitkäkestoisille tekoälysovellusten käyttöönotoille, joissa käytetään komentoa `azd deploy --timeout 1800`
- **🔎 Laajennusten tarkasteluvaiheet** komennolla `azd extension show azure.ai.agents` tekoälyn työnkulkudokumenteissa
- **🌐 Laajemmat työpajaympäristöjä koskevat ohjeet** GitHub Codespacesista, kehityssäilöistä ja paikallisista klooneista, joissa käytetään MkDocsia

#### Muutettu
- **📚 Lukujen esittely-README-tiedostot** mainitsevat nyt johdonmukaisesti, että sisältö on vahvistettu versiolla `azd 1.23.12` perustan, määrityksen, infrastruktuurin, moniagenttijärjestelmien, käyttöönoton valmistelun, vianmäärityksen ja tuotannon osioissa
- **🛠️ AZD-komentoviittaukset** päivitetty kautta dokumentaation vastaamaan nykyisiä muotoja:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` tai `azd env get-value(s)` asiayhteyden mukaan
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` kun tarkoitetaan Application Insightsin yleiskatsausta
- **🧪 Provision-esikatseluesimerkit** yksinkertaistettu nykyiseen tuettuun käyttötapaan, kuten `azd provision --preview` ja `azd provision --preview -e production`
- **🧭 Työpajan kulku** päivitetty niin, että oppijat voivat suorittaa harjoitukset Codespacesissa, kehityssäilössä tai paikallisessa kloonissa sen sijaan, että oletettaisiin käyttö vain Codespacesissa
- **🔐 Todennusohjeistus** suosittelee nyt ensisijaisesti komentoa `azd auth login` AZD-työnkuluissa, ja `az login` esitetään valinnaisena, kun Azure CLI -komentoja käytetään suoraan

#### Korjattu
- **🪟 Windowsin asennuskomennot** yhtenäistetty vastaamaan nykyistä `winget` paketin kirjainkokoa asennusoppaassa
- **🐧 Linuxin asennusohjeet** korjattu niin, etteivät ne enää sisällä tuettomien jakelukohtaisten `azd` paketinhallintaohjeita, vaan viittaavat tarvittaessa julkaisutiedostoihin
- **📦 Tekoälymalliesimerkit** päivitetty vanhoista oletuksista, kuten `gpt-35-turbo` ja `text-embedding-ada-002` nykyisiin esimerkkeihin, kuten `gpt-4.1-mini`, `gpt-4.1`, ja `text-embedding-3-large`
- **📋 Käyttöönotto- ja diagnostiikkakatkelmat** korjattu käyttämään nykyisiä ympäristö- ja tilakomentoja lokeissa, komentosarjoissa ja vianmääritysvaiheissa
- **⚙️ GitHub Actions -ohjeistus** päivitetty muodosta `Azure/setup-azd@v1.0.0` muotoon `Azure/setup-azd@v2`
- **🤖 MCP/Copilotin suostumusohjeistus** päivitetty muodosta `azd mcp consent` muotoon `azd copilot consent list`

#### Parannettu
- **🧠 Tekoälylukujen ohjeistus** selittää nyt paremmin esikatselusta riippuvaista `azd ai` toimintaa, vuokraajakohtaista kirjautumista, nykyisten laajennusten käyttöä ja päivitettyjä mallien käyttöönoton suosituksia
- **🧪 Työpajan ohjeet** käyttävät nyt realistisempia versioesimerkkejä ja selkeämpiä ympäristön määritysohjeita käytännön harjoituksiin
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

#### AZD AI CLI -komennot, sisällön tarkistus ja mallipohjien laajennus
**Tämä versio lisää `azd ai`, `azd extension`sekä `azd mcp` komentokattavuuden kaikissa tekoälyyn liittyvissä luvuissa, korjaa rikkoutuneet linkit ja vanhentuneen koodin tiedostossa agents.md, päivittää pikaoppaan ja uudistaa Example Templates -osion validoiduilla kuvauksilla ja uusilla Azure AI AZD -mallipohjilla.**

#### Lisätty
- **🤖 AZD AI CLI -sisältö** 7 tiedostoon (aiemmin vain luvussa 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Uusi Extensions and AI Commands -osio, jossa esitellään `azd extension`, `azd ai agent init`ja `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Vaihtoehto 4: `azd ai agent init` vertailutaulukko sisältäen (mallipohja- ja manifestilähestymistavan)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Aliosiot AZD Extensions for Foundry ja Agent-First Deployment
  - `docs/chapter-05-multi-agent/README.md` — Pika-aloitus esittelee nyt sekä mallipohjaan että manifestiin perustuvat käyttöönoton tavat
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Käyttöönotto-osio sisältää nyt myös `azd ai agent init` vaihtoehdon
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Aliosio AZD AI Extension Commands for Diagnostics
  - `resources/cheat-sheet.md` — Uusi AI & Extensions Commands -osio, jossa on `azd extension`, `azd ai agent init`, `azd mcp`ja `azd infra generate`
- **📦 Uudet AZD AI -esimerkkimallipohjat** hakemistoon `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG -keskustelusovellus, jossa on Blazor WebAssembly, Semantic Kernel ja puhekeskustelutuki
  - **azure-search-openai-demo-java** — Java RAG -keskustelusovellus, joka käyttää Langchain4J:tä ja ACA:ta/AKS-käyttöönottovaihtoehdot
  - **contoso-creative-writer** — Moniagenttinen luovan kirjoittamisen sovellus, joka käyttää Azure AI Agent Serviceä, Bing Groundingia ja Promptyä
  - **serverless-chat-langchainjs** — Palvelimeton RAG, joka käyttää Azure Functionsia, LangChain.js:ää ja Cosmos DB:tä sekä tukee paikallista Ollama-kehitystä
  - **chat-with-your-data-solution-accelerator** — Yrityskäyttöön tarkoitettu RAG-kiihdytin, jossa on hallintaportaali, Teams-integraatio ja PostgreSQL/Cosmos DB -vaihtoehdot
  - **azure-ai-travel-agents** — Moniagenttisen MCP-orkestroinnin viitesovellus, jonka palvelimet on toteutettu .NETillä, Pythonilla, Javalla ja TypeScriptillä
  - **azd-ai-starter** — Azure AI -infrastruktuurin minimaalinen Bicep-aloitusmalli
  - **🔗 Awesome AZD AI Gallery -linkki** — Viittaus [awesome-azd AI -galleriaan](https://azure.github.io/awesome-azd/?tags=ai) (yli 80 mallipohjaa)

#### Korjattu
- **🔗 agents.md:n navigointi**: Edellinen/Seuraava-linkit vastaavat nyt luvun 2 README-oppituntien järjestystä (Microsoft Foundry -integraatio → Agentit → Tekoälymallin käyttöönotto)
- **🔗 agents.md:n rikkinäiset linkit**: `production-ai-practices.md` korjattu muotoon `../chapter-08-production/production-ai-practices.md` (3 esiintymää)
- **📦 agents.md:n vanhentunut koodi**: Korvattu `opencensus` arvolla `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md:n virheellinen API**: Siirretty `max_tokens` kohteesta `create_agent()` kohteeseen `create_run()` muodossa `max_completion_tokens`
- **🔢 agents.md:n tunnisteiden laskenta**: Karkeat `len//4` arviot korvattu arviolla `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Palvelut korjattu muodosta ”Cognitive Search + App Service” muotoon ”Azure AI Search + Azure Container Apps” (oletusisäntä vaihtui lokakuussa 2024)
- **contoso-chat**: Kuvaus päivitetty viittaamaan Azure AI Foundryyn ja Promptyyn, jotka vastaavat repositorion varsinaista otsikkoa ja teknologiavalikoimaa

#### Poistettu
- **ai-document-processing**: Poistettu toimimaton mallipohjaviittaus (repositorio ei ole julkisesti saatavilla AZD-mallipohjana)

#### Parannettu
- **📝 agents.md:n harjoitukset**: Harjoituksessa 1 näytetään nyt odotettu tulos ja `azd monitor` vaihe; harjoitus 2 sisältää koko `FunctionTool` rekisteröintikoodin; harjoituksessa 3 epämääräinen ohjeistus on korvattu konkreettisilla `prepdocs.py` komennoilla
- **📚 agents.md:n resurssit**: Dokumentaatiolinkit päivitetty nykyisiin Azure AI Agent Service -ohjeisiin ja pika-aloitusoppaisiin
- **📋 agents.md:n Seuraavat vaiheet -taulukko**: Lisätty AI Workshop Lab -linkki, joka kattaa koko luvun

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
**Tässä versiossa README.md:n lukujen navigointia parannetaan uudistetulla taulukkomuodolla.**

#### Muutettu
- **Kurssikarttataulukko**: Parannettu lisäämällä suorat oppituntilinkit, kestoarviot ja vaikeustasot
- **Kansioiden siivous**: Poistettu tarpeettomat vanhat kansiot (käyttöönotto/, aloitus/, käyttöönottoa edeltävät/, vianmääritys/)
- **Linkkien tarkistus**: Kaikki yli 21 sisäistä linkkiä kurssikarttataulukossa tarkistettu

### [v3.16.0] - 2026-02-05

#### Tuotenimien päivitykset
**Tässä versiossa tuoteviittaukset päivitetään Microsoftin nykyisen brändäyksen mukaisiksi.**

#### Muutettu
- **Microsoft Foundry → Microsoft Foundry**: Kaikki viittaukset päivitetty käännöstiedostojen ulkopuolisissa tiedostoissa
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

#### Merkittävä repositorion uudelleenjärjestely: lukuihin perustuvat kansionimet
**Tässä versiossa dokumentaatio järjestetään omiin lukukansioihin, jotta navigointi olisi selkeämpää.**

#### Kansioiden uudelleennimeäminen
Vanhat kansiot on korvattu lukunumeroin varustetuilla kansioilla:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Lisätty uusi: `docs/chapter-05-multi-agent/`

#### Tiedostojen siirrot
| Tiedosto | Mistä | Mihin |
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
- **📚 Lukujen README-tiedostot**: Luotu README.md jokaiseen lukukansioon. Niissä on:
  - Oppimistavoitteet ja kesto
  - Oppituntitaulukko kuvauksineen
  - Pika-aloituskomennot
  - Navigointi muihin lukuihin

#### Muutettu
- **🔗 Kaikki sisäiset linkit päivitetty**: Yli 78 polkua päivitetty kaikissa dokumentaatiotiedostoissa
- **🗺️ Pää-README.md**: Kurssikartta päivitetty uuteen lukurakenteeseen
- **📝 esimerkit/README.md**: Lukukansioihin viittaavat ristiviittaukset päivitetty

#### Poistettu
- Vanha kansiorakenne (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Repositorion uudelleenjärjestely: lukujen navigointi
**Tässä versiossa lisättiin lukujen navigointiin tarkoitetut README-tiedostot (korvattu versiolla v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Uusi tekoälyagenttien opas
**Tässä versiossa lisätään kattava opas tekoälyagenttien käyttöönottoon Azure Developer CLI:n avulla.**

#### Lisätty
- **🤖 docs/microsoft-foundry/agents.md**: Kattava opas, joka käsittelee seuraavia aiheita:
  - Mitä tekoälyagentit ovat ja miten ne eroavat keskusteluboteista
  - Kolme agenttimallipohjaa pika-aloitukseen (Foundry Agents, Prompty, RAG)
  - Agenttien arkkitehtuurimallit (yksittäinen agentti, RAG, moniagenttijärjestelmä)
  - Työkalujen määritys ja mukauttaminen
  - Seuranta ja mittareiden tarkkailu
  - Kustannuksiin liittyvät näkökohdat ja optimointi
  - Yleiset vianmääritystilanteet
  - Kolme käytännön harjoitusta onnistumiskriteereineen

#### Sisällön rakenne
- **Johdanto**: Agenttien perusteet aloittelijoille
- **Pika-aloitus**: Ota agentteja käyttöön komennolla `azd init --template get-started-with-ai-agents`
- **Arkkitehtuurimallit**: Agenttimallien visuaaliset kaaviot
- **Määritys**: Työkalujen asennus ja ympäristömuuttujat
- **Seuranta**: Application Insights -integraatio
- **Harjoitukset**: Vaiheittainen käytännön oppiminen (20–45 minuuttia kukin)

---

### [v3.12.0] - 2026-02-05

#### DevContainer-ympäristön päivitys
**Tässä versiossa kehityssäilön määritykset päivitetään nykyaikaisilla työkaluilla ja paremmilla oletusasetuksilla AZD-oppimiskokemusta varten.**

#### Muutettu
- **🐳 Perusnäköistiedosto**: Päivitetty versiosta `python:3.12-bullseye` versioon `python:3.12-bookworm` (uusin vakaa Debian-versio)
- **📛 Säilön nimi**: Nimi muutettu ”Python 3” -nimestä selkeämmäksi nimeksi ”AZD for Beginners”

#### Lisätty
- **🔧 Uudet kehityssäilön ominaisuudet**:
  - `azure-cli` Bicep-tuki käytössä
  - `node:20` (AZD-mallipohjien LTS-versio)
  - `github-cli` mallipohjien hallintaan
  - `docker-in-docker` säilösovellusten käyttöönottoon

- **🔌 Porttien välitys**: Valmiiksi määritetyt portit yleiseen kehityskäyttöön:
  - 8000 (MkDocs-esikatselu)
  - 3000 (Verkkosovellukset)
  - 5000 (Python Flask)
  - 8080 (API:t)

- **🧩 Uudet VS Code -laajennukset**:
  - `ms-python.vscode-pylance` - Pythonin IntelliSense-parannukset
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

- **⚙️ VS Code -asetukset**: Lisätty oletusasetukset Python-tulkin valintaan, muotoiluun tallennuksen yhteydessä ja tyhjemerkkien poistamiseen

- **📦 Päivitetty requirements-dev.txt**:
  - Lisätty MkDocs-minify-laajennus
  - Lisätty pre-commit koodin laadun varmistamiseen
  - Lisätty Azure SDK -paketteja (azure-identity, azure-mgmt-resource)

#### Korjattu
- **Luonnin jälkeinen komento**: Tarkistaa nyt AZD:n ja Azure CLI:n asennuksen säilön käynnistyessä

---

### [v3.11.0] - 2026-02-05

#### Aloittelijaystävällinen README-uudistus
**Tässä versiossa README.md:tä parannetaan huomattavasti aloittelijoille sopivammaksi ja lisätään tärkeitä resursseja tekoälykehittäjille.**

#### Lisätty
- **🆚 Azure CLI:n ja AZD:n vertailu**: Selkeä selitys siitä, milloin kumpaakin työkalua kannattaa käyttää, sekä käytännön esimerkkejä
- **🌟 Awesome AZD -linkit**: Suorat linkit yhteisön mallipohjagalleriaan ja osallistumisresursseihin:
  - [Awesome AZD -galleria](https://azure.github.io/awesome-azd/) - Yli 200 käyttövalmista mallipohjaa
  - [Lähetä mallipohja](https://github.com/Azure/awesome-azd/issues) - Yhteisön osallistuminen
- **🎯 Pika-aloitusopas**: Yksinkertaistettu kolmivaiheinen aloitusosio (Asenna → Kirjaudu sisään → Ota käyttöön)
- **📊 Kokemukseen perustuva navigointitaulukko**: Selkeät ohjeet aloituskohdan valintaan kehittäjäkokemuksen perusteella

#### Muutettu
- **README-rakenne**: Järjestetty uudelleen vaiheittaista perehtymistä varten – tärkeimmät tiedot ensin
- **Johdanto-osio**: Kirjoitettu uudelleen selittämään ”The Magic of `azd up`” täysin aloittelijoille
- **Poistettu päällekkäinen sisältö**: Poistettu päällekkäinen vianmääritysosio
- **Vianmäärityskomennot**: Korjattu `azd logs` viittaus kelvollisen `azd monitor --logs`

#### Korjattu
- **🔐 Todennuskomennot**: Lisätty `azd auth login` ja `azd auth logout` tiedostoon cheat-sheet.md
- **Virheelliset komentoviittaukset**: Poistettu jäljellä olevat `azd logs` README-tiedoston vianmääritysosiosta

#### Huomautukset
- **Laajuus**: Muutokset tehty päätiedostoon README.md ja tiedostoon resources/cheat-sheet.md
- **Kohdeyleisö**: Parannukset on suunnattu erityisesti AZD:n käyttöä aloitteleville kehittäjille

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI -komentojen tarkkuuspäivitys
**Tässä versiossa korjataan dokumentaation olemattomat AZD-komennot ja varmistetaan, että kaikissa koodiesimerkeissä käytetään kelvollista Azure Developer CLI -syntaksia.**

#### Korjattu
- **🔧 Poistettu olemattomat AZD-komennot**: Virheellisten komentojen kattava tarkastus ja korjaus:
  - `azd logs` (ei ole olemassa) → korvattu komennoilla `azd monitor --logs` tai Azure CLI -vaihtoehdoilla
  - `azd service` alikomennot (eivät ole olemassa) → korvattu komennoilla `azd show` ja Azure CLI
  - `azd infra import/export/validate` (eivät ole olemassa) → poistettu tai korvattu kelvollisilla vaihtoehdoilla
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` valitsimet (eivät ole olemassa) → poistettu
  - `azd provision --what-if/--rollback` valitsimet (eivät ole olemassa) → päivitetty käyttämään `--preview`
  - `azd config validate` (ei ole olemassa) → korvattu komennolla `azd config list`
  - `azd info`, `azd history`, `azd metrics` (eivät ole olemassa) → poistettu

- **📚 Tiedostot, joiden komentoja korjattiin**:
  - `resources/cheat-sheet.md`: Komentoviitteet uudistettu perusteellisesti
  - `docs/deployment/deployment-guide.md`: Peruutus- ja käyttöönottostrategiat korjattu
  - `docs/troubleshooting/debugging.md`: Lokien analysointiosiot korjattu
  - `docs/troubleshooting/common-issues.md`: Vianmäärityskomennot päivitetty
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD-virheenkorjausosio korjattu
  - `docs/getting-started/azd-basics.md`: Valvontakomennot korjattu
  - `docs/getting-started/first-project.md`: Valvonta- ja virheenkorjauseimerkit päivitetty
  - `docs/getting-started/installation.md`: Ohje- ja versiokomennot korjattu
  - `docs/pre-deployment/application-insights.md`: Lokien tarkastelukomennot korjattu
  - `docs/pre-deployment/coordination-patterns.md`: Agenttien virheenkorjauskomennot korjattu

- **📝 Versioviite päivitetty**: 
  - `docs/getting-started/installation.md`: Kovakoodattu `1.5.0` versio korvattu yleisellä versiolla `1.x.x` ja linkillä julkaisutietoihin

#### Muutettu
- **Peruutusstrategiat**: Dokumentaatio päivitetty käyttämään Git-pohjaista peruutusta (AZD:ssä ei ole sisäänrakennettua peruutustoimintoa)
- **Lokien tarkastelu**: Viittaukset `azd logs` korvattu viittauksilla `azd monitor --logs`, `azd monitor --live`sekä Azure CLI -komennoilla
- **Suorituskykyosio**: Poistettu olemattomat rinnakkaisen/ja inkrementaalisen käyttöönoton valitsimet, ja annettu kelvolliset vaihtoehdot

#### Tekniset tiedot
- **Kelvolliset AZD-komennot**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Kelvolliset azd monitor -valitsimet**: `--live`, `--logs`, `--overview`
- **Poistetut ominaisuudet**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Huomautukset
- **Vahvistus**: Komennot on tarkistettu Azure Developer CLI:n versiota v1.23.x vasten

---

### [v3.9.0] - 2026-02-05

#### Työpajan viimeistely ja dokumentaation laadun päivitys
**Tässä versiossa viimeistellään vuorovaikutteiset työpajamoduulit, korjataan kaikki rikkinäiset dokumentaatiolinkit ja parannetaan sisällön yleistä laatua Microsoft AZD:tä käyttäville tekoälykehittäjille.**

#### Lisätty
- **📝 CONTRIBUTING.md**: Uusi osallistumisohjeasiakirja, joka sisältää:
  - Selkeät ohjeet ongelmista ilmoittamiseen ja muutosehdotusten tekemiseen
  - Uuden sisällön dokumentointistandardit
  - Koodiesimerkkien ohjeet ja commit-viestien käytännöt
  - Tietoa yhteisöön osallistumisesta

#### Valmis
- **🎯 Työpajan moduuli 7 (Yhteenveto)**: Täysin viimeistelty yhteenvetomoduuli, joka sisältää:
  - Kattava yhteenveto työpajan saavutuksista
  - Keskeiset opitut käsitteet: AZD, mallit ja Microsoft Foundry
  - Suosituksia oppimispolun jatkamiseen
  - Työpajan haastetehtävät vaikeustasoineen
  - Yhteisön palaute- ja tukilinkit

- **📚 Työpajan moduuli 3 (Pura osiin)**: Oppimistavoitteet päivitetty, ja ne sisältävät:
  - Ohjeet GitHub Copilotin aktivointiin MCP-palvelimien kanssa
  - AZD-mallin kansiorakenteen ymmärtäminen
  - Infrastruktuuri koodina (Bicep) organisointimallit
  - Käytännön harjoituksen ohjeet

- **🔧 Työpajan moduuli 6 (Resurssien purkaminen)**: Valmis, sisältää:
  - Resurssien siivous- ja kustannustenhallintatavoitteet
  - `azd down` käyttö turvalliseen infrastruktuurin purkamiseen
  - Ohjeet pehmeästi poistettujen kognitiivisten palveluiden palauttamiseen
  - Lisätehtäviä GitHub Copilotin ja Azure-portaalin tutkimiseen

#### Korjattu
- **🔗 Rikkinäisten linkkien korjaukset**: Yli 15 rikkinäistä sisäistä dokumentaatiolinkkiä korjattu:
  - `docs/ai-foundry/ai-model-deployment.md`: Polut tiedostoon microsoft-foundry-integration.md korjattu
  - `docs/troubleshooting/ai-troubleshooting.md`: Tiedostojen ai-model-deployment.md ja production-ai-practices.md polut korjattu
  - `docs/getting-started/first-project.md`: Olematon cicd-integration.md korvattu tiedostolla deployment-guide.md
  - `examples/retail-scenario.md`: UKK:n ja vianmääritysoppaan polut korjattu
  - `examples/container-app/microservices/README.md`: Kurssin etusivun ja käyttöönotto-oppaan polut korjattu
  - `resources/faq.md` ja `resources/glossary.md`: Tekoälylukujen viittaukset päivitetty
  - `course-outline.md`: Ohjaajan oppaan ja tekoälytyöpajan harjoitusten viittaukset korjattu

- **📅 Työpajan tilaa koskeva banneri**: Päivitetty tilasta "Rakenteilla" aktiivisen työpajan tilaksi, päivämääränä helmikuu 2026

- **🔗 Työpajan navigointi**: Korjattu työpajan README.md-tiedoston rikkinäiset navigointilinkit, jotka osoittivat olemattomaan lab-1-azd-basics-kansioon

#### Muutettu
- **Työpajan esittely**: Poistettu "rakenteilla"-varoitus; työpaja on nyt valmis ja käyttövalmis
- **Navigoinnin yhdenmukaisuus**: Varmistettu, että kaikissa työpajamoduuleissa on asianmukainen moduulien välinen navigointi
- **Oppimispolun viittaukset**: Lukujen ristiviittaukset päivitetty käyttämään oikeita microsoft-foundry-polkuja

#### Vahvistettu
- ✅ Kaikissa englanninkielisissä Markdown-tiedostoissa on kelvolliset sisäiset linkit
- ✅ Työpajamoduulit 0–7 ovat valmiita ja sisältävät oppimistavoitteet
- ✅ Lukujen ja moduulien välinen navigointi toimii oikein
- ✅ Sisältö soveltuu Microsoft AZD:tä käyttäville tekoälykehittäjille
- ✅ Aloittelijaystävällinen kieli ja rakenne on säilytetty kaikkialla
- ✅ CONTRIBUTING.md sisältää selkeät ohjeet yhteisön osallistujille

#### Tekninen toteutus
- **Linkkien tarkistus**: Automaattinen PowerShell-komentosarja tarkisti kaikki .md-tiedostojen sisäiset linkit
- **Sisällön tarkastus**: Työpajan kattavuuden ja aloittelijoille sopivuuden manuaalinen tarkistus
- **Navigointijärjestelmä**: Luvuissa ja moduuleissa käytettiin yhtenäisiä navigointimalleja

#### Huomautukset
- **Laajuus**: Muutokset koskivat vain englanninkielistä dokumentaatiota
- **Käännökset**: Käännöskansioita ei päivitetty tässä versiossa (automaattinen käännös synkronoidaan myöhemmin)
- **Työpajan kesto**: Valmis työpaja tarjoaa nyt 3–4 tuntia käytännön oppimista

---

### [v3.8.0] - 2025-11-19

#### Edistynyt dokumentaatio: valvonta, tietoturva ja usean agentin mallit
**Tässä versiossa lisätään kattavat A-tason oppitunnit Application Insights -integraatiosta, todennusmalleista ja usean agentin koordinoinnista tuotantokäyttöönottoja varten.**

#### Lisätty
- **📊 Application Insights -integraatio-oppitunti**: kohteessa `docs/pre-deployment/application-insights.md`:
  - AZD-keskeinen käyttöönotto ja automaattinen valmistelu
  - Täydelliset Bicep-mallit Application Insightsille ja Log Analyticsille
  - Toimivat Python-sovellukset mukautetulla telemetrialla (Yli 1 200 riviä)
  - Tekoälyn/LLM-valvontamallit (Microsoft Foundry Models -mallien tunnusten/kustannusseuranta)
  - 6 Mermaid-kaaviota (arkkitehtuuri, hajautettu jäljitys, telemetrian kulku)
  - 3 käytännön harjoitusta (hälytykset, koontinäytöt, tekoälyn valvonta)
  - Kusto-kyselyesimerkkejä ja kustannusten optimointistrategioita
  - Suoratoistettavat reaaliaikaiset mittarit ja virheenkorjaus
  - 40–50 minuutin opiskeluaika ja tuotantovalmiit mallit

- **🔐 Todennus- ja tietoturvamallit-oppitunti**: kohteessa `docs/getting-started/authsecurity.md`:
  - 3 todennusmallia (yhteysmerkkijonot, Key Vault, hallittu identiteetti)
  - Täydelliset Bicep-infrastruktuurimallit suojattuja käyttöönottoja varten
  - Node.js-sovelluskoodi Azure SDK -integraatiolla
  - 3 kokonaista harjoitusta (hallittujen identiteettien käyttöönotto, käyttäjälle määritetty identiteetti, Key Vaultin kierto)
  - Tietoturvan parhaat käytännöt ja RBAC-määritykset
  - Vianmääritysopas ja kustannusanalyysi
  - Tuotantovalmiit salasanattoman todennuksen mallit

- **🤖 Usean agentin koordinointimallit -oppitunti**: kohteessa `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinointimallia (peräkkäinen, rinnakkainen, hierarkkinen, tapahtumapohjainen, konsensus)
  - Täydellinen orkestrointipalvelun toteutus (Python/Flask, yli 1 500 riviä)
  - 3 erikoistuneen agentin toteutusta (Tutkija, kirjoittaja, toimittaja)
  - Service Bus -integraatio viestien jonotusta varten
  - Cosmos DB:n tilanhallinta hajautettuja järjestelmiä varten
  - 6 Mermaid-kaaviota agenttien vuorovaikutuksesta
  - 3 edistynyttä harjoitusta (aikakatkaisujen käsittely, uudelleenyrityslogiikka, sulakekatkaisija)
  - Kustannuserittely ($240-565/kuukausi) ja optimointistrategiat
  - Application Insights -integraatio valvontaa varten

#### Parannettu
- **Käyttöönottoa edeltävä luku**: Sisältää nyt kattavat valvonta- ja koordinointimallit
- **Aloitusluku**: Täydennetty ammattimaisilla todennusmalleilla
- **Tuotantovalmius**: Kattava sisältö tietoturvasta havainnoitavuuteen
- **Kurssin rakenne**: Päivitetty viittaamaan uusiin oppitunteihin luvuissa 3 ja 6

#### Muutettu
- **Oppimisen eteneminen**: Tietoturva ja valvonta nivoutuvat aiempaa paremmin koko kurssiin
- **Dokumentaation laatu**: Yhtenäiset A-tason standardit (95-97%) uusissa oppitunneissa
- **Tuotantomallit**: Kattava päästä päähän -sisältö yrityskäyttöönottoja varten

#### Parannettu
- **Kehittäjäkokemus**: Selkeä polku kehityksestä tuotannon valvontaan
- **Tietoturvastandardit**: Ammattimaiset todennus- ja salaisuuksienhallintamallit
- **Havainnoitavuus**: Täydellinen Application Insights -integraatio AZD:n kanssa
- **Tekoälykuormitukset**: Microsoft Foundry Models -mallien ja usean agentin järjestelmien erikoistunut valvonta

#### Vahvistettu
- ✅ Kaikki oppitunnit sisältävät täydellisen toimivan koodin (eivät pelkkiä katkelmia)
- ✅ Mermaid-kaaviot tukevat visuaalista oppimista (yhteensä 19 kolmessa oppitunnissa)
- ✅ Käytännön harjoitukset sisältävät vahvistusvaiheet (yhteensä 9)
- ✅ Tuotantovalmiit Bicep-mallit, jotka voidaan ottaa käyttöön komennolla `azd up`
- ✅ Kustannusanalyysi ja optimointistrategiat
- ✅ Vianmääritysoppaat ja parhaat käytännöt
- ✅ Osaamisen tarkistuspisteet ja vahvistuskomennot

#### Dokumentaation arviointitulokset
- **docs/pre-deployment/application-insights.md**: - Kattava valvontaopas
- **docs/getting-started/authsecurity.md**: - Ammattimaiset tietoturvamallit
- **docs/pre-deployment/coordination-patterns.md**: - Edistyneet usean agentin arkkitehtuurit
- **Uusi sisältö yhteensä**: - Yhtenäisen korkean laadun standardit

#### Tekninen toteutus
- **Application Insights**: Log Analytics + mukautettu telemetria + hajautettu jäljitys
- **Todennus**: Hallittu identiteetti + Key Vault + RBAC-mallit
- **Useita agentteja**: Service Bus + Cosmos DB + Container Apps + orkestrointi
- **Valvonta**: Reaaliaikaiset mittarit + Kusto-kyselyt + hälytykset + koontinäytöt
- **Kustannustenhallinta**: Otantastrategiat, säilytyskäytännöt, budjetin hallinta

### [v3.7.0] - 2025-11-19

#### Dokumentaation laadun parannukset ja uusi Microsoft Foundry Models -esimerkki
**Tässä versiossa parannetaan koko tietovaraston dokumentaation laatua ja lisätään täydellinen Microsoft Foundry Models -käyttöönottuesimerkki gpt-4.1-keskustelukäyttöliittymällä.**

#### Lisätty
- **🤖 Microsoft Foundry Models -keskusteluesimerkki**: Täydellinen gpt-4.1-käyttöönotto toimivalla toteutuksella tiedostossa `examples/azure-openai-chat/`:
  - Täydellinen Microsoft Foundry Models -infrastruktuuri (gpt-4.1-mallin käyttöönotto)
  - Python-komentorivin keskustelukäyttöliittymä keskusteluhistorian kanssa
  - Key Vault -integraatio API-avaimen suojattua tallennusta varten
  - Tunnusten käytön seuranta ja kustannusarvio
  - Nopeusrajoitus ja virheenkäsittely
  - Kattava README, jossa on 35–45 minuutin käyttöönottopas
  - 11 tuotantovalmista tiedostoa (Bicep-mallit, Python-sovellus, määritykset)
- **📚 Dokumentaatioharjoitukset**: Määritysoppaaseen lisätty käytännön harjoituksia:
  - Harjoitus 1: Usean ympäristön määritys (15 minuuttia)
  - Harjoitus 2: Salaisuuksien hallinnan harjoittelu (10 minuuttia)
  - Selkeät onnistumiskriteerit ja vahvistusvaiheet
- **✅ Käyttöönoton vahvistus**: Käyttöönotto-oppaaseen lisätty vahvistusosio:
  - Kuntotarkistuksen vaiheet
  - Onnistumiskriteerien tarkistuslista
  - Kaikkien käyttöönottokomentojen odotetut tulosteet
  - Vianmäärityksen pikaopas

#### Parannetut
- **esimerkit/README.md**: Päivitetty A-tason laatutasolle (93%):
  - azure-openai-chat lisätty kaikkiin asiaankuuluviin osioihin
  - Paikallisten esimerkkien määrä päivitetty kolmesta neljään
  - Lisätty tekoälysovellusesimerkkien taulukkoon
  - Lisätty kokeneiden käyttäjien pika-aloitusosioon
  - Lisätty Microsoft Foundry -mallien osioon
  - Vertailumatriisi ja teknologian etsimistä käsittelevät osiot päivitetty
- **Dokumentaation laatu**: Parannettu: B+ (87%) → A- (92%) dokumenttikansiossa:
  - Lisätty kriittisten komentoesimerkkien yhteyteen odotetut tulokset
  - Lisätty määritysmuutosten vahvistusvaiheet
  - Tehostettu käytännön oppimista harjoituksilla

#### Muutettu
- **Oppimisen eteneminen**: Tekoälyesimerkit integroituvat paremmin keskitason oppijoille
- **Dokumentaation rakenne**: Toiminnallisempia harjoituksia, joilla on selkeät tavoitteet
- **Vahvistusprosessi**: Keskeisiin työnkulkuihin lisätty selkeät onnistumiskriteerit

#### Parannettu
- **Kehittäjäkokemus**: Microsoft Foundry Models -mallien käyttöönotto kestää nyt 35–45 minuuttia (verrattuna monimutkaisten vaihtoehtojen 60–90 minuuttiin)
- **Kustannusten läpinäkyvyys**: Selkeät kustannusarviot ($50-200/kuukaudessa) Microsoft Foundry Models -esimerkille
- **Oppimispolku**: Tekoälykehittäjille on selkeä aloituskohta: azure-openai-chat
- **Dokumentointistandardit**: Yhtenäiset odotetut tulokset ja vahvistusvaiheet

#### Vahvistettu
- ✅ Microsoft Foundry Models -esimerkki toimii täysin komennolla `azd up`
- ✅ Kaikki 11 toteutustiedostoa ovat syntaktisesti oikein
- ✅ README-ohjeet vastaavat todellista käyttökokemusta käyttöönotossa
- ✅ Dokumentaatiolinkit päivitetty yli kahdeksassa kohdassa
- ✅ Esimerkkihakemisto vastaa tarkasti neljää paikallista esimerkkiä
- ✅ Taulukoissa ei ole päällekkäisiä ulkoisia linkkejä
- ✅ Kaikki navigointiviittaukset ovat oikein

#### Tekninen toteutus
- **Microsoft Foundry Models -arkkitehtuuri**: gpt-4.1 + Key Vault + Container Apps -malli
- **Tietoturva**: Managed Identity valmiina käyttöön, salaisuudet Key Vaultissa
- **Valvonta**: Application Insights -integraatio
- **Kustannusten hallinta**: Tunnisteiden seuranta ja käytön optimointi
- **Käyttöönotto**: Yksi `azd up` komento koko määrityksen tekemiseen

### [v3.6.0] - 2025-11-19

#### Merkittävä päivitys: Container App -käyttöönott esimerkit
**Tässä versiossa esitellään kattavat, tuotantovalmiit esimerkit konttisovellusten käyttöönotosta Azure Developer CLI:n avulla (AZD), sisältäen kattavan dokumentaation ja integraation oppimispolkuun.**

#### Lisätty
- **🚀 Container App -esimerkit**: Uudet paikalliset esimerkit kansiossa `examples/container-app/`:
  - [Pääopas](examples/container-app/README.md): Kattava yleiskatsaus konttikäyttöönottoihin, pika-aloitukseen, tuotantoon ja edistyneisiin malleihin
  - [Yksinkertainen Flask-rajapinta](../../examples/container-app/simple-flask-api): Aloittelijaystävällinen REST-rajapinta, jossa on skaalautuminen nollaan, kuntotarkistukset, valvonta ja vianmääritys
  - [Mikropalveluarkkitehtuuri](../../examples/container-app/microservices): Tuotantovalmis usean palvelun käyttöönotto (API-yhdyskäytävä, tuote, tilaus, käyttäjä, ilmoitus), asynkroninen viestintä, Service Bus, Cosmos DB, Azure SQL, hajautettu jäljitys, blue-green-/canary-käyttöönotto
- **Parhaat käytännöt**: Tietoturva, valvonta, kustannusten optimointi ja CI/CD-ohjeet konttityökuormille
- **Koodiesimerkit**: Täydelliset `azure.yaml`, Bicep-mallit ja monikieliset palvelutoteutukset (Python, Node.js, C#, Go)
- **Testaus ja vianmääritys**: Päästä päähän -testausskenaariot, valvontakomennot ja vianmääritysohjeet

#### Muutettu
- **README.md**: Päivitetty esittelemään ja linkittämään uudet Container App -esimerkit kohdassa ”Paikalliset esimerkit – konttisovellukset”
- **esimerkit/README.md**: Päivitetty nostamaan esiin Container App -esimerkit, lisäämään vertailumatriisin merkintöjä ja päivittämään teknologia-/arkkitehtuuriviittaukset
- **Kurssin runko ja opinto-opas**: Päivitetty viittaamaan uusiin Container App -esimerkkeihin ja käyttöönottomalleihin asiaankuuluvissa luvuissa

#### Vahvistettu
- ✅ Kaikki uudet esimerkit voidaan ottaa käyttöön komennolla `azd up` ja ne noudattavat parhaita käytäntöjä
- ✅ Dokumentaation ristiviittaukset ja navigointi päivitetty
- ✅ Esimerkit kattavat skenaariot aloittelijatasolta edistyneisiin, mukaan lukien tuotannon mikropalvelut

#### Huomautukset
- **Laajuus**: Vain englanninkielinen dokumentaatio ja esimerkit
- **Seuraavat vaiheet**: Lisätään tulevissa julkaisuissa muita edistyneitä konttimalleja ja CI/CD-automaatio

### [v3.5.0] - 2025-11-19

#### Tuotemerkin uudelleennimeäminen: Microsoft Foundry
**Tässä versiossa tuotteen nimeksi vaihdetaan kattavasti ”Microsoft Foundry” kaikessa englanninkielisessä dokumentaatiossa Microsoftin virallisen uudelleennimeämisen mukaisesti.**

#### Muutettu
- **🔄 Tuotenimen päivitys**: Täydellinen uudelleennimeäminen: ”Microsoft Foundry” → ”Microsoft Foundry”
  - Päivitetty kaikki viittaukset englanninkielisessä dokumentaatiossa `docs/` kansiossa
  - Kansio nimetty uudelleen: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Tiedosto nimetty uudelleen: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Yhteensä 23 sisältöviittausta päivitetty seitsemässä dokumenttitiedostossa

- **📁 Kansiorakenteen muutokset**:
  - `docs/ai-foundry/` nimetty uudelleen muotoon `docs/microsoft-foundry/`
  - Kaikki ristiviittaukset päivitetty vastaamaan uutta kansiorakennetta
  - Navigointilinkit tarkistettu koko dokumentaatiossa

- **📄 Tiedostojen uudelleennimeämiset**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kaikki sisäiset linkit päivitetty viittaamaan uuteen tiedostonimeen

#### Päivitetyt tiedostot
- **Lukujen dokumentaatio** (7 tiedostoa):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 navigointilinkkiä päivitetty
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 tuotenimiviittausta päivitetty
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Microsoft Foundry jo käytössä (aiemmista päivityksistä lähtien)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 viittausta päivitetty (yleiskatsaus, yhteisöpalaute, dokumentaatio)
  - `docs/getting-started/azd-basics.md` - 4 ristiviittauslinkkiä päivitetty
  - `docs/getting-started/first-project.md` - 2 luvun navigointilinkkiä päivitetty
  - `docs/getting-started/installation.md` - 2 seuraavan luvun linkkiä päivitetty
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 viittausta päivitetty (navigointi, Discord-yhteisö)
  - `docs/troubleshooting/common-issues.md` - 1 navigointilinkki päivitetty
  - `docs/troubleshooting/debugging.md` - 1 navigointilinkki päivitetty

- **Kurssin rakennetiedostot** (2 tiedostoa):
  - `README.md` - 17 viittausta päivitetty (kurssin yleiskatsaus, lukujen otsikot, mallipohjaosio, yhteisön näkemykset)
  - `course-outline.md` - 14 viittausta päivitetty (yleiskatsaus, oppimistavoitteet, luvun resurssit)

#### Vahvistettu
- ✅ Englanninkielisissä dokumenteissa ei ole enää ”ai-foundry”-kansiopolkuviittauksia
- ✅ Englanninkielisissä dokumenteissa ei ole enää ”Microsoft Foundry” -tuotenimiviittauksia
- ✅ Kaikki navigointilinkit toimivat uudella kansiorakenteella
- ✅ Tiedostojen ja kansioiden uudelleennimeäminen onnistui
- ✅ Lukujen väliset ristiviittaukset tarkistettu

#### Huomautukset
- **Laajuus**: Muutokset koskevat englanninkielistä dokumentaatiota vain `docs/` kansiossa
- **Käännökset**: Käännöskansioita (`translations/`) ei päivitetty tässä versiossa
- **Työpaja**: Työpajan materiaaleja (`workshop/`) ei päivitetty tässä versiossa
- **Esimerkit**: Esimerkkitiedostoissa voi yhä olla vanhoja nimityksiä (ne korjataan tulevassa päivityksessä)
- **Ulkoiset linkit**: Ulkoiset URL-osoitteet ja GitHub-arkistoviittaukset pysyvät ennallaan

#### Avustajien siirto-opas
Jos paikallisissa haaroissasi tai dokumentaatiossasi viitataan vanhaan rakenteeseen:
1. Päivitä kansioviittaukset: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Päivitä tiedostoviittaukset: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Korvaa tuotteen nimi: ”Microsoft Foundry” → ”Microsoft Foundry”
4. Varmista, että kaikki dokumentaation sisäiset linkit toimivat edelleen

---

### [v3.4.0] - 2025-10-24

#### Infrastruktuurin esikatselun ja validoinnin parannukset
**Tässä versiossa lisätään kattava tuki uudelle Azure Developer CLI:n esikatseluominaisuudelle ja parannetaan työpajan käyttökokemusta.**

#### Lisätty
- **🧪 azd provision --preview -ominaisuuden dokumentaatio**: Uuden infrastruktuurin esikatseluominaisuuden kattava käsittely
  - Komentoviite ja käyttöesimerkkejä lunttilapussa
  - Yksityiskohtainen integrointi käyttöönotto-oppaaseen käyttötapauksineen ja hyötyineen
  - Esitarkistuksen integrointi turvallisempaa käyttöönoton validointia varten
  - Aloitusoppaan päivitykset, joissa käyttöönoton turvallisuus asetetaan etusijalle
- **🚧 Työpajan tilapalkki**: Ammattimainen HTML-palkki, joka ilmaisee työpajan kehitysvaiheen
  - Liukuvärimuotoilu ja rakennustyömaata kuvaavat merkit selkeään viestintään
  - Viimeisimmän päivityksen aikaleima läpinäkyvyyden lisäämiseksi
  - Kaikille laitetyypeille mukautuva mobiilimuotoilu

#### Parannettu
- **Infrastruktuurin turvallisuus**: Esikatselutoiminto integroitu koko käyttöönottodokumentaatioon
- **Käyttöönottoa edeltävä validointi**: Automatisoidut komentosarjat sisältävät nyt infrastruktuurin esikatselutestauksen
- **Kehittäjän työnkulku**: Komentosarjat päivitetty sisältämään esikatselu parhaana käytäntönä
- **Työpajakokemus**: Käyttäjille kerrotaan selkeästi sisällön kehitysvaiheesta

#### Muutettu
- **Käyttöönoton parhaat käytännöt**: Esikatselu ensin -työnkulkua suositellaan nyt toimintatavaksi
- **Dokumentaation eteneminen**: Infrastruktuurin validointi siirretty aiempaan vaiheeseen oppimisprosessissa
- **Työpajan esittely**: Ammattimainen tilaviestintä ja selkeä kehitysaikataulu

#### Parannettu
- **Turvallisuus ensin -lähestymistapa**: Infrastruktuurimuutokset voidaan nyt validoida ennen käyttöönottoa
- **Tiimityö**: Esikatselutuloksia voidaan jakaa tarkistusta ja hyväksyntää varten
- **Kustannustietoisuus**: Resurssikustannukset ymmärretään paremmin ennen käyttöönottoa
- **Riskien vähentäminen**: Ennakkovalidointi vähentää käyttöönottovirheitä

#### Tekninen toteutus
- **Integrointi useisiin dokumentteihin**: Esikatseluominaisuus dokumentoitu neljässä keskeisessä tiedostossa
- **Komentomallit**: Yhtenäinen syntaksi ja esimerkit kaikkialla dokumentaatiossa
- **Parhaiden käytäntöjen integrointi**: Esikatselu sisällytetty validointityönkulkuihin ja komentosarjoihin
- **Visuaaliset merkit**: Selkeät UUSI-merkinnät ominaisuuden löytämisen helpottamiseksi

#### Työpajan infrastruktuuri
- **Tilaviestintä**: Ammattimainen liukuvärimuotoiltu HTML-palkki
- **Käyttökokemus**: Selkeä kehitystila ehkäisee sekaannuksia
- **Ammattimainen esitystapa**: Arkiston uskottavuus säilyy ja samalla käyttäjien odotukset selkiytyvät
- **Aikataulun läpinäkyvyys**: Lokakuu 2025 -päivitysaikaleima vastuullisuuden takaamiseksi

### [v3.3.0] - 2025-09-24

#### Parannetut työpajamateriaalit ja vuorovaikutteinen oppimiskokemus
**Tässä versiossa esitellään kattavat työpajamateriaalit, joissa on selaimessa käytettävät vuorovaikutteiset oppaat ja jäsennellyt oppimispolut.**

#### Lisätty
- **🎥 Vuorovaikutteinen työpajaopas**: Selainpohjainen työpajakokemus MkDocs-esikatselutoiminnolla
- **📝 Jäsennellyt työpajaohjeet**: Seitsemän vaiheen ohjattu oppimispolku tutustumisesta mukauttamiseen
  - 0-Introduction: Työpajan yleiskatsaus ja käyttöönotto
  - 1-Select-AI-Template: Mallipohjien etsiminen ja valinta
  - 2-Validate-AI-Template: Käyttöönotto- ja validointimenettelyt
  - 3-Deconstruct-AI-Template: Mallipohjan arkkitehtuurin ymmärtäminen
  - 4-Configure-AI-Template: Määritys ja mukauttaminen
  - 5-Customize-AI-Template: Edistyneet muutokset ja toistot
  - 6-Teardown-Infrastructure: Siivous ja resurssien hallinta
  - 7-Wrap-up: Yhteenveto ja seuraavat vaiheet
- **🛠Työpajan työkalut**: MkDocs-määritys Material-teemalla oppimiskokemuksen parantamiseksi
- **🎯 Käytännönläheinen oppimispolku**: Kolmen vaiheen menetelmä (Tutustuminen → käyttöönotto → mukauttaminen)
- **📱 GitHub Codespaces -integraatio**: Kehitysympäristön vaivaton käyttöönotto

#### Parannettu
- **Tekoälytyöpajan laboratorio**: Laajennettu kattavaksi 2–3 tunnin jäsennellyksi oppimiskokemukseksi
- **Työpajan dokumentaatio**: Ammattimainen esitystapa navigointeineen ja visuaalisine apuvälineineen
- **Oppimisen eteneminen**: Selkeät vaiheittaiset ohjeet mallipohjan valinnasta tuotantokäyttöönottoon
- **Kehittäjäkokemus**: Integroidut työkalut sujuvoittavat kehitystyönkulkuja

#### Parannettu
- **Helppokäyttöisyys**: Selainkäyttöliittymä, jossa on haku, kopiointitoiminto ja teeman vaihto
- **Omatahtinen oppiminen**: Joustava työpajan rakenne sopii erilaisiin oppimisnopeuksiin
- **Käytännön soveltaminen**: Tosielämän tekoälymallipohjien käyttöönottoskenaariot
- **Yhteisöintegraatio**: Discord-integraatio työpajan tukea ja yhteistyötä varten

#### Työpajan ominaisuudet
- **Sisäänrakennettu haku**: Avainsanojen ja oppituntien nopea haku
- **Koodilohkojen kopiointi**: Vie hiiri kopioidaksesi kaikki koodiesimerkit
- **Teeman vaihto**: Tumma/ja vaalea tila eri mieltymyksiä varten
- **Visuaaliset materiaalit**: Kuvakaappaukset ja kaaviot ymmärtämisen tueksi
- **Ohjeiden integrointi**: Suora pääsy Discordiin yhteisön tuen saamiseksi

### [v3.2.0] - 2025-09-17

#### Navigoinnin laaja uudelleenjärjestely ja lukuihin perustuva oppimisjärjestelmä
**Tässä versiossa otetaan käyttöön kattava lukuihin perustuva oppimisrakenne ja parannetaan navigointia koko arkistossa.**

#### Lisätty
- **📚 Lukuihin perustuva oppimisjärjestelmä**: Koko kurssi järjestetty uudelleen kahdeksaksi eteneväksi oppimisluvuksi
  - Luku 1: Perusteet ja pika-aloitus (⭐ - 30–45 min)
  - Luku 2: Tekoäly ensin -kehittäminen (⭐⭐ - 1–2 tuntia)
  - Luku 3: Määritys ja todennus (⭐⭐ - 45–60 min)
  - Luku 4: Infrastruktuuri koodina ja käyttöönotto (⭐⭐⭐ - 1–1,5 tuntia)
  - Luku 5: Usean agentin tekoälyratkaisut (⭐⭐⭐⭐ - 2–3 tuntia)
  - Luku 6: Käyttöönottoa edeltävä validointi ja suunnittelu (⭐⭐ - 1 tunti)
  - Luku 7: Vianmääritys ja virheenkorjaus (⭐⭐ - 1–1,5 tuntia)
  - Luku 8: Tuotanto- ja yritysmallit (⭐⭐⭐⭐ - 2–3 tuntia)
- **📚 Kattava navigointijärjestelmä**: Yhtenäiset navigointiylä- ja alatunnisteet kaikessa dokumentaatiossa
- **🎯 Edistymisen seuranta**: Kurssin suorittamisen tarkistuslista ja oppimisen varmistusjärjestelmä
- **🗺Oppimispolun ohjeistus**: Selkeät aloituskohdat eri kokemustasoille ja tavoitteille
- **🔗 Ristiviittausnavigointi**: Aiheeseen liittyvät luvut ja esitietovaatimukset linkitetty selkeästi

#### Parannettu
- **README-rakenne**: Muutettu jäsennellyksi oppimisalustaksi, jonka rakenne perustuu lukuihin
- **Dokumentaation navigointi**: Jokaisella sivulla on nyt luvun konteksti ja ohjeet etenemiseen
- **Mallipohjien järjestely**: Esimerkit ja mallipohjat yhdistetty sopiviin oppimislukuihin
- **Resurssien integrointi**: Lunttilaput, usein kysytyt kysymykset ja opinto-oppaat yhdistetty asiaankuuluviin lukuihin
- **Työpajan integrointi**: Käytännön laboratoriot yhdistetty useiden lukujen oppimistavoitteisiin

#### Muutettu
- **Oppimisen eteneminen**: Siirryttiin lineaarisesta dokumentaatiosta joustavaan lukupohjaiseen oppimiseen
- **Määritysten sijoittelu**: Määritysopas siirrettiin luvuksi 3 oppimisen sujuvoittamiseksi
- **Tekoälysisällön integrointi**: Tekoälyä koskeva sisältö integroitiin paremmin koko oppimispolkuun
- **Tuotantosisältö**: Edistyneet toimintamallit koottiin lukuun 8 yrityskäyttäjille

#### Parannettu
- **Käyttökokemus**: Selkeät navigointipolkuleivänmurut ja luvun etenemisen ilmaisimet
- **Saavutettavuus**: Yhtenäiset navigointimallit helpottavat kurssin läpikäyntiä
- **Ammattimainen esitystapa**: Yliopistotyyppinen kurssirakenne soveltuu akateemiseen ja yrityskoulutukseen
- **Oppimistehokkuus**: Oleellisen sisällön löytämiseen kuluu vähemmän aikaa paremman jäsentelyn ansiosta

#### Tekninen toteutus
- **Navigointiylätunnisteet**: Lukujen navigointi yhdenmukaistettiin yli 40 dokumentaatiotiedostossa
- **Alatunnisteen navigointi**: Yhtenäiset etenemisohjeet ja luvun suorittamisen ilmaisimet
- **Ristiinlinkitys**: Kattava sisäinen linkitysjärjestelmä yhdistää toisiinsa liittyvät käsitteet
- **Lukujen yhdistäminen**: Mallit ja esimerkit liitettiin selkeästi oppimistavoitteisiin

#### Opinto-oppaan parannukset
- **📚 Kattavat oppimistavoitteet**: Opinto-opas jäsenneltiin uudelleen vastaamaan 8 luvun järjestelmää
- **🎯 Lukukohtainen arviointi**: Jokaisessa luvussa on omat oppimistavoitteet ja käytännön harjoitukset
- **📋 Edistymisen seuranta**: Viikoittainen oppimisaikataulu, jossa on mitattavat tulokset ja suorittamisen tarkistuslistat
- **❓ Arviointikysymykset**: Jokaisen luvun tietämystä arvioivat kysymykset, joilla on ammatilliset oppimistulokset
- **🛠️ Käytännön harjoitukset**: Käytännön tehtäviä todellisten käyttöönottoesimerkkien ja vianmäärityksen parissa
- **📊 Taitojen kehittyminen**: Selkeä eteneminen peruskäsitteistä yritystason toimintamalleihin, urakehitys huomioiden
- **🎓 Sertifiointikehys**: Ammatillisen kehittymisen tulokset ja yhteisön tunnustusjärjestelmä
- **⏱️ Aikataulun hallinta**: Jäsennelty 10 viikon oppimissuunnitelma, jossa edistymisen tarkistuspisteet

### [v3.1.0] - 2025-09-17

#### Parannetut monitoimijaiset tekoälyratkaisut
**Tämä versio parantaa monitoimijaista vähittäiskaupparatkaisua selkeämmillä toimijoiden nimillä ja parannetulla dokumentaatiolla.**

#### Muutettu
- **Monitoimijaratkaisun terminologia**: "Cora agent" korvattiin kaikkialla vähittäiskaupan monitoimijaratkaisussa ilmauksella "Customer agent" selkeyden parantamiseksi
- **Toimija-arkkitehtuuri**: Kaikki dokumentaatio, ARM-mallit ja koodiesimerkit päivitettiin käyttämään yhdenmukaista "Customer agent" -nimeä
- **Määritysesimerkit**: Toimijan määritysmallit uudistettiin ajantasaisilla nimeämiskäytännöillä
- **Dokumentaation yhdenmukaisuus**: Kaikissa viittauksissa käytetään ammattimaisia ja kuvaavia toimijanimityksiä

#### Parannettu
- **ARM-mallipaketti**: retail-multiagent-arm-template päivitettiin Customer agent -viittauksilla
- **Arkkitehtuurikaaviot**: Mermaid-kaaviot päivitettiin uusilla toimijanimillä
- **Koodiesimerkit**: Python-luokissa ja toteutusesimerkeissä käytetään nyt nimeä CustomerAgent
- **Ympäristömuuttujat**: Kaikki käyttöönottoskriptit päivitettiin käyttämään CUSTOMER_AGENT_NAME käytäntöjä

#### Parannettu
- **Kehittäjäkokemus**: Toimijoiden roolit ja vastuut kuvataan dokumentaatiossa selkeämmin
- **Valmius tuotantokäyttöön**: Parempi yhdenmukaisuus yritysten nimeämiskäytäntöjen kanssa
- **Oppimateriaalit**: Intuitiivisemmat toimijanimet oppimistarkoituksiin
- **Mallien käytettävyys**: Toimijoiden tehtävien ja käyttöönottomallien ymmärtäminen on helpompaa

#### Tekniset tiedot
- Mermaid-arkkitehtuurikaaviot päivitettiin CustomerAgent-viittauksilla
- Python-esimerkeissä luokan nimi CoraAgent korvattiin nimellä CustomerAgent
- ARM-mallien JSON-määritykset muutettiin käyttämään toimijatyyppiä "customer"
- Ympäristömuuttujat päivitettiin muotoon CORA_AGENT_* muotoon CUSTOMER_AGENT_* käytännöt
- Kaikki käyttöönottokomennot ja säilömääritykset päivitettiin

### [v3.0.0] - 2025-09-12

#### Merkittävät muutokset – tekoälykehittäjiin keskittyminen ja Microsoft Foundry -integraatio
**Tässä versiossa tietovarasto muuttuu kattavaksi tekoälyyn keskittyväksi oppimisresurssiksi, johon sisältyy Microsoft Foundry -integraatio.**

#### Lisätty
- **🤖 Tekoäly ensisijaisena huomioiva oppimispolku**: Täydellinen uudelleenjärjestely, jossa etusijalla ovat tekoälykehittäjät ja -insinöörit
- **Microsoft Foundry -integraatio-opas**: Kattava dokumentaatio AZD:n yhdistämisestä Microsoft Foundry -palveluihin
- **Tekoälymallien käyttöönottomallit**: Yksityiskohtainen opas mallien valintaan, määritykseen ja tuotantoon viemisen strategioihin
- **Tekoälytyöpajan laboratorio**: 2–3 tunnin käytännön työpaja tekoälysovellusten muuntamisesta AZD:llä käyttöönotettaviksi ratkaisuiksi
- **Tekoälyn tuotantokäytön parhaat käytännöt**: Yrityskäyttöön soveltuvat toimintamallit tekoälykuormien skaalaamiseen, valvontaan ja suojaamiseen
- **Tekoälykohtainen vianmääritysopas**: Kattava vianmääritys Microsoft Foundry Models-, Cognitive Services- ja tekoälyn käyttöönotto-ongelmiin
- **Tekoälymallien valikoima**: Valikoitu kokoelma Microsoft Foundry -malleja monimutkaisuusluokituksineen
- **Työpajamateriaalit**: Täydellinen työpajan rakenne käytännön harjoituksineen ja hakuteoksineen

#### Parannettu
- **README-rakenne**: Tekoälykehittäjiin keskittyvä; Microsoft Foundry Discord -yhteisön kiinnostustiedot osoittavat 45 %:n osuuden
- **Oppimispolut**: Perinteisten opiskelijoille ja DevOps-insinööreille suunnattujen polkujen rinnalle lisättiin oma tekoälykehittäjän polku
- **Mallisuositukset**: Esiteltyjä tekoälymalleja ovat azure-search-openai-demo, contoso-chat ja openai-chat-app-quickstart
- **Yhteisöintegraatio**: Discord-yhteisön tukea parannettiin tekoälyaiheisilla kanavilla ja keskusteluilla

#### Tietoturva ja tuotantopainotus
- **Hallitun identiteetin toimintamallit**: Tekoälykohtaiset todennus- ja tietoturvamääritykset
- **Kustannusten optimointi**: Tekoälykuormien tunnisteiden käytön seuranta ja budjettirajoitukset
- **Monialuekäyttöönotto**: Tekoälysovellusten maailmanlaajuisen käyttöönoton strategiat
- **Suorituskyvyn valvonta**: Tekoälykohtaiset mittarit ja Application Insights -integraatio

#### Dokumentaation laatu
- **Lineaarinen kurssirakenne**: Looginen eteneminen aloittelijasta edistyneisiin tekoälyn käyttöönottomalleihin
- **Vahvistetut URL-osoitteet**: Kaikki ulkoiset tietovarastolinkit tarkistettiin ja todettiin toimiviksi
- **Täydellinen hakuteos**: Kaikki sisäiset dokumentaatiolinkit tarkistettiin ja todettiin toimiviksi
- **Valmis tuotantokäyttöön**: Yritystason käyttöönottomallit todellisine esimerkkeineen

### [v2.0.0] - 2025-09-09

#### Merkittävät muutokset – tietovaraston uudelleenjärjestely ja ammattimaisuuden parantaminen
**Tämä versio uudistaa merkittävästi tietovaraston rakennetta ja sisällön esitystapaa.**

#### Lisätty
- **Jäsennelty oppimiskehys**: Kaikilla dokumentaatiosivuilla on nyt osiot Johdanto, Oppimistavoitteet ja Oppimistulokset
- **Navigointijärjestelmä**: Lisättiin edellinen/ja seuraava oppitunti -linkit kaikkeen dokumentaatioon ohjattua oppimista varten
- **Opinto-opas**: Kattava study-guide.md, joka sisältää oppimistavoitteet, harjoitukset ja arviointimateriaalit
- **Ammattimainen esitystapa**: Kaikki emojikuvakkeet poistettiin saavutettavuuden ja ammattimaisen ulkoasun parantamiseksi
- **Parannettu sisällön rakenne**: Oppimateriaalien jäsentelyä ja etenemistä parannettiin

#### Muutettu
- **Dokumentaation muoto**: Kaikki dokumentaatio yhdenmukaistettiin selkeällä oppimiskeskeisellä rakenteella
- **Navigoinnin kulku**: Kaikkiin oppimateriaaleihin toteutettiin looginen etenemisjärjestys
- **Sisällön esitystapa**: Koristeelliset elementit poistettiin ja korvattiin selkeällä, ammattimaisella muotoilulla
- **Linkkirakenne**: Kaikki sisäiset linkit päivitettiin tukemaan uutta navigointijärjestelmää

#### Parannettu
- **Saavutettavuus**: Emoji-riippuvuudet poistettiin ruudunlukuohjelmien yhteensopivuuden parantamiseksi
- **Ammattimainen ulkoasu**: Selkeä akateeminen esitystapa sopii yritysten oppimiskäyttöön
- **Oppimiskokemus**: Jäsennelty lähestymistapa, jossa jokaisen oppitunnin tavoitteet ja tulokset ovat selkeät
- **Sisällön jäsentely**: Aiheiden looginen eteneminen ja keskinäiset yhteydet ovat paremmat

### [v1.0.0] - 2025-09-09

#### Ensimmäinen julkaisu – kattava AZD-oppimistietovarasto

#### Lisätty
- **Dokumentaation perusrakenne**
  - Kattava aloitusopassarja
  - Kattava käyttöönotto- ja resurssien valmisteludokumentaatio
  - Yksityiskohtaiset vianmääritysresurssit ja virheenkorjausoppaat
  - Käyttöönottoa edeltävät tarkistustyökalut ja menettelyt

- **Aloitusmoduuli**
  - AZD:n perusteet: keskeiset käsitteet ja terminologia
  - Asennusopas: alustakohtaiset asennusohjeet
  - Määritysopas: ympäristön määritys ja todennus
  - Ensimmäisen projektin opas: vaiheittainen käytännön oppiminen

- **Käyttöönotto- ja valmistelumoduuli**
  - Käyttöönotto-opas: täydellinen työnkulun dokumentaatio
  - Valmisteluopas: infrastruktuuri koodina Bicepin avulla
  - Tuotantokäyttöönottojen parhaat käytännöt
  - Monipalveluarkkitehtuurin toimintamallit

- **Käyttöönottoa edeltävä tarkistusmoduuli**
  - Kapasiteettisuunnittelu: Azure-resurssien saatavuuden tarkistus
  - SKU-valinta: kattavat ohjeet palvelutasojen valintaan
  - Käynnistystä edeltävät tarkistukset: automatisoidut vahvistuskomentosarjat (PowerShell ja Bash)
  - Kustannusarviointi- ja budjetointityökalut

- **Vianmääritysmoduuli**
  - Yleiset ongelmat: usein kohdatut ongelmat ja niiden ratkaisut
  - Virheenkorjausopas: järjestelmälliset vianmääritysmenetelmät
  - Edistyneet diagnostiikkatekniikat ja -työkalut
  - Suorituskyvyn valvonta ja optimointi

- **Resurssit ja lähteet**
  - Komentojen pikaopas: tärkeimpien komentojen tiivis hakuteos
  - Sanasto: kattavat termien ja lyhenteiden määritelmät
  - UKK: yksityiskohtaiset vastaukset yleisiin kysymyksiin
  - Linkkejä ulkoisiin resursseihin ja yhteisöihin

- **Esimerkit ja mallit**
  - Yksinkertainen verkkosovellusesimerkki
  - Staattisen verkkosivuston käyttöönottomalli
  - Säilösovelluksen määritys
  - Tietokannan integrointimallit
  - Mikropalveluarkkitehtuurin esimerkit
  - Palvelimettomien funktioiden toteutukset

#### Ominaisuudet
- **Monialustainen tuki**: Asennus- ja määritysoppaat Windowsille, macOS:lle ja Linuxille
- **Useita taitotasoja**: Sisältö on suunniteltu opiskelijoista ammattikehittäjiin
- **Käytännönläheisyys**: Käytännön esimerkkejä ja tosielämän tilanteita
- **Kattava sisältö**: Peruskäsitteistä edistyneisiin yritystason toimintamalleihin
- **Tietoturva etusijalla**: Tietoturvan parhaat käytännöt on sisällytetty kaikkialle
- **Kustannusten optimointi**: Ohjeita kustannustehokkaisiin käyttöönottoihin ja resurssien hallintaan

#### Dokumentaation laatu
- **Yksityiskohtaiset koodiesimerkit**: Käytännöllisiä, testattuja koodiesimerkkejä
- **Vaiheittaiset ohjeet**: Selkeät ja käytännössä sovellettavat ohjeet
- **Kattava virheenkäsittely**: Yleisten ongelmien vianmääritys
- **Parhaiden käytäntöjen sisällyttäminen**: Alan standardit ja suositukset
- **Versioyhteensopivuus**: Ajantasainen uusimpien Azure-palveluiden ja azd-ominaisuuksien kanssa

## Tulevaisuuteen suunnitellut parannukset

### Versio 3.1.0 (Suunniteltu)
#### Tekoälyalustan laajentaminen
- **Tuki useille malleille**: Integrointimallit Hugging Facelle, Azure Machine Learningille ja mukautetuille malleille
- **Tekoälyagenttikehykset**: Mallit LangChain-, Semantic Kernel- ja AutoGen-käyttöönottoihin
- **Edistyneet RAG-mallit**: Vektoritietokantavaihtoehdot Azure AI Searchin lisäksi (Pinecone, Weaviate jne.)
- **Tekoälyn havainnoitavuus**: Mallien suorituskyvyn, tunnisteiden käytön ja vastausten laadun tehostettu valvonta

#### Kehittäjäkokemus
- **VS Code -laajennus**: Integroitu AZD- ja Microsoft Foundry -kehityskokemus
- **GitHub Copilot -integraatio**: Tekoälyavusteinen AZD-mallien luonti
- **Interaktiiviset opetusohjelmat**: Käytännön koodiharjoituksia tekoälytilanteiden automaattisella validoinnilla
- **Videosisältö**: Täydentäviä video-oppaita visuaalisille oppijoille, painopisteenä tekoälyn käyttöönotot

### Versio 4.0.0 (Suunniteltu)
#### Yritystason tekoälymallit
- **Hallintakehys**: Tekoälymallien hallinta, vaatimustenmukaisuus ja tarkastusketjut
- **Moniasiakasympäristön tekoäly**: Mallit useiden asiakkaiden palvelemiseen eristetyillä tekoälypalveluilla
- **Tekoälyn käyttöönotto reunalaitteissa**: Integrointi Azure IoT Edgeen ja säilöinstansseihin
- **Hybridipilven tekoäly**: Tekoälykuormien monipilvi- ja hybridikäyttöönottomallit

#### Edistyneet ominaisuudet
- **Tekoälyputkien automatisointi**: MLOps-integraatio Azure Machine Learning -putkiin
- **Edistynyt tietoturva**: Nollaluottamuksen toimintamallit, yksityiset päätepisteet ja edistynyt uhkien torjunta
- **Suorituskyvyn optimointi**: Edistyneet viritys- ja skaalausstrategiat suuren läpimenon tekoälysovelluksille
- **Maailmanlaajuinen jakelu**: Tekoälysovellusten sisällönjakelu- ja reunavälimuistimallit

### Versio 3.0.0 (Suunniteltu) – Korvattu nykyisellä julkaisulla
#### Ehdotetut lisäykset – toteutettu nyt versiossa v3.0.0
- ✅ **Tekoälyyn keskittyvä sisältö**: Kattava Microsoft Foundry -integraatio (Valmis)
- ✅ **Interaktiiviset opetusohjelmat**: Käytännön tekoälytyöpajan laboratorio (Valmis)
- ✅ **Edistynyt tietoturvamoduuli**: Tekoälykohtaiset tietoturvamallit (Valmis)
- ✅ **Suorituskyvyn optimointi**: Tekoälykuormien viritysstrategiat (Valmis)

### Versio 2.1.0 (Suunniteltu) – Toteutettu osittain versiossa v3.0.0
#### Pienet parannukset – osa toteutettu nykyisessä julkaisussa
- ✅ **Lisäesimerkit**: Tekoälyyn keskittyvät käyttöönottoskenaariot (Valmis)
- ✅ **Laajennettu UKK**: Tekoälykohtaiset kysymykset ja vianmääritys (Valmis)
- **Työkalujen integrointi**: Parannetut IDE- ja editori-integraatio-oppaat
- ✅ **Valvonnan laajentaminen**: Tekoälykohtaiset valvonta- ja hälytysmallit (Valmis)

#### Suunniteltu edelleen tulevaa julkaisua varten
- **Mobiiliystävällinen dokumentaatio**: Responsiivinen suunnittelu mobiililaitteilla oppimiseen
- **Offline-käyttö**: Ladattavat dokumentaatiopaketit
- **Parannettu IDE-integraatio**: VS Code -laajennus AZD- ja tekoälytyönkulkuihin
- **Yhteisön koontinäyttö**: Yhteisön reaaliaikaiset mittarit ja osallistumisen seuranta

## Muutoslokiin osallistuminen

### Muutosten ilmoittaminen
Kun teet muutoksia tähän tietovarastoon, varmista, että muutoslokimerkinnät sisältävät seuraavat tiedot:

1. **Versionumero**: Noudattaa semanttista versiointia (major.minor.patch)
2. **Päivämäärä**: Julkaisu- tai päivityspäivämäärä muodossa YYYY-MM-DD
3. **Luokka**: Added, Changed, Deprecated, Removed, Fixed, Security
4. **Selkeä kuvaus**: Tiivis kuvaus tehdyistä muutoksista
5. **Vaikutusten arviointi**: Miten muutokset vaikuttavat nykyisiin käyttäjiin

### Muutosluokat

#### Lisätty
- Uudet ominaisuudet, dokumentaatio-osat tai valmiudet
- Uudet esimerkit, mallit tai oppimisresurssit
- Lisätyt työkalut, komentosarjat tai apuohjelmat

#### Muutettu
- Olemassa olevien toimintojen tai dokumentaation muutokset
- Selkeyttä tai tarkkuutta parantavat päivitykset
- Sisällön tai rakenteen uudelleenjärjestely

#### Vanhentunut
- Ominaisuudet tai toimintatavat, joiden käytöstä ollaan luopumassa
- Dokumentaation osat, joiden poistaminen on suunniteltu
- Menetelmät, joille on parempia vaihtoehtoja

#### Poistettu
- Ominaisuudet, dokumentaatio tai esimerkit, jotka eivät ole enää olennaisia
- Vanhentuneet tiedot tai käytöstä poistuvat toimintatavat
- Päällekkäinen tai yhdistetty sisältö

#### Korjattu
- Dokumentaation tai koodin virheiden korjaukset
- Ilmoitettujen ongelmien tai vikojen ratkaisut
- Tarkkuuden tai toiminnallisuuden parannukset

#### Tietoturva
- Tietoturvaan liittyvät parannukset tai korjaukset
- Tietoturvan parhaiden käytäntöjen päivitykset
- Tietoturva-aukkojen korjaukset

### Semanttisen versionhallinnan ohjeet

#### Pääversio (X.0.0)
- Muutokset, jotka edellyttävät käyttäjän toimia
- Sisällön tai rakenteen merkittävä uudelleenjärjestely
- Muutokset, jotka muuttavat perustavanlaatuista lähestymistapaa tai menetelmää

#### Pieni versio (X.Y.0)
- Uudet ominaisuudet tai sisältölisäykset
- Parannukset, jotka säilyttävät taaksepäinyhteensopivuuden
- Lisäesimerkit, työkalut tai resurssit

#### Korjausversio (X.Y.Z)
- Virheenkorjaukset ja korjaukset
- Nykyisen sisällön pienet parannukset
- Tarkennukset ja pienet parannukset

## Yhteisön palaute ja ehdotukset

Kannustamme aktiivisesti yhteisöä antamaan palautetta tämän oppimateriaalin parantamiseksi:

### Palautteen antaminen
- **GitHub-ongelmat**: Ilmoita ongelmista tai ehdota parannuksia (Myös tekoälyyn liittyvät ongelmat ovat tervetulleita)
- **Discord-keskustelut**: Jaa ideoita ja osallistu Microsoft Foundry -yhteisön keskusteluihin
- **Pull-pyynnöt**: Osallistu suoraan sisällön parantamiseen, erityisesti tekoälymalleihin ja -oppaisiin
- **Microsoft Foundry Discord**: Osallistu #Azure-kanava AZD + AI -keskusteluille
- **Yhteisöfoorumit**: Osallistu laajempiin Azure-kehittäjien keskusteluihin

### Palauteluokat
- **Tekoälysisällön paikkansapitävyys**: Tekoälypalveluiden integrointia ja käyttöönottoa koskevien tietojen korjaukset
- **Oppimiskokemus**: Ehdotukset tekoälykehittäjien oppimispolun parantamiseksi
- **Puuttuva tekoälysisältö**: Pyynnöt uusista tekoälymalleista, toimintamalleista tai esimerkeistä
- **Esteettömyys**: Parannukset erilaisten oppimistarpeiden huomioimiseksi
- **Tekoälytyökalujen integrointi**: Ehdotukset tekoälykehityksen työnkulun parempaan integrointiin
- **Tekoälyn tuotantokäytön toimintamallit**: Pyynnöt yritysten tekoälyn käyttöönottomalleista

### Vastaussitoumus
- **Ongelmiin vastaaminen**: Ilmoitettuihin ongelmiin vastataan 48 tunnin kuluessa
- **Ominaisuuspyynnöt**: Arviointi viikon kuluessa
- **Yhteisön osallistuminen**: Tarkistus viikon kuluessa
- **Tietoturvaongelmat**: Välitön priorisointi ja nopeutettu vastaus

## Ylläpitoaikataulu

### Säännölliset päivitykset
- **Kuukausittaiset tarkistukset**: Sisällön paikkansapitävyys ja linkkien toimivuuden tarkistaminen
- **Neljännesvuosittaiset päivitykset**: Merkittävät sisällön lisäykset ja parannukset
- **Puolivuosittaiset tarkistukset**: Kattava uudelleenjärjestely ja parantaminen
- **Vuosittaiset julkaisut**: Pääversion päivitykset merkittävin parannuksin

### Seuranta ja laadunvarmistus
- **Automaattinen testaus**: Koodiesimerkkien ja linkkien säännöllinen validointi
- **Yhteisön palautteen hyödyntäminen**: Käyttäjien ehdotusten säännöllinen sisällyttäminen
- **Teknologiapäivitykset**: Yhdenmukaisuus uusimpien Azure-palveluiden ja azd-julkaisujen kanssa
- **Esteettömyysauditoinnit**: Osallistavan suunnittelun periaatteiden säännöllinen tarkistaminen

## Versioiden tukikäytäntö

### Nykyisen version tuki
- **Uusin pääversio**: Täysi tuki ja säännölliset päivitykset
- **Edellinen pääversio**: Tietoturvapäivitykset ja kriittiset korjaukset 12 kuukauden ajan
- **Vanhat versiot**: Vain yhteisön tuki, ei virallisia päivityksiä

### Siirtymisohjeet
Pääversioiden julkaisun yhteydessä tarjoamme:
- **Siirtymisoppaat**: Vaiheittaiset siirtymisohjeet
- **Yhteensopivuushuomiot**: Tietoja yhteensopivuutta rikkovista muutoksista
- **Työkalutuki**: Komentosarjat tai apuohjelmat siirtymisen helpottamiseksi
- **Yhteisön tuki**: Siirtymistä koskeville kysymyksille tarkoitetut foorumit

---

**Siirtyminen**
- **Edellinen oppitunti**: [Opas](resources/study-guide.md)
- **Seuraava oppitunti**: Palaa kohteeseen [Päätason README](README.md)

**Pysy ajan tasalla**: Seuraa tätä tietovarastoa saadaksesi ilmoituksia uusista julkaisuista ja tärkeistä oppimateriaalien päivityksistä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->