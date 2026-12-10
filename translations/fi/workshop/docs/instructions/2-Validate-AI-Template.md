# 2. Validoi malli

> Lähdeohjeet tarkistettu AZD 1.37.2:ta ja nykyistä esimerkkiä vasten 4. marraskuuta 2026. Kuvakaappaukset ovat havainnollistavia; portaalin navigointi, mallin oletusarvot ja palveluiden saatavuus voivat muuttua. Tässä tarkistuksessa ei tehty reaaliaikaista Azure-käyttöönottoa.

> [!TIP]
> **Tämän moduulin lopussa osaat:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Tarkista edellytykset

Työkalu [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) hallinnoi sovelluksen käyttöönottoa mallin määritysten, infrastruktuurin ja koodin avulla. Tarkista asennettu versio:

```bash
azd version
```

Käytä [nykyisen asennuksen/päivitysohjeita](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) tarvittaessa. Tarkistetussa esimerkissä AZD-versioksi ilmoitetaan `>=1.14.0`, mutta suositeltavaa on käyttää nykyistä tuettua versiota. Valinnaisilla tekoälylaajennuksilla on erilliset versiovaatimukset; tämän esimerkin tavallinen `azd up` työnkulku ei edellytä agents-laajennusta.

Ennen resurssien käyttöönottoa lue esimerkin [Azure-tilin määritysohjeet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) ja [käyttöönotto-opas](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Varmista tilaus, käyttöoikeudet, mallin saatavuus, alueellinen kiintiö ja odotetut kustannukset. Azure-ilmaistili ei takaa käyttöoikeutta kaikkiin tarvittaviin palveluihin tai niiden maksuttomuutta.

## 2. Avaa valittu esimerkki

Käytä [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) -varastoa, joka alustettiin moduulissa 1. Jos et ole alustanut sitä, valitse jokin seuraavista vaihtoehdoista:

- Avaa [esimerkin Codespace](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Kloonaa esimerkki ja noudata paikallisen/dev-container-määritystä.
- Tyhjässä **hakemistossa**, suorita:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Älä alusta toista mallia olemassa olevan projektin päälle. Suorita seuraavat komennot esimerkin juurihakemistosta, jossa `azure.yaml`sijaitsee, älä kurssivaraston juurihakemistosta.

Esimerkissä on agenttipohjainen chat-sovellus Container Appsissa, ja se ottaa käyttöön tukevia Foundry-resursseja. Tarkista nykyinen arkkitehtuuri ja valinnaiset palvelut sen sijaan, että pitäisit vanhaa kuvakaappausta täsmällisenä luettelona resursseista.

![Havainnollistava arkkitehtuuri](../../../../../translated_images/fi/architecture.8cec470ec15c65c7.webp)

## 3. Ota käyttöön harkiten

```bash
azd auth login
azd up
```

Tarkista kehotteet:

1. Valitse yksilöllinen AZD-ympäristön nimi.
2. Valitse oikea tilaus, älä vain ensimmäisenä tarjottua tilausta.
3. Valitse alue, jossa vaaditun mallin/versio/SKU ja kiintiösi ovat tuettuja.
4. Lue resurssien käyttöönoton, sovelluksen julkaisun ja käyttöönoton jälkeisten koukkujen tulosteet.

Tarkistetun mallin oletuksiin kuuluvat `gpt-5-mini`, versio `2025-08-07`ja `GlobalStandard`. Tarkista alustetun mallisi ja [tuettujen mallien/alueyhdistelmät](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Mikään alue ei varmasti toimi kaikissa tapauksissa.

Käyttöönoton kesto vaihtelee. Jos resurssien käyttöönotto epäonnistuu, säilytä virhe ja korjaa sen syy ennen uutta yritystä. Älä poista käyttöönottoa tai tyhjennä resursseja pysyvästi yleisenä vianmääritystoimena.

## 4. Validoi sovellus

```bash
azd show
```

Avaa kohteen päätepiste `api_and_frontend`, tai etsi Container App käyttöönoton resurssiryhmästä [Azure-portaalista](https://portal.azure.com/). Noudata esimerkin käyttöoikeuksien/todennusohjeita, jos sisäänkirjautumista vaaditaan; älä poista todennusta käytöstä vain saadaksesi savutestin läpi.

![Havainnollistava sovellusnäkymä](../../../../../translated_images/fi/03-test-application.471910da12c3038e.webp)

Kokeile muutamaa [esimerkkikysymystä](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Yleinen tietokysymys.
- Kysymys, jonka vastaus löytyy esimerkin ladatuista asiakirjoista.
- Kysymys, johon ei voi vastata näiden asiakirjojen perusteella.

Varmista, että käyttöliittymä latautuu, API vastaa, haku käyttää odotettuja tietoja, viittaukset vastaavat lähdesisältöä ja vastaamattomiin kysymyksiin suhtaudutaan asianmukaisesti. Pelkkä onnistunut `azd up` viesti ei osoita, että nämä asiat toteutuvat.

## 5. Tarkastele käyttöönotettua agenttia

Avaa projektisi [Foundry-portaalissa](https://ai.azure.com/). Tarkistetussa portaalipolussa valitse **Build**, ja sitten **Agents**, ja etsi esimerkin luoma agentti. Siirtymisvalikkojen nimet voivat muuttua.

Kirjaa muistiin:

- Agentin nimi ja versio.
- Määritetty mallin käyttöönotto.
- Todelliset ohjeet ja käytössä olevat työkalut.
- Mitkä tiedostot tai hakuindeksi on yhdistetty ja onnistuiko määritys.

Tarkistetussa esimerkissä käytetään arviointitesteissä agenttitunnistetta `agent_name:agent_version` muodossa. Älä kopioi vanhasta kuvakaappauksesta peräisin olevaa perinteisen agentin/ketjutunnistetta uudempaan API-työnkulkuun.

Vertaa ladattuja asiakirjoja tiedostoihin `src/files/` alustetussa versiossasi. Aiemmissa kuvakaappauksissa näkyi 32 tiedostoa; määrä ei ole taattu nykyinen oletusarvo. Varmista kaikki esimerkin asiakkaisiin liittyvät vastaukset/tuotteista todellisen synteettisen lähdedatan perusteella, äläkä lataa tähän harjoitukseen oikeiden asiakkaiden tietoja.

## 6. Vertaa leikkikenttään

Avaa valitun agentin leikkikenttä Foundryssa ja esitä sama hakukysymys. Vertaa määritettyä agentin versiota, työkaluja, viittauksia ja vastausten laatua käyttöönotettuun sovellukseen.

Vastaukset ovat todennäköisyyspohjaisia; sanasta sanaan vastaaminen ei ole kriteeri. Jos tulokset eroavat huomattavasti, tarkista, että sovellus ja leikkikenttä käyttävät samaa projektia, agentin/versiota ja tietämyslähdettä.

## 7. Tarkista havainnoinnin edellytykset

Esimerkin [havainnoinnin opas](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) on jäljityksen, arvioinnin ja red team -testauksen määritysten ensisijainen lähde.

Tarkistetussa infrastruktuurin oletusmäärityksessä Application Insights on käytössä, mutta **asiakaspuolen jäljitys on poissa käytöstä** (`ENABLE_AZURE_MONITOR_TRACING=false`). Valvontaresurssin luominen ei todista, että sovellus vie jäljitystietoja. Moduulissa 5 käsitellään jäljityksen käyttöönottoa ja testipyynnön luomista.

Tutki käynnistysongelmia Container Appin sovelluslokeista ja/API-virheitä. Tarkastele Foundryssa agentin käytettävissä olevia jäljitys- ja valvontanäkymiä. Arviointimerkinnät edellyttävät asiaankuuluvaa määritystä, tuettuja arvioijia/alueella ja todellisia pyyntöjä; niitä ei taata ilmestyvän automaattisesti jokaisen suorituksen yhteydessä.

Jätä kehotteen/ja vastauksen sisällön tallennus pois käytöstä, ellei sen tietosuoja-, säilytys-, käyttöoikeus- ja peittämisvaatimuksia ole tarkistettu.

## 8. Ymmärrä ympäristöarvot

AZD tallentaa valitun ympäristön kohteeseen `.azure/<environment-name>/`. Pysyvät syötteet ja käyttöönoton tulosteet voi lukea komennolla:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` luettelee kaikki arvot, jotka voivat sisältää arkaluonteisia määrityksiä. Älä liitä tulostetta julkisiin ongelmaraportteihin tai lokeihin.

AZD käyttää valittua ympäristöä suorittaessaan komentojensa/koukkuja, ja prosessin ympäristömuuttujat voivat myös vaikuttaa komentoihin ja malleihin. Tämä **ei** vie arvoja ylempään komentotulkkiin tai jokaiseen erikseen käynnistettyyn Python-prosessiin. Noudata esimerkin [paikallisen kehityksen ohjeita](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Mallin oletusarvoja voidaan käyttää kohteessa `infra/main.parameters.json` ilman, että ne näkyvät eksplisiittisinä paikallisina arvoina. Mielivaltaisen muuttujan asettaminen ei muuta infrastruktuuria, ellei malli käytä sitä.

Esimerkiksi tarkistetut mallin oletusarvot voi valita eksplisiittisesti näin:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Tarkista ensin yhteensopivuus, kapasiteetti, saatavuus ja suunnitellut muutokset. Infrastruktuurin päivitykset edellyttävät resurssien käyttöönottoa; `azd deploy` ei yksin riitä. Tuettujen mallien vaihtaminen ei yleensä edellytä koko sovelluksen purkamista.

`azd env refresh` noutaa käyttöönoton tulosteet käytettävissä olevalle ympäristölle; se ei palauta kaikkia mukautettuja syötteitä, synkronoi salaisuuksia eikä korvaa määritysten hallintaa.

## 9. Kirjaa lähtötilanne

- [ ] Oikea ympäristö, tilaus, alue ja malli on varmistettu.
- [ ] Resurssien käyttöönotto, sovelluksen julkaisu ja vaaditut määrityskoukut suoritettiin ilman ratkaisemattomia virheitä.
- [ ] Sovelluksen käyttöoikeus, chat, haku ja viittaukset on tarkistettu.
- [ ] Agentin/versio ja tietämyslähde on tunnistettu.
- [ ] Havainnoinnin edellytykset ja jäljellä olevat esteet on kirjattu.

Jatka aiheeseen [Pura malli](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->