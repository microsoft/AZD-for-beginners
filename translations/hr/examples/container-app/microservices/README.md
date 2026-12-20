# Mikroservisi s dvije usluge — Azure Container Apps

**Razina:** Srednja · **Vrijeme:** 45–60 minuta uključujući postavljanje

Ovaj obrazovni primjer implementira **Node.js API Gateway** i **Python proizvodnu uslugu samo za čitanje**.
Izvorni kod, Dockerfileovi, Bicep i azd konfiguracija su uključeni.
Nije to proizvodni sustav otporan na greške.

## Što ćete naučiti

- Neovisno implementirati dvije usluge.
- Koristiti internu backend FQDN preko HTTPS-a.
- Provjeriti odgovore za uspjeh, ne pronađeno i nedostupnu uslugu.
- Razumjeti telemetriju i neovisne granice skaliranja.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalog proizvoda sadrži pet fiksnih proizvoda u memoriji. Nema **POST, PUT ili DELETE rukovatelja**, baze podataka,
Service Bus-a, usluge narudžbi/korisnika/obavijesti, C# ili Go koda.
To su ideje za budući razvoj, nisu uključene značajke.
Gateway ne autentificira korisnike; interni ulaz nije zamjena za autorizaciju aplikacije.

## Preduvjeti

Dovršite [jedan Flask API](../../../../../examples/container-app/simple-flask-api) prvo.
Instalirajte aktualno stabilno izdanje alata azd (provjerena verzija na dan 10. 12. 2026.: 1.40.1), Azure CLI,
i Docker s pokrenutim servisom. Trebate Azure pretplatu, dozvole za stvaranje resursa
i dodjelu uloga te regionalnu kvotu za Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Koristite istu pretplatu u oba CLI alata. Sljedeće naredbe koriste Bash.

## Implementacija i provjera

Iz korijena repozitorija:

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

**Uspjeh:** health 200; lista 200 sa **pet** proizvoda; proizvod 1 je Laptop
cijenjen na 999.99 i zaliha 50; nepoznati proizvod vraća 404.
Opisi su uključeni u odgovore; vremenske oznake variraju.

Početna implementacija koristi javne hello-world slike na portu 80 kako ne bi pokušala
povući nepostojeće slike iz praznog registra. Bicep moduli specifični za uslugu
i datoteke parametara zamjenjuju ih izgrađenim slikama i portovima/probama aplikacije tijekom
`azd deploy`. Glavni parametri čuvaju nazive objavljenih slika za kasniju implementaciju.

Za integraciju, glavni ulazni podaci ostaju `environmentName`, `location`,
`apiGatewayImage`, i `productServiceImage`. Vrijednosti slike povezuju se s
`SERVICE_API_GATEWAY_IMAGE_NAME` i `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parametri usluge koriste `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, i `PRODUCT_SERVICE_HOST` izlazne vrijednosti. Krajnja točka registra
je `AZURE_CONTAINER_REGISTRY_ENDPOINT`; javna krajnja točka za provjeru je
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` je interni HTTPS URL.
Nema novih vjerodajnica koje dostavlja korisnik ni parametara za dodjelu resursa.

## Usluge i umrežavanje

| Usluga | Izloženi krajnji punktovi | Zadani resursi |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replika |
| Produkt | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replika |

Ulaz proizvoda ima `external: false` i `allowInsecure: false`. Bicep ubrizgava
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` u gateway. HTTP bi
preusmjerio; HTTPS odgovara konfiguriranom ulazu. Kratko DNS ime mora odgovarati
**stvarnom imenu Container App**, a ne logičkom ključu usluge `product-service`.
Nemojte pokušavati izravno pozvati internu URL adresu s vašeg prijenosnog računala.

Pristupnik ima vremensko ograničenje od pet sekundi za pozive za proizvode. Nedostajući ID-jevi proizvoda
dovode do odgovora 404; pogreške prijenosa/ostale pogreške pozadinskog sustava vraćaju 503. Pristupnik
`/health` provjerava samo pristupnik, a ne dostupnost pozadinskog sustava.
Odgovori ne otkrivaju adrese pozadinskog sustava ni pojedinosti o iznimkama. Neispravan JSON
vraća 400, preveliko JSON tijelo vraća 413, a nepoznate rute vraćaju JSON 404.

## Datoteke i konfiguracija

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

Skaliranje, CPU/memorija, portovi i probe postavljeni su u `infra/app/*.bicep`. Promijenite te
datoteke i pokrenite `azd up` da primijenite infrastrukturu i ponovno implementirate. Nema
`GATEWAY_MAX_REPLICAS` parametra za varijablu okruženja u ovom primjeru.

Za promjene samo koda:

```bash
azd deploy product-service
azd deploy api-gateway
```

Slika Node koristi Node 26 LTS; slika za Python koristi Python 3.15, što zadovoljava
Microsoft OpenTelemetryja 1.6.0 `Python >=3.10` zahtjev. Obje se izvode kao nekorijenski korisnici i vežu se na
`0.0.0.0`. Ingress/probeovi koriste port 8080 (gateway) i 8000 (product), redom.
Privatno preuzimanje slika koristi zasebne upravljane identitete s opsegom ograničenim na registar `AcrPull`,
a ne lozinke administratora registra. Administratorski račun registra onemogućen je.

Za regresijske testove izvornog koda lokalno upotrijebite Python 3.15 i Node.js 26.12.1 ili noviji 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Očekuje se da prođe šest testova proizvoda i osam rezultata Node testova. Testovi pristupnika
ispituju lokalnu testnu pozadinsku uslugu, uključujući istek vremena, prekid veze, odgovor 500 pozadinske usluge,
404, nevažeće ID-jeve, neispravan JSON i prevelik unos. Za njih nisu potrebne vjerodajnice
za Azure. Regresijski testovi s omogućenom telemetrijom također ispituju stvarne SDK-ove u novim
procesima, bilježeći spanove lokalno umjesto da ih šalju na Azure.
Pogledajte [vodič za testiranje verzija i HTTP-a](../README.md#versions-and-local-regression-checks)
za točne stabilne verzije, službene izvore i neobavezne argumente za izgradnju sa zrcalom paketa.

## Lokalni razvoj s Dockerom

Pokrenite iz ovog direktorija primjera. Koristite mrežu definiranu od strane korisnika, **ne `localhost`
da jedan kontejner dosegne drugi**:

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

Očekivano: pet proizvoda. HTTP se koristi samo za ovu lokalnu Docker mrežu.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Praćenje

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` otvara prikaz portala; ne struji zapisnike terminala.
Node SDK mora se pokrenuti **prije učitavanja Expressa i Axiosa**. Application
Insights 3.17.1 podržava testirano okruženje izvođenja Node.js 26.15.0 (raspon podržanih verzija Nodea 26
je `^26.12.1`). Nadjačavanja npm-a namjerno zadržavaju njegov exporter na
`1.0.0-beta.47`, što odgovara ovisnosti Azure Monitor 1.21.0, i OpenTelemetry API
na `1.9.1`, unutar raspona peer ovisnosti SDK-a 2.x. Exporter `beta.48` uvodi ovisnosti SDK-a 3.x
ovisnosti; dopuštanje obiju generacija API-ja u ovom grafu uzrokovalo je pogreške pri registraciji
i pružatelja praćenja koji ne radi ništa. Zadržite ova ograničenja kompatibilnosti dok
ažuriranje SDK-a ne prođe regresijski test za omogućenu telemetriju.
Nadjačavanje instrumentacije HTTP-a zaključava `@opentelemetry/instrumentation-http` na
`0.222.0` kako bi se ispravio [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Ovo izdanje redigira poznate osjetljive parametre upita, kao što su vjerodajnice potpisanih URL-ova
iz spanova dolaznih zahtjeva. Regresijska provjera telemetrije provjerava ovo
redigiranje uz očuvanje neosjetljivih parametara upita.

Node SDK prikuplja zahtjeve pristupnika/ovisnosti. Python koristi podržani
`microsoft-opentelemetry` distro, a ne zastarjeli OpenCensus. Prije stvaranja Flask aplikacije,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfigurira automatsku instrumentaciju zahtjeva Flask aplikacije i podržava
instrumentaciju ovisnosti i zapisnike aplikacije. Uvezite `Flask` **nakon** tog poziva:
instrumentor zamjenjuje `flask.Flask`, pa raniji `from flask import Flask`
zadržava neinstrumentiranu klasu čak i ako zapisivanje i HTTP ovisnosti rade.
Distro čita
`APPLICATIONINSIGHTS_CONNECTION_STRING` iz okruženja, umetnutu kao
tajnu usluge Container Apps putem Bicepa. Izvoznik telemetrije ne pokreće se kada ta vrijednost
nedostaje, pa lokalni testovi rade izvan mreže. Instrumentacija za Node i Python trebala bi
propagirati standardni kontekst praćenja; unos u Azure i korelaciju među uslugama
i dalje treba provjeriti pri implementaciji.

Dolazni HTTP SERVER spanovi trebali bi popunjavati `requests`; odlazni HTTP CLIENT
spanovi popunjavaju `dependencies`. Python `logger.info` poruke popunjavaju `traces`,
ne `requests`, čak i kada njihov tekst kaže „Request”. Gateway `console.log`
poruke ostaju stdout zapisnici; telemetrija konzole nije omogućena. Uzorkovanje i
kašnjenje unosa znače da ove tablice ne moraju nužno imati jednak broj redaka.
Nepostavljena runtime-varijabla `OTEL_SERVICE_NAME` stvara rezervnu ulogu kao što je
`unknown_service:python3.15`; samo to ne znači da je praćenje zahtjeva pokvareno.
Ta se runtime varijabla trenutačno ne umeće putem Bicepa niti se mapira iz azd env.

U Application Insights Logs generirajte zahtjeve i pregledajte:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Za Python aplikacijske poruke:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Dozvolite kašnjenje unosa i uzorkovanje; ne očekujte točan broj zahtjeva ili
zajamčeno trajanje. Nema konfiguriranih prilagođenih upozorenja ili nadzornih ploča.

## Praktični zadaci

### Zadatak 1: Izmijenite katalog

**Početna točka:** `src/product-service/main.py`.
**Cilj:** potvrditi neovisnu implementaciju usluge.
Promijenite zalihu Laptopa s 50 na 49 u fiksnoj `products` listi, pokrenite
`azd deploy product-service`, zatim zatražite `${GATEWAY_URL}/api/products/1`.

**Kriteriji uspjeha / rješenje:** HTTP 200 s `"stock":49`. Vratite 50 i ponovno implementirajte.
**Čest problem:** uređivanje gatewaya umjesto usluge koja posjeduje katalog.
To mijenja izvorne podatke, ne trajnu bazu inventara.

### Zadatak 2: Provjerite konfiguraciju replika

**Početna točka:** `infra/app/product-service.bicep`.
**Cilj:** promatrati promjenu infrastrukture bez nagađanja o automatskom skaliranju.
Promijenite `minReplicas: 1` na `minReplicas: 2`, pokrenite `azd up`, zatim:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Kriteriji uspjeha:** minimalno konfigurirano je 2, a maksimalno ostaje 10.
Vratite minimalno 1 i pokrenite `azd up`.
**Čest problem:** `azd deploy` sam ne primjenjuje promjene na povezanu zajedničku
infrastrukturu. Nemojte postavljati `maxReplicas` na nulu kao simulaciju kvara.
Ovo potvrđuje konfiguraciju, ne opterećenje ili zajamčeni trenutačni broj replika.

### Zadatak 3: Testirajte rukovanje nedostupnom uslugom lokalno

**Početna točka:** oba lokalna Docker kontejnera gore rade.
**Cilj:** razlikovati kvar backend-a od nedostajućeg proizvoda.
Zaustavite samo kontejner proizvoda:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Kriteriji uspjeha:** dok je zaustavljen, gateway vraća 503 s
`"error":"Product service unavailable"`; nakon restartanja, lista vraća 200.
Ponovite nakon kratkog kašnjenja pokretanja ako je potrebno.
**Čest problem:** zaustavljanje gatewaya testira drugačiji kvar (nema HTTP odgovora).

## Troškovi i praznine za produkciju

Zadane minimalne replike održavaju pokretanje računskih resursa. Registar i nadzor također
stvaraju troškove. Ne postoji potvrđeni fiksni ukupni iznos od 50 $ mjesečno:
procijenite regionalni CPU/memoriju, sate replika, zahtjeve, registar i držanje logova u
[Azure kalkulatoru cijena](https://azure.microsoft.com/pricing/calculator/).
Izbrišite resurse za učenje odmah nakon završetka.

Produkcijski rad obuhvaća autentifikaciju/autorizaciju, upravljane identitete ograničenog opsega,
trajne podatke, ulazni/validaciju odgovora, provjeru opservabilnosti,
opterećenja/testiranje kvarova, CI/CD, upozorenja i postupke oporavka. Dodavanje narudžbenog
servisa, reda čekanja ili baze podataka zaseban je implementacijski zadatak, a ne dovršena
vježba ili značajka koja je već dostupna ovdje.

## Otklanjanje poteškoća i čišćenje

- **Slika nije pronađena tijekom prvog postavljanja:** početno pokretanje treba upotrebljavati javnu sliku;
  provjerite zadane vrijednosti parametra glavne slike i mapiranja modula za implementaciju.
- **503 proizvoda:** provjerite zapisnike proizvoda, reviziju slike i umetnuti interni HTTPS URL.
- **404 neočekivana putanja:** API proizvoda je samo za čitanje; provjerite rutu, a ne nepostojeći CRUD rukovatelj.
- **Nema telemetrije:** pregledajte nizove veza tijekom izvođenja bez njihova otkrivanja i
  dopustite kašnjenje unosa podataka. Provjerite je li varijabla okruženja za niz veze
  prisutna prije pokretanja; lokalna pokretanja namjerno ostavljaju telemetriju onemogućenom.
  Pokretanje SDK-a zadržite prije uvoza okvira i instalirajte predanu zaključanu datoteku
  pomoću `npm ci`; miješane generacije API-ja OpenTelemetry mogu tiho onemogućiti
  pružatelja Node. Sami zapisnici tragova ne dokazuju instrumentaciju Flask zahtjeva.

Iz ovog direktorija primjera:

```bash
azd down
```

Pregledajte upite za brisanje i provjerite da je predana grupa resursa uklonjena.

[Prethodno: Flask API](../../../../../examples/container-app/simple-flask-api) · [Sljedeće: Database app](../../../../../examples/database-app) ·
[AI razvoj](../../../docs/chapter-02-ai-development/README.md) ·
[Početna stranica tečaja](../../../README.md) · [Prijavi problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->