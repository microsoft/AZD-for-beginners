# Usein kysytyt kysymykset (UKK)

**Hanki apua luvuittain**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../README.md)
- **🚆 Asennusongelmat**: [Luku 1: Asennus ja määritys](../docs/chapter-01-foundation/installation.md)
- **🤖 Tekoälyä koskevat kysymykset**: [Luku 2: Tekoälylähtöinen kehitys](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 Vianmääritys**: [Luku 7: Vianmääritys ja virheenkorjaus](../docs/chapter-07-troubleshooting/common-issues.md)

## Johdanto

Tämä kattava UKK vastaa yleisimpiin Azure Developer CLI:tä (azd) ja Azure-käyttöönottoja koskeviin kysymyksiin. Löydä nopeita ratkaisuja yleisiin ongelmiin, tutustu parhaisiin käytäntöihin ja selvitä azd:n käsitteitä ja työnkulkuja.

## Oppimistavoitteet

Tämän UKK:n avulla voit:
- Löytää nopeasti vastauksia yleisiin Azure Developer CLI:tä koskeviin kysymyksiin ja ongelmiin
- Ymmärtää keskeisiä käsitteitä ja termejä käytännön kysymysten ja vastausten avulla
- Löytää vianmääritysratkaisuja yleisiin ongelmiin ja virhetilanteisiin
- Oppia parhaita käytäntöjä yleisten optimointia koskevien kysymysten avulla
- Tutustua edistyneisiin ominaisuuksiin ja toimintoihin asiantuntijatason kysymysten avulla
- Löytää tehokkaasti ohjeita kustannuksiin, tietoturvaan ja käyttöönottostrategioihin

## Oppimistulokset

Kun palaat tähän UKK:hon säännöllisesti, pystyt:
- Ratkaisemaan yleisiä Azure Developer CLI -ongelmia itsenäisesti annettujen ratkaisujen avulla
- Tekemään tietoon perustuvia päätöksiä käyttöönottostrategioista ja määrityksistä
- Ymmärtämään azd:n ja muiden Azure-työkalujen ja -palvelujen välisen suhteen
- Soveltamaan yhteisön kokemukseen ja asiantuntijoiden suosituksiin perustuvia parhaita käytäntöjä
- Selvittämään tehokkaasti todennus-, käyttöönotto- ja määritysongelmia
- Optimoimaan kustannuksia ja suorituskykyä UKK:n tietojen ja suositusten avulla

## Sisällysluettelo

- [Aloittaminen](#getting-started)
- [Todennus ja käyttöoikeudet](#authentication--access)
- [Mallit ja projektit](#templates--projects)
- [Käyttöönotto ja infrastruktuuri](#deployment--infrastructure)
- [Määritys ja ympäristöt](#configuration--environments)
- [Vianmääritys](#troubleshooting)
- [Kustannukset ja laskutus](#cost--billing)
- [Parhaat käytännöt](#best-practices)
- [Edistyneet aiheet](#advanced-topics)

---

## Aloittaminen

### K: Mikä on Azure Developer CLI (azd)?
**V**: Azure Developer CLI (azd) on kehittäjille suunnattu komentorivityökalu, joka nopeuttaa sovelluksen siirtämistä paikallisesta kehitysympäristöstä Azureen. Se tarjoaa parhaita käytäntöjä mallien avulla ja tukee käyttöönoton koko elinkaarta.

### K: Miten azd eroaa Azure CLI:stä?
**V**: 
- **Azure CLI**: Yleiskäyttöinen työkalu Azure-resurssien hallintaan
- **azd**: Kehittäjille suunnattu työkalu sovellusten käyttöönottotyönkulkuihin
- azd:llä on oma todennus- ja käyttöönottotyönkulkunsa; Azure CLI on erillinen, täydentävä työkalu
- azd sisältää malleja, ympäristönhallinnan ja käyttöönoton automatisoinnin

### K: Tarvitsenko Azure CLI:n asennettuna azd:n käyttöä varten?
**V**: AZD:n peruskäyttö ei sitä edellytä. Todenna komennolla `azd auth login`. Asenna Azure CLI erikseen, jos mallin hook tai harjoitus suorittaa nimenomaisesti `az` komentoja.

### K: Mitä ohjelmointikieliä azd tukee?
**V**: azd ei ole sidottu tiettyyn ohjelmointikieleen. Se toimii seuraavien kanssa:
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- Staattiset verkkosivustot
- Kontitetut sovellukset

### K: Voinko käyttää azd:tä olemassa olevien projektien kanssa?
**V**: Kyllä! Voit joko:
1. käyttää komentoa `azd init` lisätäksesi azd-määritykset olemassa oleviin projekteihin
2. mukauttaa olemassa olevia projekteja azd-mallin rakenteeseen sopiviksi
3. luoda mukautettuja malleja nykyisen arkkitehtuurisi pohjalta

### K: Mitä tapahtui Foundry-laajennuksen yleisen saatavuuden myötä?
**V**: Paketti `microsoft.foundry` saavutti version 1.0 ja yleisen saatavuuden 5. marraskuuta 2026. AZD-versiolla 1.37.0 tai uudemmalla voit asentaa komennolla `azd ext install microsoft.foundry` seitsemän ydintoimintojen laajennusta agenteille, yhteyksille, tarkastimelle, projekteille, rutiineille, taidoille ja työkalupakeille. Kyseessä ei ole uusi komentojen nimiavaruus, ja sen osat versioidaan itsenäisesti. Arvioinnit, tietojoukot, hienosäätö ja mukautetut mallit asennetaan erikseen; valinnaisista esikatseluominaisuuksista ei tule yleisesti saatavilla olevia vain siksi, että paketti on yleisesti saatavilla.

Opastuksessa [isännöidyn agentin käyttöönottoon](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käytetään Python 3.13:a tai uudempaa versiota ja uv:n nykyistä versiota. `azd ai agent run` avaa Agent Inspectorin paikallisesti, mutta mallikutsut käyttävät edelleen Azurea ja aiheuttavat kustannuksia. Kooditila `azd deploy` lataa lähdekoodin etärakennusta varten ilman paikallista konttirakennusta.

### K: Poistaako `azd down` isännöidyn agentin olemassa olevasta Foundry-projektista?
**V**: Ei isännöidyn agentin pikaoppaan uudelleenkäytettävän projektin toimintatavassa: se jättää projektin, isännöidyn agentin ja muut resurssit ennalleen. Poista tarpeettomat resurssit erikseen äläkä poista jaettuja resursseja. Jos ympäristö loi uuden Foundry-projektin, `azd down` poistaa sen resurssiryhmän ja kaiken siihen kuuluvan. Tutustu [siivousohjeisiin](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) ja poistamisen vahvistuskehotteisiin ennen vahvistamista.

---

## Todennus ja käyttöoikeudet

### K: Miten todennan Azuren kanssa azd:tä käyttäessäni?
**V**: Käytä komentoa `azd auth login` joka avaa selainikkunan Azure-todennusta varten. CI-/CD-tilanteissa käytä palvelun päänimiä tai hallittuja identiteettejä.

### K: Voinko käyttää azd:tä useiden Azure-tilausten kanssa?
**V**: Kyllä. Määritä komennolla `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` kullekin ympäristölle käytettävä tilaus.

### K: Mitä käyttöoikeuksia tarvitsen azd-käyttöönottoon?
**V**: Tarvitset yleensä seuraavat:
- **Contributor** -rooli resurssiryhmässä tai tilauksessa
- **User Access Administrator** jos otat käyttöön resursseja, jotka edellyttävät roolimäärityksiä
- Tarvittavat käyttöoikeudet vaihtelevat mallin ja käyttöönotettavien resurssien mukaan

### K: Voinko käyttää azd:tä CI-/CD-putkissa?
**V**: Ehdottomasti! azd on suunniteltu CI-/CD-integraatioon. Käytä todennukseen palvelun päänimiä ja määritä asetukset ympäristömuuttujilla.

### K: Miten käsittelen todennuksen GitHub Actionsissa?
**V**: Suosi työkuorman identiteetin federoitumista (OIDC), joka määritetään komennolla `azd pipeline config`. Luotu työnkulku asentaa AZD:n ja todentaa sen suoraan federoidulla identiteetillä. Pelkkä `azure/login` vaihe ei kirjaa AZD:tä sisään. Kirjautumisvaihe olemassa olevassa työssä on seuraavanlainen:
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

Tee valmistelu tai käyttöönotto kirjautumisen jälkeen, kun haluttu AZD-ympäristö, tilaus ja sijainti on määritetty. Identiteetin federoidun tunnistetiedon on luotettava työnkulun arkiston/viitteeseen tai GitHub-ympäristöön, ja sen Azure-roolien on sallittava pyydetyt toiminnot.

---

## Mallit ja projektit

### K: Mistä löydän azd-malleja?
**V**: 
- Viralliset mallit ja yhteisön mallit: [Awesome AZD](https://azure.github.io/awesome-azd/)
- Yhteisön mallit: hae GitHubista hakusanalla "azd-template"
- Käytä komentoa `azd template list` saatavilla olevien mallien selaamiseen

### K: Miten luon mukautetun mallin?
**V**: 
1. Aloita olemassa olevan mallin rakenteesta
2. Muokkaa `azure.yaml`, infrastruktuuritiedostoja ja sovelluskoodia
3. Testaa huolellisesti komennolla `azd up`
4. Julkaise GitHubissa sopivilla tunnisteilla

### K: Voinko käyttää azd:tä ilman mallia?
**V**: Kyllä, luo komennolla `azd init` tarvittavat määritystiedostot olemassa olevaan projektiin. Sinun on määritettävä manuaalisesti `azure.yaml` ja infrastruktuuritiedostot.

### K: Mitä eroa on virallisilla ja yhteisön malleilla?
**V**: 
- **Viralliset mallit**: Microsoft ylläpitää niitä, niitä päivitetään säännöllisesti ja niihin kuuluu kattava dokumentaatio
- **Yhteisön mallit**: Kehittäjien luomia; ne voivat palvella erikoistuneita käyttötapauksia, ja niiden laatu ja ylläpito voivat vaihdella

### K: Miten päivitän projektini mallin?
**V**: Malleja ei päivitetä automaattisesti. Voit:
1. vertailla ja yhdistää lähdemallin muutokset manuaalisesti
2. aloittaa alusta komennolla `azd init` käyttäen päivitettyä mallia
3. valita yksittäisiä parannuksia päivitetyistä malleista

---

## Käyttöönotto ja infrastruktuuri

### K: Mitä Azure-palveluita azd voi ottaa käyttöön?
**V**: azd voi ottaa käyttöön minkä tahansa Azure-palvelun Bicepin/ARM-mallien avulla, mukaan lukien:
- App Services, Container Apps ja Functions
- Tietokannat (SQL, PostgreSQL ja Cosmos DB)
- Storage, Key Vault ja Application Insights
- Verkko-, tietoturva- ja valvontaresurssit

### K: Voinko ottaa käyttöön useilla alueilla?
**V**: Kyllä. Määritä Bicep-malleihisi useita alueita ja aseta kullekin ympäristölle sopiva sijaintiparametri.

### K: Miten käsittelen tietokannan skeeman siirrot?
**V**: Käytä käyttöönoton hookeja komennossa `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### K: Voinko ottaa käyttöön vain infrastruktuurin ilman sovelluksia?
**V**: Kyllä, käytä komentoa `azd provision` ottaaksesi käyttöön vain malleissasi määritetyt infrastruktuurikomponentit.

### K: Miten otan käyttöön olemassa oleviin Azure-resursseihin?
**V**: Kyllä, jos malli tukee sitä. Viittaa olemassa oleviin resursseihin Bicepin `existing` määrityksillä tai mallin dokumentoiduilla olemassa olevien resurssien parametreilla ja yhdistä sovelluspalvelut niille tarkoitettuihin kohteisiin. Tämä ei siirrä omistajuutta eikä luo puuttuvia käyttöoikeuksia automaattisesti. Tarkista malli ennen käyttöönottoa.

### K: Voinko käyttää Bicepin sijaan Terraformia?
**V**: Kyllä. AZD tukee sekä Terraformia että Bicepiä. Valitse Terraform-pohjainen malli tai määritä `infra.provider: terraform` komennossa `azure.yaml`sopivat Terraform-tiedostot ja tilan/taustajärjestelmän määritys. Katso [Terraform-työnkulku](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## Määritys ja ympäristöt

### K: Miten hallitsen eri ympäristöjä (kehitys, testaus, tuotanto)?
**V**: Luo erilliset ympäristöt komennolla `azd env new <environment-name>` ja määritä kullekin erilaiset asetukset:
```bash
azd env new development
azd env new staging  
azd env new production
```

### K: Mihin ympäristömääritykset tallennetaan?
**V**: Projektihakemiston `.azure` kansioon. Jokaisella ympäristöllä on oma kansionsa ja määritystiedostonsa.

### K: Miten määritän ympäristökohtaisia asetuksia?
**V**: Määritä ympäristömuuttujat komennolla `azd env set` :
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### K: Voinko jakaa ympäristömääritykset tiimin muiden jäsenten kanssa?
**V**: Kansio `.azure` sisältää arkaluonteisia tietoja, eikä sitä pidä tallentaa versionhallintaan. Sen sijaan voit:
1. Dokumentoida tarvittavat ympäristömuuttujat
2. Käyttää käyttöönottoskriptejä ympäristöjen määrittämiseen
3. Käyttää Azure Key Vaultia arkaluonteisten asetusten hallintaan

### K: Miten ohitan mallin oletusarvot?
**V**: Aseta mallin parametreja vastaavat ympäristömuuttujat:
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

Käyttöönottoon vaikuttavat vain mallin käyttämät muuttujat. `SKU_NAME` Yllä oleva on esimerkki mukautetusta syötteestä, ei yleinen AZD-asetus.

---

## Vianmääritys

### K: Miksi komento `azd up` epäonnistuu?
**V**: Yleisiä syitä:
1. **Todennusongelmat**: Suorita komento `azd auth login`
2. **Riittämättömät käyttöoikeudet**: Tarkista Azure-roolimääritykset
3. **Resurssien nimiristiriidat**: Tarkista ristiriitainen resurssi ja mallin nimenantoon liittyvät syötteet; luo tarvittaessa erillinen ympäristö komennolla `azd env new` eristämistä varten
4. **Kiintiö-/tai kapasiteettiongelmat**: Tarkista alueellinen saatavuus
5. **Mallivirheet**: Vahvista Bicep-mallit

### K: Miten teen käyttöönoton virheistä vianmäärityksen?
**V**: 
1. Käytä komentoa `azd deploy --debug` yksityiskohtaista tulostetta varten
2. Tarkista käyttöönottohistoria Azure-portaalissa
3. Tarkista Azure-portaalin toimintoloki
4. Käytä komentoa `azd show` nykyisen ympäristön tilan näyttämiseen

### K: Miksi ympäristömuuttujani eivät toimi?
**V**: Tarkista seuraavat:
1. Muuttujien nimet vastaavat täsmälleen mallin parametreja
2. Arvot on lainausmerkitty oikein, jos ne sisältävät välilyöntejä
3. Ympäristö on valittu: `azd env select <environment>`
4. Muuttujat on asetettu oikeassa ympäristössä

### K: Miten siivoan epäonnistuneet käyttöönotot?
**V**: 
```bash
azd down
```
Tarkista ensin valittu ympäristö ja poistamisen vahvistus. Tämä poistaa käyttöön otetut Azure-resurssit, ei paikallista `.azure` ympäristön määritystä. `--purge` pyytää lisäksi tuettujen, pehmeästi poistettujen resurssien pysyvää poistamista, ja sen voi estää säilytyksen/tyhjennyssuojaus; kyse ei ole tavanomaisesta palautustoimesta.

### K: Miksi sovellukseeni ei pääse käyttöönoton jälkeen?
**V**: Tarkista seuraavat:
1. Käyttöönotto valmistui onnistuneesti
2. Sovellus on käynnissä (tarkista lokit Azure-portaalissa)
3. Verkon suojausryhmät sallivat liikenteen
4. DNS- ja/mukautetut toimialueet on määritetty oikein

---

## Kustannukset ja laskutus

### K: Kuinka paljon azd-käyttöönotot maksavat?
**V**: Kustannukset riippuvat seuraavista:
- Käyttöönotetut Azure-palvelut
- Palvelutasot/Valitut SKU:t
- Alueelliset hintaerot
- Käyttötavat

Käytä [Azure-hinnoittelulaskuria](https://azure.microsoft.com/pricing/calculator/) arvioiden tekemiseen.

### K: Miten hallitsen azd-käyttöönottojen kustannuksia?
**V**: 
1. Käytä kehitysympäristöissä alemman tason SKU:ita
2. Määritä Azure-budjetit ja -hälytykset
3. Käytä komentoa `azd down` resurssien poistamiseen, kun niitä ei tarvita
4. Valitse sopivat alueet (kustannukset vaihtelevat sijainnin mukaan)
5. Käytä Azure Cost Management -työkaluja

### K: Onko azd-malleille tarjolla maksuttomia tasovaihtoehtoja?
**V**: Joissakin palveluissa on maksuttomia SKU-vaihtoehtoja tai kuukausittaisia käyttöoikeuksia, joihin sovelletaan kelpoisuus-, hosting-palvelupaketti-, alue- ja tilausrajoituksia. Tämä ei tee koko mallista maksutonta: tietokannoista, hausta, verkkoyhteyksistä, rekisteristä, telemetriasta ja mallien päättelystä voi aiheutua erillisiä maksuja. Tarkista [Azuren maksuttomien palveluiden luettelo](https://azure.microsoft.com/free/) ja kunkin resurssin ajantasainen hinnoittelu ennen käyttöönottoa.

### K: Miten arvioin kustannukset ennen käyttöönottoa?
**V**: 
1. Tarkista mallin `main.bicep` nähdäksesi luotavat resurssit
2. Käytä Azure-hinnoittelulaskuria ja määritä tarkat SKU-vaihtoehdot
3. Ota malli ensin käyttöön kehitysympäristössä ja seuraa todellisia kustannuksia
4. Käytä Azure Cost Managementia yksityiskohtaiseen kustannusanalyysiin

---

## Parhaat käytännöt

### K: Mitkä ovat azd-projektin rakenteen parhaat käytännöt?
**V**: 
1. Pidä sovelluskoodi erillään infrastruktuurista
2. Käytä palveluille kuvaavia nimiä tiedostossa `azure.yaml`
3. Toteuta koontikomentosarjoihin asianmukainen virheenkäsittely
4. Käytä ympäristökohtaisia määrityksiä
5. Sisällytä kattava dokumentaatio

### K: Miten järjestän useita palveluita azd:ssä?
**V**: Käytä suositeltua rakennetta:
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### K: Pitäisikö `.azure` kansio lisätä versionhallintaan?
**V**: **Ei!** Kansio `.azure` sisältää arkaluonteisia tietoja. Lisää se tiedostoon `.gitignore`:
```gitignore
.azure/
```

### K: Miten käsittelen salaisuuksia ja arkaluonteisia määrityksiä?
**V**: 
1. Käytä Azure Key Vaultia salaisuuksien tallentamiseen
2. Viittaa sovelluksen määrityksissä Key Vaultin salaisuuksiin
3. Älä koskaan lisää salaisuuksia versionhallintaan
4. Käytä hallittuja identiteettejä palveluiden väliseen todennukseen

### K: Mikä on suositeltu tapa toteuttaa CI/CD azd:llä?
**V**: 
1. Käytä kullekin vaiheelle erillistä ympäristöä (kehitys/esituotanto/tuotanto)
2. Toteuta automaattinen testaus ennen käyttöönottoa
3. Käytä todennukseen palvelun päänimiä
4. Tallenna arkaluonteiset määritykset putken salaisuuksiin/muuttujiin
5. Lisää hyväksyntäportit tuotantoon tehtäville käyttöönotolle

---

## Edistyneet aiheet

### K: Voinko laajentaa azd:tä mukautetuilla toiminnoilla?
**V**: Kyllä, käyttöönoton hookeilla tiedostossa `azure.yaml`:
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### K: Miten integroin azd:n nykyisiin DevOps-prosesseihin?
**V**: 
1. Käytä azd-komentoja nykyisissä putkien komentosarjoissa
2. Ota azd-mallit käyttöön yhdenmukaisena käytäntönä tiimeissä
3. Integroi nykyisiin valvonta- ja hälytysjärjestelmiin
4. Käytä azd:n JSON-tulostetta putki-integraatioon

### K: Voinko käyttää azd:tä Azure DevOpsin kanssa?
**V**: Kyllä, azd toimii minkä tahansa CI/CD-järjestelmän kanssa. Luo Azure DevOps -putkia, jotka käyttävät azd-komentoja.

### K: Miten voin osallistua azd:n kehittämiseen tai luoda yhteisömalleja?
**V**: 
1. **azd-työkalu**: Osallistu kehittämiseen: [Azure/azure-dev](https://github.com/Azure/azure-dev)
2. **Mallit**: Noudata [Awesome AZD -gallerian osallistumisohjeita](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. **Dokumentaatio**: Osallistu dokumentaation kehittämiseen: [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs)

### K: Millainen azd:n tiekartta on?
**V**: Katso [virallinen tiekartta](https://github.com/Azure/azure-dev/projects) suunnitelluista ominaisuuksista ja parannuksista.

### K: Miten siirryn muista käyttöönottotyökaluista azd:hen?
**V**: 
1. Analysoi nykyinen käyttöönottoratkaisu
2. Luo vastaavat Bicep-mallit
3. Määritä `azure.yaml` vastaamaan nykyisiä palveluita
4. Testaa perusteellisesti kehitysympäristössä
5. Siirrä ympäristöt vaiheittain

---

## Onko sinulla vielä kysyttävää?

### **Etsi ensin**
- Tarkista [virallinen dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- Hae [GitHub-ongelmista](https://github.com/Azure/azure-dev/issues) samankaltaisia ongelmia

### **Pyydä apua**
- [GitHub-keskustelut](https://github.com/Azure/azure-dev/discussions) – yhteisön tuki
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) – tekniset kysymykset
- [Azure Discord](https://discord.gg/azure) – reaaliaikainen keskustelu yhteisön kanssa

### **Ilmoita ongelmista**
- [GitHub-ongelmat](https://github.com/Azure/azure-dev/issues/new) – virheraportit ja ominaisuuspyynnöt
- Liitä mukaan olennaiset lokit, virheilmoitukset ja ongelman toistamiseen tarvittavat vaiheet

### **Lue lisää**
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*Tekninen ohjeistus tarkistettu: 4. marraskuuta 2026. Pilvipalveluiden saatavuus ja hinnoittelu on tarkistettava tilauksen ja alueen mukaan.*

---

**Siirtyminen**
- **Edellinen oppitunti**: [Sanasto](glossary.md)
- **Seuraava oppitunti**: [Opinto-opas](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->