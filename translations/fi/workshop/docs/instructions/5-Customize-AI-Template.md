# 5. Räätälöi mallipohja

!!! tip "TÄMÄN MODUULIN LOPPUUN MENNESSÄ OSAA"

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Perustason luominen

Käytä alustettuja [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) -varastoja aiemmista moduuleista. Kirjaa ylös mallipohjan revisio, AZD-versio, valittu ympäristö, mallin käyttöönotto ja toimivat esimerkkikysymykset ennen minkään muuttamista.

Esimerkki toteuttaa agenttiin perustuvan chat-sovelluksen. Se **ei** muutu kahden agentin vähittäisjärjestelmäksi pelkästään asettamalla ympäristömuuttujia tai tallentamalla lisäohjeistustiedostoja. Lisäagentit, työkalukäsittelijät, reititys, valtuutus ja tiedon saatavuus vaativat sovelluskoodia.

Tarkastele tällä hetkellä käyttöönotetun agentin ohjeita ja työkaluja Foundryssa. Testaa yksi tosiasiakysymys, yksi hakukysymys ja yksi kysymys, johon esimerkkidatat eivät vastaa. Varmista viittaukset vertaamalla alkuperäisiin lähdedokumentteihin sen sijaan, että olettaisit sujuvan vastauksen olevan oikea.

## 5.2 Räätälöi tiedonhaku

Mallipohja tukee tiedostopohjaista hakua ja valinnaista Azure AI Search -integraatiota. Seuraa [nykyistä AI Search -ohjetta](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) indeksoinnin ja työkalukonfiguraation osalta.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Palvelun käyttöönotto on vain yksi osa hakua. Ennen oman datan lataamista:

1. Varmista, että sinulla on lupa käyttää dokumentteja ja poista arkaluonteinen tieto.
2. Valitse alueessasi tuettu upotusmalli ja määritä sen yhteensopiva versio, käyttöönottoa tyyppi ja vektorin ulottuvuudet.
3. Luo/täytä indeksi esimerkin dokumentoidun prosessin mukaisesti.
4. Määritä agentin hakutyökalu käyttämään tätä indeksiä.
5. Testaa haku, viittaukset, valtuutus ja käyttäytyminen, kun relevanttia dokumenttia ei ole.

Älä vaihda `text-embedding-3-small`-upotusmallista toiseen tarkistamatta ulottuvuuksia ja uudelleenrakentamatta/uudelleenindeksoimatta vektoreita tarpeen mukaan. Nimi kuten `retail-products` ei ole toteutettu luettelo tai pääsynhallintapolitiikka.

## 5.3 Jäljitys ja valvonta

Seuraa [esimerkin havaittavuusohjetta](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Varmista, että vaadittu Application Insights -resurssi ja yhteys ovat jo olemassa; jos muutat infrastruktuuriasetuksia, käytä `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Lähetä testipyyntö ja tarkastele Container Appin sovelluslokit ja agentin jäljitysnäkymä Foundryssa. Tarkista viive, työkalukutsut, virheet ja pyynnön ja jäljityksen välinen korrelaatio. Älä oleta telemetrian olevan kytketty vain koska käyttöönotto onnistui.

Jätä `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` pois päältä, ellei sinulla ole nimenomaista suostumuksen, sensuurin, säilytyksen ja pääsynvalvonnan tarkastusta. Jäljitykset voivat sisältää arkaluonteisia työkalun argumentteja tai dokumentin sisältöä, vaikka tavalliset sovelluslokit näyttäisivät harmittomilta.

## 5.4 Agentin arviointi

Esimerkin arviointipiste on nyt [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ei `evals/`-hakemisto. Esimerkin juuressa käytä Python-ympäristöä, joka täyttää dokumentoidut vaatimukset:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Ennen ajoa suorita [arvioinnin ennakkovaatimukset](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testit lataavat konfiguraation valitusta `.azure/<environment>/.env`; varmista, että oikea ympäristö on valittuna. Tärkeitä syötteitä ovat:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID` käyttäen esimerkin vaatimaa formaattia (tarkasteltu versio käyttää `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, jota käytetään tuomari-mallin käyttöönotossa

Tutki testejä ymmärtääksesi arvioijan valinnan, kynnysarvot, vaaditut roolit ja mallin kustannukset. Suorituksen päättyminen ei automaattisesti tarkoita hyväksyttyä laadun hallintapistettä; tarkastele pisteitä, epäonnistuneita/virheellisiä tapauksia ja linkitettyjä Foundryn tuloksia.

### Erillinen AZD-arviointilaajennus

Kuten yllä oleva Python-testi on **esimerkkikohtainen työnkulku**. Valinnainen `azure.ai.evaluations`-laajennus on eri työnkulku, omalla `evals/azure.eval.yaml`-konfiguraatiollaan. Se asennetaan erikseen, eikä ole osana yleisesti saatavilla olevaa `microsoft.foundry` 1.0-kokonaisuutta:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Täydellistä laajennuksen asetusta varten katso [arviointityönkulut ja migraatio](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Agents-laajennuksen beta.22 versiosta lähtien, älä käytä poistettuja `azd ai agent eval`-komentoja. Arviointilaajennuksen asentaminen ei muunna esimerkin Python-testien toimintaa tai luo automaattisesti arviointikonfiguraatiota.

Erillistä **GA-hosted-agent-harjoitusta** varten käytä tyhjää kansiota tämän työpajan esimerkin ulkopuolella ja seuraa [Foundryn paikalliseen pilveen -kävelyä](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Se käyttää AZD 1.37.0+:aa, `microsoft.foundry`-pakettia, Python 3.13+:aa ja nykyistä uv:tä. Tarkastelet `azure.yaml`, testaat paikallisesti Agent Inspectorin kanssa, otat lähdekoodin etäiseen Foundry-rakennukseen käyttöön ja luot/tarkistat aineiston ja arviointikriteerit ennen kuin määrität `azd ai eval init --name quality`. Älä korvaa tämän esimerkin testejä tai oleta, että paketin asentaminen muuttaa sen isäntämallia.

## 5.5 AI red teaming ja jatkuva arviointi

Nykyinen esimerkki tarjoaa [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Täytä sen ennakkovaatimukset ja tarkastele suunniteltua kohdetta ja kustannuksia ennen ajoa:

```bash
pytest tests/test_red_teaming.py -s
```

Käytä valtuutettua testiympäristöä ja synteettistä dataa. Tarkastele luotuja hyökkäyksiä ja tuloksia; tämä skannaus ei takaa sovelluksen olevan turvallinen tai vaatimustenmukainen.

Myös [havaittavuusopas](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) kuvaa jatkuvan arvioinnin, joka on määritetty kontin käynnistyksen yhteydessä. Se arvioi todellisia käyttäjävuorovaikutuksia, ei generoituja testiliikenteitä, ja arviointituen saatavuus vaihtelee alueittain. Ei vuorovaikutuksia tarkoittaa ei arviointimerkintöjä. Tarkista asennettu esimerkkiversio ja arviointiasetukset sen sijaan, että olettaisit jokaisen käyttöönoton käyttävän samoja oletusasetuksia.

Todennus on erillinen arvioinnista. Noudata esimerkin dokumentoitua identiteetti/pääsyasetusta. Julkisen rajapinnan suojaamiseksi ei ole dokumentoitua ”perusautentikoinnin varavaihtoehtoa”.

## 5.6 Suunnitteluharjoitus: vähittäiskaupan räätälöinti

!!! warning "Suunnitteluharjoitus, ei valmis käyttöönotto"

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Kirjoita lyhyt suunnitelma, jossa käsitellään:

| Alue | Päätös ja kerättävä näyttö |
|------|----------------------------------|
| Agenttien vastuut | Aloita yhdellä agentilla, tai perustele erilliset Shopper- ja Loyalty-agentit ja reitityslogiikka |
| Tiedot | Määritä synteettinen katalogi/palkkiotietokanta ja päivitysten omistajuus |
| Työkalut | Toteuta ensin vain lukuoikeudet; määritä valtuutus ja validointi kaikille kirjoituksille |
| Mallit | Valitse saatavilla olevat malli/versio/SKU-yhdistelmät ja varmista kiintiö; vältä käyttämättömien mallien varaamista |
| Haku | Määritä indeksointi, upotusulottuvuudet, viitteet ja asiakirjatasoiset käyttöoikeudet |
| Arviointi | Lisää odotetun vastauksen, tukemattomien kysymysten, työkalujen käytön ja turvallisuustapaukset selkeine kynnysarvoineen |
| Käyttö | Määritä telemetria, latenssin/virhekustannukset, kulurajat ja siivousvastuut |

Tallentaminen `custom-agents/shopper-agent-instructions.md` ei saa esimerkkiä lataamaan sitä. Etsi sovelluskoodi, joka luo tai päivittää agentin, liitä tarkastamasi ohjeet sinne ja varmista agentin versio ennen testausta. Ohjeet eivät voi antaa pääsyä tietoihin tai työkaluihin, joita et ole toteuttanut.

Tee yksi muutos kerrallaan, ota vaikuttavat osat uudelleen käyttöön ja suorita peruskysymykset ja arvioinnit uudelleen. Säilytä toimiva versio vertailua varten. Arkkitehtuurivinkkejä löytyy myös [vähittäiskaupan pohjapiirroksesta](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), joka ei myöskään ole valmis sovellus.

!!! quote "TÄMÄN HARJOITUKSEN LOPUSSA SINULLA PITÄISI OLLA"

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Jatka kohtaan [Infrastruktuurin purku](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->