# Esimerkkejä — englanninkielinen lähdekoodi ja Azure Samples

Nämä ovat oppimiseen tarkoitettuja esimerkkejä, eivät tuotantokäyttöön sertifioituja sovelluksia. Lue kunkin
esimerkin edellytykset, rajoitukset, kustannukset ja siivousohjeet ennen
komentojen suorittamista. Tarkista Azuren saatavuus ja kiintiöt tilauksestasi.

- [Kurssin etusivu](../README.md)
- [Asennus](../docs/chapter-01-foundation/installation.md)
- [Vianmääritys](../docs/chapter-07-troubleshooting/common-issues.md)

## Mitä paikallisesti oikeasti on

Paikallisesti on **neljä sovellusesimerkkiä** ja **yksi infrastruktuurirunko**:

| Esimerkki | Paikallinen toteutus | Oppimisen painopiste | Taso |
|---|---|---|---|
| [Yksinkertainen Flask-rajapinta](../../../examples/container-app/simple-flask-api) | Flask CRUD -rajapinta, Dockerfile, Bicep, `azure.yaml` | Säilöön käyttöönotto, koetukset, lokit | Aloittelija |
| [Kahden palvelun mikropalvelut](../../../examples/container-app/microservices) | Node.js-yhdyskäytävä ja vain luku -tilassa toimiva Python-tuotepalvelu, Dockerfilet, Bicep, `azure.yaml` | Sisäinen HTTPS-tiedonsiirto, itsenäinen skaalaus | Keskitaso |
| [Tietokantasovellus](../../../examples/database-app) | Flask-luku-rajapinta, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-yhteydet, alustus, lokit | Keskitaso |
| [Azure OpenAI -keskustelu](../../../examples/azure-openai-chat) | Paikallinen Python CLI, Azure OpenAI- ja Key Vault -Bicep, vain infrastruktuuri `azure.yaml` | Mallin käyttöönotto, keskusteluhistoria, token-arviot | Keskitaso |
| [Vähittäiskaupan infrastruktuuri](../../../examples/retail-multiagent-arm-template) | ARM-malli, parametrit, Bash-käyttöönottoskripti; **vain hello-world-säilöt** | Tulevan moniagenttisovelluksen infrastruktuuri | Edistynyt |

Tämä [vähittäiskaupan skenaario](retail-scenario.md) on **arkkitehtuuriluonnos**, eikä
valmis moniagenttitoteutus. Mukana ei ole vähittäiskaupan agenttikoodia, keskustelukäyttöliittymää eikä reitittimen
rajapintaa, haun tietoputkea, arvioinnin CLI:tä, automaattista vikasietoisuutta tai tuotantokäytön
vahvistuksia. Nämä on suunniteltava, toteutettava ja testattava erikseen.

Tämä [mikropalvelujen yleiskatsaus](microservices/README.md) viittaa suoritettavaan
kahden palvelun esimerkkiin; kyseessä ei ole toinen käyttöönottohakemisto.

## Suositeltu oppimispolku

1. Ota Flask-rajapinta käyttöön ja varmista `/health` sekä CRUD-toiminnot.
2. Ota tietokantasovellus käyttöön ja varmista sen viisi esitäytettyä tuotetta.
3. Ota kahden palvelun esimerkki käyttöön ja varmista yhdyskäytävän ja tuotepalvelun väliset pyynnöt.
4. Ota keskusteluresurssit käyttöön ja suorita interaktiivinen CLI **paikallisesti**.
5. Tutustu vähittäiskaupan arkkitehtuuriluonnokseen toimivien esimerkkien suorittamisen jälkeen.

Varaa kuhunkin sovellusesimerkkiin noin 30–60 minuuttia edellytykset ja
tarkistukset mukaan lukien. Vähittäiskaupan toteutus on erillinen kehitysprojekti, ei
30 minuutin työpaja. Arkkitehtuuriin tutustumiseen kuluu noin 2–3 tuntia; toteutus
ja tuotantovalmius voivat viedä huomattavasti kauemmin kuin oppaassa esitetyt
suuntaa-antavat 80–120 kehitystuntia.

## Pika-aloitus

Suorita ensimmäisen säilöesimerkin komennot repositorion juurihakemistosta:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Odotettu tulos: HTTP 200 ja JSON, joka sisältää `"status": "healthy"`.
Paikallista säilön koontia varten Dockerin on oltava käynnissä.

Keskustelusovellusta varten noudata [keskustelusovelluksen README-tiedostoa](azure-openai-chat/README.md): käytä
`azd provision`, lataa API-avain Key Vaultista nykyiseen komentotulkkiin, asenna
`src/requirements.txt`ja suorita `python src/chat.py`. Isännöityä keskustelupalvelua ei ole.

Vähittäiskaupan esimerkissä käytä [ARM-opasta](retail-multiagent-arm-template/README.md).
Siinä ei ole `azure.yaml` eikä sitä **ole** otettu käyttöön tai poistettu komennolla `azd up`/`azd down`.

## Kustannukset ja rajoitukset

- Kaikki käyttöönotot luovat laskutettavia Azure-resursseja. Skaalaus nollaan koskee vain
  sovelluksen laskentatehoa; se ei poista rekisterin, tietokannan, tallennustilan, haun tai lokien kustannuksia.
- Tarkat hinnat riippuvat alueesta, valuutasta, liikenteestä, mallin/SKU:sta ja säilytysajasta.
  Käytä ennen käyttöönottoa [Azuren hinnoittelulaskuria](https://azure.microsoft.com/pricing/calculator/)
  ja määritä budjetti Azure Cost Managementissa.
- Flask CRUD -sovelluksen tiedot ovat muistissa. Sovellus on oletusarvoisesti rajoitettu yhteen työskentelijään ja enintään yhteen replikaan.
  Tiedot katoavat uudelleenkäynnistyksen tai nollaan skaalauksen yhteydessä. Tämä ei ole pysyvää tallennustilaa.
- Tuotemikropalvelu tarjoaa vain GET-päätepisteitä. Mukana ei ole tilauspalvelua, käyttäjäpalvelua,
  tietokantaa, Service Busia, C#- tai Go-toteutusta.
- Application Insights -resurssit eivät instrumentoi automaattisesti kaikkia sovelluksia.
  Tarkista kunkin esimerkin ohjeista, mitä telemetriatietoja se todellisuudessa tuottaa.
- Esimerkeissä ei toteuteta sovellustason todennusta. Lisää ennen tuotantokäyttöä identiteetinhallinta, käyttöoikeuksien hallinta,
  pysyvä tallennustila, verkkorajoitukset, testit ja operatiiviset menettelyt.

## Ulkoiset Azure Samples -esimerkit — kloonaa erikseen

Nämä linkit viittaavat erillisiin repositorioihin, **eivät paikallisiin esimerkkeihin**.
Niiden ylläpitäjät vastaavat käyttöönotto-ohjeista, toteutuksesta, riippuvuuksista ja kustannuksista.

| Esimerkki | Painopiste |
|---|---|
| [Node.js + MongoDB -todo-sovellus](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js-sovellus tietokannalla |
| [C# + SQL -todo-sovellus](https://github.com/Azure-Samples/todo-csharp-sql) | C# ja Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Staattinen käyttöliittymä, jossa on C# Functions ja SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python-palvelimeton sovellus |
| [Container Apps -kaupan rajapinta](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Säilöihin paketoitu kaupan taustapalvelu |
| [Tekoälykeskustelun pika-aloitus](https://github.com/Azure-Samples/get-started-with-ai-chat) | Tekoälykeskustelusovellus |
| [Tekoälyagenttien pika-aloitus](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agenttisovellus |
| [Search + OpenAI -esittely](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG hakua ja lähdeviittauksia käyttäen |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Keskusteleva tekoälyesimerkki |
| [Java Container Appsissa](https://github.com/Azure-Samples/java-on-aca) | Java-mikropalvelut |

Tutustu muihin projekteihin [AZD-mallipohjien galleriassa](https://azure.github.io/awesome-azd/).
Älä oleta ulkoisen projektin tukevan `azd` tätä tarkistamatta sen ajantasaista README-tiedostoa.

## Repositorion rakenne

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

Yhteistä `configurations/`, `scripts/`- tai testihakemistoa, jota tämä hakemisto lupaa, ei ole.
Todelliset tiedostot ja valinnaiset laajennusideat esitellään kunkin oppaan yhteydessä.

## Siivous

Suorita nämä neljälle AZD-esimerkille **valitun esimerkin hakemistosta**:

```bash
azd down
```

Tarkista poistokehotteen tiedot. Poista vähittäiskaupan esimerkissä vain oma erillinen resurssiryhmäsi
ARM-oppaan ohjeiden mukaisesti. Tarkista Azure Cost Management siivouksen
jälkeen; laskutustiedot voivat tulla näkyviin viiveellä.

## Osallistuminen

Sisällytä kuhunkin sovellusesimerkkiin lähdekoodi, infrastruktuuri, käyttöönoton määritykset sekä selkeät käyttöönotto- ja
tarkistusvaiheet, rajoitukset ja siivousohjeet.
Merkitse arkkitehtuuriaineisto ja keskeneräiset koodikatkelmat selvästi.
Älä väitä sovellusta tuotantovalmiiksi ilman käyttöönotto-, toiminnallisuus- ja operatiivisia testejä.

[UKK](../resources/faq.md) · [Opas](../resources/study-guide.md) ·
[Ilmoita ongelmasta](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->