# 5. Mallipohjan mukauttaminen

[!TIP]
> **TÄMÄN MODUULIN JÄLKEEN OSAAT:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Lähtötilanteen määrittäminen

Käytä alustettua [Aloittaminen AI-agenttien kanssa](https://github.com/Azure-Samples/get-started-with-ai-agents) edellisten moduulien repositoriota. Kirjaa mallipohjan versio, AZD-versio, valittu ympäristö, mallin käyttöönotto ja toimivat esimerkkikysymykset ennen muutosten tekemistä.

Esimerkki toteuttaa agenttipohjaisen keskustelusovelluksen. Se ei **muutu** kahden agentin vähittäiskauppajärjestelmäksi pelkästään ympäristömuuttujia asettamalla tai lisää ohjetiedostoja tallentamalla. Lisäagentit, työkalujen käsittelijät, reititys, valtuutus ja tietojen käyttö edellyttävät sovelluskoodia.

Tarkastele Foundryssa käytössä olevan agentin ohjeita ja työkaluja. Testaa yksi tosiasioihin perustuva kysymys, yksi tiedonhakuun liittyvä kysymys ja yksi kysymys, johon esimerkkidata ei pysty vastaamaan. Varmista viittaukset alkuperäisistä lähdeasiakirjoista äläkä oleta sujuvan vastauksen olevan oikea.

## 5.2 Tietohaun mukauttaminen

Mallipohja tukee tiedostopohjaista hakua ja valinnaista Azure AI Search -integrointia. Noudata [ajantasaista AI Search -opasta](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) indeksointia ja työkalujen määritystä varten.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Palvelun käyttöönotto on vain yksi osa hakua. Ennen omien tietojen lataamista:

1. Varmista, että sinulla on lupa käyttää asiakirjoja, ja poista arkaluonteiset tiedot.
2. Valitse alueellasi tuettu upotusmalli ja määritä sen kanssa yhteensopiva versio, käyttöönottotyyppi ja vektoriulottuvuudet.
3. Luo/täytä indeksi esimerkin dokumentoidun prosessin mukaisesti.
4. Määritä agentin hakutyökalu käyttämään kyseistä indeksiä.
5. Testaa haku, viittaukset, valtuutus ja toiminta tilanteessa, jossa olennaista asiakirjaa ei löydy.

Älä vaihda mallista `text-embedding-3-small` toiseen upotusmalliin tarkistamatta ulottuvuuksia ja rakentamatta/vektoreita uudelleen indeksoimatta niitä tarvittaessa. Nimi, kuten `retail-products` ei tarkoita toteutettua luetteloa tai käyttöoikeuskäytäntöä.

## 5.3 Jäljitys ja valvonta

Noudata [esimerkin havainnointiohjetta](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Varmista, että vaadittu Application Insights -resurssi ja yhteys ovat jo olemassa; jos muutat infrastruktuuriasetuksia, käytä `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Lähetä testipyyntö ja tarkastele sitten Container Appin sovelluslokeja ja agentin jäljitysnäkymää Foundryssa. Tarkista viive, työkalukutsut, virheet sekä pyynnön ja jäljityksen välinen yhteys. Älä oleta telemetrian olevan yhdistetty vain siksi, että käyttöönotto onnistui.

Jätä `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` pois käytöstä, ellet ole nimenomaisesti arvioinut suostumusta, tietojen peittämistä, säilytystä ja käyttöoikeuksien hallintaa. Jäljitystiedot voivat sisältää arkaluonteisia työkalujen argumentteja tai asiakirjojen sisältöä, vaikka tavalliset sovelluslokit vaikuttaisivat harmittomilta.

## 5.4 Agentin arviointi

Esimerkin arvioinnin käynnistyskohta on nyt [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ei `evals/` hakemisto. Käytä esimerkin juurihakemistosta käsin sen dokumentoidut vaatimukset täyttävää Python-ympäristöä:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Suorita ensin [arvioinnin edellytykset](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testit lataavat määritykset valitusta `.azure/<environment>/.env`ympäristöstä; varmista, että oikea ympäristö on valittuna. Tärkeitä syötteitä ovat:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, esimerkin nykyisen version edellyttämässä muodossa (tarkistetussa versiossa käytetään `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, tuomarin mallin käyttöönottona

Tutustu testeihin, jotta ymmärrät arvioijan valinnan, kynnysarvot, vaaditut roolit ja mallien kustannukset. Suorituksen valmistuminen ei automaattisesti tarkoita laadunvarmistuksen läpäisemistä; tarkista pisteet, epäonnistuneet/ja virheelliset tapaukset sekä linkitetyt Foundry-tulokset.

### Erillinen AZD-arviointilaajennus

Yllä oleva Python-testi on **esimerkkikohtainen työnkulku**. Valinnainen `azure.ai.evaluations` laajennus on eri työnkulku, jolla on oma `evals/azure.eval.yaml` määrityksensä. Se asennetaan erikseen, eikä sisälly yleisesti saatavilla olevaan `microsoft.foundry` 1.0-pakettiin:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Katso laajennuksen täydelliset asennusohjeet kohdasta [arviointityönkulut ja siirtyminen](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Agents-laajennuksen beta.22-versiosta alkaen älä käytä poistettuja `azd ai agent eval` komentoja. Arviointilaajennuksen asentaminen ei muuta esimerkin Python-testejä eikä luo automaattisesti arviointimääritystä.

Erillistä **yleisesti saatavilla olevan isännöidyn agentin harjoitusta varten**, käytä tämän työpajan esimerkin ulkopuolista tyhjää kansiota ja noudata [Foundryn paikallisesta pilveen -opasta](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Siinä käytetään AZD 1.37.0+:aa, `microsoft.foundry` pakettia, Python 3.13+:aa ja ajantasaista uv:tä. Tutustut `azure.yaml`agenttiin, testaat sitä paikallisesti Agent Inspectorilla, otat lähdekoodin käyttöön etäkoontia varten Foundryssa ja luot/tarkastelet tietojoukkoa ja arviointiperustetta ennen `azd ai eval init --name quality`määritystä. Älä korvaa tämän esimerkin testejä äläkä oleta paketin asentamisen muuttavan sen isännöintimallia.

## 5.5 Tekoälyn red teaming ja jatkuva arviointi

Nykyinen esimerkki sisältää [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Suorita ensin edellytykset ja tarkista suunniteltu kohde ja kustannukset:

```bash
pytest tests/test_red_teaming.py -s
```

Käytä testaukseen valtuutettua käyttöönottoa ja synteettisiä tietoja. Tarkastele luotuja hyökkäyksiä ja tuloksia; tämä tarkistus ei osoita sovelluksen olevan turvallinen tai vaatimusten mukainen.

Myös [havainnointiohjeessa](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) kuvataan konttien käynnistyksen yhteydessä määritettävää jatkuvaa arviointia. Se arvioi todellisia käyttäjävuorovaikutuksia, ei luotua testiliikennettä, ja arvioijien tuki vaihtelee alueittain. Ilman vuorovaikutuksia arviointimerkintöjä ei synny. Tarkista asennetun esimerkin versio ja arvioijan määritys sen sijaan, että olettaisit jokaisessa käyttöönotossa olevan samat oletusarvot.

Todennus on erillinen arvioinnista. Noudata esimerkin dokumentoituja identiteetin/ja käyttöoikeuksien määritysohjeita. Julkisen päätepisteen suojaamisessa ei voi turvautua dokumentoimattomaan ”perustodennuksen vararatkaisuun”.

## 5.6 Suunnitteluharjoitus: vähittäiskaupan mukauttaminen

> [!WARNING]
> **Suunnitteluharjoitus, ei valmis käyttöönotto**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Laadi lyhyt suunnitelma, jossa käsittelet seuraavia asioita:

| Osa-alue | Päätös ja kerättävä näyttö |
|------|----------------------------------|
| Agenttien vastuut | Aloita yhdellä agentilla tai perustele erilliset Shopper- ja Loyalty-agentit sekä reitityslogiikka |
| Tiedot | Määritä synteettinen luettelo/ja palkkiotietojoukko sekä tietojen päivityksistä vastaava taho |
| Työkalut | Toteuta ensin vain luku -käsittelijät; määritä valtuutus ja validointi kaikille kirjoituksille |
| Mallit | Valitse saatavilla oleva mallin/versio/ja SKU-yhdistelmät sekä varmista kiintiö; vältä käyttämättömien mallien käyttöönottoa |
| Haku | Määritä indeksointi, upotusulottuvuudet, viittaukset ja asiakirjakohtaiset käyttöoikeuksien hallintakäytännöt |
| Arviointi | Lisää odotettujen vastausten, kysymysten joihin ei voi vastata, työkalujen käytön ja turvallisuuden testit sekä selkeät kynnysarvot |
| Toiminnot | Määritä telemetria, viiveen/ja virheiden budjetit, kustannusrajat sekä resurssien siivouksesta vastaava taho |

Tallentaminen `custom-agents/shopper-agent-instructions.md` ei saa esimerkkiä lataamaan sitä. Etsi sovelluskoodi, joka luo/tai päivittää agentin, liitä tarkistetut ohjeesi siihen ja varmista agentin tuloksena oleva versio ennen testausta. Ohjeet eivät voi myöntää pääsyä tietoihin tai työkaluihin, joita et ole toteuttanut.

Tee yksi muutos kerrallaan, ota muutetut osat uudelleen käyttöön ja suorita lähtötilanteen kysymykset ja arvioinnit uudelleen. Säilytä toimiva versio vertailua varten. Arkkitehtuurin suunnitteluun saat ideoita [vähittäiskaupan suunnitelmasta](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), joka ei sekään ole kokonainen vähittäiskauppasovellus.

> [!NOTE]
> **LABORATORIOTYÖN PÄÄTTEEKSI SINULLA PITÄISI OLLA**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Jatka kohtaan [Infrastruktuurin purkaminen](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->