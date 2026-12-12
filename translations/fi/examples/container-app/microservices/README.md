# Kaksi palvelua mikropalveluina — Azure Container Apps

**Taso:** Keskitaso · **Aika:** 45–60 minuuttia, sisältäen asetukset

Tämä oppimismalli toteuttaa **Node.js API -portin** ja **Pythonin vain luku -tuotepalvelun**.
Lähdekoodi, Docker-tiedostot, Bicep ja azd-konfiguraatio sisältyvät.
Se ei ole tuotantoon valmis järjestelmä.

## Mitä opit

- Julkaisemaan kaksi palvelua itsenäisesti.
- Käyttämään sisäistä backendin FQDN:ää HTTPS:n yli.
- Varmistamaan onnistuneet, ei löytynyt ja ei saatavilla -vastaukset.
- Ymmärtämään telemetriaa ja itsenäisiä skaalauksen rajoja.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Tuotekatalogi sisältää viisi kiinteää tuotetta muistissa. **POST-, PUT- tai DELETE-käsittelijöitä ei ole**,
tietokantaa, Service Busia, tilaus-/käyttäjä-/ilmoituspalvelua,
C#- tai Go-koodia ei ole. Nämä ovat tulevaisuuden kehitysideoita, eivät sisältyviä ominaisuuksia.
Portti ei tunnista käyttäjiä; sisäinen sisäänkäynti ei korvaa sovelluksen valtuutusta.


## Ennen aloittamista

Suorita [yksittäinen Flask-rajapinta](../../../../../examples/container-app/simple-flask-api) ensin.
Asenna ajantasainen vakaa azd (10.12.2026 vahvistettu julkaisu: 1.40.1), Azure CLI,
ja Docker, jonka taustaprosessi on käynnissä. Tarvitset Azure-tilauksen, resurssien
luonti- ja roolimääritysoikeudet sekä Container Apps -palvelun alueellisen kiintiön.

```bash
azd version
az version
docker info
azd auth login
az login
```

Käytä samaa tilausta molemmissa CLI-työkaluissa. Alla olevat komennot käyttävät Bashia.

## Ota käyttöön ja varmista

Tietovaraston juuresta:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Onnistui:** health 200; list 200, jossa **viisi** tuotetta; tuote 1 on Kannettava tietokone
hinnalla 999,99 ja varastossa 50; tuntematon tuote palauttaa 404.
Kuvaukset sisältyvät vastauksiin; aikaleimat vaihtelevat.

Alkuperäinen käyttöönotto käyttää julkisia hello-world-kuvia portissa 80, joten se ei yritä
hakea olemattomia kuvia tyhjästä rekisteristä. Palvelukohtaiset Bicep-moduulit
ja parametritiedostot korvaavat ne rakennetuilla kuville ja sovelluksen porteilla/tarkastuskojeilla aikana
`azd deploy`. Pääparametrit säilyttävät julkaistut kuvanimet myöhempää käyttöönottoa varten.

Integrointia varten tärkeimmät syötteet ovat edelleen `environmentName`, `location`,
`apiGatewayImage`, ja `productServiceImage`. Kuvan arvot vastaavat
`SERVICE_API_GATEWAY_IMAGE_NAME` ja `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Palvelun parametrit käyttävät `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, ja `PRODUCT_SERVICE_HOST` tulosteita. Rekisterin päätepiste
on `AZURE_CONTAINER_REGISTRY_ENDPOINT`; julkinen varmennuksen päätepiste on
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` on sisäinen HTTPS-URL-osoite.
Uusia käyttäjän antamia tunnistetietoja tai käyttöönoton parametreja ei ole.

## Palvelut ja verkotus

| Palvelu | Altistettavat päätepisteet | Oletusresurssit |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 kopiota |
| Tuote | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 kopiota |

Tuotteen ingressissä on `external: false` ja `allowInsecure: false`. Bicep injektoi
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` gatewayhin. HTTP toimisi
uudelleenohjaus; HTTPS vastaa määritettyä ingressiä. Lyhyen DNS-nimen on vastattava
**varsinaista Container Appin nimeä**, ei loogista palveluavainta `product-service`.
Älä yritä kutsua sisäistä URL-osoitetta suoraan läppäriltäsi.

Yhdyskäytävässä on viiden sekunnin aikakatkaisu tuotekutsuille. Puuttuvat tuotetunnukset
välittyvät 404-virheinä; siirtovirheet/muut taustajärjestelmän virheet palauttavat 503. Yhdyskäytävä
`/health` tarkistaa vain yhdyskäytävän, ei taustajärjestelmän käytettävyyttä.
Vastaukset eivät paljasta taustajärjestelmien osoitteita tai poikkeusten tietoja. Virheellinen JSON
palauttaa 400, liian suuri JSON-runko palauttaa 413, ja tuntemattomat reitit palauttavat JSON-muotoisen 404-virheen.

## Tiedostot ja asetukset

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Skaalaus, CPU/muisti, portit ja sondit määritellään `infra/app/*.bicep`. Muokkaa näitä
tiedostoja ja suorita `azd up` ottaaksesi infrastruktuurin käyttöön ja uudelleenjulkaistaksesi sovelluksen. Tässä esimerkissä ei ole
`GATEWAY_MAX_REPLICAS` -ympäristömuuttujaparametria.

Koodimuutoksille:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node-kuva käyttää Node 26 LTS:ää; Python-kuva käyttää Python 3.15:tä, joka täyttää
Microsoft OpenTelemetry 1.6.0:n `Python >=3.10` vaatimuksen. Molemmat suoritetaan ei-root-käyttäjinä ja sidotaan osoitteeseen
`0.0.0.0`Ingress/koettimet käyttävät porttia 8080 (yhdyskäytävä) ja porttia 8000 (tuote), vastaavasti.
Yksityisten kuvien noutamiseen käytetään erillisiä hallittuja identiteettejä, joilla on rekisteriin rajatut `AcrPull`,
eikä rekisterin järjestelmänvalvojan salasanoja. Rekisterin järjestelmänvalvojan tili on poistettu käytöstä.

Käytä lähdekoodin regressiotesteihin paikallisesti Python 3.15:tä ja Node.js 26.12.1:tä tai uudempaa 26.x-versiota:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Odotettavissa: kuusi tuotetestiä ja kahdeksan Node-testitulosta menee läpi. Yhdyskäytävätestit
testaavat paikallista testitaustajärjestelmää, mukaan lukien aikakatkaisun, yhteyden katkeamisen ja taustajärjestelmän 500-virheen,
404-virheen, virheelliset tunnisteet, virheellisen JSONin ja liian suuren syötteen. Ne eivät tarvitse Azureen liittyviä
tunnistetietoja. Käytössä olevan telemetrian regressiotestit testaavat myös oikeita SDK:ita uusissa
prosesseissa ja tallentavat span-tiedot paikallisesti sen sijaan, että ne lähetettäisiin Azureen.
Katso [versio- ja HTTP-testausoppaasta](../README.md#versions-and-local-regression-checks)
tarkat vakaat julkaisuversiot, viralliset lähteet ja valinnaiset pakettipeilin koontiargumentit.

## Paikallinen kehitys Dockerin avulla

Suorita tästä esimerkkihakemistosta. Käytä käyttäjän määrittelemää verkkoa, **älä `localhost`
yhdestä säilöstä toiseen saapumiseksi**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Odotettu: viisi tuotetta. HTTP:tä käytetään vain tässä paikallisessa Docker-verkossa.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Valvonta

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` avaa portaalinäkymän; se ei suoratoista päätelokin tietoja.
Node SDK:n on käynnistyttävä **ennen kuin Express ja Axios ladataan**. Application
Insights 3.17.1 tukee testattua Node.js 26.15.0 -suoritusaikaa (sen Node 26 -moottorin
versioalue on `^26.12.1`). npm override -määritykset pitävät tarkoituksella sen viejän versiossa
`1.0.0-beta.47`, joka vastaa Azure Monitor 1.21.0:n riippuvuutta, sekä OpenTelemetry API
versiossa `1.9.1`, SDK 2.x:n vertaisriippuvuusalueen sisällä. Viejä `beta.48` tuo mukanaan SDK 3.x:n
riippuvuuksia; molempien API-sukupolvien salliminen tässä riippuvuusgraafissa aiheutti rekisteröintivirheitä
ja sai tracer-palveluntarjoajan olemaan tekemättä mitään. Pidä nämä yhteensopivuusrajoitukset voimassa, kunnes
päivitys läpäisee käytössä olevan telemetrian regressiotestin.
HTTP-instrumentoinnin override-määritys lukitsee `@opentelemetry/instrumentation-http` versioon
`0.222.0` korjatakseen [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Tämä julkaisu peittää tunnetut arkaluonteiset kyselyparametrit, kuten allekirjoitettujen URL-osoitteiden
tunnistetiedot, saapuvien pyyntöjen span-tiedoista. Telemetrian regressiotesti tarkistaa tämän
peittämisen ja säilyttää samalla ei-arkaluonteiset kyselyparametrit.

Node SDK kerää yhdyskäytävän pyyntöjä/riippuvuuksia. Python käyttää tuettua
`microsoft-opentelemetry` jakelua, ei käytöstä poistettua OpenCensusia. Ennen Flaskin luomista,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
määrittää automaattisen Flask-pyyntöjen instrumentoinnin sekä tuettujen riippuvuuksien
instrumentoinnin ja sovelluslokit. Tuo `Flask` **vasta** kyseisen kutsun jälkeen: instrumentointiohjelma
korvaa `flask.Flask`, joten aiempi `from flask import Flask`
säilyttää luokan ilman instrumentointia, vaikka lokitus ja HTTP-riippuvuudet toimisivat.
Distro lukee
`APPLICATIONINSIGHTS_CONNECTION_STRING` ympäristöstä, johon se lisätään
Container Apps -salaisuutena Bicepin avulla. Telemetriaviejää ei käynnistetä, jos kyseinen arvo
puuttuu, joten paikalliset testit toimivat ilman verkkoyhteyttä. Noden ja Pythonin instrumentoinnin pitäisi
välittää standardin mukaista jäljityskontekstia; Azuren tietojen vastaanotto ja palvelujen välinen korrelaatio
vaativat silti käyttöönoton varmistamista.

Saapuvien HTTP SERVER -spanien pitäisi täyttää `requests`; lähtevien HTTP CLIENT -
spanit täyttävät `dependencies`. Pythonin `logger.info` viestit täyttävät `traces`,
eivät `requests`, vaikka niiden tekstissä lukisi ”Request”. Gatewayn `console.log`
viestit pysyvät stdout-lokeina; konsolin telemetriaa ei ole otettu käyttöön. Otanta ja
tiedon sisäänlukuviive tarkoittavat, ettei näissä taulukoissa välttämättä ole yhtä monta riviä.
Asettamaton runtime-muuttuja `OTEL_SERVICE_NAME` tuottaa vararoolin, kuten
`unknown_service:python3.15`; tämä ei yksin tarkoita, että pyyntöjen jäljitys olisi rikki.
Kyseistä runtime-muuttujaa ei tällä hetkellä lisätä Bicepillä eikä yhdistetä azd env -arvoista.

Application Insights Logsissa luo pyyntöjä ja tarkastele:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python-sovellusviesteille:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Salli viive tietojen keruussa ja otanta; älä odota tarkkaa pyyntömäärää tai
taattua viivettä. Ei ole määritetty räätälöityjä hälytyksiä tai kojelautoja.

## Käytännön harjoitukset

### Harjoitus 1: Muokkaa luetteloa

**Alkuperäispiste:** `src/product-service/main.py`.
**Tavoite:** varmista itsenäinen palvelun käyttöönotto.
Vaihda kannettavan varasto 50:stä 49:ään kiinteässä `products` listassa, suorita
`azd deploy product-service`, sitten pyyntö `${GATEWAY_URL}/api/products/1`.

**Onnistumiskriteerit / ratkaisu:** HTTP 200 ja `"stock":49`. Palauta 50 ja ota uudelleen käyttöön.
**Yleinen virhe:** muokataan gateway'ta sen sijaan, että muokattaisiin palvelua, joka omistaa hakemiston.
Tämä muuttaa lähdetietoja, ei pysyvää varastotietokantaa.

### Harjoitus 2: Vahvista replikan konfigurointi

**Lähtökohta:** `infra/app/product-service.bicep`.
**Tavoite:** havainnoi infrastruktuurin muutos arvaamatta autoskaalausta.
Vaihda `minReplicas: 1` arvoon `minReplicas: 2`, aja `azd up`, sitten:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Onnistumiskriteeri:** asetettu minimi on 2 ja maksimi pysyy 10.
Palauta minimiin 1 ja aja `azd up`.
**Yleinen ongelma:** `azd deploy` yksinään ei tee muutoksia muihin jaettuihin
infrastruktuureihin liittymättömiin osiin. Älä aseta `maxReplicas` nollaksi epäonnistumisen simuloimiseksi.
Tämä tarkistaa konfiguraation, ei kuormitustestiä tai taattua hetkellistä kopiokertaa.

### Harjoitus 3: Testaa palvelun puuttumisen käsittely paikallisesti

**Alku:** molemmat yllä olevat paikalliset Docker-kontit ovat käynnissä.
**Tavoite:** erottaa backend-vika puuttuvasta tuotteesta.
Pysäytä vain tuotekontti:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Onnistumiskriteerit:** pysäytyksen aikana yhdyskäytävä palauttaa 503-koodin
`"error":"Product service unavailable"`; uudelleenkäynnistyksen jälkeen lista palauttaa 200.
Yritä uudelleen lyhyen käynnistysviiveen jälkeen tarvittaessa.
**Yleinen ongelma:** yhdyskäytävän pysäyttäminen testaa toisenlaista vikaa (ei HTTP-vastausta).

## Kustannukset ja tuotannon aukot

Oletusarvoiset minimikopiot pitävät laskennan käynnissä. Rekisteröinti ja valvonta myös aiheuttavat
kustannuksia. Ei ole varmistettua kiinteää 50 dollarin kuukausimaksua: arvioi alueelliset CPU/muisti,
kopioiden tunnit, pyynnöt, rekisteri ja lokien säilytys
[Azure-hinnoittelulaskin](https://azure.microsoft.com/pricing/calculator/).
Poista oppimateriaali viipymättä.

Tuotantotyöhön kuuluu todennus/valtuutus, rajatut hallitut identiteetit,
pysyvä data, syötteen/vastauksen validointi, havainnoitavuuden varmistaminen,
kuormitus/vikatestaus, CI/CD, hälytykset ja palautumismenettelyt. Tilaus
palvelun, jonon tai tietokannan lisääminen on erillinen toteutustehtävä, ei valmis
harjoitus eikä ominaisuus, joka olisi jo täällä käytettävissä.

## Vianmääritys ja siivous

- **Kuvaa ei löytynyt ensimmäisen käyttöönoton aikana:** käynnistysprosessin tulisi käyttää julkista levykuvaa;
  varmista, että pääkuvan parametrin oletusarvot ja käyttöönottomoduulin yhdistämismääritykset ovat oikein.
- **Tuotteiden 503-virhe:** tarkista tuotteen lokit, levykuvan versio ja injektoitu sisäinen HTTPS-URL-osoite.
- **404 odottamaton polku:** tuote-API on vain luku -tilassa; tarkista reitti, älä olematonta CRUD-käsittelijää.
- **Ei telemetriaa:** tarkista suorituksenaikaiset yhteysmerkkijonot paljastamatta niitä ja
  varaa aikaa tietojen vastaanotolle. Varmista, että yhteysmerkkijonon ympäristömuuttuja on
  määritetty ennen käynnistystä; paikalliset ajot jättävät telemetrian tarkoituksella pois käytöstä.
  Pidä SDK:n käynnistys ennen sovelluskehysten tuonteja ja asenna versionhallintaan tallennettu lukitustiedosto
  komennolla `npm ci`; OpenTelemetry API:n eri sukupolvien yhdistelmä voi poistaa
  Node-palveluntarjoajan käytöstä huomaamatta. Pelkät lokiin kirjatut jäljet eivät todista Flask-pyyntöjen instrumentoinnin toimivuutta.

Tästä esimerkkihakemistosta:

```bash
azd down
```

Tarkista poiston kehotteet ja varmista, että omistettu resurssiryhmä poistetaan.

[Edellinen: Flask API](../../../../../examples/container-app/simple-flask-api) · [Seuraava: Tietokantasovellus](../../../../../examples/database-app) ·
[AI-kehitys](../../../docs/chapter-02-ai-development/README.md) ·
[Kurssin etusivu](../../../README.md) · [Ilmoita ongelmasta](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->