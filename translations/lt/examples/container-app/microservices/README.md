# Dviejų paslaugų mikroservisai — Azure konteinerių programos

**Lygis:** Tarpinis · **Laikas:** 45–60 minučių įskaitant diegimą

Ši mokymosi pavyzdyje įgyvendintas **Node.js API vartų** ir **tik skaitymui skirtos Python
Produkto paslaugos**. Įtraukti šaltiniai, Dockerfailai, Bicep ir azd konfigūracija.
Tai nėra gamybai pritaikyta sistema.

## Ką sužinosite

- Diegti dvi paslaugas nepriklausomai.
- Naudoti vidinį backend FQDN per HTTPS.
- Patikrinti sėkmės, nerasto ir nepasiekiamos paslaugos atsakymus.
- Suprasti telemetriją ir nepriklausomus mastelio ribojimus.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Produkto kataloge yra penki fiksuoti produktai atmintyje. Nėra **POST,
PUT arba DELETE apdorojimo**, duomenų bazės, Service Bus, užsakymų/vartotojų/pranešimų paslaugos,
C# arba Go kodo. Tai ateities plėtros idėjos, neįtrauktos funkcijos.
Vartai neatlieka naudotojų autentifikacijos; vidinis įėjimas nėra programos autorizacijos pakaitalas.


## Prieš pradedant

Užbaikite [vieną Flask API](../../../../../examples/container-app/simple-flask-api) pirmiausia.
Įdiekite naujausią stabilią azd versiją (2026-12-10 patvirtinta versija: 1.40.1), Azure CLI,
ir Docker su veikiančiu demonu. Jums reikia Azure prenumeratos, išteklių
kūrimo ir vaidmenų priskyrimo teisių bei Container Apps regioninės kvotos.

```bash
azd version
az version
docker info
azd auth login
az login
```

Naudokite tą pačią prenumeratą abiejuose CLI įrankiuose. Žemiau pateikti komandų pavyzdžiai parašyti Bash.

## Diegimas ir patikrinimas

Iš saugyklos šaknies:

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

**Sėkmė:** health 200; list 200 su **penkiais** produktais; produktas 1 yra Laptopas
kainuojantis 999,99 su 50 vienetų atsargų; nežinomas produktas grąžina 404.
Aprašymai įtraukti atsakymuose; laiko žymos skiriasi.

Pradinė diegimo stadija naudoja viešai prieinamus hello-world atvaizdus 80 prievade, todėl nemėgina
traukti neegzistuojančių atvaizdų iš tuščios saugyklos. Paslaugai skirtos Bicep moduliai
ir parametrų failai pakeičiami sukurtomis paveikslėliais bei programos prievadais/probomis vykdymo metu
`azd deploy`. Pagrindiniai parametrai išlaiko paskelbtų paveikslėlių pavadinimus tolimesniam paruošimui.

Integracijai pagrindinės įvestys išlieka `environmentName`, `location`,
`apiGatewayImage`ir `productServiceImage`. Vaizdo reikšmės susiejamos su
`SERVICE_API_GATEWAY_IMAGE_NAME` ir `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Paslaugos parametrai naudoja `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, ir `PRODUCT_SERVICE_HOST` išvestimis. Registro galinis punktas
yra `AZURE_CONTAINER_REGISTRY_ENDPOINT`; viešasis patikros galinis punktas yra
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` yra vidinis HTTPS URL.
Nėra naujų naudotojo pateikiamų kredencialų ar parengimo parametrų.

## Paslaugos ir tinklas

| Paslauga | Atidengti galiniai taškai | Numatyti ištekliai |
|---|---|---|
| Vartai | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 kopijų |
| Produktas | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 kopijų |

Produkto įėjimas turi `external: false` ir `allowInsecure: false`. Bicep įpila
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` į vartus. HTTP būtų
peradresavimas; HTTPS atitinka sukonfigūruotą įėjimą. Trumpas DNS vardas turi atitikti
**tikrą Container App pavadinimą**, o ne loginį paslaugos raktą `product-service`.
Nereikia bandyti tiesiogiai kreiptis į vidinį URL iš savo nešiojamojo kompiuterio.

Šliuzas produktų užklausoms taiko penkių sekundžių skirtąjį laiką. Trūkstamų produktų ID
grąžinami kaip 404; transporto klaidos/kitos vidinės sistemos klaidos grąžina 503. Šliuzas
`/health` tikrina tik šliuzą, o ne vidinės sistemos pasiekiamumą.
Atsakymuose neatskleidžiami vidinės sistemos adresai ar išimčių informacija. Netaisyklingas JSON
grąžina 400, per didelis JSON turinys grąžina 413, o nežinomi maršrutai grąžina JSON 404.

## Failai ir konfigūracija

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

Mastelis, CPU/atmintis, prievadai ir probos nustatomi `infra/app/*.bicep`. Pakeiskite
šiuos failus ir paleiskite `azd up`, kad pritaikytumėte infrastruktūrą ir iš naujo paleistumėte. Šiame pavyzdyje nėra
`GATEWAY_MAX_REPLICAS` aplinkos kintamojo parametro.

Tiks kodui skirtų pakeitimų atveju:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node atvaizdas naudoja Node 26 LTS; Python atvaizdas naudoja Python 3.15, kuris atitinka
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` reikalavimą. Abu veikia kaip ne root naudotojai ir klausosi adresu
`0.0.0.0`. Ingress/patikros naudoja 8080 prievadą (šliuzo) ir 8000 (produkto), atitinkamai.
Privatiems atvaizdams atsisiųsti naudojamos atskiros valdomosios tapatybės, apribotos registro apimtimi `AcrPull`,
o ne registro administratoriaus slaptažodžiai. Registro administratoriaus paskyra išjungta.

Šaltinio kodo regresijos testams vietoje naudokite Python 3.15 ir Node.js 26.12.1 arba naujesnę 26.x versiją:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Tikimasi, kad sėkmingai praeis šeši produkto testai ir aštuoni Node testų rezultatai. Šliuzo testai
tikrina vietinę bandomąją serverio dalį, įskaitant skirtąjį laiką, atsijungimą, serverio klaidą 500,
404 klaidą, netinkamus ID, netaisyklingą JSON ir per didelę įvestį. Jiems nereikia „Azure“
kredencialų. Įjungtos telemetrijos regresiniai testai taip pat tikrina tikruosius SDK naujuose
procesuose ir vietoje fiksuoja sekimo intervalus, užuot siuntę juos į „Azure“.
Žr. [versijų ir HTTP testavimo vadovą](../README.md#versions-and-local-regression-checks)
kuriame nurodomi tikslūs stabilūs leidimai, oficialūs šaltiniai ir pasirenkami paketų veidrodžio kūrimo argumentai.

## Vietinis vystymas su Docker

Paleiskite iš šio pavyzdžio katalogo. Naudokite vartotojo apibrėžtą tinklą, **o ne `localhost`,
kad vienas konteineris galėtų pasiekti kitą**:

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

Laukiama: penki produktai. HTTP naudojamas tik šiam vietiniam Docker tinklui.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Stebėjimas

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` atidaro portalo rodinį; terminalo žurnalų srauto neteikia.
Node SDK turi būti paleistas **prieš įkeliant Express ir Axios**. Application
Insights 3.17.1 palaiko išbandytą Node.js 26.15.0 vykdymo aplinką (jo Node 26 variklio
diapazonas yra `^26.12.1`). npm overrides sąmoningai nustato jo eksportuotojo versiją į
`1.0.0-beta.47`, atitinkančią Azure Monitor 1.21.0 priklausomybės versiją, o OpenTelemetry API
versiją `1.9.1`, patenkančią į SDK 2.x peer priklausomybių diapazoną. Eksportuotojas `beta.48` įveda SDK 3.x
priklausomybes; leidus šiame grafike naudoti abi API kartas, kilo registravimo
klaidų ir buvo naudojamas neveikiantis sekimo teikėjas.
Išlaikykite šiuos suderinamumo apribojimus, kol SDK atnaujinimas sėkmingai praeis įjungtos telemetrijos regresijos testą.
HTTP instrumentavimo perrašymo taisyklė nustato `@opentelemetry/instrumentation-http` į
`0.222.0` siekiant ištaisyti [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Šis leidimas iš įeinančių užklausų sekimo segmentų pašalina žinomus jautrius užklausos parametrus, pavyzdžiui, pasirašytų URL
prisijungimo duomenis. Telemetrijos regresijos testas patikrina šį
pašalinimą, išsaugodamas nejautrius užklausos parametrus.

Node SDK renka šliuzo užklausas/priklausomybes. Python naudoja palaikomą
`microsoft-opentelemetry` distro, o ne nebepalaikomą OpenCensus. Prieš sukuriant Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
sukonfigūruoja automatinį Flask užklausų instrumentavimą, palaikomų priklausomybių
instrumentavimą ir programos žurnalus. Importuokite `Flask` **po** šio kvietimo:
instrumentorius pakeičia `flask.Flask`, todėl ankstesnis `from flask import Flask`
palieka neinstrumentuotą klasę, net jei žurnalų registravimas ir HTTP priklausomybės veikia.
Distro nuskaito
`APPLICATIONINSIGHTS_CONNECTION_STRING` iš aplinkos, įterptą kaip
„Container Apps“ paslaptį, kurią įterpė Bicep. Telemetrijos eksportuotojas nepaleidžiamas, kai šios reikšmės
nėra, todėl vietiniai testai veikia neprisijungus prie tinklo. Node ir Python instrumentavimas turėtų
perduoti standartinį sekimo kontekstą; Azure duomenų priėmimą ir tarpservisinę koreliaciją
dar reikia patikrinti diegiant.

Gaunami HTTP SERVER spanai turėtų užpildyti `requests`; siunčiami HTTP CLIENT
spanai užpildo `dependencies`. Python `logger.info` pranešimai užpildo `traces`,
ne `requests`, net jei jų tekste parašyta „Request“. Gateway `console.log`
pranešimai lieka stdout žurnalais; konsolės telemetrija neįjungta. Atranka ir
duomenų įtraukimo delsa reiškia, kad šiose lentelėse eilučių skaičius nebūtinai sutampa.
Jei nenustatytas `OTEL_SERVICE_NAME` vykdymo aplinkos kintamasis, sukuriamas atsarginis vaidmuo, pvz.,
`unknown_service:python3.15`; vien tai nereiškia, kad užklausų sekimas neveikia.
Šis vykdymo aplinkos kintamasis šiuo metu nėra įterpiamas per Bicep ar susiejamas iš azd env.

Application Insights žurnaluose sugeneruokite užklausas ir patikrinkite:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python programų žinutėms:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Leiskite įrašymo delsą ir atranką; nesitikėkite tikslaus užklausų skaičiaus ar
garantuoto delsos laiko. Nėra sukonfigūruotų pasirinktinių įspėjimų ar informacinių skydelių.

## Praktiniai užsiėmimai

### Užduotis 1: Keisti katalogą

**Pradinė pozicija:** `src/product-service/main.py`.
**Tikslas:** patikrinti nepriklausomą paslaugos diegimą.
Pakeiskite Laptop atsargas iš 50 į 49 fiksuotame `products` sąraše, paleiskite
`azd deploy product-service`, tada paprašykite `${GATEWAY_URL}/api/products/1`.

**Sėkmės kriterijai / sprendimas:** HTTP 200 su `"stock":49`. Atstatykite 50 ir perkraukite.
**Dažna problema:** redaguojamas gateway, o ne paslauga, kuriai priklauso katalogas.
Tai keičia šaltinio duomenis, ne nuolatinę inventoriaus duomenų bazę.

### Užduotis 2: Patvirtinti kopijos konfigūraciją

**Pradinė pozicija:** `infra/app/product-service.bicep`.
**Tikslas:** stebėti infrastruktūros pasikeitimą be spėjimo apie automatinį mastelį.
Pakeiskite `minReplicas: 1` į `minReplicas: 2`, paleiskite `azd up`, tada:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Sėkmės kriterijai:** sukonfigūruotas minimumas yra 2, maksimumas lieka 10.
Atstatykite minimumą 1 ir paleiskite `azd up`.
**Dažna problema:** vien `azd deploy` nepakeičia nesusijusios bendros
infrastruktūros. Nesukurkite `maxReplicas` lygų nuliui kaip gedimo simuliacijos.
Tai patvirtina konfigūraciją, ne apkrovos testą ar garantuotą momentinį kopijų skaičių.

### Užduotis 3: Išbandyti nėra-paslaugos valdymą lokaliai

**Pradinė pozicija:** abu aukščiau esantys vietiniai Docker konteineriai veikia.
**Tikslas:** atskirti backend gedimą nuo trūkstamo produkto.
Sustabdykite tik produkto konteinerį:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Sėkmės kriterijai:** sustabdžius gateway grąžina 503 su
`"error":"Product service unavailable"`; po perkrovimo sąrašas grąžina 200.
Pakartokite po trumpo paleidimo delsos, jei reikia.
**Dažna problema:** gateway sustabdymas tikrina kitą klaidą (nėra HTTP atsako).

## Išlaidos ir gamybos spragos

Numatyti minimalūs replikų skaičiai palaiko veikiančią skaičiavimo dalį. Registras ir stebėjimas taip pat sukelia
išlaidas. Nėra patvirtintos fiksuotos 50 $/mėn sumos: įvertinkite regioninį CPU/atmintį,
replikų valandas, užklausas, registrą ir žurnalų saugojimą
[Azure kainų skaičiuoklėje](https://azure.microsoft.com/pricing/calculator/).
Išmoktas resursus ištrinkite operatyviai.

Gamybinis darbas apima autentifikavimą/autorizavimą, ribotos apimties valdomas tapatybes,
nuolatinius duomenis, įvesties/atsakymų tikrinimą, stebimumo patikrą,
apkrovos/gedimų testavimą, CI/CD, įspėjimus ir atkūrimo procedūras. Užsakymo pridėjimas
paslaugos, eilės ar duomenų bazės yra atskira įgyvendinimo užduotis, o ne užbaigtas
pratimas ar čia jau prieinama funkcija.

## Gedimų šalinimas ir valymas

- **Atvaizdas nerastas per pirmąjį parengimą:** paleidimo procesas turėtų naudoti viešąjį atvaizdą;
  patikrinkite pagrindinio atvaizdo parametro numatytąsias reikšmes ir diegimo modulių susiejimus.
- **503 produktai:** patikrinkite produktų žurnalus, atvaizdo versiją ir įterptą vidinį HTTPS URL.
- **404 netikėtas kelias:** produktų API yra tik skaitoma; patikrinkite maršrutą, o ne neegzistuojančią CRUD apdorojimo funkciją.
- **Nėra telemetrijos:** patikrinkite vykdymo aplinkos ryšio eilutes jų neatskleisdami ir
  palaukite, kol duomenys bus priimti. Patvirtinkite, kad ryšio eilutės aplinkos kintamasis yra
  nustatytas prieš paleidimą; vietiniuose paleidimuose telemetrija sąmoningai išjungta.
  SDK paleidimą atlikite prieš importuodami karkasą ir įdiekite užfiksuotas priklausomybes iš lockfile failo
  su `npm ci`; skirtingos OpenTelemetry API kartos gali nepastebimai išjungti
  Node teikėją. Vien žurnalų pėdsakai neįrodo, kad Flask užklausų instrumentavimas veikia.

Iš šio pavyzdinio katalogo:

```bash
azd down
```

Peržiūrėkite ištrynimo raginimus ir įsitikinkite, kad skirtas resursų grupė pašalinta.

[Ankstesnis: Flask API](../../../../../examples/container-app/simple-flask-api) · [Tolimesnis: Duomenų bazės programa](../../../../../examples/database-app) ·
[AI vystymas](../../../docs/chapter-02-ai-development/README.md) ·
[Kurso pradžia](../../../README.md) · [Pranešti apie problemą](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->