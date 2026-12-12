# Esimerkit — englanninkielinen lähde ja Azure&#45;esimerkit

Nämä ovat oppimisesimerkkejä, eikä niiden tuotantokelpoisuutta ole sertifioitu&#46; Lue kunkin
esimerkin edellytykset, rajoitukset, kustannukset ja siivousohjeet ennen
komentojen suorittamista&#46; Tarkista Azuren saatavuus ja kiintiöt omasta tilauksestasi&#46;

- [Kurssin etusivu](../README.md)
- [Asennus](../docs/chapter-01-foundation/installation.md)
- [Vianmääritys](../docs/chapter-07-troubleshooting/common-issues.md)

## Mitä paikallisesti oikeasti on

Paikallisesti on **neljä sovellusesimerkkiä** ja **yksi infrastruktuurirunko**:

| Esimerkki | Paikallinen toteutus | Oppimisen painopiste | Taso |
|---|---|---|---|
| [Yksinkertainen Flask&#45;rajapinta](../../../examples/container-app/simple-flask-api) | Flask CRUD &#45;rajapinta, Dockerfile, Bicep, `azure.yaml` | säilön käyttöönotto, tarkistukset, lokit | Aloittelija |
| [Kahden palvelun mikropalvelut](../../../examples/container-app/microservices) | Node&#46;js&#45;yhdyskäytävä ja vain luku &#45;tilassa toimiva Python&#45;tuotepalvelu, Dockerfilet, Bicep, `azure.yaml` | Sisäinen HTTPS&#45;tiedonsiirto, itsenäinen skaalaus | Keskitaso |
| [Tietokantasovellus](../../../examples/database-app) | Flask&#45;luku&#45;rajapinta, Azure SQL, App Service, Bicep, `azure.yaml` | SQL&#45;yhteydet, alustaminen, lokit | Keskitaso |
| [Azure OpenAI &#45;keskustelu](../../../examples/azure-openai-chat) | Paikallinen Python CLI, salasanaton Foundry&#45;tili/projekti/malli&#45;Bicep, vain infrastruktuuri `azure.yaml` | Entra&#45;todennus, v1 Responses, keskusteluhistoria | Keskitaso |
| [Vähittäiskaupan infrastruktuuri](../../../examples/retail-multiagent-arm-template) | ARM&#45;malli, parametrit, Bash&#45;käyttöönottoskripti; **vain hello&#45;world&#45;säilöt** | Infrastruktuuri tulevaa moniagenttisovellusta varten | Edistynyt |

Vähittäiskaupan [käyttötapaus](retail-scenario.md) on **arkkitehtuuriluonnos**, eikä
valmis moniagenttitoteutus&#46; Mukana ei ole vähittäiskaupan agenttikoodia, keskustelukäyttöliittymää, reitittimen
rajapintaa, haun tietoputkea, arvioinnin CLI&#45;työkalua, automaattista vikasietoisuutta eikä tuotantokäyttöön
tarvittavaa kovennusta&#46; Nämä on suunniteltava, toteutettava ja testattava erikseen&#46;

Mikropalvelujen [yleiskatsaus](microservices/README.md) viittaa suoritettavaan
kahden palvelun esimerkkiin; se ei ole toinen käyttöönottohakemisto&#46;

## Mitä on validoitu

10&#46; joulukuuta 2026 laaditussa [validointiraportissa](VALIDATION.md) luetellaan tarkat tarkistukset
kullekin paikalliselle sovellukselle azd 1&#46;40&#46;2&#58;lla&#46; Näihin kuuluvat todelliset HTTP&#45;tarkistukset,
salasanattomat mallikutsut, SQL&#45;pysyvyys&#45; ja hallitun identiteetin tarkistukset sekä
palvelujen välinen telemetria siltä osin kuin se on toteutettu&#46; Keskustelusovellus on edelleen
paikallinen CLI, joka kutsuu Azurea, ei isännöity verkkosovellus&#46;

Vähittäiskaupan esimerkissä on onnistuneita inventaarion ja upotusten päättelytuloksia, mutta sen
täydellinen monialuerunko on edelleen estynyt, eikä toimivaa agenttisovellusta
ole saatavilla&#46; Myös kehityssäilön koko kuvan muodostus onnistuu; dokumentoitu
oletusrajoitus koskee pakettiverkkoa luontivaiheen jälkeen&#46; Käsittele lähdekoodin
koontia, kuvan koontia, käynnissä olevan palvelun tarkistusta ja täydellistä Azure&#45;käyttöönottoa eri tuloksina&#46;

## Suositeltu oppimispolku

1. Ota Flask&#45;rajapinta käyttöön ja tarkista `/health` &#45; ja CRUD&#45;toiminnot&#46;
2. Ota tietokantasovellus käyttöön ja tarkista sen viisi alustettua tuotetta&#46;
3. Ota kahden palvelun esimerkki käyttöön ja tarkista yhdyskäytävän ja tuotepalvelun pyynnöt&#46;
4. Luo keskustelun resurssit ja suorita vuorovaikutteinen CLI **paikallisesti**.
5. Tutustu vähittäiskaupan luonnokseen, kun olet suorittanut toimivat esimerkit&#46;

Varaa noin 30–60 minuuttia sovellusesimerkkiä kohti, mukaan lukien edellytykset ja
tarkistus&#46; Vähittäiskaupan toteutus on erillinen kehitysprojekti, ei
30 minuutin työpaja&#46; Arkkitehtuurin lukemiseen kuluu noin 2–3 tuntia; toteutus
ja tuotantovalmiuden saavuttaminen voi viedä huomattavasti enemmän aikaa kuin oppaassa esitetyt
suuntaa&#45;antavat 80–120 kehitystuntia&#46;

## Pika&#45;aloitus

Suorita ensimmäisen säilöesimerkin komennot tietovaraston juuresta&#58;

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Odotettu tulos&#58; HTTP 200 ja JSON, joka sisältää `"status": "healthy"`.
Paikallisen säilön koontia varten Dockerin on oltava käynnissä&#46;

Keskustelusovellusta varten noudata [keskustelusovelluksen README&#45;tiedostoa](azure-openai-chat/README.md)&#58; käytä
`azd provision`, lataa ei&#45;salainen päätepiste/käyttöönoton tulosteista, kirjaudu sisään komennolla
Azure CLI, asenna `src/requirements.txt`ja suorita `python src/chat.py`.
Isännöityä keskustelupalvelua tai noudettavaa API&#45;avainta ei ole&#46;

Vähittäiskaupan esimerkkiä varten käytä [ARM&#45;opasta](retail-multiagent-arm-template/README.md).
Siinä ei ole `azure.yaml` eikä sitä **ole** otettu käyttöön tai poistettu komennoilla `azd up`/`azd down`.

## Kustannukset ja rajoitukset

- Kaikki käyttöönotot luovat laskutettavia Azure&#45;resursseja&#46; Skaalaus nollaan koskee vain
  sovelluksen laskentatehoa; se ei poista rekisterin, tietokannan, tallennustilan, haun tai lokien kustannuksia&#46;
- Tarkat hinnat riippuvat alueesta, valuutasta, liikenteestä, mallin/SKU&#58;sta ja säilytysajasta&#46;
  Käytä [Azuren hinnoittelulaskuria](https://azure.microsoft.com/pricing/calculator/)
  ennen käyttöönottoa ja määritä budjetti Azure Cost Managementissa&#46;
- Flask CRUD &#45;sovelluksen tiedot ovat muistissa; oletusarvoisesti käytössä on yksi työntekijä ja enintään yksi replika&#46;
  Tiedot katoavat uudelleenkäynnistyksen tai nollaan skaalaamisen yhteydessä&#46; Tämä ei ole pysyvää tallennustilaa&#46;
- Tuotemikropalvelu tarjoaa vain GET&#45;päätepisteitä&#46; Mukana ei ole tilauspalvelua, käyttäjäpalvelua, tietokantaa, Service Busia, C
  &#45;, tai Go&#45;toteutusta&#46;#Application Insights &#45;resurssit eivät automaattisesti kerää telemetriaa jokaisesta sovelluksesta&#46;
- Katso kustakin esimerkistä, mitä telemetriaa se todella tuottaa&#46;
  Esimerkeissä ei toteuteta sovellustason todennusta&#46; Lisää identiteetinhallinta, käyttöoikeuksien valvonta,
- pysyvä tallennustila, verkkohallinta, testit ja operatiiviset menettelyt ennen tuotantokäyttöä&#46;
  Ulkoiset Azure&#45;esimerkit — kloonaa erikseen

## Nämä linkit viittaavat erillisiin tietovarastoihin,

eivät paikallisiin esimerkkeihin **Niiden ylläpitäjät vastaavat asennusohjeista, toteutuksesta, riippuvuuksista ja kustannuksista&#46;**.
Esimerkki

| Painopiste | Node&#46;js &#43; MongoDB &#45;tehtävälista |
|---|---|
| [Node&#46;js&#45;sovellus tietokantoineen](https://github.com/Azure-Samples/todo-nodejs-mongo) | C |
| [&#43; SQL &#45;tehtävälista# C](https://github.com/Azure-Samples/todo-csharp-sql) | ja Azure SQL# Static Web Apps &#43; Functions |
| [Staattinen käyttöliittymä, jossa on C](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Functions ja SQL# Python Functions &#43; MongoDB |
| [Python&#45;palvelimetön sovellus](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Container Apps &#45;kaupan rajapinta |
| [Säilöihin paketoitu kaupan taustajärjestelmä](https://github.com/Azure-Samples/container-apps-store-api-microservice) | AI&#45;keskustelun pika&#45;aloitus |
| [AI&#45;keskustelusovellus](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI&#45;agenttien pika&#45;aloitus |
| [Agenttisovellus](https://github.com/Azure-Samples/get-started-with-ai-agents) | Search &#43; OpenAI &#45;esittely |
| [RAG hakua ja viitteitä käyttäen](https://github.com/Azure-Samples/azure-search-openai-demo) | Contoso Chat |
| [Keskusteleva AI&#45;esimerkki](https://github.com/Azure-Samples/contoso-chat) | Java Container Appsissa |
| [Java&#45;mikropalvelut](https://github.com/Azure-Samples/java-on-aca) | Ylävirran tila tarkistettu 10&#46; joulukuuta 2026 |

**neljä:** tässä taulukossa mainittua tietovarastoa `todo-*` on
arkistoitu `contoso-chat` Pidä ne vain historiallisina **viitteinä, älä nykyisinä käyttöönoton lähtökohtina&#46; Viittä muuta tietovarastoa**. ei ole arkistoitu&#46; Seuranta&#45;
viestissä
kirjataan 11 valmiiksi saatettua komponenttikoonti&#45; [ja testitarkistusta 20&#58;stä, mukaan lukien vaihtoehtoiset](VALIDATION.md#external-source-pins-and-validation-scope)
julkiset pakettien siirtotavat&#46; Yhdeksän yksikköä on edelleen estynyt; mitään näistä ulkoisista/sovelluksista ei otettu tässä tarkastuksessa uudelleen käyttöön Azuressa&#46;
Löydä lisää projekteja
AZD&#45;mallipohjagalleriasta

Älä oleta ulkoisen projektin tukevan [tarkistamatta sen ajantasaista README&#45;tiedostoa&#46;](https://azure.github.io/awesome-azd/).
Tietovaraston rakenne `azd` Tässä hakemistossa ei luvata olevan yhteistä

## tai testihakemistoa&#46; Todelliset tiedostot ja valinnaiset laajennusideat kuvataan kunkin oppaan yhteydessä&#46;

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Siivous `configurations/`, `scripts/`Suorita neljän AZD&#45;esimerkin osalta tämä
valitun esimerkin hakemistosta

## Tarkista poistokehotteen tiedot&#46; Poista vähittäiskaupan esimerkkiä varten vain erillinen resurssiryhmä,

jonka loit, ja noudata sen ARM&#45;oppaan ohjeita&#46; Tarkista Azure Cost Management siivouksen **jälkeen; laskutustiedot voivat saapua viiveellä&#46; Varmista, että poistaminen on valmis,**:

```bash
azd down
```

eikä vain lähetetty käsiteltäväksi&#46; Älä poista uudelleenkäytettyjä Foundry&#45;projekteja tai tyhjennä
pehmeästi poistettuja kohteita ilman erillistä omistajuuden tarkistusta ja nimenomaista hyväksyntää&#46;
Osallistuminen
Sisällytä kuhunkin sovellusesimerkkiin lähdekoodi, infrastruktuuri, käyttöönoton määritykset, selkeät asennus&#45; ja
tarkistusohjeet, rajoitukset sekä siivousohjeet&#46; Merkitse arkkitehtuuriluonnokset ja keskeneräiset katkelmat selvästi&#46;

## Älä väitä sovellusta tuotantovalmiiksi ilman käyttöönotto&#45;, toiminnallisia ja operatiivisia testejä&#46;

UKK
Opas opiskeluun
Ilmoita ongelmasta
FAQ

[Opas opiskeluun](../resources/faq.md) · [Ilmoita ongelmasta](../resources/study-guide.md) ·
[Ilmoita ongelmasta](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->