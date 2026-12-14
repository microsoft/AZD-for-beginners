# Container Appsin käyttöönottoesimerkkejä AZD:llä

Tämä hakemisto sisältää kaksi opetusnäytettä, joissa on lähdekoodi, Dockerfile-tiedostot,
Bicep-infrastruktuuri ja `azure.yaml`. Kumpikaan niistä ei ole tuotantokäyttöön kovennettu.

## Valitse esimerkki

| Näyte | Toteutus | Edellytys |
|---|---|---|
| [Yksinkertainen Flask-API](../../../../examples/container-app/simple-flask-api) | Yksittäinen Python CRUD -rajapinta, muistissa säilytettävät kohteet, kuntotarkistukset, HTTP-skaalaus | CLI:n ja HTTP:n perusteet |
| [Kahden palvelun mikropalvelut](../../../../examples/container-app/microservices) | Node.js-yhdyskäytävä, sisäinen vain luku -Python-tuotepalvelu, telemetria ja skaalaus | Suorita ensin yhden palvelun näyte |

Varaa 30–60 minuuttia asennukseen ja tarkistukseen. Azure-resurssien luonnin kesto vaihtelee.

## Edellytykset

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) tarkistuskomentoja varten
- Docker ja käynnissä oleva taustapalvelu näiden säilökuvien rakentamista varten
- Azure-tilaus, jossa on resurssien luontioikeudet ja riittävä aluekohtainen kiintiö
- Bash komentotulkkiesimerkkejä varten tai vastaavat PowerShell-komennot

```bash
azd version
az version
docker info
azd auth login
az login
```

Työkaluilla on erilliset kirjautumisistunnot. Käytä ajantasaista vakaata azd-versiota; tarkistushetkellä
vahvistettu julkaisu (2026-12-10) on 1.40.1. Vanhemmat vähimmäisversiota koskevat väitteet eivät ole
yhteensopivuustakuu.

## Pika-aloitus

Suorita seuraavat komennot repositorion juurihakemistossa:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Odotettu tulos: HTTP 200 ja `"status": "healthy"`. Noudata näytteen README-ohjeita kohteen luomiseen,
lukemiseen, päivittämiseen ja poistamiseen sekä lokien tarkasteluun.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Alkuvaiheen käyttöönotossa käytetään julkista hello-world-kuvaa portissa 80. Palvelukohtaiset
Bicep-parametritiedostot mahdollistavat sen, että `azd deploy` voit korvata sen rakennetun sovelluksen kuvalla
ja oikealla sovellusportilla/sekä kuntotarkistuksilla (8000 Flaskille/tuotteelle, 8080 yhdyskäytävälle).
Pidä nämä tiedostot niiden `azure.yaml` `module` asetusten kanssa.

## Määritys: mikä muuttaa mitä

`azure.yaml` valitsee lähdehakemistot, kielet, isännät ja käyttöönottomoduulit.
Säilön suorittimen/muisti, sisääntuleva liikenne, kuntotarkistukset, replikoiden määrä ja skaalaussäännöt määritellään
tiedostossa **Bicep,**, eivät mielivaltaiset `resources`, `scale`tai `regions` palveluominaisuudet.

`azd env set SOME_VALUE ...` tallentaa arvon paikallisesti. Se muuttaa käyttöönotettua
resurssia vain, jos parametri, ympäristömääritys tai koukku käyttää sitä nimenomaisesti
arvoa. Nämä esimerkit eivät käytä `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`eivätkä azd-ympäristöarvoista tulevia mukautettuja canary-asetuksia.
Muokkaa kyseistä Bicep-tiedostoa ja suorita `azd up` resurssien uudelleenluontia ja käyttöönottoa varten.

Älä sijoita sovelluksen lähdekoodia hakemistoon `infra/`. `project` sen on osoitettava lähdehakemistoon,
jossa ovat Dockerfile ja riippuvuusluettelo.

## Valvonta ja kustannukset

- `azd monitor --logs` avaa portaalinäkymän; se ei ole päätteen lokivirta.
  Käytä komentoa `az containerapp logs show --follow` todellisen resurssin nimen kanssa.
- Yksinkertainen API kirjoittaa stdout-lokeja, jotka kerätään Container Apps/Log Analyticsin kautta.
  Luotu Application Insights -resurssi ei saa automaattisesti instrumentointia.
- Mikropalvelujen yhdyskäytävä käyttää Node.js Application Insights -SDK:ta; Python-
  palvelu käyttää tuettua Microsoft OpenTelemetry -jakelua Flask-pyyntöjen,
  tuettujen riippuvuuksien ja sovelluslokien keräämiseen, kun yhteysmerkkijono on määritetty.
- Nollaan skaalaaminen voi vähentää laskentakustannuksia, mutta rekisterin ja lokien/tallennustila
  voivat silti aiheuttaa kuluja. Mikropalvelujen oletusasetukset pitävät replikoita käynnissä.
  Arvioi alueesi ja käyttötapasi kustannukset
  [Azure-hinnoittelulaskurissa](https://azure.microsoft.com/pricing/calculator/).

## Edistyneet toimintamallit — eivät sisälly toteutuksiin

Nämä ovat suunnittelusuuntia, eivät lisäpaikallisia projekteja tai suoraan kopioitavia ja suoritettavia koodinpätkiä:

- **Pysyvä data ja todennus:** korvaa muistissa säilytettävät tietovarastot ja lisää
  Microsoft Entra ID -todennus/sekä valtuutus ennen tuotantokäyttöä.
- **Blue-green-/ja canary-käyttöönotot:** käyttävät Container Appsin usean revision tilaa, revision
  tunnisteita, liikennepainotuksia, kuntotarkistuksia ja palautusmenettelyjä.
  Näytteissä ei ole `deploymentStrategy: canary` azd-määritystä.
  Katso [revisioiden hallinta](https://learn.microsoft.com/azure/container-apps/revisions).
- **Usean alueen käyttöönotto:** luo Bicepissä erilliset ympäristöt ja sovellukset ja suunnittele
  yleinen reititys ja datan yhdenmukaisuus. Palvelu- `regions` luettelo ei ole azd:n
  käyttöönottomekanismi.
- **Jonotyöntekijät:** lisää työntekijän lähdekoodi, riippuvuudet, jonoresurssit ja hallittu
  identiteetti datatason rooleineen sekä todennettu skaalaussääntö. Älä kopioi
  tyhjää `src/worker` polkua ja oleta, että siitä syntyy suoritettava projekti.
- **Dapr:** luo komponentit, määritä sivuprosessi, asenna vastaava SDK
  ja toteuta tilan/sekä pub/sub-virheiden käsittely.
- **Salaisuudet:** käytä hallittua identiteettiä ja roolimäärityksiä aina kun mahdollista. Pelkkä
  Key Vaultin luominen ei anna sovelluksille käyttöoikeutta eikä lataa salaisuuksia.

## Versiot ja paikalliset regressiotarkistukset

Kuvissa käytetään Node.js 26 LTS:ää ja Python 3.15:tä. Microsoft OpenTelemetry 1.6.0
ilmoittaa `Python >=3.10` ilman ylärajaa; sen PyPI-luokittimissa
mainitaan tällä hetkellä versiot 3.14:ään asti, mikä ei nimenomaisesti sulje pois versiota 3.15.
Riippuvuudet on lukittu vakaisiin julkaisuihin, jotka tarkistettiin 2026-12-10.

• **Python-rajapinnat**: Flask 3.1.3, Werkzeug 3.1.9 ja Gunicorn 27.0.1.
• **Yhdyskäytävä**: Express 5.3.0, Axios 1.22.0 ja Application Insights 3.17.1.
  `npm ci` käyttää repositorioon tallennettua eheystarkistettua lukitustiedostoa.
  Yhteensopivuusohitukset säilyttävät vientikomponentin `1.0.0-beta.47` ja OpenTelemetry-API:n
  `1.9.1` SDK:n OpenTelemetry 2.x -riippuvuusgraafia varten; vientikomponentti `beta.48` vetää mukaan
  yhteensopimattoman 3.x-riippuvuusgraafin. Todellinen käytössä olevan SDK:n regressiotesti varmistaa tämän rajan.
• **Python-telemetria**: `microsoft-opentelemetry` 1.6.0 korvaa käytöstä poistetun
  `opencensus-ext-azure`. Sen vakaa jakelu sisältää alkuperäiset esijulkaisuvaiheen
  OpenTelemetry-instrumentoinnit/ja viejät; kyseessä on tuetun paketin
  riippuvuusjoukko, eikä väite siitä, että jokainen siirtymäriippuvuus olisi GA-julkaisu.
• **Kuvien nouto**: kullakin sovelluksella on oma käyttäjän määrittämä hallittu identiteetti, jolla on
  rekisteriin rajattu `AcrPull`rooli; rekisterin järjestelmänvalvojan salasanat eivät ole käytössä. Käyttöönoton suorittava
  pääkäyttäjä tarvitsee resurssien lisäksi oikeuden luoda roolimäärityksiä.
  `LegacyRegistryPermissions` valitsee nimenomaisesti ACR:n RBAC-tilan; `AcrPull`;
  ABAC-tilaan vaihtaminen edellyttää eri repositoriorooleja.

Suorita ensin kunkin näytteen lähdetestikomennot. Suorita sitten repositorion juurihakemistossa
jaetut HTTP-sav testit kohteelle **vain paikallisissa säilöissäsi**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Julkaise tuotteen portti 8000 isännän porttiin 8001 suoria tuotetarkistuksia varten.
Määrittämättömät URL-osoitteet ohittavat kyseisen näytteen. Pysäytä vain tuotteen säilö ja testaa sitten virheenkäsittelyä komennoilla
ja `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
sekä samalla unittest-komennolla (jätä `PRODUCT_URL` määrittämättä). Käynnistä säilö sen jälkeen uudelleen.
Testit kattavat aidot CRUD-toiminnot, vain luku -tuotteet, yhdyskäytävän välityksen ja
siistityt 503-virheet. Azure-toimintoja tai tunnistetietoja ei tarvita.

Viralliset viitteet: [Pythonin elinkaari](https://devguide.python.org/versions/),
[Node.js-julkaisut](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0:n API- ja ajonaikainen tuki](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[alkuperäisten julkaisujen historia](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
ja [Microsoftin aloitussuositus](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker-koonnit käyttävät oletuksena julkista PyPI-/ja npm-rekisteriä. Jos ympäristösi käyttää hyväksyttyä
anonyymia peilipalvelinta, välitä `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` tai
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Älä koskaan sijoita tunnistetietoja koonnin
argumentteihin, lukitustiedostoihin, `.env` tiedostoihin tai repositorioon tallennettuun lähdekoodiin. Luo npm-lukitustiedosto uudelleen komennolla
jotta `npm install --package-lock-only --omit-lockfile-registry-resolved` ympäristökohtaisen syötepalvelun
tilin/URL-osoitteita ei tallenneta; eheystiivisteet säilyvät.

Bicep-malleissa käytetään vakaita rajapintoja:
[Container Apps/-ympäristöt 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Container Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
ja [resurssiryhmät 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Paikallinen käännös ei todista käyttöönoton onnistumista; Bicepin vanhemmat tyyppipaketit saattavat
varoittaa, ettei uusinta Registry-skeemaa ole saatavilla.

### Vahvistuksen tilannekuva — 2026-12-10

Yhdyskäytävän kuva muodostui onnistuneesti paikallisella ARM64 Docker -moottorilla
(Node.js 26.15.0). Molemmat Python-kuvat rakennettiin uudelleen ja testattiin
`--platform linux/amd64`käyttäen Python 3.15.3:a. Kaikki kuvat suoritetaan UID 1000:lla. Hyväksyttyä anonyymia
pakettien peilipalvelinta käytettiin, koska julkisen paketti-CDN:n TLS-kättelyt epäonnistuivat
testiympäristössä; varmenteiden tarkistuksia ei poistettu käytöstä eikä versioita alennettu.
`azd` asettaa Container Apps -kuvakoontien oletukseksi AMD64:n; paikalliset kuv testit eivät korvaa
käyttöönoton ja telemetrian vastaanoton vahvistamista Azuressa.

• **Lähdetestit**: Flask 5/5, tuote 6/6, yhdyskäytävä 8/8 läpäisty, mukaan lukien todellinen
  viiden sekunnin aikakatkaisu kaikilla yhdyskäytävän tuoterouteilla. Molemmat Python-kuvat läpäisivät
  `python -m pip check`; yhdyskäytävä `npm ls --omit=dev` ei ilmoittanut ongelmia.
• **HTTP-sav testit**: kaikki kolme testisarjaa läpäisivät testit rakennetuilla säilöillä
  dynaamisesti määritetyissä loopback-porteissa. Pelkän tuotesäilön pysäyttäminen
  tuotti yhdyskäytävältä siistityt 503-vastaukset; sen käynnistäminen uudelleen palautti 200-vastaukset.
  Pysäytyksen ja/uudelleenkäynnistyksen yhteydessä suorituksista ohitettiin tarkoituksella kaksi asiaankuulumatonta testisarjaa.
  Nämä koko pinon tarkistukset suoritettiin aluksi Python 3.14:llä; päivittämisen jälkeen versioon 3.15.3
  molemmat Python-kuvat läpäisivät jälleen lähdetestinsä, riippuvuustarkistuksensa ja aidot
  Gunicornin HTTP CRUD-/sekä vain luku -tarkistukset AMD64:llä.
• **Telemetrian käynnistys**: asennetun Microsoft-jakelun konsoliviejä
  tuotti aidon Flask-pyynnön spanin ilman verkkoyhteyttä. Azureen vientiä ja tietojen
  vastaanottoa ei testattu. Käytössä olevan telemetrian jatkoregressiotesteissä havaittiin puuttuvia
  SERVER-spaneja ennen kehysten tuontijärjestyksen korjaamista. Node.js tarvitsi myös puhtaan,
  yhteensopivan OpenTelemetry-riippuvuusgraafin: aiemmat sekoittuneet API-versiot
  jättivät käytöstä poistetun tarjoajan HTTP-testeistä huolimatta. Korjattu lukitustiedosto
  muodostuu ilman aiempia vertaisriippuvuuksien selvitysvaroituksia, ja varsinainen SDK
  vie nyt paikallisesti tallennetut pyyntöjen/riippuvuuksien spanit jaetulla jäljitystunnuksella.
• **Infrastruktuuri**: näillä vain paikallisilla komennoilla käännettiin molemmat päämallit
  ja niiden palvelumoduulit Bicep 0.48.1:llä:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kääntäjä varoitti `BCP081` Registry API 2026-11-01:n (tyypeistä, joita ei vielä ole
paikallisessa kääntäjäpaketissa,) ja ilmoitti uudemmasta Bicepistä; yleisiä työkaluja ei
päivitetty. `git diff --check -- examples/container-app` läpäistiin. Repositorion
offline-linkkitarkistin vahvisti kaikkien kolmen muokatun README-tiedoston linkit: 15 paikallista linkkiä, ei
virheitä (suoritettiin väliaikaisessa säilössä, koska isäntäkoneesta puuttui Markdown-).
Azure-resurssien
toimintoja, pilvikäyttöönottoa, kuvien julkaisemista tai reaaliaikaisen telemetrian vahvistusta ei
suoritettu näille näytteille. Resurssien luonti,/käyttöönotto ja Azure RBAC -oikeuksien välittyminen
ovat erillisiä integraatiotarkistuksia.

## Siivous

Suorita näytteen hakemistosta:

```bash
azd down
```

Tarkista poistokehotteet ja varmista, että erillinen resurssiryhmä poistetaan.
Älä käytä näitä näytteitä tuotannon lähtökohtana ilman lisäsuunnittelua ja testejä.

[Esimerkkihakemisto](../README.md) · [Kurssin etusivu](../../README.md) ·
[Container Apps -dokumentaatio](https://learn.microsoft.com/azure/container-apps/) ·
[Ilmoita ongelmasta](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->