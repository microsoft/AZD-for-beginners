# មីក្រូសេវាកម្មពីរសេវា — Azure Container Apps

**កម្រិត:** មធ្យម · **រយៈពេល:** 45–60 នាទី រួមទាំងការរៀបចំ

គំរូសិក្សានេះអនុវត្ត **Node.js API Gateway** និង **សេវា Python
Product Service ដែលអនុញ្ញាតតែការអាន**. មាន Source, Dockerfiles, Bicep និងការកំណត់រចនាសម្ព័ន្ធ azd រួមបញ្ចូល។
វាមិនមែនជាប្រព័ន្ធដែលបានពង្រឹងសម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្មទេ។

## អ្វីដែលអ្នកនឹងរៀន

- ដាក់ពង្រាយសេវាពីរដោយឯករាជ្យពីគ្នា។
- ប្រើ FQDN ខាងក្រោយផ្ទៃក្នុងតាម HTTPS។
- ផ្ទៀងផ្ទាត់ការឆ្លើយតបពេលជោគជ័យ រកមិនឃើញ និងសេវាមិនអាចប្រើបាន។
- ស្វែងយល់អំពី telemetry និងព្រំដែននៃការធ្វើមាត្រដ្ឋានដោយឯករាជ្យ។

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

កាតាឡុកផលិតផលមានផលិតផលកំណត់ទុកជាមុនចំនួនប្រាំនៅក្នុងអង្គចងចាំ។ មិនមាន **POST,
ឧបករណ៍ដោះស្រាយ PUT ឬ DELETE**, មូលដ្ឋានទិន្នន័យ, Service Bus, សេវាបញ្ជាទិញ/អ្នកប្រើ/សេវាជូនដំណឹង,
កូដ#, ឬ Go ទេ។ ទាំងនេះជាគំនិតសម្រាប់ការអភិវឌ្ឍនាពេលអនាគត មិនមែនជាមុខងារដែលបានរួមបញ្ចូលទេ។
Gateway មិនផ្ទៀងផ្ទាត់អត្តសញ្ញាណអ្នកប្រើទេ។ Ingress ខាងក្នុងមិនមែនជាការជំនួស
ការអនុញ្ញាតរបស់កម្មវិធីទេ។

## តម្រូវការជាមុន

បញ្ចប់ [Flask API តែមួយ](../../../../../examples/container-app/simple-flask-api) ជាមុនសិន។
ដំឡើង azd ជំនាន់ស្ថិរភាពបច្ចុប្បន្ន (កំណែដែលបានផ្ទៀងផ្ទាត់នៅ 2026-12-10៖ 1.40.1), Azure CLI,
និង Docker ដែល daemon កំពុងដំណើរការ។ អ្នកត្រូវការការជាវ Azure សិទ្ធិ
បង្កើតធនធាន និងផ្ដល់តួនាទី ព្រមទាំងកូតាតាមតំបន់សម្រាប់ Container Apps។

```bash
azd version
az version
docker info
azd auth login
az login
```

ប្រើការជាវដូចគ្នាក្នុង CLI ទាំងពីរ។ ពាក្យបញ្ជាខាងក្រោមប្រើ Bash។

## ដាក់ពង្រាយ និងផ្ទៀងផ្ទាត់

ពីថតឫសរបស់ repository៖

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

**ជោគជ័យ:** health 200; បញ្ជី 200 មាន **ប្រាំ** ផលិតផល; ផលិតផលលេខ 1 គឺ Laptop
តម្លៃ 999.99 និងស្តុក 50; ផលិតផលមិនស្គាល់ត្រឡប់ 404។
ការពិពណ៌នាត្រូវបានរួមបញ្ចូលក្នុងការឆ្លើយតប; ត្រាពេលវេលាអាចខុសគ្នា។

ការផ្ដល់ធនធានដំបូងប្រើរូបភាព hello-world សាធារណៈលើច្រក 80 ដើម្បីកុំឱ្យវាព្យាយាម
ទាញរូបភាពដែលមិនមានពី registry ទទេ។ ម៉ូឌុល Bicep ជាក់លាក់តាមសេវា
និងឯកសារប៉ារ៉ាម៉ែត្រជំនួសវាដោយរូបភាពដែលបានបង្កើត និងច្រកកម្មវិធី/probes ក្នុងអំឡុងពេល
`azd deploy`. ប៉ារ៉ាម៉ែត្រចម្បងរក្សាឈ្មោះរូបភាពដែលបានផ្សព្វផ្សាយសម្រាប់ការផ្ដល់ធនធានពេលក្រោយ។

សម្រាប់ការរួមបញ្ចូល តម្លៃបញ្ចូលចម្បងនៅតែជា `environmentName`, `location`,
`apiGatewayImage`, និង `productServiceImage`. តម្លៃរូបភាពភ្ជាប់ទៅនឹង
`SERVICE_API_GATEWAY_IMAGE_NAME` និង `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
ប៉ារ៉ាម៉ែត្រសេវាប្រើ `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, និង `PRODUCT_SERVICE_HOST` លទ្ធផល។ ចំណុចបញ្ចប់របស់ registry
គឺ `AZURE_CONTAINER_REGISTRY_ENDPOINT`; ចំណុចបញ្ចប់ផ្ទៀងផ្ទាត់សាធារណៈគឺ
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` គឺជា URL HTTPS ខាងក្នុង។
មិនមានព័ត៌មានសម្ងាត់ ឬប៉ារ៉ាម៉ែត្រផ្ដល់ធនធានថ្មីដែលអ្នកប្រើត្រូវបញ្ចូលទេ។

## សេវា និងបណ្ដាញ

| សេវា | ចំណុចបញ្ចប់ដែលបង្ហាញ | ធនធានលំនាំដើម |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, ចម្លង 2–20 |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, ចម្លង 1–10 |

Ingress របស់ Product មាន `external: false` និង `allowInsecure: false`. Bicep បញ្ចូល
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ទៅក្នុង gateway។ HTTP នឹង
បញ្ជូនបន្ត; HTTPS ស្របតាម ingress ដែលបានកំណត់រចនាសម្ព័ន្ធ។ ឈ្មោះ DNS ខ្លីត្រូវតែត្រូវគ្នានឹង
**ឈ្មោះ Container App ពិតប្រាកដ**, មិនមែនសោសេវាឡូជីខលទេ `product-service`.
កុំព្យាយាមហៅ URL ខាងក្នុងដោយផ្ទាល់ពីកុំព្យូទ័រយួរដៃរបស់អ្នក។

Gateway មានការអស់ពេលប្រាំវិនាទីសម្រាប់ការហៅទៅកាន់ product។ អត្តសញ្ញាណផលិតផលដែលបាត់
ត្រូវបញ្ជូនកំហុស 404 ត្រឡប់ទៅវិញ; កំហុសដឹកជញ្ជូន/និងកំហុស backend ផ្សេងទៀតត្រឡប់ 503។ Gateway
`/health` ពិនិត្យតែ gateway ប៉ុណ្ណោះ មិនពិនិត្យភាពមានដំណើរការរបស់ backend ទេ។
ការឆ្លើយតបមិនបង្ហាញអាសយដ្ឋាន backend ឬព័ត៌មានលម្អិតអំពីករណីលើកលែងទេ។ JSON មិនត្រឹមត្រូវ
ត្រឡប់ 400; តួ JSON ធំពេកត្រឡប់ 413; ហើយ route មិនស្គាល់ត្រឡប់ JSON 404។

## ឯកសារ និងការកំណត់រចនាសម្ព័ន្ធ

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

ការធ្វើមាត្រដ្ឋាន, CPU/អង្គចងចាំ ច្រក និង probes ត្រូវបានកំណត់ក្នុង `infra/app/*.bicep`. កែប្រែឯកសារទាំងនោះ
ហើយដំណើរការ `azd up` ដើម្បីអនុវត្តហេដ្ឋារចនាសម្ព័ន្ធ និងដាក់ពង្រាយឡើងវិញ។ មិនមាន
`GATEWAY_MAX_REPLICAS` ប៉ារ៉ាម៉ែត្រអថេរបរិស្ថានក្នុងគំរូនេះទេ។

សម្រាប់ការកែប្រែកូដតែប៉ុណ្ណោះ៖

```bash
azd deploy product-service
azd deploy api-gateway
```

រូបភាព Node ប្រើ Node 26 LTS; រូបភាព Python ប្រើ Python 3.15 ដែលបំពេញតាម
តម្រូវការរបស់ Microsoft OpenTelemetry 1.6.0។ អ្នកប្រើទាំងពីរដំណើរការជា `Python >=3.10` អ្នកប្រើដែលមិនមែន root ហើយភ្ជាប់ទៅ
`0.0.0.0`. Probes ingress/ប្រើច្រក 8080 (សម្រាប់ gateway) និង 8000 (សម្រាប់ product)រៀងៗគ្នា។
ការទាញរូបភាពឯកជនប្រើអត្តសញ្ញាណដែលគ្រប់គ្រងដោយឡែកពីគ្នា និងមានសិទ្ធិកំណត់ត្រឹម registry `AcrPull`,
មិនប្រើពាក្យសម្ងាត់គ្រប់គ្រង registry ទេ។ គណនី admin របស់ registry ត្រូវបានបិទ។

សម្រាប់តេស្ត regression របស់ source សូមប្រើ Python 3.15 និង Node.js 26.12.1 ឬកំណែ 26.x ថ្មីជាងនេះក្នុងម៉ាស៊ីនមូលដ្ឋាន៖

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

លទ្ធផលរំពឹងទុក៖ តេស្តផលិតផលចំនួនប្រាំមួយ និងលទ្ធផលតេស្ត Node ចំនួនប្រាំបីឆ្លងកាត់។ តេស្ត Gateway
សាកល្បង backend មូលដ្ឋានសម្រាប់តេស្ត រួមទាំងការអស់ពេល ការផ្ដាច់ការតភ្ជាប់ backend 500,
404, ID មិនត្រឹមត្រូវ, JSON មិនត្រឹមត្រូវ និងការបញ្ចូលធំពេក។ តេស្តទាំងនេះមិនត្រូវការ
ព័ត៌មានសម្ងាត់ Azure ទេ។ ការតេស្ត regression ដែលបើក telemetry ក៏សាកល្បង SDK ពិតក្នុង
ដំណើរការថ្មីៗ ដោយចាប់យក spans នៅមូលដ្ឋាន ជំនួសឱ្យការផ្ញើទៅ Azure។
សូមមើល [មគ្គុទ្ទេសក៍កំណែ និងតេស្ត HTTP](../README.md#versions-and-local-regression-checks)
សម្រាប់កំណែស្ថិរភាពជាក់លាក់ ប្រភពផ្លូវការ និងអាគុយម៉ង់បង្កើត package-mirror ដែលជាជម្រើស។

## ការអភិវឌ្ឍមូលដ្ឋានដោយ Docker

ដំណើរការពីថតឧទាហរណ៍នេះ។ ប្រើបណ្ដាញដែលកំណត់ដោយអ្នកប្រើ **មិនមែន `localhost`
ពី container មួយទៅ container មួយទៀត**:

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

លទ្ធផលរំពឹងទុក៖ ផលិតផលប្រាំ។ HTTP ត្រូវបានប្រើតែក្នុងបណ្ដាញ Docker មូលដ្ឋាននេះប៉ុណ្ណោះ។

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## ការត្រួតពិនិត្យ

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` បើកទិដ្ឋភាព portal; វាមិនបញ្ជូន log ក្នុង terminal ជាបន្តបន្ទាប់ទេ។
Node SDK ត្រូវចាប់ផ្ដើម **មុនពេល Express និង Axios ត្រូវបានផ្ទុក**. Application
Insights 3.17.1 គាំទ្រ runtime Node.js 26.15.0 ដែលបានសាកល្បង (ជួរ engine របស់ Node 26
គឺ `^26.12.1`). npm overrides កំណត់ exporter របស់វាឱ្យនៅ
`1.0.0-beta.47`, ដើម្បីឱ្យត្រូវគ្នានឹង dependency របស់ Azure Monitor 1.21.0 និង OpenTelemetry API
នៅ `1.9.1`, ក្នុងជួរ peer របស់ SDK 2.x។ Exporter `beta.48` នាំមកនូវ dependencies របស់ SDK 3.x
ការអនុញ្ញាតឱ្យ API ទាំងពីរជំនាន់មានក្នុងក្រាហ្វនេះ បណ្ដាលឱ្យមានកំហុស
ក្នុងការចុះឈ្មោះ និង tracer provider ដែលមិនដំណើរការ។ រក្សាការកំណត់ភាពឆបគ្នាទាំងនេះ រហូតដល់
ការធ្វើបច្ចុប្បន្នភាព SDK ឆ្លងកាត់តេស្ត regression ដែលបើក telemetry។
ការកំណត់ override របស់ HTTP instrumentation កំណត់ `@opentelemetry/instrumentation-http` ទៅជា
`0.222.0` ដើម្បីដោះស្រាយ [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
កំណែនេះលុបព័ត៌មានសម្ងាត់នៃ query ដែលគេស្គាល់ ដូចជាព័ត៌មានសម្ងាត់ URL ដែលបានចុះហត្ថលេខា
ចេញពី spans នៃសំណើចូល។ តេស្ត regression telemetry ពិនិត្យការលុបបាំងនេះ
ខណៈពេលដែលនៅរក្សាប៉ារ៉ាម៉ែត្រ query ដែលមិនមានព័ត៌មានរសើប។

Node SDK ប្រមូលសំណើ gateway/និង dependencies។ Python ប្រើ distro ដែលគាំទ្រ
`microsoft-opentelemetry` មិនប្រើ OpenCensus ដែលលែងថែទាំទេ។ មុនពេលបង្កើត Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
កំណត់រចនាសម្ព័ន្ធ instrumentation សំណើ Flask ដោយស្វ័យប្រវត្តិ instrumentation នៃ dependency ដែលគាំទ្រ
និង application logs។ នាំចូល `Flask` **បន្ទាប់ពី** ការហៅនោះ៖
instrumentor ជំនួស `flask.Flask`, ដូច្នេះការនាំចូលមុននេះ `from flask import Flask`
រក្សាថ្នាក់ដែលមិនបានធ្វើ instrumentation ទោះបី logging និង HTTP dependencies ដំណើរការក៏ដោយ។
Distro អាន
`APPLICATIONINSIGHTS_CONNECTION_STRING` ពីបរិស្ថាន ដែល Bicep បញ្ចូលជាអាថ៌កំបាំង
របស់ Container Apps។ មិនចាប់ផ្ដើម telemetry exporter ទេ នៅពេលតម្លៃនោះ
អវត្តមាន ដូច្នេះតេស្តមូលដ្ឋានដំណើរការក្រៅបណ្ដាញបាន។ Instrumentation របស់ Node និង Python គួរតែ
បញ្ជូនបន្ត standard trace context; ការបញ្ចូលទៅ Azure និងការភ្ជាប់ទំនាក់ទំនងឆ្លងសេវា
នៅតែត្រូវការការផ្ទៀងផ្ទាត់ពេលដាក់ពង្រាយ។

HTTP SERVER spans ចូលគួរតែបំពេញ `requests`; HTTP CLIENT spans ចេញ
បំពេញ `dependencies`. Python `logger.info` សារបំពេញ `traces`,
មិនមែន `requests`ទេ ទោះបីអត្ថបទរបស់វានិយាយថា “Request” ក៏ដោយ។ សារ Gateway `console.log`
នៅតែជា stdout logs; console telemetry មិនត្រូវបានបើកទេ។ ការយកគំរូ និង
ការពន្យារពេលបញ្ចូលមានន័យថាតារាងទាំងនេះមិនចាំបាច់មានចំនួនជួរស្មើគ្នាទេ។
runtime ដែលមិនបានកំណត់ `OTEL_SERVICE_NAME` បង្កើត role ជំនួស ដូចជា
`unknown_service:python3.15`; នេះតែឯងមិនមានន័យថាការតាមដានសំណើខូចទេ។
អថេរ runtime នោះបច្ចុប្បន្នមិនត្រូវបានបញ្ចូលដោយ Bicep ឬផ្គូផ្គងពី azd env ទេ។

ក្នុង Application Insights Logs បង្កើតសំណើ រួចពិនិត្យ៖

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

សម្រាប់សារ application របស់ Python៖

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ទុកពេលឱ្យទិន្នន័យបញ្ចូល និងការយកគំរូ; កុំរំពឹងចំនួនសំណើពិតប្រាកដ ឬ
រយៈពេលឆ្លើយតបដែលធានា។ មិនបានកំណត់ alerts ឬ dashboards ផ្ទាល់ខ្លួនទេ។

## លំហាត់អនុវត្ត

### លំហាត់ទី 1៖ កែប្រែកាតាឡុក

**ចំណុចចាប់ផ្ដើម:** `src/product-service/main.py`.
**គោលដៅ:** ផ្ទៀងផ្ទាត់ការដាក់ពង្រាយសេវាដោយឯករាជ្យ។
ប្ដូរស្តុករបស់ Laptop ពី 50 ទៅ 49 ក្នុងបញ្ជី `products` ថេរ ដំណើរការ
`azd deploy product-service`, បន្ទាប់មកស្នើសុំ `${GATEWAY_URL}/api/products/1`.

**លក្ខខណ្ឌជោគជ័យ / ដំណោះស្រាយ:** HTTP 200 ដែលមាន `"stock":49`. ស្ដារ 50 ហើយដាក់ពង្រាយឡើងវិញ។
**បញ្ហាទូទៅ:** កែ gateway ជំនួសសេវាដែលជាម្ចាស់កាតាឡុក។
នេះកែប្រែទិន្នន័យប្រភព មិនមែនមូលដ្ឋានទិន្នន័យស្តុកដែលមានការរក្សាទុកជាប់លាប់ទេ។

### លំហាត់ទី 2៖ ផ្ទៀងផ្ទាត់ការកំណត់រចនាសម្ព័ន្ធ replica

**ចំណុចចាប់ផ្ដើម:** `infra/app/product-service.bicep`.
**គោលដៅ:** សង្កេតមើលការផ្លាស់ប្ដូរហេដ្ឋារចនាសម្ព័ន្ធ ដោយមិនប៉ាន់ស្មានអំពីការធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិ។
ប្ដូរ `minReplicas: 1` ទៅជា `minReplicas: 2`, ដំណើរការ `azd up`, បន្ទាប់មក៖

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**លក្ខខណ្ឌជោគជ័យ:** ចំនួនអប្បបរមាដែលបានកំណត់គឺ 2 ហើយចំនួនអតិបរមានៅតែជា 10។
ស្ដារចំនួនអប្បបរមាទៅ 1 ហើយដំណើរការ `azd up`.
**បញ្ហាទូទៅ:** `azd deploy` តែមួយមុខមិនអនុវត្តការផ្លាស់ប្ដូរទៅលើហេដ្ឋារចនាសម្ព័ន្ធរួមដែលមិនពាក់ព័ន្ធទេ។
កុំកំណត់ `maxReplicas` ទៅសូន្យដើម្បីធ្វើត្រាប់តាមការបរាជ័យ។
នេះផ្ទៀងផ្ទាត់ការកំណត់រចនាសម្ព័ន្ធ មិនមែនការធ្វើតេស្តផ្ទុក ឬចំនួន replica ភ្លាមៗដែលធានានោះទេ។

### លំហាត់ទី 3៖ សាកល្បងការដោះស្រាយសេវាមិនអាចប្រើបាននៅមូលដ្ឋាន

**ចំណុចចាប់ផ្ដើម:** container Docker មូលដ្ឋានទាំងពីរខាងលើកំពុងដំណើរការ។
**គោលដៅ:** បែងចែកកំហុស backend ចេញពីផលិតផលដែលរកមិនឃើញ។
បញ្ឈប់តែ product container ប៉ុណ្ណោះ៖

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**លក្ខខណ្ឌជោគជ័យ:** នៅពេលវាឈប់ gateway ត្រឡប់ 503 ដែលមាន
`"error":"Product service unavailable"`; បន្ទាប់ពីចាប់ផ្ដើមឡើងវិញ បញ្ជីត្រឡប់ 200។
បើចាំបាច់ សាកល្បងម្ដងទៀតក្រោយពេលរង់ចាំខ្លីឱ្យវាចាប់ផ្ដើម។
**បញ្ហាទូទៅ:** ការបញ្ឈប់ gateway សាកល្បងកំហុសផ្សេង (គ្មានការឆ្លើយតប HTTP).

## ចំណាយ និងចំណុចខ្វះខាតសម្រាប់ផលិតកម្ម

ចំនួន replica អប្បបរមាលំនាំដើមធ្វើឱ្យការគណនានៅតែដំណើរការ។ Registry និងការត្រួតពិនិត្យក៏មាន
ការគិតថ្លៃដែរ។ មិនមានចំនួនសរុបប្រចាំខែថេរដែលបានផ្ទៀងផ្ទាត់ទេ៖ ប៉ាន់ស្មានតាម CPU តាមតំបន់ $50/និងអង្គចងចាំ/,
ម៉ោងប្រើ replica សំណើ registry និងការរក្សាទុក log ក្នុង
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).
លុបធនធានសម្រាប់ការសិក្សាឱ្យបានឆាប់។

ការងារសម្រាប់ផលិតកម្មរួមមានការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ/ការអនុញ្ញាត អត្តសញ្ញាណដែលគ្រប់គ្រងដោយកំណត់សិទ្ធិ
ទិន្នន័យដែលរក្សាទុកជាប់លាប់ ការផ្ទៀងផ្ទាត់/សំណើ និងការឆ្លើយតប ការផ្ទៀងផ្ទាត់ observability
ការផ្ទុក/និងការធ្វើតេស្តបរាជ័យ CI/CD, alerts និងនីតិវិធីស្ដារឡើងវិញ។ ការបន្ថែមសេវាបញ្ជាទិញ
queue ឬមូលដ្ឋានទិន្នន័យ គឺជាកិច្ចការអនុវត្តដាច់ដោយឡែក មិនមែនលំហាត់ដែលបានបញ្ចប់
ឬមុខងារដែលមានរួចនៅទីនេះទេ។

## ដោះស្រាយបញ្ហា និងសម្អាត

- **រករូបភាពមិនឃើញក្នុងការផ្ដល់ធនធានលើកដំបូង:** ការចាប់ផ្ដើមដំបូងគួរប្រើរូបភាពសាធារណៈ;
  ផ្ទៀងផ្ទាត់លំនាំដើមនៃប៉ារ៉ាម៉ែត្ររូបភាពចម្បង និងការផ្គូផ្គងម៉ូឌុលដាក់ពង្រាយ។
- **503 ផលិតផល:** ពិនិត្យ log របស់ product, image revision និង URL HTTPS ខាងក្នុងដែលបានបញ្ចូល។
- **404 ផ្លូវមិនរំពឹងទុក:** product API អនុញ្ញាតតែការអាន; ផ្ទៀងផ្ទាត់ route មិនមែន handler CRUD ដែលមិនមានទេ។
- **គ្មាន telemetry:** ពិនិត្យ connection strings របស់ runtime ដោយមិនបង្ហាញវា ហើយ
  ទុកពេលឱ្យទិន្នន័យបញ្ចូល។ បញ្ជាក់ថាអថេរបរិស្ថាន connection-string មាន
  មុនពេលចាប់ផ្ដើម; ការដំណើរការមូលដ្ឋានបិទ telemetry ដោយចេតនា។
  រក្សាការចាប់ផ្ដើម SDK ឱ្យនៅមុនការនាំចូល framework ហើយដំឡើង lockfile ដែលបាន commit
  ដោយ `npm ci`; OpenTelemetry API ជំនាន់ចម្រុះអាចបិទ
  Node provider ដោយស្ងាត់ៗ។ Log traces តែឯងមិនបញ្ជាក់ថា Flask request instrumentation ដំណើរការទេ។

ពីថតគំរូនេះ៖

```bash
azd down
```

ពិនិត្យសំណើលុប ហើយផ្ទៀងផ្ទាត់ថា resource group ដែលបានកំណត់ជាក់លាក់ត្រូវបានលុបចេញ។

[មុននេះ៖ Flask API](../../../../../examples/container-app/simple-flask-api) · [បន្ទាប់៖ កម្មវិធីមូលដ្ឋានទិន្នន័យ](../../../../../examples/database-app) ·
[ការអភិវឌ្ឍ AI](../../../docs/chapter-02-ai-development/README.md) ·
[ទំព័រដើមវគ្គសិក្សា](../../../README.md) · [រាយការណ៍បញ្ហា](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->