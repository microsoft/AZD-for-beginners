# Opinto-opas – kattavat oppimistavoitteet

**Oppimispolun navigointi**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../README.md)
- **📖 Aloita oppiminen**: [Luku 1: Perusteet ja pika-aloitus](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Edistymisen seuranta**: [Kurssin suorittaminen](../README.md#-course-completion--certification)

## Johdanto

Tämä kattava opinto-opas sisältää jäsennellyt oppimistavoitteet, keskeiset käsitteet, harjoitukset ja arviointimateriaalit, joiden avulla voit oppia Azure Developer CLI:n (azd)-työkalun hallinnan. Seuraa oppaasta edistymistäsi ja varmista, että olet käsitellyt kaikki olennaiset aiheet.

## Oppimistavoitteet

Kun olet suorittanut tämän opinto-oppaan, osaat:
- hallita Azure Developer CLI:n perusteet ja edistyneet käsitteet
- kehittää käytännön taitoja Azure-sovellusten käyttöönotossa ja hallinnassa
- saada varmuutta käyttöönottojen vianmääritykseen ja optimointiin
- ymmärtää tuotantovalmiit käyttöönottokäytännöt ja tietoturvanäkökohdat

## Oppimistulokset

Kun olet suorittanut kaikki tämän opinto-oppaan osiot, osaat:
- suunnitella, ottaa käyttöön ja hallita kokonaisia sovellusarkkitehtuureja azd:n avulla
- toteuttaa kattavia valvonta-, tietoturva- ja kustannusten optimointistrategioita
- selvittää itsenäisesti monimutkaisia käyttöönotto-ongelmia
- luoda mukautettuja malleja ja osallistua azd-yhteisön toimintaan

## Oppimiskokonaisuus: 8 lukua

Käytä [päivättyä esimerkin validointitietuetta](../examples/VALIDATION.md) tämän oppaan rinnalla.
Oppaan joulukuun perustaso on **azd 1.40.2**; Foundry-paketin
**vähimmäisversio 1.37.0** ei ole väite uusimmasta versiosta. Savutesti on pieni tarkistus
käynnissä olevalle oikealle palvelulle, kuten sen terveystarkistuksen vastaukselle. Onnistunut koonti
ei yksin todista, että palvelu otetaan käyttöön tai toimii.

Aloita [paikallisen sovelluksen oppimispolusta](../examples/README.md#recommended-learning-path).
Käytä luotuja syötteitä ja Microsoft Entra -identiteettitodennusta, älä tallennettuja API
avaimia tai oikeita asiakastietoja. Vähittäiskaupan runkoprojektilla ja ulkoisilla projekteilla on
erilliset toteutus-, pakettiverkko- ja käyttöönottorajoitukset; valitse harjoitus niiden
dokumentoidun näytön perusteella sen sijaan, että olettaisit kaikkien esimerkkien olevan
valmiita suoritettaviksi sellaisinaan.

### Luku 1: Perusteet ja pika-aloitus (Viikko 1)
**Kesto**: 75–120 minuuttia, mukaan lukien ensimmäinen käyttöönotto | **Vaativuus**: ⭐

#### Oppimistavoitteet
- Ymmärrä Azure Developer CLI:n keskeiset käsitteet ja terminologia
- Asenna ja määritä AZD onnistuneesti kehitysalustallesi
- Ota ensimmäinen sovelluksesi käyttöön valmiin mallin avulla
- Käytä AZD:n komentorivikäyttöliittymää sujuvasti

#### Hallittavat keskeiset käsitteet
- AZD-projektin rakenne ja osat (azure.yaml, infra/, src/)
- Mallipohjaiset käyttöönottotyönkulut
- Ympäristön määrityksen perusteet
- Resurssiryhmien ja tilausten hallinta

#### Käytännön harjoitukset
1. **Asennuksen tarkistus**: Asenna AZD ja varmista asennus komennolla `azd version`
2. **Ensimmäinen käyttöönotto**: Ota käyttöön [paikallinen Flask-rajapinta](../../../examples/container-app/simple-flask-api) ja tarkista sen terveystarkistus- ja CRUD-vastaukset; älä aloita arkistoiduista todo-malleista
3. **Ympäristön määritys**: Määritä ensimmäiset ympäristömuuttujasi
4. **Resurssien tarkastelu**: Tutustu käyttöönotettuihin resursseihin Azure-portaalissa
5. **Kehitysympäristö**: Tarkista `azd version` -säilössä ja [dev container](../docs/chapter-01-foundation/dev-containers.md)-ympäristössä; erota kuvan koonnin onnistuminen käyttöönoton jälkeisistä määrityksistä ja vuorovaikutteisesta käynnistyksestä
6. **Siivouksen tarkistus**: Tarkista `azd down` valitsemassasi ympäristössä ja varmista, että sen resurssit poistuvat; älä tyhjennä tai poista uudelleenkäytettyjä projekteja automaattisesti

#### Arviointikysymykset
- Mitkä ovat AZD-projektin keskeiset osat?
- Miten alustat uuden projektin mallista?
- Mitä eroa on komennoilla `azd up` ja `azd deploy`?
- Miten hallitset useita ympäristöjä AZD:llä?

---

### Luku 2: Tekoälylähtöinen kehitys (Viikko 2)
**Kesto**: 4–5 tuntia, mukaan lukien työpaja | **Vaativuus**: ⭐⭐

#### Oppimistavoitteet
- Integroi Microsoft Foundry -palvelut AZD-työnkulkuihin
- Käytä GA- `microsoft.foundry` pakettia hosted-agent-kehitykseen AZD 1.37.0+:lla
- Ota tekoälypohjaisia sovelluksia käyttöön ja määritä ne
- Ymmärrä RAG:n (hakuun perustuvan täydennetyn generoinnin) toteutusmallit
- Hallitse tekoälymallien käyttöönottoja ja skaalausta

#### Hallittavat keskeiset käsitteet
- Microsoft Foundry Models -palvelun integrointi ja API-hallinta
- AI Searchin määritys ja vektori-indeksointi
- Mallien käyttöönottostrategiat ja kapasiteetin suunnittelu
- Tekoälysovellusten valvonta ja suorituskyvyn optimointi
- Local Agent Inspector verrattuna pilvipalvelun jäljitystietoihin, lähdekoodin käyttöönottoon ja versionhallinnassa oleviin arviointiresursseihin

#### Käytännön harjoitukset
1. **Salasanaton keskustelu**: Noudata ohjeita [paikallisen chat-CLI:n](../../../examples/azure-openai-chat) resurssien käyttöönottoon ja synteettisen vastauksen sekä keskusteluhistorian tarkistamiseen
2. **Valinnainen RAG-projekti**: Tutustu [Search + OpenAI -käyttöönottosuunnitelmaan](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ennen luotujen asiakirjojen indeksointia; sen taustajärjestelmän kuvan koonti ei vahvista koko sovelluksen toimivuutta
3. **Mallin määritys**: Määritä useita tekoälymalleja eri käyttötarkoituksiin
4. **Tekoälyn valvonta**: Ota Application Insights käyttöön tekoälykuormille
5. **GA Hosted Agent**: Noudata ohjeita [hosted-agent-oppaassa](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)vertaa paikallisia ja pilvivastauksia, tarkastele arviointitulosta ja varmista, kuka vastaa siivouksesta

#### Arviointikysymykset
- Miten Microsoft Foundry Models -palvelut määritetään AZD-mallissa?
- Mitkä ovat RAG-arkkitehtuurin keskeiset osat?
- Miten hallitset tekoälymallien kapasiteettia ja skaalausta?
- Mitkä valvontamittarit ovat tärkeitä tekoälysovelluksille?
- Mitä laajennuksia sisältyy pakettiin `microsoft.foundry`, ja miksi arvioinnit asennetaan erikseen?
- Miksi paikalliset agenttitestit aiheuttavat silti Azure-mallikustannuksia?
- Mitä `azd down` jättää jälkeensä, kun käytät olemassa olevaa Foundry-projektia uudelleen?
- Miksi toimiva paikallinen chat-CLI ei todista, että hosted-agent- tai RAG-sovellus on otettu käyttöön?

---

### Luku 3: Määritykset ja todennus (Viikko 3)
**Kesto**: 90–150 minuuttia, mukaan lukien integrointiharjoitukset | **Vaativuus**: ⭐⭐

#### Oppimistavoitteet
- Hallitse ympäristön määritys- ja hallintastrategiat
- Toteuta suojatut todennusmallit ja hallittu identiteetti
- Järjestä resurssit asianmukaisten nimeämiskäytäntöjen avulla
- Määritä usean ympäristön käyttöönotot (dev, staging, prod)

#### Hallittavat keskeiset käsitteet
- Ympäristöhierarkia ja määritysten etusijajärjestys
- Hallittu identiteetti ja palveluperiaatetodennus
- Key Vaultin integrointi salaisuuksien hallintaan
- Ympäristökohtaisten parametrien hallinta

#### Käytännön harjoitukset
1. **Usean ympäristön määritys**: Määritä dev-, staging- ja prod-ympäristöt
2. **Tietoturvan määritys**: Toteuta hallitun identiteetin todennus
3. **Salaisuuksien hallinta**: Integroi Azure Key Vault arkaluonteisia tietoja varten
4. **Parametrien hallinta**: Luo ympäristökohtaiset määritykset

#### Arviointikysymykset
- Miten määrität eri ympäristöjä AZD:llä?
- Mitä etuja hallitun identiteetin käytöllä on palveluperiaatteisiin verrattuna?
- Miten sovelluksen salaisuuksia hallitaan suojatusti?
- Mikä on AZD:n määrityshierarkia?

---

### Luku 4: Infrastruktuuri koodina ja käyttöönotto (Viikot 4–5)
**Kesto**: 2–3 tuntia lukemista; varaa lisäksi aikaa käyttöönotolle | **Vaativuus**: ⭐⭐⭐

#### Oppimistavoitteet
- Luo ja mukauta Bicep-infrastruktuurimalleja
- Toteuta edistyneitä käyttöönottomalleja ja työnkulkuja
- Ymmärrä resurssien provisiointistrategiat
- Suunnittele skaalautuvia usean palvelun arkkitehtuureja

- Ota konttisovelluksia käyttöön Azure Container Appsilla ja AZD:llä


#### Hallittavat keskeiset käsitteet
- Bicep-mallien rakenne ja parhaat käytännöt
- Resurssiriippuvuudet ja käyttöönottojärjestys
- Parametritiedostot ja mallien modulaarisuus
- Mukautetut koukut ja käyttöönoton automatisointi
- Konttisovellusten käyttöönottomallit (pika-aloitus, tuotanto, mikropalvelut)

#### Käytännön harjoitukset
1. **Mukautetun mallin luominen**: Rakenna usean palvelun sovellusmalli
2. **Bicepin hallinta**: Luo modulaarisia, uudelleenkäytettäviä infrastruktuurikomponentteja
3. **Käyttöönoton automatisointi**: Toteuta käyttöönottoa edeltävät/ja sen jälkeiset koukut
4. **Arkkitehtuurin suunnittelu**: Ota käyttöön monimutkainen mikropalveluarkkitehtuuri
5. **Konttisovelluksen käyttöönotto**: Ota käyttöön [yksinkertainen Flask-rajapinta](../../../examples/container-app/simple-flask-api) ja [mikropalveluarkkitehtuurin](../../../examples/container-app/microservices) esimerkit AZD:n avulla

#### Arviointikysymykset
- Miten luot mukautettuja Bicep-malleja AZD:lle?
- Mitkä ovat infrastruktuurikoodin järjestämisen parhaat käytännöt?
- Miten käsittelet resurssiriippuvuuksia malleissa?
- Mitkä käyttöönottomallit tukevat päivityksiä ilman käyttökatkoja?

---

### Luku 5: Usean agentin tekoälyratkaisut (Viikot 6–7)
**Kesto**: 2–3 tuntia | **Vaativuus**: ⭐⭐⭐⭐

#### Oppimistavoitteet
- Suunnittele ja toteuta usean agentin tekoälyarkkitehtuureja
- Orkestroi agenttien yhteistoimintaa ja viestintää
- Tunnista ennen tuotantokäyttöä tarvittavat toteutus- ja valvontatyöt
- Ymmärrä agenttien erikoistuminen ja työnkulkumallit
- Integroi konttipohjaisia mikropalveluja osaksi usean agentin ratkaisuja

#### Hallittavat keskeiset käsitteet
- Usean agentin arkkitehtuurimallit ja suunnitteluperiaatteet
- Agenttien viestintäprotokollat ja tietovirta
- Tekoälyagenttien kuormantasaus- ja skaalausstrategiat
- Usean agentin järjestelmien tuotantovalvonta
- Palvelujen välinen viestintä konttiympäristöissä

#### Käytännön harjoitukset
1. **Vähittäiskaupan arkkitehtuurin tarkastelu**: Analysoi vähittäiskaupan arkkitehtuuriluonnosta ja tunnista, mitkä sovelluskomponentit on toteutettava ennen käyttöönottoa
2. **Agenttien suunnittelu**: Määrittele Customer- ja Inventory-agenttien toiminta toteutustyönä; vähittäiskaupan konteissa ei ole agenttikoodia
3. **Arkkitehtuurin skaalaus**: Laadi kuormantasaus- ja vikasietoisuustestit sen sijaan, että olettaisit niiden sisältyvän toimitukseen
4. **Tuotantovalvonta**: Määrittele valvonta- ja hälytysvaatimukset; Application Insightsin provisiointi ei instrumentoi sovellusta
5. **Mikropalvelujen integrointi**: Laajenna [mikropalveluarkkitehtuurin](../../../examples/container-app/microservices) esimerkkiä tukemaan agenttipohjaisia työnkulkuja
6. **Valinnainen mallin savutesti**: Tutustu vähittäiskaupan [synteettisen päättelyn tarkistimeen](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) erikseen hyväksytyn provisioinnin jälkeen; kaikki neljä käyttöönottoa vaaditaan, eikä mallipäättely ole agentin päästä päähän -testi

#### Arviointikysymykset
- Miten suunnittelet tehokkaita usean agentin viestintämalleja?
- Mitkä ovat tekoälyagenttikuormien skaalaamisen keskeiset näkökohdat?
- Miten valvot ja selvität usean agentin tekoälyjärjestelmien ongelmia?
- Mitkä tuotantomallit varmistavat tekoälyagenttien luotettavuuden?

---

### Luku 6: Käyttöönottoa edeltävä validointi ja suunnittelu (Viikko 8)
**Kesto**: 2–4 tuntia lukemista; varaa lisää aikaa sovitettuun laboratorioharjoitukseen | **Vaativuus**: ⭐⭐

#### Oppimistavoitteet
- Tee kattavaa kapasiteettisuunnittelua ja resurssien validointia
- Valitse kustannustehokkaat Azure-SKU:t
- Toteuta automatisoidut ennakkotarkistukset ja validointi
- Suunnittele käyttöönotot kustannusten optimointistrategioiden avulla

#### Hallittavat keskeiset käsitteet
- Azure-resurssien kiintiöt ja kapasiteettirajoitukset
- SKU:n valintaperusteet ja kustannusten optimointi
- Automaattiset validointiskriptit ja testaus
- Käyttöönoton suunnittelu ja riskien arviointi

#### Käytännön harjoitukset
1. **Kapasiteetin analysointi**: Analysoi sovellustesi resurssivaatimuksia
2. **SKU-optimointi**: Vertaa palvelutasoja ja valitse kustannustehokkaat vaihtoehdot
3. **Validoinnin automatisointi**: Toteuta käyttöönottoa edeltäviä tarkistusskriptejä
4. **Kustannussuunnittelu**: Laadi käyttöönoton kustannusarvioita ja budjetteja

#### Arviointikysymykset
- Miten validoit Azure-kapasiteetin ennen käyttöönottoa?
- Mitkä tekijät vaikuttavat SKU:n valintaan?
- Miten automatisoit käyttöönottoa edeltävän validoinnin?
- Millä strategioilla käyttöönoton kustannuksia voidaan optimoida?
- Miksi ARM-validointi ja käytettävissä oleva mallikiintiö voivat läpäistä tarkistukset, vaikka palvelu silti hylkää provisioinnin?
- Mitä pitäisi tehdä, kun Azure ilmoittaa tilitason provisiointirajoituksesta kapasiteettipulan sijaan?

---

### Luku 7: Vianmääritys ja virheenkorjaus (Viikko 9)
**Kesto**: 1–1,5 tuntia | **Vaativuus**: ⭐⭐

#### Oppimistavoitteet
- Kehitä järjestelmällisiä AZD-käyttöönottojen virheenkorjaustapoja
- Ratkaise yleisiä käyttöönotto- ja määritysongelmia
- Selvitä tekoälyyn liittyviä ongelmia ja suorituskykyongelmia
- Toteuta valvonta ja hälytykset ongelmien ennakoivaa havaitsemista varten

#### Hallittavat keskeiset käsitteet
- Diagnostiikkatekniikat ja lokituskäytännöt
- Yleiset virhetilanteet ja niiden ratkaisut
- Suorituskyvyn valvonta ja optimointi
- Häiriötilanteisiin reagointi ja palautumismenettelyt

#### Käytännön harjoitukset
1. **Diagnostiikkataidot**: Harjoittele tarkoituksella rikkinäisillä käyttöönotoilla
2. **Lokien analysointi**: Käytä Azure Monitoria ja Application Insightsia tehokkaasti
3. **Suorituskyvyn viritys**: Optimoi hitaasti toimivia sovelluksia
4. **Palautumismenettelyt**: Toteuta varmuuskopiointi ja palautuminen katastrofitilanteista
5. **Virhetilanteiden turvallinen käsittely**: Poista yksityisistä diagnostiikkatiedoista tunnistetiedot; keskeytä ja ota yhteyttä Azure-tukeen palvelupuolen provisiointirajoituksen vuoksi sen sijaan, että yrittäisit kiertää sitä muuttamalla identiteettejä, alueita tai API-rajapintoja

#### Arviointikysymykset
- Mitkä ovat yleisimmät AZD-käyttöönottojen virheet?
- Miten selvität todennus- ja käyttöoikeusongelmia?
- Millaiset valvontastrategiat auttavat ehkäisemään tuotanto-ongelmia?
- Miten optimoit sovellusten suorituskykyä Azuressa?

---

### Luku 8: Tuotanto- ja yrityskäytännöt (Viikot 10–11)
**Kesto**: 2–3 tuntia | **Vaativuus**: ⭐⭐⭐⭐

#### Oppimistavoitteet
- Toteuta yritystason käyttöönottostrategioita
- Suunnittele tietoturvakäytäntöjä ja vaatimustenmukaisuuskehyksiä
- Luo valvonta-, hallinta- ja kustannustenhallintakäytännöt
- Luo skaalautuvia CI/CD-putkia AZD-integroinnilla
- Sovella tuotannon konttisovellusten parhaita käytäntöjä (tietoturva, valvonta, kustannukset, CI/CD)

#### Hallittavat keskeiset käsitteet
- Yritystason tietoturva- ja vaatimustenmukaisuusvaatimukset
- Hallintakehykset ja käytäntöjen toteutus
- Edistynyt valvonta ja kustannusten hallinta
- CI/CD-integrointi ja automatisoidut käyttöönottoputket
- Sinivihreät ja kanarialintujulkaisut konttikuormille

#### Käytännön harjoitukset
1. **Yritystason tietoturva**: Toteuta kattavia tietoturvakäytäntöjä
2. **Hallintakehys**: Määritä Azure Policy ja resurssien hallinta
3. **Edistynyt valvonta**: Luo koontinäyttöjä ja automatisoituja hälytyksiä
4. **CI/CD-integrointi**: Rakenna automatisoituja käyttöönottoputkia
5. **Tuotannon Container Apps**: Toteuta tietoturva, valvonta ja kustannusten optimointi [Mikropalveluarkkitehtuuri](../../../examples/container-app/microservices) -esimerkin pohjalta

#### Arviointikysymykset
- Miten toteutat yritystason tietoturvan AZD-käyttöönotossa?
- Millaiset hallintamallit varmistavat vaatimustenmukaisuuden ja kustannusten hallinnan?
- Miten suunnittelet skaalautuvan valvonnan tuotantojärjestelmille?
- Mitkä CI/CD-mallit sopivat parhaiten AZD-työnkulkuihin?

#### Oppimistavoitteet
- Azure Developer CLI:n perusteiden ja keskeisten käsitteiden ymmärtäminen
- azd:n asentaminen ja määrittäminen kehitysympäristöösi
- Ensimmäisen käyttöönoton tekeminen olemassa olevan mallin avulla
- azd-projektirakenteessa navigointi ja keskeisten osien ymmärtäminen

#### Keskeiset hallittavat käsitteet
- Mallit, ympäristöt ja palvelut
- azure.yaml-määrityksen rakenne
- azd:n peruskomennot (init, up, down, deploy)
- Infrastruktuuri koodina -periaatteet
- Azure-todennus ja -valtuutus

#### Harjoitukset

**Harjoitus 1.1: Asennus ja käyttöönotto**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Harjoitus 1.2: Ensimmäinen käyttöönotto**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Harjoitus 1.3: Projektirakenteen analysointi**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Itsearviointikysymykset
1. Mitkä ovat azd-arkkitehtuurin kolme keskeistä käsitettä?
2. Mikä on azure.yaml-tiedoston tarkoitus?
3. Miten ympäristöt auttavat hallitsemaan eri käyttöönottokohteita?
4. Mitä todennusmenetelmiä azd:n kanssa voi käyttää?
5. Mitä tapahtuu, kun suoritat komennon `azd up` ensimmäistä kertaa?

---

## Edistymisen seuranta- ja arviointikehys
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Harjoitus 2.2: Lisämääritykset**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Harjoitus 2.3: Tietoturvan määritys**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Itsearviointikysymykset
1. Miten azd käsittelee ympäristömuuttujien etusijajärjestystä?
2. Mitä käyttöönoton koukut ovat ja milloin niitä kannattaa käyttää?
3. Miten määrität eri SKU:t eri ympäristöille?
4. Mitä tietoturvavaikutuksia eri todennusmenetelmiin liittyy?
5. Miten hallitset salaisuuksia ja arkaluonteisia määritystietoja?

### Moduuli 3: Käyttöönotto ja resurssien provisiointi (Viikko 4)

#### Oppimistavoitteet
- Käyttöönoton työnkulkujen ja parhaiden käytäntöjen hallinta
- Infrastruktuuri koodina -ratkaisujen ymmärtäminen Bicep-mallien avulla
- Monimutkaisten usean palvelun arkkitehtuurien toteuttaminen
- Käyttöönoton suorituskyvyn ja luotettavuuden optimointi

#### Keskeiset hallittavat käsitteet
- Bicep-mallien rakenne ja moduulit
- Resurssien riippuvuudet ja järjestys
- Käyttöönoton strategiat (sinivihreä käyttöönotto, vaiheittaiset päivitykset)
- Usean alueen käyttöönotot
- Tietokantojen migraatiot ja tietojen hallinta

#### Harjoitukset

**Harjoitus 3.1: Mukautettu infrastruktuuri**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Harjoitus 3.2: Usean palvelun sovellus**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Harjoitus 3.3: Tietokantaintegraatio**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Itsearviointikysymykset
1. Mitä etuja Bicepin käytössä on ARM-malleihin verrattuna?
2. Miten tietokantamigraatiot käsitellään azd-käyttöönotossa?
3. Millaisia nollakatkon käyttöönoton strategioita on olemassa?
4. Miten hallitset palvelujen välisiä riippuvuuksia?
5. Mitä usean alueen käyttöönotossa on huomioitava?

### Moduuli 4: Käyttöönottoa edeltävä validointi (Viikko 5)

#### Oppimistavoitteet
- Kattavien käyttöönottoa edeltävien tarkistusten toteuttaminen
- Kapasiteettisuunnittelun ja resurssien validoinnin hallinta
- SKU-valintojen ja kustannusten optimoinnin ymmärtäminen
- Automaattisten validointiputkien rakentaminen

#### Keskeiset hallittavat käsitteet
- Azure-resurssien kiintiöt ja rajoitukset
- SKU-valintaperusteet ja kustannusvaikutukset
- Automaattiset validointikomentosarjat ja työkalut
- Kapasiteettisuunnittelun menetelmät
- Suorituskyvyn testaus ja optimointi

#### Harjoitukset

**Harjoitus 4.1: Kapasiteettisuunnittelu**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Harjoitus 4.2: Käyttöönottoa edeltävä validointi**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Harjoitus 4.3: SKU-optimointi**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Itsearviointikysymykset
1. Mitkä tekijät vaikuttavat SKU-valintoihin?
2. Miten varmistat Azure-resurssien saatavuuden ennen käyttöönottoa?
3. Mitkä ovat käyttöönottotarkistusten järjestelmän keskeiset osat?
4. Miten arvioit ja hallitset käyttöönoton kustannuksia?
5. Millainen valvonta on olennaista kapasiteettisuunnittelussa?

### Moduuli 5: Vianmääritys ja virheenkorjaus (Viikko 6)

#### Oppimistavoitteet
- Järjestelmällisten vianmääritysmenetelmien hallinta
- Monimutkaisten käyttöönotto-ongelmien virheenkorjauksen asiantuntemuksen kehittäminen
- Kattavan valvonnan ja hälytysten toteuttaminen
- Häiriötilanteisiin reagointi- ja palautumismenettelyjen rakentaminen

#### Keskeiset hallittavat käsitteet
- Yleiset käyttöönoton epäonnistumismallit
- Lokien analysointi- ja korrelaatiotekniikat
- Suorituskyvyn valvonta ja optimointi
- Tietoturvahäiriöiden tunnistus ja niihin reagointi
- Katastrofista palautuminen ja liiketoiminnan jatkuvuus

#### Harjoitukset

**Harjoitus 5.1: Vianmääritystilanteet**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Harjoitus 5.2: Valvonnan toteuttaminen**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Harjoitus 5.3: Häiriötilanteisiin reagointi**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Itsearviointikysymykset
1. Millainen on järjestelmällinen lähestymistapa azd-käyttöönottojen vianmääritykseen?
2. Miten korreloit useiden palvelujen ja resurssien lokit?
3. Mitkä valvontamittarit ovat tärkeimpiä ongelmien varhaisessa havaitsemisessa?
4. Miten toteutat tehokkaat katastrofista palautumisen menettelyt?
5. Mitkä ovat häiriötilanteisiin reagointisuunnitelman keskeiset osat?

### Moduuli 6: Edistyneet aiheet ja parhaat käytännöt (Viikot 7–8)

#### Oppimistavoitteet
- Yritystason käyttöönottomallien toteuttaminen
- CI:n/CD-integraation ja automaation hallinta
- Mukautettujen mallien kehittäminen ja yhteisöön osallistuminen
- Edistyneiden tietoturva- ja vaatimustenmukaisuusvaatimusten ymmärtäminen

#### Keskeiset hallittavat käsitteet
- CI/CD-putken integrointimallit
- Mukautettujen mallien kehittäminen ja jakelu
- Yritystason hallinta ja vaatimustenmukaisuus
- Edistyneet verkko- ja tietoturvamääritykset
- Suorituskyvyn optimointi ja kustannusten hallinta

#### Harjoitukset

**Harjoitus 6.1: CI/CD-integraatio**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Harjoitus 6.2: Mukautetun mallin kehittäminen**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Harjoitus 6.3: Yritystason toteutus**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Itsearviointikysymykset
1. Miten integroit azd:n nykyisiin CI/CD-työnkulkuihin?
2. Mitkä ovat mukautettujen mallien kehittämisen keskeiset huomioitavat asiat?
3. Miten toteutat hallinnan ja vaatimustenmukaisuuden azd-käyttöönotossa?
4. Mitkä ovat yritystason käyttöönottojen parhaat käytännöt?
5. Miten osallistut tehokkaasti azd-yhteisön toimintaan?

## Käytännön projektit

### Projekti 1: Henkilökohtainen portfoliosivusto
**Vaativuus**: Aloittelija  
**Kesto**: 1–2 viikkoa

Rakenna ja ota käyttöön henkilökohtainen portfoliosivusto käyttämällä seuraavia:
- Staattisen verkkosivuston isännöinti Azure Storagessa
- Mukautetun toimialueen määritys
- CDN-integraatio maailmanlaajuisen suorituskyvyn parantamiseksi
- Automaattinen käyttöönottoputki

**Tuotokset**:
- Toimiva Azureen käyttöönotettu verkkosivusto
- Mukautettu azd-malli portfoliosivustojen käyttöönottoon
- Käyttöönottoprosessin dokumentaatio
- Kustannusanalyysi ja optimointisuositukset

### Projekti 2: Tehtävienhallintasovellus
**Vaativuus**: Keskitaso  
**Kesto**: 2–3 viikkoa

Luo täyden pinon tehtävienhallintasovellus, jossa on seuraavat:
- App Serviceen käyttöönotettu React-käyttöliittymä
- Node.js-API-taustajärjestelmä todennuksella
- PostgreSQL-tietokanta migraatioineen
- Application Insights -valvonta

**Tuotokset**:
- Täydellinen sovellus käyttäjätodennuksella
- Tietokantaskeema ja migraatiokomentosarjat
- Valvontanäkymät ja hälytyssäännöt
- Usean ympäristön käyttöönottomääritys

### Projekti 3: Mikropalveluihin perustuva verkkokauppa-alusta
**Vaativuus**: Edistynyt  
**Kesto**: 4–6 viikkoa

Suunnittele ja toteuta mikropalveluihin perustuva verkkokauppa-alusta:
- Useita API-palveluita (luettelo, tilaukset, maksut, käyttäjät)
- Viestijonointegraatio Service Busin kanssa
- Redis-välimuisti suorituskyvyn optimointiin
- Kattava lokitus ja valvonta

**Viite-esimerkki**: Katso [Mikropalveluarkkitehtuuri](../../../examples/container-app/microservices) kahden palvelun oppimisesimerkkiä ja käyttöönotto-opasta varten. Jonot, pysyvä tallennus, todennus, maksujen käsittely ja tuotantokäyttöön viimeistely ovat erillisiä projektitöitä.

**Tuotokset**:
- Täydellinen mikropalveluarkkitehtuuri
- Palvelujen väliset viestintämallit
- Suorituskyvyn testaus ja optimointi
- Tuotantokäyttöön valmis tietoturvan toteutus

## Arviointi ja sertifiointi

### Tietotarkistukset

Suorita nämä arvioinnit kunkin moduulin jälkeen:

**Moduulin 1 arviointi**: Peruskäsitteet ja asennus
- Monivalintakysymyksiä keskeisistä käsitteistä
- Käytännön asennus- ja määritystehtäviä
- Yksinkertainen käyttöönottotehtävä

**Moduulin 2 arviointi**: Määritykset ja ympäristöt
- Ympäristönhallinnan tilanteita
- Määritysten vianmääritysharjoituksia
- Tietoturvamääritysten toteutus

**Moduulin 3 arviointi**: Käyttöönotto ja resurssien provisiointi
- Infrastruktuurin suunnitteluhaasteita
- Usean palvelun käyttöönoton tilanteita
- Suorituskyvyn optimointiharjoituksia

**Moduulin 4 arviointi**: Käyttöönottoa edeltävä validointi
- Kapasiteettisuunnittelun tapaustutkimuksia
- Kustannusten optimointiin liittyviä tilanteita
- Validointiputken toteutus

**Moduulin 5 arviointi**: Vianmääritys ja virheenkorjaus
- Ongelmien diagnosointiharjoituksia
- Valvonnan toteutustehtäviä
- Häiriötilanteisiin reagoinnin simulaatioita

**Moduulin 6 arviointi**: Edistyneet aiheet
- CI/CD-putken suunnittelu
- Mukautetun mallin kehittäminen
- Yritysarkkitehtuurin tilanteita

### Lopputyöprojekti

Suunnittele ja toteuta kokonaisratkaisu, joka osoittaa kaikkien käsitteiden hallinnan:

**Vaatimukset**:
- Monitasoinen sovellusarkkitehtuuri
- Useita käyttöönottoympäristöjä
- Kattava valvonta ja hälytykset
- Tietoturvan ja vaatimustenmukaisuuden toteutus
- Kustannusten optimointi ja suorituskyvyn hienosäätö
- Kattava dokumentaatio ja toimintaohjeet

**Arviointiperusteet**:
- Teknisen toteutuksen laatu
- Dokumentaation kattavuus
- Tietoturvan ja parhaiden käytäntöjen noudattaminen
- Suorituskyvyn ja kustannusten optimointi
- Vianmäärityksen ja valvonnan tehokkuus

## Opiskeluresurssit ja lähteet

### Virallinen dokumentaatio
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-dokumentaatio](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Yhteisöresurssit
- [AZD-malligalleria](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub -organisaatio](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub -tietovarasto](https://github.com/Azure/azure-dev)

### Harjoitteluympäristöt
- [Azure Free Account](https://azure.microsoft.com/free/)
- [Azure DevOps Free Tier](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Lisätyökalut
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Opiskeluaikataulusuositukset

### Päätoiminen opiskelu (8 viikkoa)
- **Viikot 1–2**: Moduulit 1–2 (Aloittaminen, määritykset)
- **Viikot 3–4**: Moduulit 3–4 (Käyttöönotto, käyttöönottoa edeltävät tehtävät)
- **Viikot 5–6**: Moduulit 5–6 (Vianmääritys, edistyneet aiheet)
- **Viikot 7–8**: Käytännön projektit ja loppuarviointi

### Osa-aikainen opiskelu (16 viikkoa)
- **Viikot 1–4**: Moduuli 1 (Aloittaminen)
- **Viikot 5–7**: Moduuli 2 (Määritykset ja ympäristöt)
- **Viikot 8–10**: Moduuli 3 (Käyttöönotto ja resurssien provisiointi)
- **Viikot 11–12**: Moduuli 4 (Käyttöönottoa edeltävä validointi)
- **Viikot 13–14**: Moduuli 5 (Vianmääritys ja virheenkorjaus)
- **Viikot 15–16**: Moduuli 6 (Edistyneet aiheet ja arviointi)

---

## Edistymisen seuranta- ja arviointikehys

### Lukujen suorituslista

Seuraa edistymistäsi kussakin luvussa näiden mitattavien tulosten avulla:

#### 📚 Luku 1: Perusteet ja pika-aloitus
- [ ] **Asennus valmis**: AZD asennettu ja toiminta tarkistettu omalla alustallasi
- [ ] **Ensimmäinen käyttöönotto**: todo-nodejs-mongo-malli otettu onnistuneesti käyttöön
- [ ] **Ympäristön määritys**: Ensimmäiset ympäristömuuttujat määritetty
- [ ] **Resurssien selaaminen**: Käyttöönotetut resurssit tutkittu Azure-portaalissa
- [ ] **Komentojen hallinta**: AZD:n peruskomentojen käyttö sujuu

#### 🤖 Luku 2: Tekoälylähtöinen kehitys  
- [ ] **Tekoälymallin käyttöönotto**: azure-search-openai-demo otettu onnistuneesti käyttöön
- [ ] **RAG-toteutus**: Asiakirjojen indeksointi ja haku määritetty
- [ ] **Mallien määritys**: Useita tekoälymalleja määritetty eri käyttötarkoituksiin
- [ ] **Tekoälyn valvonta**: Application Insights otettu käyttöön tekoälykuormia varten
- [ ] **Suorituskyvyn optimointi**: Tekoälysovelluksen suorituskykyä hienosäädetty

#### ⚙️ Luku 3: Määritykset ja todennus
- [ ] **Usean ympäristön määritys**: Kehitys-, testi- ja tuotantoympäristöt määritetty
- [ ] **Tietoturvan toteutus**: Hallittuun identiteettiin perustuva todennus määritetty
- [ ] **Salaisuuksien hallinta**: Azure Key Vault yhdistetty arkaluonteisia tietoja varten
- [ ] **Parametrien hallinta**: Ympäristökohtaiset määritykset luotu
- [ ] **Todennuksen hallinta**: Suojatut käyttömallit toteutettu

#### 🏗️ Luku 4: Infrastruktuuri koodina ja käyttöönotto
- [ ] **Mukautetun mallin luominen**: Usean palvelun sovellusmalli rakennettu
- [ ] **Bicepin hallinta**: Modulaarisia, uudelleenkäytettäviä infrastruktuurikomponentteja luotu
- [ ] **Käyttöönoton automatisointi**: Käyttöönottoa edeltävät/ja sen jälkeiset koukut toteutettu
- [ ] **Arkkitehtuurin suunnittelu**: Monimutkainen mikropalveluarkkitehtuuri otettu käyttöön
- [ ] **Mallien optimointi**: Mallit optimoitu suorituskyvyn ja kustannusten osalta

#### 🎯 Luku 5: Usean agentin tekoälyratkaisut
- [ ] **Vähittäiskaupan arkkitehtuurin arviointi**: Puuttuvat sovelluskomponentit tunnistettu ja niiden toteutus sekä validointi suunniteltu
- [ ] **Agenttien mukauttaminen**: Customer- ja Inventory-agenttien toimintaa muokattu
- [ ] **Arkkitehtuurin skaalaus**: Kuormantasaus ja automaattinen skaalaus toteutettu
- [ ] **Tuotannon valvonta**: Kattava valvonta ja hälytykset määritetty
- [ ] **Suorituskyvyn hienosäätö**: Usean agentin järjestelmän suorituskykyä optimoitu

#### 🔍 Luku 6: Käyttöönottoa edeltävä validointi ja suunnittelu
- [ ] **Kapasiteettianalyysi**: Sovellusten resurssivaatimukset analysoitu
- [ ] **SKU-optimointi**: Valittu kustannustehokkaat palvelutasot
- [ ] **Validoinnin automatisointi**: Toteutettu käyttöönottoa edeltävät tarkistusskriptit
- [ ] **Kustannussuunnittelu**: Laadittu käyttöönoton kustannusarviot ja budjetit
- [ ] **Riskien arviointi**: Tunnistettu käyttöönottoon liittyvät riskit ja pienennetty niitä

#### 🚨 Luku 7: Vianmääritys ja virheenkorjaus
- [ ] **Diagnosointitaidot**: Virheellisesti rikotut käyttöönotot saatu onnistuneesti toimimaan
- [ ] **Lokien analysointi**: Azure Monitoria ja Application Insightsia käytetty tehokkaasti
- [ ] **Suorituskyvyn viritys**: Hitaasti toimivien sovellusten suorituskykyä optimoitu
- [ ] **Palautusmenettelyt**: Varmuuskopiointi ja palautuminen katastrofitilanteista toteutettu
- [ ] **Valvonnan määrittäminen**: Ennakoiva valvonta ja hälytykset määritetty

#### 🏢 Luku 8: Tuotanto- ja yritystason toimintamallit
- [ ] **Yritystason tietoturva**: Kattavat tietoturvakäytännöt toteutettu
- [ ] **Hallintamalli**: Azure Policy ja resurssienhallinta otettu käyttöön
- [ ] **Edistynyt valvonta**: Koontinäytöt ja automaattiset hälytykset luotu
- [ ] **CI/CD-integraatio**: Automaattiset käyttöönottoputket rakennettu
- [ ] **Vaatimustenmukaisuuden toteutus**: Yritystason vaatimustenmukaisuusvaatimukset täytetty

### Oppimisen aikajana ja välitavoitteet

#### Viikot 1–2: Perustan rakentaminen
- **Välitavoite**: Ensimmäisen tekoälysovelluksen käyttöönotto AZD:n avulla
- **Validointi**: Toimiva sovellus käytettävissä julkisen URL-osoitteen kautta
- **Taidot**: AZD:n perustyönkulut ja tekoälypalveluihin integrointi

#### Viikot 3–4: Määritysten hallinta
- **Välitavoite**: Käyttöönotto useissa ympäristöissä suojattua tunnistautumista käyttäen
- **Validointi**: Sama sovellus otettu käyttöön dev-ympäristössä/staging-ympäristössä/prod-ympäristössä
- **Taidot**: Ympäristöjen hallinta ja tietoturvan toteutus

#### Viikot 5–6: Infrastruktuurin asiantuntemus
- **Välitavoite**: Mukautettu malli monimutkaiselle, useita palveluita sisältävälle sovellukselle
- **Validointi**: Toinen tiimin jäsen ottanut uudelleenkäytettävän mallin käyttöön
- **Taidot**: Bicepin hallinta ja infrastruktuurin automatisointi

#### Viikot 7–8: Edistynyt tekoälyn toteutus
- **Välitavoite**: Tuotantovalmis usean agentin tekoälyratkaisu
- **Validointi**: Järjestelmä käsittelee todellista kuormitusta valvonnan ollessa käytössä
- **Taidot**: Usean agentin orkestrointi ja suorituskyvyn optimointi

#### Viikot 9–10: Tuotantovalmius
- **Välitavoite**: Yritystason käyttöönotto, joka täyttää kaikki vaatimukset
- **Validointi**: Läpäisee tietoturvatarkastuksen ja kustannusoptimoinnin auditoinnin
- **Taidot**: Hallinta, valvonta ja CI/CD-integraatio

### Arviointi ja sertifiointi

#### Osaamisen arviointimenetelmät
1. **Käytännön käyttöönotot**: Toimivat sovellukset jokaista lukua varten
2. **Koodikatselmoinnit**: Mallien ja määritysten laadun arviointi
3. **Ongelmanratkaisu**: Vianmääritystilanteet ja niiden ratkaisut
4. **Vertaisopetus**: Käsitteiden selittäminen muille oppijoille
5. **Yhteisön toimintaan osallistuminen**: Mallien tai parannusten jakaminen

#### Ammatillisen kehittymisen tulokset
- **Portfolioprojektit**: Oppimiseen liittyvät käyttöönotot ja arkkitehtuuriharjoitukset; tuotantovalmius edellyttää erillistä toteutusta ja arviointia
- **Tekniset taidot**: Alan standardien mukainen AZD- ja tekoälykäyttöönottojen asiantuntemus
- **Ongelmanratkaisutaidot**: Itsenäinen vianmääritys ja optimointi
- **Yhteisön tunnustus**: Aktiivinen osallistuminen Azure-kehittäjäyhteisöön
- **Uralla eteneminen**: Taidot soveltuvat suoraan pilvi- ja tekoälyalan tehtäviin

#### Menestymisen mittarit
- **Käyttöönottojen onnistumisprosentti**: >95 % käyttöönotosta onnistuu
- **Vianmääritykseen kuluva aika**: <30 minuuttia yleisissä ongelmatilanteissa
- **Suorituskyvyn optimointi**: Osoitettavissa olevat parannukset kustannuksissa ja suorituskyvyssä
- **Tietoturvatarkastus**: Dokumentoi hallintakeinot ja jäljellä olevat puutteet organisaatiosi vaatimuksiin nähden; kurssin suorittaminen ei sertifioi vaatimustenmukaisuutta
- **Tiedon jakaminen**: Kyky ohjata muita kehittäjiä

### Jatkuva oppiminen ja yhteisöön osallistuminen

#### Pysy ajan tasalla
- **Azure-päivitykset**: Seuraa Azure Developer CLI:n julkaisutietoja
- **Yhteisötapahtumat**: Osallistu Azuren ja tekoälyn kehittäjätapahtumiin
- **Dokumentaatio**: Osallistu yhteisön dokumentaation ja esimerkkien laatimiseen
- **Palautesilmukka**: Anna palautetta kurssin sisällöstä ja Azure-palveluista

#### Uran kehittäminen
- **Ammatillinen verkosto**: Luo yhteyksiä Azure- ja tekoälyasiantuntijoihin
- **Esiintymismahdollisuudet**: Esittele oppimaasi konferensseissa tai tapaamisissa
- **Avoimen lähdekoodin kehittäminen**: Osallistu AZD-mallien ja -työkalujen kehittämiseen
- **Mentorointi**: Ohjaa muita kehittäjiä heidän AZD-oppimispolullaan

---

**Lukujen selaus:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../README.md)
- **📖 Aloita opiskelu**: [Luku 1: Perusteet ja pika-aloitus](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Edistymisen seuranta**: Seuraa etenemistäsi kattavassa kahdeksan luvun oppimiskokonaisuudessa
- **🤝 Yhteisö**: [Azure Discord](https://discord.gg/microsoft-azure) tukea ja keskustelua varten

**Opintojen edistymisen seuranta**: Käytä tätä jäsenneltyä opasta Azure Developer CLI:n hallintaan vaiheittaisen ja käytännönläheisen oppimisen kautta, jonka tulokset ja ammatillisen kehittymisen hyödyt ovat mitattavissa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->