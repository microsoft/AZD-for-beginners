# Kahe teenuse mikroteenused — Azure Container Apps

**Tase:** Kesktase · **Aeg:** 45–60 minutit koos seadistamisega

See õppenäide juurutab **Node.js-i API-lüüsi** ja **kirjutuskaitstud Pythoni
tooteteenuse**. Kaasas on lähtekood, Dockerfile'id, Bicep ja azd konfiguratsioon.
Tegemist ei ole tootmiskasutuseks karastatud süsteemiga.

## Mida õpid

- Juurutama kaks teenust üksteisest sõltumatult.
- Kasutama sisemist taustateenuse FQDN-i HTTPS-i kaudu.
- Kontrollima eduka, leidmata ja kättesaamatu teenuse vastuseid.
- Mõistma telemeetriat ja sõltumatu skaleerimise piire.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Tootekataloog sisaldab viit fikseeritud toodet mälus. Puuduvad **POST-,
PUT- ja DELETE-käsitlejad**, andmebaasi-, Service Busi, tellimuse/kasutaja-/teavitusteenuse,
C-#ega Go koodi. Need on tulevased arendusideed, mitte kaasatud funktsioonid.
Lüüs ei autendi kasutajaid; sisemine ingress ei asenda
rakenduse autoriseerimist.

## Eeltingimused

Lõpeta esmalt [ühe Flaski API](../../../../../examples/container-app/simple-flask-api) õppemoodul.
Paigalda ajakohane stabiilne azd (väljalase, mis valideeriti 2026-12-10: 1.40.1), Azure CLI
ja töötava deemoniga Docker. Vaja on Azure'i tellimust, ressursside
loomise ja rollide määramise õigusi ning Container Appsi piirkondlikku kvooti.

```bash
azd version
az version
docker info
azd auth login
az login
```

Kasuta mõlemas CLI-tööriistas sama tellimust. Alltoodud käsud kasutavad Bashi.

## Juurutamine ja kontrollimine

Käivita hoidla juurkataloogist:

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

**Edu:** health 200; loend 200 koos **viie** tootega; toode 1 on sülearvuti
hinnaga 999.99 ja laoseisuga 50; tundmatu toote puhul tagastatakse 404.
Vastused sisaldavad kirjeldusi; ajatemplid võivad erineda.

Esialgne ettevalmistus kasutab pordil 80 avalikke hello-world-tõmmiseid, et ei
proovitaks tühjast registrist puuduvaid tõmmiseid alla laadida. Teenusepõhised Bicepi moodulid
ja parameetrifailid asendavad need koostatud tõmmiste ja rakenduse portide/kontrollidega protsessi käigus
`azd deploy`. Põhiparameetrid säilitavad avaldatud tõmmiste nimed hilisemaks juurutamiseks.

Integratsiooni jaoks jäävad põhisätted `environmentName`, `location`,
`apiGatewayImage`ja `productServiceImage`. Tõmmiste väärtused seotakse
`SERVICE_API_GATEWAY_IMAGE_NAME` ja `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Teenuse parameetrid kasutavad `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`ja `PRODUCT_SERVICE_HOST` väljundeid. Registri lõpp-punkt
on `AZURE_CONTAINER_REGISTRY_ENDPOINT`; avalik kontrollimise lõpp-punkt
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` on sisemine HTTPS-i URL.
Uusi kasutaja sisestatavaid mandaate ega juurutusparameetreid pole.

## Teenused ja võrgundus

| Teenus | Avatud lõpp-punktid | Vaikeressursid |
|---|---|---|
| Lüüs | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 koopiat |
| Toode | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 koopiat |

Toote ingressil on `external: false` ja `allowInsecure: false`. Bicep lisab
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` lüüsi. HTTP suunaks ümber;
HTTPS vastab seadistatud ingressile. Lühike DNS-nimi peab vastama
**tegelikule Container Appi nimele**, mitte teenuse loogilisele võtmele `product-service`.
Ära proovi sisemist URL-i otse sülearvutist avada.

Lüüsil on tootepäringute jaoks viiesekundiline ajalõpp. Puuduvad toote ID-d
tagastatakse 404-na; transporditõrgete/ja muude taustateenuse tõrgete korral tagastatakse 503. Lüüs
`/health` kontrollib ainult lüüsi, mitte taustateenuse saadavust.
Vastustes ei avaldata taustateenuste aadresse ega erandi üksikasju. Vigane JSON
tagastab 400, liiga suur JSON-i sisu 413 ja tundmatud marsruudid JSON-vormingus 404.

## Failid ja konfiguratsioon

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

Skaleerimine, CPU/mälu, pordid ja kontrollid määratakse failis `infra/app/*.bicep`. Muuda neid
faile ja käivita `azd up` taristu rakendamiseks ja uuesti juurutamiseks. Selles näites pole
`GATEWAY_MAX_REPLICAS` keskkonnamuutuja parameetrit.

Ainult koodimuudatuste jaoks:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node'i tõmmis kasutab Node 26 LTS-i; Pythoni tõmmis Python 3.15, mis vastab
Microsoft OpenTelemetry 1.6.0 nõuetele. Mõlemad töötavad mittejuurkasutajatena ja seovad end pordile `Python >=3.10` .
`0.0.0.0`Ingressi/kontrollid kasutavad vastavalt porte 8080 (lüüsi) ja 8000 (toote)jaoks.
Privaatsete tõmmiste allalaadimiseks kasutatakse registriga seotud eraldi hallatavaid `AcrPull`,
identiteete, mitte registri administraatori paroole. Registri administraatori konto on keelatud.

Lähtekoodi regressioonitestide jaoks kasuta kohapeal Python 3.15 ja Node.js 26.12.1 või uuemat versiooni 26.x seeriast:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Oodatav tulemus: kuus tootetesti ja kaheksa Node'i testitulemust läbivad. Lüüsitestid
kasutavad kohalikku test-taustateenust, hõlmates ajalõppu, ühenduse katkemist, taustateenuse 500,
404, vigaseid ID-sid, vigast JSON-i ja liiga suurt sisendit. Azure'i
mandaate pole vaja. Lubatud telemeetriaga regressioonitestid käivitavad värsketes protsessides ka päris
SDK-d ning koguvad jälgi kohapeal, selle asemel et need Azure'isse saata.
Vaata [versioonide ja HTTP-testide juhendist](../README.md#versions-and-local-regression-checks)
täpseid stabiilseid väljalaskeid, ametlikke allikaid ja valikulisi paketipeegli koostamise argumente.

## Kohalik arendus Dockeriga

Käivita selle näite kataloogist. Kasuta kasutaja määratud võrku, **mitte `localhost`
ühest konteinerist teise jõudmiseks**:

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

Oodatav tulemus: viis toodet. HTTP-d kasutatakse ainult selle kohaliku Dockeri võrgu jaoks.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Seire

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` avab portaali vaate; terminalilogisid see reaalajas ei kuva.
Node'i SDK peab käivituma **enne Expressi ja Axiost laaditakse**. Application
Insights 3.17.1 toetab testitud Node.js 26.15.0 käituskeskkonda (selle Node 26 mootori
vahemik on `^26.12.1`). npm-i override'id hoiavad teadlikult selle eksportija versioonil
`1.0.0-beta.47`, mis vastab Azure Monitor 1.21.0 sõltuvusele, ja OpenTelemetry API versioonil
, mis jääb SDK 2.x partnerivahemikku. Eksportija `1.9.1`toob kaasa SDK 3.x `beta.48` sõltuvused; mõlema API põlvkonna lubamine selles sõltuvusgraafis põhjustas registreerimistõrkeid
ja tühikäigul oleva tracer provider'i. Säilita need ühilduvuspiirangud, kuni
SDK uuendus läbib lubatud telemeetria regressioonitesti.
HTTP instrumentatsiooni override fikseerib versiooni
versioonile `@opentelemetry/instrumentation-http` versioonile
`0.222.0` haavatavuse parandamiseks [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
See väljalase eemaldab sissetulevate päringute jälgedest teadaolevad tundlikud päringuparameetrid, näiteks allkirjastatud URL-i
mandaadid. Telemeetria regressioonitest kontrollib nende eemaldamist, säilitades samal ajal mittetundlikud päringuparameetrid.
Node'i SDK kogub lüüsi päringuid

ja sõltuvusi. Python kasutab toetatud/distro't, mitte aegunud OpenCensust. Enne Flaski loomist
`microsoft-opentelemetry` seadistab automaatse Flaski päringute instrumentatsiooni, toetatud sõltuvuste
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
instrumentatsiooni ja rakenduse logid. Impordi
pärast `Flask` **seda väljakutset:** instrumentor asendab
, nii et varasem `flask.Flask`jätab kasutusele instrumenteerimata klassi isegi siis, kui logimine ja HTTP-sõltuvused töötavad. `from flask import Flask`
Distro loeb
keskkonnast, kuhu Bicep lisab selle
`APPLICATIONINSIGHTS_CONNECTION_STRING` Container Appsi saladusena. Kui väärtus puudub, ei käivitata ühtegi telemeetria eksportijat,
nii et kohalikud testid töötavad võrguühenduseta. Node'i ja Pythoni instrumentatsioon peaks
edastama standardset jälgede konteksti; Azure'isse andmete edastamine ja teenustevaheline korrelatsioon
vajavad siiski juurutamise käigus kontrollimist.
Sissetulevad HTTP SERVER-jäljed peaksid täitma välja

; väljaminevad HTTP CLIENT `requests`jäljed täidavad välja
. Pythoni `dependencies`sõnumid täidavad välja `logger.info` mitte välja `traces`,
, isegi kui nende tekstis on „Request“. Lüüs `requests`väljastab sõnumid stdout-logidena; konsooli telemeetria pole lubatud. Valim ja `console.log`
andmete edastamise viivitus tähendavad, et nende tabelite ridade arv ei pruugi olla sama.
Kui käituskeskkonna
muutuja pole määratud, kasutatakse varurolli, näiteks `OTEL_SERVICE_NAME` ; see üksi ei tähenda, et päringute jälgimine oleks katki.
`unknown_service:python3.15`Bicep ei lisa seda käituskeskkonna muutujat praegu ega seo seda azd env-iga.
Rakenduse Insights Logsis loo päringuid ja vaata:

Pythoni rakenduse sõnumite jaoks:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Arvesta andmete edastamise viivituse ja valimiga; ära eelda täpset päringute arvu ega

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

garanteeritud latentsust. Kohandatud hoiatusi ega armatuurlaudu pole seadistatud.
Praktilised harjutused

## Harjutus 1: muuda kataloogi

### Lähteolukord

**Eesmärk:** `src/product-service/main.py`.
**kontrollida teenuste sõltumatut juurutamist.:** Muuda sülearvuti laoseis fikseeritud
loendis 50-lt 49-le, käivita `products` ja küsi seejärel
`azd deploy product-service`Edu kriteeriumid `${GATEWAY_URL}/api/products/1`.

**lahendus / HTTP 200 koos väärtusega:** . Taasta väärtus 50 ja juuruta uuesti. `"stock":49`Levinud probleem
**muudetakse kataloogi omava teenuse asemel lüüsi.:** See muudab lähteandmeid, mitte püsivat laoseisu andmebaasi.
Harjutus 2: kontrolli koopiate konfiguratsiooni

### Lähteolukord

**Eesmärk:** `infra/app/product-service.bicep`.
**näha taristu muudatuse mõju ilma automaatsest skaleerimisest oletusi tegemata.:** Muuda
väärtuseks `minReplicas: 1` , käivita `minReplicas: 2`ja seejärel: `azd up`Edu kriteeriumid

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**seadistatud miinimum on 2 ja maksimum jääb 10-ks.:** Taasta miinimumiks 1 ja käivita
Levinud probleem `azd up`.
**üksi ei rakenda muudatusi muule jagatud:** `azd deploy` taristule. Ära sea väärtuseks
nulli tõrke simuleerimiseks. `maxReplicas` See kontrollib konfiguratsiooni, mitte koormustesti ega garanteeritud hetkelist koopiate arvu.
Harjutus 3: testi kättesaamatu teenuse käsitlemist kohapeal

### Lähteolukord

**mõlemad ülaltoodud kohalikud Dockeri konteinerid töötavad.:** Eesmärk
**eristada taustateenuse tõrget puuduva toote veast.:** Peata ainult toote konteiner:
Edu kriteeriumid

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**peataoleku ajal tagastab lüüs 503 koos väärtusega:** ; pärast taaskäivitamist tagastab loend 200.
`"error":"Product service unavailable"`Vajaduse korral proovi pärast lühikest käivitusaega uuesti.
Levinud probleem
**lüüsi peatamine testib teistsugust tõrget:** HTTP-vastust ei tule (Kulud ja puudujäägid tootmiskasutuseks).

## Vaikimisi hoiavad minimaalsed koopiad arvutusressursse töös. Registriga ja seirega kaasnevad samuti

kulud. Kindlaksmääratud ja valideeritud kuukulu
pole: hinda piirkondlikku CPU $50/mälu,/koopiatunde, päringuid, registrit ja logide säilitamist
Azure'i hinnakalkulaatoris
[.](https://azure.microsoft.com/pricing/calculator/).
Kustuta õpperessursid viivitamata.

Tootmiskasutuseks on vaja autentimist/ja autoriseerimist, piiratud ulatusega hallatavaid identiteete,
püsivaid andmeid, sisendi/ja vastuste valideerimist, vaadeldavuse kontrollimist,
koormus-/ja tõrketeste, CI/ja CD-d, hoiatusi ning taasteprotseduure. Tellimuse
teenuse, järjekorra või andmebaasi lisamine on eraldi teostusülesanne, mitte lõpetatud
harjutus ega siin juba saadaval olev funktsioon.

## Tõrkeotsing ja koristamine

- **Tõmmist ei leita esimesel ettevalmistusel:** algseadistus peaks kasutama avalikku tõmmist;
  kontrolli peamise tõmmiseparameetri vaikeväärtusi ja juurutusmoodulite vastendusi.
- **503 toodete päringul:** kontrolli tootelogisid, tõmmise versiooni ja lisatud sisemist HTTPS-i URL-i.
- **Ootamatu 404 tee:** toote API on kirjutuskaitstud; kontrolli marsruuti, mitte olematut CRUD-käsitlejat.
- **Telemeetriat pole:** kontrolli käituskeskkonna ühendusstringe neid avaldamata ja
  arvesta andmete edastamise viivitusega. Kontrolli enne käivitamist, et ühendusstringi keskkonnamuutuja
  oleks olemas; kohalikus käituses on telemeetria tahtlikult keelatud.
  Hoia SDK käivitamine raamistikute importimisest eespool ja paigalda kinnitatud lukufail
  käsuga `npm ci`; OpenTelemetry API eri põlvkondade segamine võib Node'i provider'i vaikselt keelata.
  Ainult jälgede logimine ei tõesta Flaski päringute instrumentatsiooni toimimist.

Käivita selle näite kataloogist:

```bash
azd down
```

Vaata kustutamise kinnitusküsimused üle ja veendu, et spetsiaalne ressursirühm on eemaldatud.

[Eelmine: Flaski API](../../../../../examples/container-app/simple-flask-api) · [Järgmine: andmebaasirakendus](../../../../../examples/database-app) ·
[Tehisintellekti arendus](../../../docs/chapter-02-ai-development/README.md) ·
[Kursuse avaleht](../../../README.md) · [Teata probleemist](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->