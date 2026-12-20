# Dalawang-Serbisyo na Microservices — Azure Container Apps

**Antas:** Intermediate · **Oras:** 45–60 minuto kabilang ang setup

Ang learning sample na ito ay nagpapatupad ng **Node.js API Gateway** at isang **read-only na Python
Product Service**. Kasama ang source, Dockerfiles, Bicep, at azd configuration.
Hindi ito isang production-hardened na sistema.

## Ano ang matututuhan mo

- Mag-deploy ng dalawang serbisyo nang independente.
- Gumamit ng internal backend FQDN sa HTTPS.
- Patunayan ang success, not-found, at unavailable-service na mga tugon.
- Unawain ang telemetry at mga hangganan ng independent scaling.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Ang katalogo ng produkto ay naglalaman ng limang fixed na produkto sa memorya. Walang **POST,
PUT, o DELETE handlers**, database, Service Bus, order/user/notification service,
C#, o Go code. Ang mga iyon ay mga ideya para sa hinaharap na development, hindi kabilang sa mga feature.
Hindi ina-authenticate ng gateway ang mga user; ang internal ingress ay hindi kapalit ng
aplikasyon ng authorization.

## Mga Kinakailangan

Kumpletuhin ang [iisang Flask API](../../../../../examples/container-app/simple-flask-api) muna.
I-install ang kasalukuyang stable na azd (release na napatunayan noong 2026-12-10: 1.40.1), Azure CLI,
at Docker na tumatakbo ang daemon. Kailangan mo ng Azure subscription, mga pahintulot sa paggawa ng resource
at pagtatalaga ng role, at regional quota para sa Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Gamitin ang parehong subscription sa dalawang CLI tools. Ang mga command sa ibaba ay gamit ang Bash.

## I-deploy at i-verify

Mula sa root ng repository:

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

**Tagumpay:** health 200; list 200 na may **limang** produkto; ang produkto 1 ay isang Laptop
na may presyo na 999.99 at stock na 50; ang hindi kilalang produkto ay bumabalik ng 404.
Kasama ang mga deskripsyon sa mga tugon; nag-iiba ang mga timestamp.

Ang paunang provision ay gumagamit ng public hello-world images sa port 80 kaya hindi nito sinusubukang
i-pull ang mga non-existent na imahe mula sa walang laman na registry. Ang Bicep modules na specific sa serbisyo
at mga parameter files ay pumapalit sa kanila gamit ang mga built images at app ports/probes habang
`azd deploy`. Pinananatili ng pangunahing mga parameter ang mga pangalan ng published image para sa susunod na provisioning.

Para sa integrasyon, nananatili ang mga pangunahing input `environmentName`, `location`,
`apiGatewayImage`, at `productServiceImage`. Nakatali ang mga value ng image sa
`SERVICE_API_GATEWAY_IMAGE_NAME` at `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Ginagamit ng mga parameter ng serbisyo ang `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, at `PRODUCT_SERVICE_HOST` mga output. Ang endpoint ng registry
ay `AZURE_CONTAINER_REGISTRY_ENDPOINT`; ang pampublikong endpoint ng verification ay
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ay isang panloob na HTTPS URL.
Walang bagong kredensyal na ibinigay ng user o parameter para sa provisioning.

## Mga Serbisyo at Networking

| Serbisyo | Mga exposed na endpoint | Default na resources |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replicas |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replicas |

Ang ingress ng Product ay may `external: false` at `allowInsecure: false`. Ini-inject ng Bicep
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` sa gateway. Ang HTTP ay
redirect; Ang HTTPS ay tumutugma sa naka-configure na ingress. Ang isang maikling DNS name ay dapat tumugma sa
**aktwal na Pangalan ng Container App**, hindi ang lohikal na susi ng serbisyo `product-service`.
Huwag subukan na tawagan nang direkta ang internal na URL mula sa iyong laptop.

Ang gateway ay may limang segundong timeout para sa mga tawag sa produkto. Ang mga nawawalang product ID
ay ipinapasa bilang 404; ang mga pagkabigo sa transportasyon/at iba pang pagkabigo sa backend ay nagbabalik ng 503. Ang Gateway
`/health` tinitingnan lamang ang gateway, hindi ang availability ng backend.
Hindi inilalantad ng mga response ang mga address ng backend o mga detalye ng exception. Ang malformed JSON
ay nagbabalik ng 400, ang sobrang laking JSON body ay nagbabalik ng 413, at ang mga hindi kilalang ruta ay nagbabalik ng JSON 404.

## Mga File at konfigurasyon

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

Ang Scaling, CPU/memory, ports, at probes ay nakatakda sa `infra/app/*.bicep`. Baguhin ang mga
file na iyon at patakbuhin ang `azd up` upang i-apply ang infrastructure at i-redeploy. Walang
`GATEWAY_MAX_REPLICAS` environment-variable parameter sa sample na ito.

Para sa mga pagbabago na code lang:

```bash
azd deploy product-service
azd deploy api-gateway
```

Ginagamit ng Node image ang Node 26 LTS; ginagamit ng Python image ang Python 3.15, na pumapasa sa pamantayan ng
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` na kinakailangan. Parehong tumatakbo bilang mga user na hindi root at naka-bind sa
`0.0.0.0`. Ang mga Ingress/probe ay gumagamit ng port 8080 (gateway) at 8000 (product), ayon sa pagkakasunod.
Gumagamit ang mga pribadong pagkuha ng image ng magkakahiwalay na managed identity na may saklaw na registry `AcrPull`,
hindi mga password ng admin ng registry. Naka-disable ang admin account ng registry.

Para sa mga source regression test, gumamit ng Python 3.15 at Node.js 26.12.1 o mas bagong bersyon ng 26.x nang lokal:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Inaasahan: pumasa ang anim na pagsubok ng produkto at walong resulta ng Node test. Sinusubok ng mga Gateway test
ang isang lokal na test backend, kabilang ang timeout, pagkakadiskonekta, backend 500,
404, mga di-wastong ID, malformed na JSON, at sobrang laking input. Hindi kailangan ng mga ito ng mga kredensyal sa Azure.
Sinusubok din ng mga regression test sa naka-enable na telemetry ang mga tunay na SDK sa mga bagong proseso, at lokal na kinukuha ang mga span
sa halip na ipadala ang mga ito sa Azure.
Tingnan ang [gabay sa bersyon at pagsubok sa HTTP](../README.md#versions-and-local-regression-checks)
para sa mga eksaktong stable release, opisyal na source, at mga opsyonal na argumento sa pagbuo gamit ang package mirror.

## Lokal na pag-develop gamit ang Docker

Patakbuhin mula sa direktoryong ito ng halimbawa. Gumamit ng user-defined na network, **hindi ang `localhost`
mula sa isang container upang maabot ang isa pa**:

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

Inaasahan: limang produkto. HTTP ay ginagamit lamang para sa lokal na Docker network na ito.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Pagmomonitor

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` nagbubukas ng portal view; hindi ito nag-i-stream ng mga terminal log.
Dapat magsimula ang Node SDK **bago ma-load ang Express at Axios**. Application
Insights 3.17.1 ay sumusuporta sa nasubok na runtime na Node.js 26.15.0 (ang engine nito para sa Node 26
range ay `^26.12.1`). Sadyang pinananatili ng mga npm override ang exporter nito sa
`1.0.0-beta.47`, na tumutugma sa dependency ng Azure Monitor 1.21.0, at ang OpenTelemetry API
sa `1.9.1`, na pasok sa peer range ng SDK 2.x. Nagpapasok ang Exporter `beta.48` ng mga dependency ng SDK 3.x
; nagdulot ng mga error sa pagpaparehistro ang pagpapahintulot sa dalawang henerasyon ng API sa graph na ito
at isang no-op tracer provider. Panatilihin ang mga limitasyon sa compatibility na ito hanggang
makapasa ang isang update ng SDK sa regression test para sa pinaganang telemetry.
Itinatakda ng override ng HTTP instrumentation ang `@opentelemetry/instrumentation-http` sa
`0.222.0` upang ayusin ang [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Inaalis ng release na ito sa mga span ng papasok na request ang mga kilalang sensitibong parameter ng query, gaya ng mga kredensyal sa nilagdaang URL
. Sinusuri ng regression test ng telemetry ang pag-aalis na ito
habang pinananatili ang mga hindi sensitibong parameter ng query.

Ang Node SDK ay nangongolekta ng mga request sa gateway/mga dependency. Ginagamit ng Python ang sinusuportahang
`microsoft-opentelemetry` distro, hindi ang hindi na ginagamit na OpenCensus. Bago malikha ang Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
nagko-configure ng awtomatikong instrumentation ng mga Flask request, at instrumentation ng mga sinusuportahang dependency
instrumentation, at mga application log. I-import `Flask` **pagkatapos** ng tawag na iyon: ang
pinapalitan ng instrumentor ang `flask.Flask`, kaya ang mas naunang `from flask import Flask`
ay nagpapanatili ng isang hindi nai-instrument na klase kahit gumagana ang logging at mga HTTP dependency.
Binabasa ng distro
`APPLICATIONINSIGHTS_CONNECTION_STRING` mula sa environment, na ini-inject bilang isang
Container Apps secret ng Bicep. Walang telemetry exporter na sinisimulan kapag ang value na iyon
ay wala, kaya gumagana offline ang mga lokal na test. Dapat ipasa ng instrumentation ng Node at Python ang
karaniwang konteksto ng trace; ang Azure ingestion at cross-service correlation
ay kailangan pa ring beripikahin sa deployment.

Dapat mapunan ng mga papasok na HTTP SERVER span ang `requests`; ang mga palabas na HTTP CLIENT
span ay pumupuno sa `dependencies`. Ang Python `logger.info` mga mensahe ay pumupuno sa `traces`,
hindi `requests`, kahit na sinasabi ng teksto ng mga ito na “Request”. Ang Gateway `console.log`
nananatiling stdout log ang mga mensahe; hindi pinagana ang telemetry ng console. Ang sampling at
pagkaantala sa ingestion ay nangangahulugang hindi kinakailangang magkapareho ang bilang ng mga row sa mga talahang ito.
Ang runtime na walang nakatakdang halaga `OTEL_SERVICE_NAME` ay nagbubunga ng fallback na role gaya ng
`unknown_service:python3.15`; hindi ito nangangahulugang sira ang pagsubaybay sa mga request.
Hindi kasalukuyang ini-inject ng Bicep o mina-map mula sa azd env ang runtime variable na iyon.

Sa Application Insights Logs, gumawa ng mga requests at siyasatin:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Para sa mga mensahe ng Python application:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Pahintulutan ang delay sa ingesting at sampling; huwag asahan ang eksaktong bilang ng request o isang
garantisadong latency. Walang mga custom na alerto o dashboard na naka-configure.

## Mga Praktikal na Ehersisyo

### Ehersisyo 1: Baguhin ang katalogo

**Panimulang punto:** `src/product-service/main.py`.
**Layunin:** patunayan ang independiyenteng deployment ng serbisyo.
Palitan ang stock ng Laptop mula 50 papuntang 49 sa naka-fix na listahan ng `products`, patakbuhin ang
`azd deploy product-service`, tapos mag-request ng `${GATEWAY_URL}/api/products/1`.

**Pamantayan ng tagumpay / solusyon:** HTTP 200 na may `"stock":49`. Ibalik sa 50 at i-redeploy.
**Karaniwang isyu:** pagbabago sa gateway imbis sa serbisyong nagmamay-ari ng katalogo.
Binabago nito ang pinanggalingang data, hindi isang persistent na inventory database.

### Ehersisyo 2: Suriin ang replica configuration

**Panimulang punto:** `infra/app/product-service.bicep`.
**Layunin:** obserbahan ang pagbabago sa infrastructure nang hindi hinuhulaang autoscaling.
Palitan ang `minReplicas: 1` sa `minReplicas: 2`, patakbuhin ang `azd up`, tapos:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Pamantayan ng tagumpay:** naka-configure ang minimum na 2 at ang maximum ay nananatiling 10.
Ibalik ang minimum sa 1 at patakbuhin ang `azd up`.
**Karaniwang isyu:** `azd deploy` lang ay hindi nag-aapply ng mga pagbabago sa mga hindi kaugnay na shared
infrastructure. Huwag itakda ang `maxReplicas` sa zero bilang simulation ng pagkabigo.
Ipinapakita nito ang configuration, hindi isang load-test o garantisadong agarang bilang ng replica.

### Ehersisyo 3: Subukan ang paghawak sa unavailable-service nang lokal

**Panimulang punto:** pareho ang tumatakbong lokal na Docker containers sa itaas.
**Layunin:** pag-iba sa pagkabigo ng backend mula sa nawawalang produkto.
Patigilin lamang ang product container:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Pamantayan ng tagumpay:** habang nakahinto, ang gateway ay nagbabalik ng 503 na may
`"error":"Product service unavailable"`; pagkatapos ng restart, ang listahan ay nagbabalik ng 200.
Subukang muli pagkatapos ng maikling startup delay kung kinakailangan.
**Karaniwang isyu:** ang pagtigil sa gateway ay sumusubok ng ibang pagkabigo (walang HTTP response).

## Mga gastos at kakulangan sa produksyon

Ang default na minimum replicas ay nagpapatakbo ng compute. Ang registry at monitoring ay nagdudulot din ng
singil. Walang pinagbatayan na fixed $50/buwan sa kabuuan: tantyahin ang rehiyonal na CPU/memory,
replica hours, requests, registry, at log retention sa
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).
Agad na burahin ang mga learning resources.

Kasama sa gawaing pangproduksyon ang pagpapatotoo/awtorisasyon, mga pinamamahalaang pagkakakilanlang may saklaw,
patuloy na datos, pagpapatunay ng input/at tugon, beripikasyon ng observability,
pagsusuri sa pagkarga/at pagkabigo, CI/CD, mga alerto, at mga pamamaraan sa pagbawi. Ang pagdaragdag ng isang order
na serbisyo, pila, o database ay hiwalay na gawaing pang implementasyon, hindi isang nakumpletong
pagsasanay o tampok na magagamit na rito.

## Pag-troubleshoot at paglilinis

- **Hindi nakita ang image noong unang provisioning:** dapat gumamit ng pampublikong image ang bootstrap;
  i-verify ang mga default ng pangunahing parameter ng image at ang mga mapping ng deployment module.
- **503 na mga produkto:** suriin ang mga log ng produkto, rebisyon ng image, at ini-inject na panloob na HTTPS URL.
- **404 na hindi inaasahang path:** read-only ang product API; i-verify ang route, hindi ang CRUD handler na wala naman.
- **Walang telemetry:** siyasatin ang mga runtime connection string nang hindi inilalantad ang mga ito at
  maglaan ng panahon para sa ingestion delay. Kumpirmahing naroroon ang environment variable ng connection string
  bago magsimula; sadyang hindi pinagana ang telemetry sa mga lokal na run.
  Panatilihin ang pagsisimula ng SDK bago ang mga framework import at i-install ang naka-commit na lockfile
  gamit ang `npm ci`; maaaring tahimik na hindi paganahin ng magkakahalong henerasyon ng OpenTelemetry API ang
  Node provider. Hindi patunay ng instrumentation ng mga Flask request ang mga trace log lamang.

Mula sa direktoryong ito ng sample:

```bash
azd down
```

Suriin ang mga prompt ng pagtanggal at tiyaking tinanggal ang dedikadong resource group.

[Nakaraan: Flask API](../../../../../examples/container-app/simple-flask-api) · [Susunod: Database app](../../../../../examples/database-app) ·
[AI development](../../../docs/chapter-02-ai-development/README.md) ·
[Home ng Kurso](../../../README.md) · [Iulat ang isang isyu](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->