# Container App -käyttöönottoesimerkkejä AZD:llä

Tämä hakemisto sisältää kaksi oppimisnäytettä lähdekoodilla, Dockerfileillä,
Bicep-infrastruktuurilla ja `azure.yaml`. Kumpaakaan ei ole kovennettu tuotantokäyttöä varten.

## Valitse esimerkki

| Näyte | Toteutus | Edellytys |
|---|---|---|
| [Yksinkertainen Flask-API](../../../../examples/container-app/simple-flask-api) | Yksipalveluinen Python CRUD -rajapinta, muistissa säilytettävät kohteet, kuntotarkistukset ja HTTP-skaalaus | CLI:n ja HTTP:n perusteiden tuntemus |
| [Kahden palvelun mikropalvelut](../../../../examples/container-app/microservices) | Node.js-yhdyskäytävä, sisäinen vain luku -käyttöön tarkoitettu Python-tuotepalvelu, telemetria ja skaalaus | Tee ensin yksipalvelunäyte |

Varaa 30–60 minuuttia asennukseen ja tarkistukseen. Azuren käyttöönoton kesto vaihtelee.

## Edellytykset

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) tarkistuskomentoja varten
- Docker ja sen käynnissä oleva taustaprosessi näiden konttikuvien rakentamista varten
- Azure-tilaus, jossa on resurssien luontioikeudet ja riittävä alueellinen kiintiö
- Bash komentotulkkiesimerkkejä varten tai vastaavat PowerShell-komennot

```bash
azd version
az version
docker info
azd auth login
az login
```

Työkaluilla on erilliset kirjautumisistunnot. Käytä ajantasaista vakaata azd-versiota; tarkistushetkellä
julkaistu uusin versio on 1.37.2. Vanhempia vähimmäisversiovaatimuksia koskevat väitteet eivät ole
yhteensopivuustakuu.

## Pika-aloitus

Suorita komennot repositorion juuresta:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Odotettu tulos: HTTP 200 ja `"status": "healthy"`. Luo,
lue, päivitä ja poista kohde sekä tarkastele lokeja näytteen README-ohjeiden mukaan.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Alkuvaiheen käyttöönotossa käytetään julkista hello-world-kuvaa portissa 80. Palvelukohtaiset
Bicep-parametritiedostot mahdollistavat sen, että `azd deploy` se korvataan rakennetun sovelluksen kuvalla
ja oikealla sovellusportilla/kuntotarkistuksia varten (8000 Flask-tuotteelle/ja 8080 yhdyskäytävälle).
Säilytä nämä tiedostot niihin liittyvien `azure.yaml` `module` asetusten kanssa.

## Määritykset: mikä muuttaa mitä

`azure.yaml` valitsee lähdehakemistot, kielet, isännät ja käyttöönottomoduulit.
Kontin suoritinresurssit/muisti, sisääntuleva liikenne, kuntotarkistukset, replikoiden määrät ja skaalaussäännöt määritellään
tiedostossa **Bicep**, eikä niitä voi määrittää mielivaltaisina `resources`, `scale`, tai `regions` palvelun ominaisuuksina.

`azd env set SOME_VALUE ...` tallentaa arvon paikallisesti. Se muuttaa käyttöönotettua
resurssia vain, jos parametri, ympäristön kuvaus tai hook käyttää kyseistä arvoa nimenomaisesti.
Nämä esimerkit eivät käytä `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`eivätkä mukautettuja canary-asetuksia azd-ympäristöarvoista.
Muokkaa asiaankuuluvaa Bicep-tiedostoa ja suorita `azd up` resurssien uudelleenvalmistelua ja käyttöönottoa varten.

Älä sijoita sovelluksen lähdekoodia hakemiston alle `infra/`. `project` on osoitettava lähdehakemistoon,
joka sisältää Dockerfilen ja riippuvuusluettelon.

## Valvonta ja kustannukset

- `azd monitor --logs` avaa portaalinäkymän; se ei ole päätteen lokivirta.
  Käytä komentoa `az containerapp logs show --follow` todellisen resurssinimen kanssa.
- Yksinkertainen API kirjoittaa stdout-lokeja, jotka kerätään Container Apps/Log Analyticsin kautta.
  Käyttöön otettua Application Insights -resurssia ei instrumentoiteta automaattisesti.
- Mikropalvelujen yhdyskäytävä käyttää Node.js:n Application Insights SDK:ta; Python-
  palvelu vie sovelluksen lokijälkiä. Pythonin pyyntöjen koko/riippuvuuksien jäljitys
  ei ole määritetty.
- Nollaan skaalautuminen voi pienentää laskentakustannuksia, mutta rekisterin ja lokien/tallennus
  voivat silti aiheuttaa kuluja. Mikropalvelujen oletusasetukset pitävät replikoita käynnissä.
  Arvioi alueesi ja käyttötapasi kustannukset
  [Azuren hinnoittelulaskurilla](https://azure.microsoft.com/pricing/calculator/).

## Edistyneet mallit – eivät sisälly toteutuksiin

Nämä ovat suunnittelusuuntia, eivät uusia paikallisia projekteja tai suoraan suoritettavia koodiesimerkkejä:

- **Pysyvä data ja todennus:** korvaa muistissa säilytettävät tietovarastot ja lisää
  Microsoft Entra ID -todennus/sekä valtuutus ennen tuotantokäyttöä.
- **Sinivihreät käyttöönotot/canary-käyttöönotot:** käyttävät Container Apps -palvelun usean revision tilaa, revision
  tunnisteita, liikennepainotuksia, kuntotarkistuksia ja palautusmenettelyjä.
  Näytteissä ei ole `deploymentStrategy: canary` azd-määritystä.
  Katso [revisioiden hallinta](https://learn.microsoft.com/azure/container-apps/revisions).
- **Monialuekäyttö:** luo erilliset ympäristöt ja sovellukset Bicepissä ja suunnittele
  yleinen reititys sekä datan yhdenmukaisuus. Palvelu `regions` luettelo ei ole azd:n
  käyttöönottomekanismi.
- **Jonotyöntekijät:** lisää työntekijöiden lähdekoodi, riippuvuudet, jonoresurssit ja hallittu
  identiteetti tietotason rooleineen sekä todennettu skaalaussääntö. Älä kopioi
  tyhjää `src/worker` polkua ja odota suoritettavaa projektia.
- **Dapr:** valmistele komponentit, määritä sivuprosessi, asenna vastaava SDK
  ja toteuta tilan/ja julkaisutilausviestien virheenkäsittely.
- **Salaisuudet:** käytä hallittua identiteettiä ja roolimäärityksiä aina kun mahdollista. Pelkkä
  Key Vaultin luominen ei anna sovelluksille käyttöoikeutta eikä lataa salaisuuksia.

## Siivous

Suorita komennot näytehakemistosta:

```bash
azd down
```

Tarkista poistokehotteet ja varmista, että oma resurssiryhmä poistetaan.
Älä käytä näitä näytteitä tuotannon lähtökohtana ilman lisäsuunnittelua ja testejä.

[Esimerkkihakemisto](../README.md) · [Kurssin etusivu](../../README.md) ·
[Container Apps -dokumentaatio](https://learn.microsoft.com/azure/container-apps/) ·
[Ilmoita ongelmasta](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->