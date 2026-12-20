# Microservices ya Huduma Mbili — Azure Container Apps

**Kiwango:** Kati · **Muda:** dakika 45–60 ikiwa ni pamoja na usanidi

Mfano huu wa kujifunza unatekeleza **Nzira ya API ya Node.js** na **Huduma ya Bidhaa ya Python ya kusoma tu**.
Chanzo, Dockerfiles, Bicep, na usanidi wa azd vimejumuishwa.
Sio mfumo uliobebwa kwa ajili ya utengenezaji.

## Utajifunza nini

- Tengeneza huduma mbili kwa kujitegemea.
- Tumia FQDN ya nyuma ya ndani kupitia HTTPS.
- Thibitisha mafanikio, majibu ya si-kujulikana, na huduma isiyopatikana.
- Elewa telemetry na mipaka ya upanuzi huru.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalogi ya bidhaa ina bidhaa tano zilizowekwa katika kumbukumbu. Hakuna **wasimamizi wa POST,
PUT, au DELETE**, hifadhidata, Service Bus, huduma ya oda/m Mtumiaji/taarifa,
C#, au msimbo wa Go. Hizo ni mawazo ya maendeleo ya baadaye, si vipengele vilivyojumuishwa.
Lango halithibitishi watumiaji; ingizo la ndani si badala ya
idhini ya programu.

## Masharti ya awali

Kamilisha [API moja ya Flask](../../../../../examples/container-app/simple-flask-api) kwanza.
Sakinisha toleo thabiti la sasa la azd (toleo lililothibitishwa tarehe 2026-12-10: 1.40.1), Azure CLI,
na Docker ikiwa daemon inaendelea kufanya kazi. Unahitaji usajili wa Azure, ruhusa za kuunda rasilimali
na kukabidhi majukumu, pamoja na mgao wa kikanda wa Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Tumia usajili ule ule katika zana zote mbili za CLI. Amri zilizo hapa chini zinatumia Bash.

## Sambaza na hakikisha

Kutoka kwenye mzizi wa hazina:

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

**Mafanikio:** afya 200; orodha 200 na bidhaa **tano**; bidhaa 1 ni Kompyuta Mpya
yenye bei 999.99 na hisa 50; bidhaa isiyojulikana hurudisha 404.
Maelezo yamejumuishwa katika majibu; alama za wakati hutofautiana.

Usambazaji wa awali hutumia picha za hello-world za umma kwenye bandari 80 ili isijaribu
kuvuta picha zisizoipo kutoka rejista tupu. Moduli za Bicep maalum za huduma
na faili za vigezo zinazibadilisha na picha zilizojengwa na bandari/probes za programu wakati wa
`azd deploy`. Vigezo vikuu huhifadhi majina ya picha zilizochapishwa kwa usambazaji wa baadaye.

Kwa ajili ya muunganisho, ingizo kuu bado ni `environmentName`, `location`,
`apiGatewayImage`, na `productServiceImage`. Thamani za picha hufungamana na
`SERVICE_API_GATEWAY_IMAGE_NAME` na `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Vigezo vya huduma hutumia `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, na `PRODUCT_SERVICE_HOST` matokeo. Mwisho wa usajili
ni `AZURE_CONTAINER_REGISTRY_ENDPOINT`; mwisho wa uthibitishaji wa umma ni
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ni URL ya ndani ya HTTPS.
Hakuna vitambulisho vipya vinavyotolewa na mtumiaji wala vigezo vya utoaji.

## Huduma na mtandao

| Huduma | Mifumo iliyo wazi | Rasilimali za kawaida |
|---|---|---|
| Gateway | PATA `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, nakala 2–20 |
| Product | PATA `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, nakala 1–10 |

Ingizo la bidhaa lina `external: false` na `allowInsecure: false`. Bicep huchoma
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` kwenye gateway. HTTP angalizika;
HTTPS inalingana na ingizo iliyowekwa. Jina fupi la DNS lazima lilingane na
**jina halisi la Maombi ya Kontena**, si muhimu wa huduma wa mantiki `product-service`.
Usijaribu kuita URL ya ndani moja kwa moja kutoka kwenye kompyuta yako mpakato.

Lango lina muda wa kuisha wa sekunde tano kwa maombi ya bidhaa. Vitambulisho vya bidhaa visivyopatikana
hurudishwa kama 404; hitilafu za usafirishaji/hitilafu nyingine za mfumo wa nyuma hurudisha 503. Lango
`/health` hukagua lango pekee, si upatikanaji wa mfumo wa nyuma.
Majibu hayaonyeshi anwani za mifumo ya nyuma au maelezo ya vighairi. JSON yenye muundo usio sahihi
hurudisha 400, mwili wa JSON ulio mkubwa kupita kiasi hurudisha 413, na njia zisizojulikana hurudisha JSON 404.

## Faili na usanidi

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

Kupanua, CPU/kumbukumbu, bandari, na probes huwekwa katika `infra/app/*.bicep`. Badilisha
faili hizo kisha tumia `azd up` ili kutekeleza miundombinu na kusambazaje tena. Hakuna
vigezo vya mazingira vya `GATEWAY_MAX_REPLICAS` katika sampuli hii.

Kwa mabadiliko ya msimbo pekee:

```bash
azd deploy product-service
azd deploy api-gateway
```

Picha ya Node hutumia Node 26 LTS; picha ya Python hutumia Python 3.15, ambayo inakidhi
mahitaji ya Microsoft OpenTelemetry 1.6.0 `Python >=3.10` yanayohitajika.
`0.0.0.0`. Ingress/uchunguzi hutumia porti 8080 (lango kuu) na 8000 (bidhaa), mtawalia.
Upakuaji wa picha za faragha hutumia vitambulisho tofauti vinavyodhibitiwa vyenye ruhusa zinazohusu sajili `AcrPull`,
si nywila za msimamizi wa sajili. Akaunti ya msimamizi wa sajili imezimwa.

Kwa majaribio ya urejeshaji wa chanzo, tumia Python 3.15 na Node.js 26.12.1 au toleo jipya zaidi la 26.x kwenye mashine yako ya karibu:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Inatarajiwa: majaribio sita ya bidhaa na matokeo manane ya majaribio ya Node yapite. Majaribio ya Gateway
hukagua backend ya majaribio ya ndani, ikijumuisha muda kuisha, kukatika kwa muunganisho, backend 500,
404, vitambulisho batili, JSON iliyoumbizwa vibaya, na ingizo kubwa kupita kiasi. Hayahitaji vitambulisho vya Azure.
Majaribio ya kurudi nyuma ya telemetry iliyowashwa pia hukagua SDK halisi katika
michakato mipya, yakirekodi spans ndani badala ya kuzituma kwa Azure.
Tazama [mwongozo wa majaribio ya toleo na HTTP](../README.md#versions-and-local-regression-checks)
kwa matoleo thabiti kamili, vyanzo rasmi, na hoja za hiari za ujenzi wa kioo cha vifurushi.

## Maendeleo ya ndani na Docker

Endesha kutoka kwenye saraka hii ya mfano. Tumia mtandao uliobuniwa na mtumiaji, **si `localhost`
kutoka kontena moja kufikia nyingine**:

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

Inatarajiwa: bidhaa tano. HTTP hutumiwa tu kwa mtandao huu wa ndani wa Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Ufuatiliaji

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` hufungua mwonekano wa portal; haitiririshi kumbukumbu za terminal.
Node SDK lazima ianze **kabla Express na Axios hazijapakiwa**. Application
Insights 3.17.1 inasaidia mazingira ya utekelezaji ya Node.js 26.15.0 yaliyofanyiwa majaribio (injini yake ya Node 26
ni `^26.12.1`). npm overrides huhakikisha kwa makusudi kwamba exporter yake inatumia
`1.0.0-beta.47`, ikilingana na utegemezi wa Azure Monitor 1.21.0, na API ya OpenTelemetry
katika `1.9.1`, ndani ya kiwango cha peer cha SDK 2.x. Exporter `beta.48` huleta utegemezi wa SDK 3.x
; kuruhusu vizazi vyote viwili vya API katika grafu hii kulisababisha hitilafu za usajili
na mtoa huduma wa tracer asiotenda chochote. Dumisha vizuizi hivi vya uoanifu hadi
sasisho la SDK lipitishe jaribio la urekebishaji wa telemetry iliyowezeshwa.
Ubatilishaji wa instrumentation ya HTTP hupachika `@opentelemetry/instrumentation-http` kwenye
`0.222.0` ili kurekebisha [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Toleo hili huficha vigezo nyeti vya hoja za URL vinavyojulikana, kama vile vitambulisho
vya URL zilizotiwa saini, kutoka kwenye spans za maombi yanayoingia. Jaribio la kurudi nyuma la telemetry hukagua ufichaji huu
huku likihifadhi vigezo vya hoja za URL visivyo nyeti.

SDK ya Node hukusanya maombi ya lango/na vitegemezi. Python hutumia distro
`microsoft-opentelemetry` inayoungwa mkono, si OpenCensus iliyositishwa. Kabla Flask haijaundwa,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
husanidi uwekaji ala otomatiki wa maombi ya Flask, uwekaji ala wa vitegemezi vinavyoungwa mkono
na uwekaji ala wa programu, pamoja na kumbukumbu za programu. Ingiza `Flask` **baada** ya mwito huo: kifaa cha
uwekaji ala hubadilisha `flask.Flask`, kwa hiyo uingizaji wa mapema wa `from flask import Flask`
hubakiza darasa lisilowekewa ala hata kama kumbukumbu na vitegemezi vya HTTP vinafanya kazi.
Distro husoma
`APPLICATIONINSIGHTS_CONNECTION_STRING` kutoka kwenye mazingira, ikiingizwa kama
siri ya Container Apps kupitia Bicep. Hakuna kisafirishaji cha telemetry kinachoanzishwa thamani hiyo
ikiwa haipo, kwa hiyo majaribio ya ndani hufanya kazi bila muunganisho wa mtandao. Uwekaji ala wa Node na Python unapaswa
kueneza muktadha wa kawaida wa ufuatiliaji; upokeaji wa data katika Azure na uhusishaji kati ya huduma mbalimbali
bado vinahitaji kuthibitishwa wakati wa kusambaza.

Vipindi vya SERVER vya HTTP vinavyoingia vinapaswa kujaza `requests`; vinavyotoka vya HTTP CLIENT
vipindi hujaza `dependencies`. Python `logger.info` ujumbe hujaza `traces`,
si `requests`, hata kama maandishi yake yanasema “Request”. Gateway `console.log`
ujumbe hubaki kuwa kumbukumbu za stdout; telemetry ya console haijawashwa. Sampuli na
ucheleweshaji wa uingizaji humaanisha kuwa majedwali haya si lazima yawe na idadi sawa ya safu.
Kigezo cha runtime kisichowekwa `OTEL_SERVICE_NAME` hutoa jukumu mbadala kama vile
`unknown_service:python3.15`; hili pekee halimaanishi kuwa ufuatiliaji wa maombi umeharibika.
Kigezo hicho cha runtime hakijaingizwa na Bicep kwa sasa wala kuunganishwa kutoka azd env.

Katika Application Insights Logs, tengeneza maombi na kagua:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Kwa ujumbe wa programu ya Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Ruhusu ucheleweshaji wa ulaji na sampuli; usitarajie idadi halisi ya ombi au
ucheleweshaji uliodhibitiwa. Hakuna onyo au dashibodi maalum zilizowekwa.

## Mazoezi ya vitendo

### Zozi 1: Badilisha katalogi

**Mwanzo:** `src/product-service/main.py`.
**Lengo:** hakikisha usambazaji wa huduma huru.
Badilisha hisa za Kompyuta Mpya kutoka 50 hadi 49 katika orodha ya thabiti ya `products`, endesha
`azd deploy product-service`, kisha omba `${GATEWAY_URL}/api/products/1`.

**Vigezo vya mafanikio / suluhisho:** HTTP 200 na `"stock":49`. Rudisha 50 na sambaza tena.
**Tatizo la kawaida:** kuhariri gateway badala ya huduma inayomiliki katalogi.
Hii hubadilisha data ya chanzo, si hifadhidata ya hesabu ya kudumu.

### Zozi 2: Hakiki usanidi wa nakala

**Mwanzo:** `infra/app/product-service.bicep`.
**Lengo:** tazama mabadiliko ya miundombinu bila kukisia ujazo kiotomatiki.
Badilisha `minReplicas: 1` kuwa `minReplicas: 2`, endesha `azd up`, kisha:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Vigezo vya mafanikio:** kiwango cha chini kilichosanidiwa ni 2 na kiwango cha juu kinaendelea kuwa 10.
Rejesha chini kuwa 1 na endesha `azd up`.
**Tatizo la kawaida:** `azd deploy` pekee haiwabadili mabadiliko kwenye miundombinu ya pamoja isiyohusiana.
Usitengeneze `maxReplicas` kuwa zero kama kuiga kushindwa.
Hii inathibitisha usanidi, si jaribio la mzigo au idadi ya nakala iliyohakikishwa mara moja.

### Zozi 3: Jaribu kushughulikia huduma isiyopatikana kwa ndani

**Mwanzo:** kontena zote mbili za ndani za Docker hapo juu zinaendesha.
**Lengo:** tofautisha kushindwa kwa backend na bidhaa isiyopo.
Zima kontena ya bidhaa pekee:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Vigezo vya mafanikio:** wakati imezimwa, gateway hurudisha 503 na
`"error":"Product service unavailable"`; baada ya kuanzisha tena, orodha hurudisha 200.
Jaribu tena baada ya kuchelewa kidogo kuanza ikiwa ni lazima.
**Tatizo la kawaida:** kuzima gateway huharibu aina tofauti ya kushindwa (hakuna majibu ya HTTP).

## Gharama na mapengo ya uzalishaji

Nakala za chini za kawaida zinaendesha kompyuta. Rejista na ufuatiliaji pia husababisha
malipo. Hakuna jumla ya $50/thamani iliyothibitishwa: makadirio ya CPU/kumbukumbu ya mkoa,
saa za nakala, maombi, rejista, na kuhifadhi kumbukumbu katika
[kalkuleta ya bei ya Azure](https://azure.microsoft.com/pricing/calculator/).
Futa rasilimali za kujifunza mara moja.

Kazi ya uzalishaji inajumuisha uthibitishaji/uidhinishaji, utambulisho unaosimamiwa wenye upeo,
data endelevu, ingizo/uthibitishaji wa majibu, uhakiki wa ufuatiliaji,
mzigo/majaribio ya kushindwa, CI/CD, arifa, na taratibu za urejeshaji. Kuongeza huduma ya agizo
au foleni au hifadhidata ni kazi tofauti ya utekelezaji, si kitu kilichokamilika kama
zoezi au kipengele ambacho tayari kinapatikana hapa.

## Kutatua matatizo na usafi

- **Picha haikupatikana wakati wa utoaji wa kwanza:** bootstrap inapaswa kutumia image ya umma;
  thibitisha chaguo-msingi za kigezo kikuu cha image na ulinganifu wa moduli za deployment.
- **Bidhaa za 503:** kagua kumbukumbu za bidhaa, toleo la image, na URL ya ndani ya HTTPS iliyoingizwa.
- **Njia isiyotarajiwa ya 404:** API ya bidhaa ni ya kusoma tu; thibitisha route, si handler ya CRUD isiyokuwepo.
- **Hakuna telemetry:** kagua connection strings za runtime bila kuzifichua na
  ruhusu ucheleweshaji wa ingestion. Thibitisha kuwa kigezo cha mazingira cha connection string
  kipo kabla ya startup; uendeshaji wa ndani huacha telemetry ikiwa imezimwa kimakusudi.
  Dumisha uanzishaji wa SDK kabla ya imports za framework na usakinishe lockfile iliyowekwa kwenye commit
  kwa `npm ci`; vizazi vilivyochanganywa vya API ya OpenTelemetry vinaweza kuzima kimyakimya
  provider ya Node. Kuweka kumbukumbu za traces pekee hakuthibitishi instrumentation ya maombi ya Flask.

Kutoka kwenye saraka hii ya sampuli:

```bash
azd down
```

Kagua maelekezo ya kufuta na uhakikishe kikundi cha rasilimali kilichotengwa kimeondolewa.

[Kabla: API ya Flask](../../../../../examples/container-app/simple-flask-api) · [Ifuatayo: programu ya Hifadhidata](../../../../../examples/database-app) ·
[Maendeleo ya AI](../../../docs/chapter-02-ai-development/README.md) ·
[Nyumbani kwa kozi](../../../README.md) · [Ripoti tatizo](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->