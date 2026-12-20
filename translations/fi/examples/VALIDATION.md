# Esimerkki validointitietueesta

Tarkistuspäivä: **10. joulukuuta 2026**. Tässä tietueessa erotetaan suoritettavat paikalliset
sovellukset infrastruktuurin rungosta, havainnollistavista oppituntikatkelmista ja
ulkoisista projekteista. Onnistunut koonti tai simuloitu testi ei todista käyttöönottoa.

## Suunnitelman ja julkaisun lähtötaso

1. Tarkista julkisen julkaisun metatiedot ja tuettujen suoritusympäristöjen/elinkaaret.
2. Päivitä tarvittaessa neljä paikallista sovellusta ja vähittäiskaupan infrastruktuuri.
3. Suorita kohdennetut sovellustestit, konttikoontiversiot, infrastruktuurin validointi,
   englanninkielisten linkkien tarkistukset ja tiukka työpajakoonti.
4. Suorita eristettyjä Azure-testejä, jos todennus, alueellinen kiintiö ja verkkoyhteydet
   sen sallivat; kirjaa esteet selkeästi.
5. Tarkista ennen pull-pyynnön lähettämistä, ettei muutoksissa ole tunnistetietoja.

Nykyinen vakaa azd-julkaisu on
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Kehityssäiliö kiinnittää tämän CLI:n ydinkomponentin version; `azd:0` ominaisuustunniste on
erillinen versio. Foundry-paketin ydinversion vähimmäisvaatimus, **1.37.0**, on
vähimmäisvaatimus, ei väite siitä, että kyseessä olisi uusin julkaisu.

Julkaisu 1.40.2 säilyttää lainausmerkit, kenoviivat ja rivinvaihdot Bicep-/Terraform-
ympäristömuunnoksen aikana. Suorita uudelleen `azd pipeline config` olemassa oleville putkille
ja tarkista uudelleen luotujen muuttujien käsittely. Laajennusten tarjoajien tuki versiossa
`azd infra generate` on **esikatselussa**, eikä ole näiden esimerkkien vaatimus.

| Riippuvuus | Tarkistettu nykyinen julkaisu | Ylävirran lähde |
|---|---|---|
| Python | 3.15.3 testattujen sovellusten näköistiedostoissa | [Python-lataukset](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-julkaisut](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Rekisterin metatiedot eivät todista asennuksen onnistumista. Ensimmäisessä riippuvuuksien asennuksessa käytettiin
indeksiä, josta puuttuivat OpenAI:n uusimmat versiot. Julkisessa PyPI:ssä oli versio 3.66.0, mutta sen wheel-paketin
metatietojen/latauspäätepisteen TLS-kättely epäonnistui validointikoneelta.
Sama **virallinen GitHub-julkaisutunniste 3.66.0** asentui onnistuneesti ja läpäisi
`pip check`, kuusi simuloitua regressiotestiä ja reaaliaikaisen päättelyn. Varmenteiden tarkistuksia
ei poistettu käytöstä. Tavallinen PyPI-asennuspolku riippuu edelleen siitä, että
verkkosi pääsee pakettien CDN-palveluun.

## Sovellusten ja infrastruktuurin matriisi

| Esimerkki | Kattavuus | Validoinnin tila |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Muistissa toimiva CRUD-sovellus | Python 3.15 AMD64 -näköistiedosto, kohdennetut CRUD-regressiotestit, todelliset paikalliset ja käyttöönotetut CRUD-HTTP-toiminnot, riippuvuuksien yhdenmukaisuus, Bicep, azd-esikatselu ja Azureen tehty täydellinen käyttöönotto läpäisty |
| [Mikropalvelut](../../../examples/container-app/microservices) | Yhdyskäytävä ja vain luku -tuoteliittymä | Node 26/Python 3.15 -näköistiedostot, kohdennetut regressiotestit, todellinen HTTP/virheistä palautuminen, Bicep, Azure-esikatselut/käyttöönotot, todellinen palvelinpyyntöjen vastaanotto ja kolme palvelujen välistä korreloitua toimintoa läpäisty |
| [Tietokanta](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 konttiregressiotestiä, natiivi ODBC 18, ei-pääkäyttäjän Gunicorn, Bicep/skeema, Azure-esikatselu ja käyttöönotto West US 3:ssa läpäisty. Kaksi käynnistysajoa, viiden pysyvän tuotteen ja oikean SQL-identiteetin tarkistus uudella yhteydellä sekä todelliset hallitun identiteetin HTTP-lukuoperaatiot läpäisty |
| [Keskustelu](../../../examples/azure-openai-chat) | Paikallinen CLI, salasanaton Foundry-projekti/malli | Kuusi regressiotestiä, riippuvuuksien yhdenmukaisuus, Bicep, Azure-mallin validointi, azd 1.40.2 -esikatselu/paketin/käyttöönotto, reaaliaikainen päättely ja keskusteluhistoria läpäisty |
| [Vähittäiskauppa](../../../examples/retail-multiagent-arm-template) | Infrastruktuuri ja hello-world-paikkamerkit | Tavallinen/yhden alueen käyttöönotto West US 3:ssa ja molemmat paikkamerkkien HTTP-tarkistukset läpäisty. Jatkotoimissa: 11 mallin/vastauksen/yksityisyysregressiotestiä ja todellinen varaston/upotusten päättely läpäisty; täydellinen monialueinen käyttöönotto on edelleen estynyt, kuten alla kuvataan |

Keskustelun oletusmalli `gpt-6.1-sol` (`2026-09-29`) ja vähittäiskaupan varaston oletusmalli
`gpt-5.4-mini` (`2026-03-17`) olivat luettelossa `GenerallyAvailable` East US 2:n
luettelossa. Vähittäiskaupan upotuksissa käytetään versiota `text-embedding-3-small` versio `1`, ei vanhaa
Ada-upotusmallia. Tämä on päivätty havainto, ei lupaus saatavuudesta
kaikilla alueilla tai tilauksissa. Tarkista jokainen alue erikseen ja sulje pois
vanhentuneet/ja käytöstä poistetut versiot ennen käyttöönottoa.

Uusi erillinen Foundry-tili/projekti/malli otettiin käyttöön onnistuneesti. Todellinen
salasanaton v1-päättely palautti pyydetyn sanan ja ilmoitti 31 tokenia;
toinen pyyntö käytti oikein aiemman keskustelun kontekstia. Tilin ilmoittama arvo on
`disableLocalAuth: true`. API-avainta ei noudettu eikä tallennettu.

Vähittäiskaupan testi osoittaa, miksi onnistunut ARM-validointi ja mallikiintiö eivät ole
kapasiteettivarauksia: East US 2:n Search palautti `InsufficientResourcesAvailable`.
Epäonnistunut toiminto tutkittiin. Käyttäjän nimenomaisella hyväksynnällä erillinen
West US 3:n tavallinen/yhden alueen testi otettiin sitten onnistuneesti käyttöön. Molempien testien
paikkamerkkien päätepisteet tarkistettiin, ja koko uudelleenyrityksen Search-resurssi
ilmoitti tavallisen tason käyttöönoton onnistuneen. Nämä alkuperäiset testit eivät
validoinut monialueista käyttöönottoa, varaston/upotusten päättelyä eivätkä toimivaa
agenttisovellusta. Alla olevissa jatkotoimissa lisätään todelliset varasto- ja upotuskutsut,
mutta niiden perusteella ei väitetä agenttisovelluksen toimivan.

Myös mallien täydellinen oletustarkistus paljasti todellisia määritysvirheitä: nykyinen
varastomalli puuttui alueelta West US 2, ja valittu alueellinen upotusten SKU
puuttui alueelta France Central. Oletuksissa käytetään nyt varastolle West US 3:a ja
`GlobalStandard` upotuksille. Kaikkien neljän oletusmallin/versio-/SKU- ja yhteenlasketun
kiintiön tarkistukset läpäisevät testit kaikilla kolmella määritetyllä alueella. Globaali käsittely ei
tarkoita, että tiedot pysyisivät tilin alueella.

Telemetriapäivitys muuttaa toimintaa, eikä ole pelkkä riippuvuuden päivitys: SDK:t on käynnistettävä
ennen verkkokehysten tuontia. Noden OpenTelemetryn transitiivinen riippuvuusgraafi
tarvitsi myös dokumentoidut yhteensopivan API:n/viejän ohitukset; palveluntarjoajien sukupolvien huolimaton sekoittaminen
tuotti toimimattoman jäljityksen. Todelliset SDK:n span-regressiotestit kattavat nyt
tämän, ja uudelleen rakennetut Azure-näköistiedostot tuottivat molempien palvelujen palvelinspanit jaetuin
toimintotunnuksin. Yksinkertainen Flask-esimerkki kirjoittaa edelleen vain vakiotulosteeseen; Insights-resurssi
ei instrumentoi sovellusta automaattisesti.

SQL-pilvitesti löysi kaksi virhettä, joita simuloidut lukutoiminnot eivät paljastaneet. Tietokannan
käyttäjän on oltava yhdistetty hallitun identiteetin **asiakastunnukseen**, ja ODBC-
yhteyden on hallittava yhtä tapahtumaa, joka vahvistetaan nimenomaisesti. Sisäkkäinen tapahtuma oli
`BEGIN TRANSACTION` aiemmin kirjannut onnistumisen tallentamatta skeemaa,
alkurivejä tai käyttäjää. Tilalliset regressiotestit kattavat nyt vahvistamisen ja palautuksen.
Uudelleen rakennettu näköistiedosto suoritti käynnistyksen kahdesti; uusi järjestelmänvalvojan yhteys
vahvisti sitten täsmälleen viisi pysyvää riviä ja asiakastunnusta vastaavan SQL-käyttäjän. Käyttöönotetun
sovelluksen hallittu identiteetti palautti odotetun kuntotarkastusvastauksen, viisi
tuotetta täsmällisine JSON-kenttineen ja hintoineen, vastaavat tuotetiedot sekä
oikean puuttuvan tuotteen 404-virheen. SQL:n Entra-only-todennus on käytössä ja
rekisterin järjestelmänvalvojan todennus on poissa käytöstä.

Ensimmäinen SQL-alue palautti `ProvisioningDisabled`; nimenomaisesti hyväksytty
uudelleenyritys West US 3:ssa onnistui. Validointikoneen HTTPS-välityspalvelimen osoite myös
poikkesi sen SQL-yhteysosoitteesta. Käynnistystä varten sallittiin vain SQL:n havaitsema tarkka asiakasosoite;
tunnistetietoja, osoitetta tai raakaa yhteysvirhettä
ei julkaistu.

Erilliset Foundry-resurssit säilytetään käyttäjän pyynnöstä, ja niistä voi edelleen
aiheutua kuluja. Kaikkien kuuden muun testiresurssiryhmän siivous
hyväksyttiin ja käynnistettiin. Kaikkien kuuden alkuperäisen väliaikaisen ryhmän puuttuminen on nyt vahvistettu,
mukaan lukien aiemmin odottanut mikropalveluryhmä. Jatko-
vähittäiskaupan resurssit jätettiin aluksi tarkastelua varten; niiden erikseen hyväksytty
siivous on nyt valmis, ja ryhmän puuttuminen on vahvistettu. Käyttämättömän
vararyhmänkin puuttuminen on vahvistettu. Keskustelun erilliset Foundry-resurssit
säilytetään. Muihin kuin näihin liittyviin resurssiryhmiin ei kajottu.

## Jatkotoimien kattavuus ja turvalliset käyttöönottosuunnitelmat

Jatkotoimissa käytetään luotua testitekstiä ja puhdasta julkista lähdekoodia, ei yksityisiä
sovellustietoja. Julkiseen näyttöön kuuluvat pakettiversiot, julkiset commit-tunnukset,
tarkistukset ja tulokset; siitä jätetään pois tunnistetiedot, yksityiset päätepisteet, tilin ja
resurssien tunnisteet, raakamuotoiset ympäristövedokset, mallitekstit ja vektoriarvot.

Koontiversiot ja paikalliset testit ovat erillisiä pilvikäyttöönotosta. Alla olevia viittä ulkoista
käyttöönottosuunnitelmaa **ei ole suoritettu eikä hyväksytty käyttöönotettaviksi**; ja jokainen
edellyttää tuoreita saatavuus-, kiintiö-, käyttöoikeus- ja yksityisyystarkistuksia.

### Todelliset vähittäiskaupan varasto- ja upotuskutsut

Eristetyssä monialueyrityksessä luotiin varaston käyttöönotto West US 3:ssa
ja upotusten käyttöönotto France Centralissa. Varastomalli vastasi oikein
keksittyyn tuotteen/SKU:ta koskevaan kysymykseen valmiilla vastauksella ja positiivisella
tokenien käytöllä. Upotusmalli palautti kaksi yksilöllisesti indeksoitua, äärellistä ja nollasta poikkeavaa
vektoria, joiden ulottuvuus oli **1 536**, ja joiden käyttö oli positiivista. Molemmat kutsut käyttivät lyhytikäisiä
Entra-tunnuksia prosessin muistissa; API-avainta ei noudettu.

East US 2:n tavallinen runko kohtasi edelleen Search-kapasiteettivirheen
onnistuneen ARM-validoinnin ja vain luontiin rajoittuvan esikatselun jälkeen. Nimenomaisesti hyväksytty
vararatkaisu West US 3:ssa estyi sitten palvelupuolen käyttöönottorajoitukseen;
vararyhmää ei luotu. Muita käyttöönottokokeita ei jatkettu. Azure-
tuen on ratkaistava rajoitus; identiteettien, alueiden tai APIen vaihtaminen ei ole
kiertotapa.

Käyttäjän pyynnöstä molemmat alkuperäiset ARM-orestroinnit peruutettiin ja niiden tila
vahvistettiin `Canceled`. Valmiit jatkotoimien resurssit jätettiin aluksi säilytettäviksi
tarkastelua varten. Käyttäjä hyväksyi myöhemmin vain jäljellä olevan vähittäiskaupan
validointiryhmän poistamisen ja pyysi nimenomaisesti säilyttämään erillisen keskustelun Foundry-ryhmän.
Vähittäiskaupan poisto valmistui, ja myöhempi nimenomainen olemassaolotarkistus vahvistaa,
että ryhmää ei ole. Säilytetty Foundry-ryhmä on edelleen olemassa; kaikki kuusi alkuperäistä
väliaikaista ryhmää sekä käyttämätön vararyhmä tarkistettiin myös, eikä niitä ole.
Viimeinen tarkistus oli vain luku -tarkistus: poistamista ei yritetty uudelleen, pehmeästi poistettuja kohteita
ei tyhjennetty eikä uusia käyttöönottotoimia tehty. Säilytetyistä Foundry-
resursseista voi edelleen aiheutua kuluja; poistettujen resurssien laskutustiedot voivat päivittyä viiveellä.

Uuden ensisijaisen/arvioijan tilin luomista ja täydellistä monialueista runkoa
**ei ole sertifioitu**. Säilytettyyn keskustelun Foundry-käyttöönottoon ei kajottu.

Uudelleenkäytettävä [synteettinen savutestitarkistin](../../../examples/retail-multiagent-arm-template/verify_inference.py)
edellyttää kaikkia neljää käyttöönottoa ja epäonnistuu, jos jokin niistä puuttuu. Sen vastaus-,
upotusten muoto-, HTTPS-kohde-, uudelleenohjauksen hylkäys- ja virheiden tietojen peittämisen tarkistukset
kuuluvat vähittäiskaupan testisarjaan. HTTP-onnistuminen ilman odotetun
tekstin valmistumista, positiivista käyttöä tai vaadittua vektorimuotoa ei ole hyväksytty tulos.

### Kehityssäiliön koko näköistiedoston koonti

Koko ominaisuuksien näköistiedosto koontuu onnistuneesti **Python 3.15 Bookwormilla**. Trixie-
yritys paljasti kaksi asennusvirhettä: Docker-ominaisuus edellytti
Docker CE -valintaa (`moby: false`), ja jakelun Azure CLI -paketissa oli
rikkinäiset `monitor` - ja `rdbms` -tuonnit. Bookworm asentaa Microsoftin Azure CLI -paketin
omassa Python-ympäristössään; CLI:n ja sovelluksen ei tarvitse
käyttää samaa tulkkiversiota. Valinnaisen Node-paketin asennusta myös
muutettiin, jotta vältetään tarpeettomasti epäonnistuva npm-rekisteripolku.

Valmis näköistiedosto
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Sen sovelluksen Python-versio on **3.15.2**, Azure CLI:n versio **2.94.1**, ja CLI:n
paketoitu Python-versio **3.14.10**. Kehityssäiliön näköistiedoston Python-korjausversio poikkeaa
erikseen testattujen 3.15.3-sovellusnäköistiedostojen versiosta; samaan
ala-versioon viittaava tunniste ei tarkoita identtistä korjausversiota.

Oletusarvoinen **luonnin jälkeinen komento epäonnistuu edelleen tämän validointiverkon
julkisen PyPI-tiedostopalvelimen TLS-kättelyssä**. Erikseen valitulla,
varmennetulla julkisella peilipalvelimella luonnin jälkeinen toiminto ja tiukka työpajakäännös
onnistuvat. Kyseisellä ajolla myös `az monitor --help`, MySQL-ohje ja Bicepin todellinen käännös
onnistuvat. Peilipalvelin on valinnainen, eikä sitä ole leivottu oletusmääritykseen; katso
kehityssäiliön [opas](../docs/chapter-01-foundation/dev-containers.md).
Varmenteiden tarkistusta ei poistettu käytöstä.

Koontiversioissa käytettiin Gitistä vietyä julkista kopiota ilman/pilvitilaa, käyttäjäprofiileja,
SSH-agentteja, rekisteritodennusta, yksityisiä ympäristötiedostoja tai liitettyä
isäntäkoneen Docker-socketia. Etuoikeutettua konttia ei suoritettu. Docker-ominaisuuden asennus
ja asiakastyökalut katetaan; etuoikeutetun Docker-in-Docker-palvelimen toimintaa ja
VS Code/Codespacesin vuorovaikutteista käynnistystä **ei** ole sertifioitu näillä tarkistuksilla.

### Ulkoisten lähteiden kiinnitykset ja validoinnin kattavuus

Ulkoisissa jatkotoimissa käytetään täsmälleen näitä julkisia committeja, ei jatkuvasti muuttuvaa haaraa.
Nimittäjässä on **20 käyttöönotettavaa sovellusyksikköä**: erikseen määritellyt
palvelut lasketaan erikseen, kun taas yhdistetty API- ja/käyttöliittymäkuva lasketaan kerran.
Lähdekoodin kääntäminen, konttikuvan luominen, paikallinen HTTP-savukoe ja Azureen
käyttöönotto ovat eri näyttötasoja; mikään niistä ei korvaa seuraavaa.

| Ulkoinen repositorio | Arkistoitu | Yksiköitä | Kiinnitetty julkinen commit |
|---|---|---:|---|
| todo-nodejs-mongo | Kyllä | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Kyllä | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Kyllä | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Kyllä | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Ei | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Ei | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Ei | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Ei | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Kyllä | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Ei | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Arkistoidut lähteet ovat edelleen historiallisia viitteitä riippumatta siitä, onnistuuko koonti.
Alla olevat viisi suunnitelmaa koskevat vain ylläpidettyjä viitteitä, eivätkä ne
anna lupaa suorittaa pilvitoimintoja tai muuttaa niiden alkupään koodia.

**Yksikkötason 20 tarkistuksesta saatiin valmiiksi yksitoista:** neljä konttikuvaa, kaksi C# APIa
julkaisukoontia ja viisi Java-moduulin koontia/testein (seitsemän testiä läpäistiin).
Vain Go-kuva käytti oletuspakettipolkua; kolmessa muussa onnistuneessa
kuvassa käytettiin nimenomaista julkista Python-peiliä. Molemmat C# API:t tarvitsivat
vaihtoehtoisen virallisen NuGet v2 -päätepisteen. Nämä eivät ole yksitoista päästä päähän -sovelluksen
tai Azure-käyttöönoton läpäisyä. Search-tulos koskee sen taustajärjestelmän kuvaa, ei
käyttöliittymän paketointia tai käyttöönoton koukkuja.

Muiden **yhdeksän yksikön käsittely ei valmistunut**. Pythonin oletuslataukset epäonnistuivat
julkisen tiedostopalvelimen TLS-varmenteen tarkistukseen; npm:ssä ilmeni edelleen sisäisiä asennusvirheitä tai TLS epäonnistui
varmenteen tarkistus käytössä ja TLS 1.2 valittuna. npm:n paluukoodia
nolla ei hyväksytty onnistumiseksi, kun vaadittuja koontityökaluja puuttui.
Arkistoidussa Python-todo-API:ssa on myös erillinen testiriippuvuuden virhe:
sen määritellyistä vaatimuksista puuttuu `httpx`, joten testien keräys epäonnistui ennen mitään
testiä tai tietokantatoimintoa.

### Ulkoiset yksikkötason koontitulokset

Alla olevat lähdepolut ovat suhteessa kiinnitettyihin julkisiin repositorioihin. Kielikohtaiset
komennot suoritettiin kertakäyttöisissä Linux-säilöissä luetelluissa hakemistoissa;
Java-komennot suoritettiin repositorion juuresta. Kuvia koskevilla riveillä
`docker build -f Dockerfile .` luotiin kuva luetellusta julkisesta kontekstista käyttäen
Docker-asiakasohjelman määritystä ilman tunnistetietoja; sen socketia ei liitetty
säilöön. Ylävirran sovelluskoodia ei muutettu. Pythonin Dockerfile-kopioinneissa käytettiin
vain pakettien siirtoon liittyvää muutosta.
Ulkoisten lähteiden määrittämät SDK:n/perus-/ja ajonaikaiset versiot testattiin; niitä ei
uudistettu eikä sertifioitu tämän kurssin nykyistä paikallista julkaisutasoa vasten.

| Yksikkö | Lähdepolku | Komento ja tulos |
|---|---|---|
| Node-todo-verkkosovellus | `src/web` | `npm ci --include=dev`: npm päättyi koodilla 0, mutta sisäinen exit-handler-virhe ilmeni; `npm run build`: päättyi koodilla 127, puuttuu `tsc` |
| Node-todo-API | `src/api` | Sama asennustulos; `npm run build`: päättyi koodilla 127, prebuild puuttuu `eslint` |
| C# SQL-API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` ja `dotnet build Todo.Api.csproj -c Release --no-restore`: molemmat päättyivät koodilla 0, kaksi nullable-varoitusta |
| C# SQL-verkkosovellus | `src/web` | `npm ci --include=dev`: päättyi koodilla 0 sisäisen virheen kanssa; `npm run build`: päättyi koodilla 127, puuttuu `tsc` |
| C# Function-API | `src/api` | Sama palautus nimenomaisella määrityksellä: päättyi koodilla 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: päättyi koodilla 0, myös luodun WorkerExtensions-palautuksen osalta |
| C# Function-verkkosovellus | `src/web` | `npm ci --include=dev`: päättyi koodilla 0 sisäisen virheen kanssa; `npm run build`: päättyi koodilla 127, puuttuu `tsc` |
| Python-todo-API | `src/api` | Dockerin oletuskoonti: PyPI:n TLS-virhe. Peiliä käyttävä `pip install -r requirements.txt -r requirements-test.txt`: päättyi koodilla 0; `pytest -s -q tests`: päättyi koodilla 4 tuonnin aikana, puuttuu `httpx`. Peiliä käyttävä kuvan koonti ei onnistunut |
| Python-todo-verkkosovellus | `src/web` | `npm ci --include=dev`: päättyi koodilla 0 sisäisen virheen kanssa; `npm run build`: päättyi koodilla 127, puuttuu `tsc` |
| Store Node | `node-service` | Dockerfilen koonti: päättyi koodilla 1 kohdassa `npm install`; kuvaa ei luotu |
| Store Python | `python-service` | Peiliä käyttävä Dockerfile-kopiointikoonti: päättyi koodilla 0 |
| Store Go | `go-service` | Dockerfilen oletuskoonti: päättyi koodilla 0; verkkoyhteydet eristävä paikallinen `GET /inventory?id=smoke` palautti odotetun vakiovastauksen |
| Yhdistetty AI Chat -kuva | `src` | Peiliä käyttävä Dockerfile-kopiointi: päättyi koodilla 1 NodeSourcen/APT-määrityksen kohdalla Python-riippuvuuksien jälkeen. Erillinen pnpm-käynnistys epäonnistui tiukan TLS-tarkistuksen vuoksi; käyttöliittymän koontiin ei päästy |
| Yhdistetty AI Agents -kuva | `src` | Sama kuvakoontivaihe ja pnpm-käynnistyksen virheet; käyttöliittymän koontiin ei päästy |
| Search-taustajärjestelmän kuva | `app/backend` | Peiliä käyttävä Dockerfile-kopiointikoonti: päättyi koodilla 0; käyttöliittymää, testejä, koukkuja tai pilvisavukoetta ei suoritettu |
| Contoso Chat -API-kuva | `src/api` | Peiliä käyttävä Dockerfile-kopiointikoonti: päättyi koodilla 0; päättelyä ei suoritettu/arviointi |
| Java-API-yhdyskäytävä | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: päättyi koodilla 0, neljä testiä |
| Java-asiakkaat | `src/spring-petclinic-customers-service` | Sama Maven-komento käyttäen `-pl spring-petclinic-customers-service`: päättyi koodilla 0, yksi testi |
| Java-eläinlääkärit | `src/spring-petclinic-vets-service` | Sama Maven-komento käyttäen `-pl spring-petclinic-vets-service`: päättyi koodilla 0, yksi testi |
| Java-käynnit | `src/spring-petclinic-visits-service` | Sama Maven-komento käyttäen `-pl spring-petclinic-visits-service`: päättyi koodilla 0, yksi testi |
| Java-chat-agentti | `src/spring-petclinic-chat-agent` | Sama Maven-komento käyttäen `-pl spring-petclinic-chat-agent`: päättyi koodilla 0; testejä ei raportoitu eikä mallia kutsuttu |

Viisi todo-käyttöliittymää/ja API:a, joiden npm-käännös epäonnistui, käyttivät
`npm ci --include=dev` asetusta `NODE_OPTIONS=--tls-max-v1.2` ja tiukka SSL-tarkistus oli yhä
käytössä. Kahden AI:n `npm install -g pnpm@10.6.0` pika-aloitusprojektin yhteinen
yritys päättyi koodiin 1 TLS-kättelyhälytyksen vuoksi. Syntaksitarkistuksia ja valmiita
riippuvuuksien asennuksia ei lasketa onnistuneiksi sovelluskoonneiksi.

Vaihtoehtoinen Python-lähde oli
`https://pypi.tuna.tsinghua.edu.cn/simple`, ja se valittiin nimenomaisesti asetuksella
`--index-url` puhtaissa koontityötiloissa; isännän pysyviä asetuksia ei muutettu.
Varmenteiden tarkistus pysyi käytössä. Julkinen peili on erillinen
päätös pakettien toimitusketjun luottamuksesta, eikä keino lähettää yksityisiä riippuvuuksia tai
sovellustietoja; käytä omassa työssäsi organisaation hyväksymää lähdettä.

Molemmat C# -koonnit käyttivät .NET 8 SDK -säilöjä ja väliaikaista `/workspace/NuGet.Config`
jonka pakettim lähdeluettelo sisälsi vain `https://www.nuget.org/api/v2/`.
Function-koonti välitti lähteen nimenomaisesti myös luodun
WorkerExtensions-palautuksen yhteydessä. Näitä väliaikaisia asetuksia ei tallennettu ylävirran repositorioon.
Arkistoitujen lähteiden onnistunut kääntäminen ei ole tuki-ilmoitus ajonaikaiselle käytölle.

Ulkoisia AZD-koukkuja, pilvikäyttöönottoja, mallikutsuja, jaetun tietokannan muutoksia
tai etuoikeutettuja ajonaikaisia testejä ei suoritettu. Java-käännökset/eivät sertifioi sen
konttikuvia tai palveluita. Go HTTP -savukoe on ainoa tässä tehty ulkoinen palvelun
ajonaikainen savukoe; muut onnistuneet tarkistukset ovat vain koonteja/ja testejä.

### Ulkoinen käyttöönottosuunnitelma: Container Apps Store API

Käytä uutta erillistä resurssiryhmää erikseen hyväksytyllä alueella. Perusratkaisu tarvitsee
yksityisen rekisterin, yhden Container Apps -ympäristön, kolme palvelua, Log Analyticsin,
Application Insightsin, Cosmos DB:n, tilaus-tietokannan/säilön ja Dapr-tilan.
Cosmos-säilön automaattisen skaalauksen enimmäisarvo on 4 000 RU/:ta. Poista valinnainen API
Management käytöstä ensimmäistä testiä varten sen sijaan, että hyväksyisit sen Bicep-oletusarvon.

Ennen resurssien käyttöönottoa selvitä ylävirran rekisterin käyttäjänimi-/ja salasanaparametrit
sekä Cosmos-avaimeen perustuva tilakomponentti. Suosi rajattuja, hallittuun identiteettiin perustuvia rekisterin
noutoja ja tuettuja Entra-pohjaisia Dapr-tilan käyttöoikeuksia. Älä kirjoita tunnistetietoja
parametritiedostoon äläkä muuta ulkoista mallia huomaamatta ja väitä sitä validoiduksi.
Tämä suunnitelma edellyttää erikseen tarkistettua salasanatonta määritystä ennen hyväksyntää.
Rakenna/ja lähetä kolme kuvaa, validoi tarkistettu malli ja esikatselu,
ota käyttöön ja testaa `/`, `/inventory?id=smoke`, sekä nimenomaisesti hyväksytyt synteettiset
tilauskirjoitukset/ja -luvut. Säilytä kaikki resurssit käyttäjän tarkistukseen asti; poista vain täsmällinen
erillinen resurssiryhmä erillisen siivoushyväksynnän jälkeen.

### Ulkoinen käyttöönottosuunnitelma: AI Chat -pika-aloitus

Käytä uutta resurssiryhmää ja AI-projektia, älä kurssin säilytettyä projektia. Ylävirran
perusratkaisu sisältää AI-tilin,/projektin ja chat-käyttöönoton, Storage-palvelun, rekisterin,
valvonnan, Container Apps -ympäristön/sovelluksen, työkuorman identiteetin ja roolimääritykset.
Search on valinnainen ja oletuksena poissa käytöstä. Tarkista ylävirran mallin/versio/ja kapasiteetti
nykyisestä alueellisesta luettelosta sen sijaan, että olettaisit oletusarvojen olevan edelleen
sopivia.

Tarkista `preup` ympäristön validointi- ja `postdeploy` komentosarjat ennen niiden suorittamista
`azd up`. Varmista alue, mallikiintiö, roolimääritysten käyttöoikeudet ja
avaimeton työkuorman käyttöoikeus; pidä GenAI-sisällön tallennus pois käytöstä. Mallin
validoinnin ja/esikatselun sekä nimenomaisen käyttöönottoluvan jälkeen testaa käyttöliittymän juuriosoite ja
synteettinen `/chat` pyyntö, jonka käsittely tuottaa valmiin tuloksen. Säilytä uudet resurssit
tarkistukseen asti; siivous edellyttää täsmälliseen resurssiryhmään kohdistuvaa hyväksyntää, mukaan lukien pehmeän poiston vaikutukset.

### Ulkoinen käyttöönottosuunnitelma: AI Agents -pika-aloitus

Käytä toista uutta resurssiryhmää ja/projektia alueella, jonka kiinnitetty Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`sallii `westus3`), nykyinen saatavuus huomioiden
agentin/mallille. Perusratkaisu sisältää AI-tilin,/projektin ja mallin,
Storagen, rekisterin, valvonnan, yhden Container Apps -ympäristön/sovelluksen, työkuorman
identiteetin ja roolimääritykset. Valinnaiset Search ja upotukset ovat oletuksena pois käytöstä.
Parametritiedoston ja Bicep-varamallin asetukset eroavat toisistaan; selvitä ne nimenomaisesti.

Tarkista kaikki AZD-koukut, poista viestisisällön jäljitys käytöstä, validoi valittu
malli/ja versio/SKU,/kapasiteetti sekä valmistele vain luontiin keskittyvä esikatselu ennen hyväksyntää.
Ota sitten resurssit käyttöön/tarkistetulla `azd up` kululla, testaa `/`, ja kokeile
esimerkin `/agent` päätepistettä synteettisillä syötteillä. Agentin arviointi tai
red team -työnkulut ovat erillisiä maksullisia toimintoja, eivät automaattisia savutarkistuksia.
Säilytä resurssit ja synteettiset testitiedot tarkistukseen asti; siivous
edellyttää erillistä täsmälliseen resurssiryhmään kohdistuvaa valtuutusta.

### Ulkoinen käyttöönottosuunnitelma: Search + OpenAI -demo

Valitse ensin isännöintikohde: kiinnitetyn Bicepin oletuksena on App Service B1-sopimuksella,
vaikka README puhuu Container Appsista. Alkuperäinen suunnitelma sisältää yhden
uuden B1-sopimuksen,/Web Appin, Basic Searchin, OpenAI-chatin/ja upotusten käyttöönotot, Storagen sekä
valvonnan. Jätä valinnaiset Speech, Cosmos-historia, arviointi ja pilvestä tuonti
pois käytöstä. Valitse nykyiset mallinimet, versiot, käyttöönottonimet, SKU:t ja
kapasiteetit nimenomaisesti; sen ympäristömuuttujien korvaukset eivät ole validoituja käyttöönoton oletusarvoja.

Tarkista AZD-koukut ja indeksointikäyttäytyminen, käytä vain luotuja asiakirjoja ja varmista
Entra-roolit sovelluksen Search-/OpenAI- ja/Storage-käyttöä varten. Aluetarkistusten jälkeen
validoi,/esikatsele ja hyväksy käyttöönotto, suorita tarkistettu `azd up`työnkulku, varmista
`/`ja tarkista synteettinen `/chat` vastaus odotettuine viittauksineen. Älä koskaan sijoita
yksityisiä asiakirjoja siemendatahakemistoon. Searchista voi aiheutua maksuja myös
keskeytyneen käyttöönoton jälkeen. Säilytä erillinen resurssiryhmä tarkistusta varten ja
pyydä myöhemmin hyväksyntä täsmällisesti rajatulle siivoukselle.

### Ulkoinen käyttöönottosuunnitelma: Java Container Appsissa

Käytä uutta erillistä resurssiryhmää ylävirran sallimalla alueella. Perusratkaisu sisältää
rekisterin, identiteetit, VNet-/aliverkon, Container Apps -ympäristön, kolme hallittua Java-
komponenttia, viisi sovelluspalvelua, MySQL Flexible Server -/tietokannan, valvonnan ja
OpenAI:n. Tietokannan oletukset ovat Burstable B1ms, 20 Gt, seitsemän päivän varmuuskopiointi eikä HA:ta.
Tarkista vanha upotusten oletusarvo ja päivätyt kuvat nykyisen elinkaaren
ja kuvatukien kannalta ennen käyttöönottomäärityksen valintaa.

Selvitä ensin toinenkin ristiriita: parametreissa valitaan päivättyjä valmiiksi koottuja MCR-
kuvia, kun taas `azure.yaml` kuvaa lähdekoodista koontia ja sen mukautettu `up` työnkulku
vain ottaa resursseja käyttöön. Valitse valmiiksi koottujen ja lähteestä koottujen kuvien välillä nimenomaisesti; Maven-koonti ei sertifioi kumpaakaan
polkua. Selvitä myös järjestelmänvalvojan salasanan
alustus ja laaja Azure-palveluiden tietokannan palomuurisääntö ennen hyväksyntää.
Suosi salasanatonta tietokannan/alustuskäyttöä silloin, kun se on tuettu; salasanatiedostoa
tai salaisuuksia sisältävää komentoriviä ei tämän suunnitelman mukaan sallita. Kun nämä
päätökset on tehty, tarkista hookit ja validoi/esikatselu, ota valittu image-polku käyttöön ja
testaa yhdyskäytävä sekä Petclinicin vain luku -reitit. Synteettinen chat-agenttikutsu on
erillinen mallin tarkistus. Säilytä kaikki tarkastelua varten; myöhempi siivous on
rajattava nimenomaisesti hyväksyttyyn ryhmään, ei uudelleenkäytettyihin ulkoisiin resursseihin.

## Dokumentaation ja kattavuuden rajat

Olemassa oleva linkkien tarkistajan yksikkötestikokoelma läpäisee testit, ja tiukka MkDocs-työpajan koontiversio
läpäisee testit sen jälkeen, kun `requirements-dev.txt` on palautettu eristetyssä ympäristössä.
Lopullinen englanninkielinen offline-tarkistus raportoi **67 tiedostoa, 725 paikallista linkkiä ja nolla virhettä**;
; sen 272 ulkoista URL-osoitetta on luetteloitu, mutta niitä ei ole haettu.

Englanninkieliset luvut sisältävät osittaisia Bicep-/YAML- ja/Python-integraatiokatkelmia, manuaalisia
komentoja ja itsenäisesti ylläpidettyjä ulkoisia malleja. Ne **eivät kaikki ole
itsenäisesti suoritettavia sovelluksia**. Älä suorita jokaista koodilohkoa komentosarjana
äläkä kuvaile ulkoisia projekteja näiden paikallisten testien varmentamiksi. Aiemmat päivätyt
marraskuun katselmoinnit ovat historiallista näyttöä, eivät joulukuussa uudelleen suoritettuja testejä.

Alkuperäisen auditoinnin koodilohkojen luettelointi juuritason README-tiedostosta, englanninkielisistä luvuista,
resursseista ja työpajasta löysi **42 Python-lohkoa**, jotka kaikki ovat jäsennettävissä Python 3.13:n
`ast.parse`. Tämä tarkistaa
vain syntaksin, ei tuonteja, palveluyhteensopivuutta, ympäröivän sovelluskoodin puuttumista,
tunnistetietoja tai ajonaikaista toimintaa. Sama luettelo sisältää 105 Bicep-
katkelmaa, 59 YAML-lohkoa ja 474 pelkkää Bash-lohkoa; niitä ei suoritettu massana.
Bash-asennuksen/retail-komentosarjat ja PowerShell-asennuskomentosarja läpäisevät syntaksitarkistukset.
Alkuperäisessä auditoinnissa ei koottu dev-container-kuvan/ominaisuuksia päästä päähän;
seurantatuloksissa erotetaan kuvan koonti toimivista työkaluista ja luontivaiheen jälkeisestä
suorituksesta.

Luotuja tiedostoja `translations/` ja `translated_images/` ei muokata.
Tässä validointitietueessa ei saa olla oikeita tunnistetietoja, ympäristön vedoksia, tilitunnisteita tai yhteys
merkkijonoja.

Kaikki esimerkkihakemistossa linkitetyt kymmenen ulkoista tietovarastoa ovat tavoitettavissa. Viisi on
arkistoitu: neljä `todo-*` linkkiä ja `contoso-chat`. Ne on nyt nimenomaisesti merkitty
historiallisiksi viitteiksi; juuritason pika-aloitus käyttää ylläpidettyä paikallista Flask-rajapintaa.
Yllä esitetty kiinnitetyn koonnin näyttö ei osoita, että viisi ylläpidettyä
ulkoista sovellusta otetaan käyttöön tai suoritetaan päästä päähän.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->