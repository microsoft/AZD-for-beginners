# Microservices wey Get Two Services — Azure Container Apps

**Level:** Intermediate · **Time:** 45–60 minutes including setup

Dis learning sample dey implement one **Node.js API Gateway** and one **read-only Python
Product Service**. Dem include source, Dockerfiles, Bicep, and azd configuration.
E no be system wey dem harden for production.

## Wetin you go learn

- Deploy two services one-one.
- Use internal backend FQDN over HTTPS.
- Confirm success, not-found, and unavailable-service responses.
- Understand telemetry and independent scaling boundaries.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

The product catalog get five fixed products for memory. No **POST,
PUT, or DELETE handlers**, database, Service Bus, order/user/notification service,
C#, or Go code dey inside. Dem na ideas for future development, dem no be features wey dey included.
The gateway no dey authenticate users; internal ingress no be replacement
for application authorization.

## Wetin you need first

Complete the [single Flask API](../../../../../examples/container-app/simple-flask-api) first.
Install current stable azd (validated release on 2026-12-10: 1.40.1), Azure CLI,
and Docker wey daemon dey run. You need Azure subscription, permission to
create resources and assign roles, and Container Apps regional quota.

```bash
azd version
az version
docker info
azd auth login
az login
```

Use the same subscription for both CLI tools. The commands below dey use Bash.

## Deploy and confirm

From the repository root:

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

**Success:** health 200; list 200 with **five** products; product 1 na Laptop
wey cost 999.99 and get stock 50; unknown product go return 404.
Responses include descriptions; timestamps dey change.

The first provision dey use public hello-world images for port 80 so e no go try
pull images wey no dey from empty registry. Service-specific Bicep modules
and parameter files go replace dem with built images and app ports/probes during
`azd deploy`. Main parameters dey keep published image names for later provisioning.

For integration, the main inputs still be `environmentName`, `location`,
`apiGatewayImage`, and `productServiceImage`. The image values dey connect to
`SERVICE_API_GATEWAY_IMAGE_NAME` and `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Service parameters dey use `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, and `PRODUCT_SERVICE_HOST` outputs. The registry endpoint
na `AZURE_CONTAINER_REGISTRY_ENDPOINT`; the public verification endpoint
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` na internal HTTPS URL.
No new user-supplied credentials or provisioning parameters dey.

## Services and network

| Service | Endpoints wey dey exposed | Default resources |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replicas |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replicas |

Product ingress get `external: false` and `allowInsecure: false`. Bicep dey put
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` inside the gateway. HTTP go
redirect; HTTPS dey match the ingress wey dem configure. Short DNS name suppose match the
**actual Container App name**, no be the logical service key `product-service`.
No try to call the internal URL direct from your laptop.

The gateway get five-second timeout for product calls. Missing product IDs
go return as 404; transport failures/and other backend failures go return 503. Gateway
`/health` dey check only the gateway, no be backend availability.
Responses no dey show backend addresses or exception details. Malformed JSON
go return 400, JSON body wey too big go return 413, and unknown routes go return JSON 404.

## Files and configuration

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

Scaling, CPU,/memory, ports, and probes dey set for `infra/app/*.bicep`. Change those
files and run `azd up` to apply infrastructure and deploy again. No
`GATEWAY_MAX_REPLICAS` environment-variable parameter dey inside this sample.

For code-only changes:

```bash
azd deploy product-service
azd deploy api-gateway
```

The Node image dey use Node 26 LTS; the Python image dey use Python 3.15, wey meet
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` requirement. Both dey run as non-root users and bind to
`0.0.0.0`. Ingress/probes dey use port 8080 (gateway) and 8000 (product), respectively.
Private image pulls dey use separate managed identities wey registry-scoped, `AcrPull`,
no be registry admin passwords. Dem don disable the registry admin account.

For source regression tests, use Python 3.15 and Node.js 26.12.1 or newer 26.x locally:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Expected: six product tests and eight Node test results go pass. Gateway tests
dey test local test backend, including timeout, disconnection, backend 500,
404, invalid IDs, malformed JSON, and input wey too big. Dem no need Azure
credentials. Regression tests with telemetry on still dey test the real SDKs for fresh
processes, dey capture spans locally instead of sending dem to Azure.
Check the [version and HTTP test guide](../README.md#versions-and-local-regression-checks)
for exact stable releases, official sources, and optional package-mirror build arguments.

## Local development with Docker

Run am from this example directory. Use network wey user don define, **no be `localhost`
from one container to reach the other**:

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

Expected: five products. Dem dey use HTTP only for this local Docker network.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitoring

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` dey open portal view; e no dey stream terminal logs.
The Node SDK suppose start **before dem load Express and Axios**. Application
Insights 3.17.1 dey support the tested Node.js 26.15.0 runtime (im Node 26 engine
range na `^26.12.1`). The npm overrides dey deliberately keep im exporter at
`1.0.0-beta.47`, to match Azure Monitor 1.21.0 dependency, and OpenTelemetry API
at `1.9.1`, inside the SDK 2.x peer range. Exporter `beta.48` dey bring SDK 3.x
dependencies; allowing both API generations for this graph cause registration
errors and no-op tracer provider. Keep these compatibility rules until
SDK update pass the regression wey get telemetry turned on.
The HTTP instrumentation override dey pin `@opentelemetry/instrumentation-http` to
`0.222.0` to fix [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Dis release dey redact known sensitive query parameters, like signed URL
credentials, from incoming request spans. The telemetry regression dey check this
redaction while e still dey preserve query parameters wey no sensitive.

The Node SDK dey collect gateway requests/dependencies. Python dey use supported
`microsoft-opentelemetry` distro, no be retired OpenCensus. Before dem create Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
dey configure automatic Flask request instrumentation, supported dependency
instrumentation, and application logs. Import `Flask` **after** that call: the
instrumentor dey replace `flask.Flask`, so earlier `from flask import Flask`
go keep class wey no get instrumentation even if logging and HTTP dependencies dey work.
The distro dey read
`APPLICATIONINSIGHTS_CONNECTION_STRING` from the environment, wey Bicep inject as
Container Apps secret. E no start telemetry exporter if that value
no dey, so local tests dey work offline. Node and Python instrumentation suppose
propagate standard trace context; dem still need verify Azure ingestion and cross-service correlation
after deployment.

Incoming HTTP SERVER spans suppose fill `requests`; outgoing HTTP CLIENT
spans dey fill `dependencies`. Python `logger.info` messages dey fill `traces`,
no be `requests`, even if the text talk “Request”. Gateway `console.log`
messages dey remain stdout logs; console telemetry no dey enabled. Sampling and
ingestion delay mean these tables no necessarily get the same number of rows.
Runtime wey no set `OTEL_SERVICE_NAME` go produce fallback role like
`unknown_service:python3.15`; this alone no mean say request tracing don break.
Bicep no inject this runtime variable now, and azd env no map am.

For Application Insights Logs, generate requests and check:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

For Python application messages:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Allow time for ingestion and sampling; no expect exact request count or
latency wey guaranteed. Dem no configure custom alerts or dashboards.

## Practical Exercises

### Exercise 1: Change the catalog

**Starting point:** `src/product-service/main.py`.
**Goal:** confirm say service deployment dey independent.
Change Laptop stock from 50 to 49 for the fixed `products` list, run
`azd deploy product-service`, then request `${GATEWAY_URL}/api/products/1`.

**Success criteria / solution:** HTTP 200 with `"stock":49`. Change am back to 50 and deploy again.
**Common issue:** editing the gateway instead of the service wey own the catalog.
This dey change source data, no be persistent inventory database.

### Exercise 2: Confirm replica configuration

**Starting point:** `infra/app/product-service.bicep`.
**Goal:** see infrastructure change without guessing about autoscaling.
Change `minReplicas: 1` to `minReplicas: 2`, run `azd up`, then:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Success criteria:** configured minimum na 2 and maximum still be 10.
Set minimum back to 1 and run `azd up`.
**Common issue:** `azd deploy` alone no dey apply changes to unrelated shared
infrastructure. No set `maxReplicas` to zero as failure simulation.
This dey confirm configuration, no be load test or guarantee say replica count go change immediately.

### Exercise 3: Test how e dey handle unavailable service locally

**Starting point:** both local Docker containers above dey run.
**Goal:** tell backend failure apart from missing product.
Stop only the product container:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Success criteria:** while e dey stopped, gateway go return 503 with
`"error":"Product service unavailable"`; after restart, the list go return 200.
If you need am, try again after short startup delay.
**Common issue:** stopping the gateway dey test different failure (no HTTP response).

## Costs and gaps for production

Default minimum replicas dey keep compute running. Registry and monitoring dey also bring
charges. No validated fixed $50/monthly total dey: estimate regional CPU/memory,
replica hours, requests, registry, and log retention with the
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).
Delete learning resources quickly.

Production work include authentication/authorization, scoped managed identities,
persistent data, input/response validation, observability verification,
load/failure testing, CI/CD, alerts, and recovery procedures. Adding order
service, queue, or database na separate implementation task, no be finished
exercise or feature wey dey available here already.

## Troubleshooting and cleanup

- **Image no show during first provision:** bootstrap suppose use public image;
  check the main image parameter defaults and deployment module mappings.
- **503 for products:** check product logs, image revision, and internal HTTPS URL wey dem inject.
- **404 for unexpected path:** product API na read-only; check the route, no be CRUD handler wey no dey.
- **No telemetry:** check runtime connection strings without showing dem and
  allow time for ingestion. Confirm say the connection-string environment variable dey
  before startup; local runs dey intentionally leave telemetry turned off.
  Make SDK start before framework imports and install the lockfile wey dem commit
  with `npm ci`; mixing OpenTelemetry API generations fit quietly disable the
  Node provider. Logs alone no prove say Flask request instrumentation dey work.

From this sample directory:

```bash
azd down
```

Check deletion prompts and confirm say dem remove the dedicated resource group.

[Previous: Flask API](../../../../../examples/container-app/simple-flask-api) · [Next: Database app](../../../../../examples/database-app) ·
[AI development](../../../docs/chapter-02-ai-development/README.md) ·
[Course home](../../../README.md) · [Report an issue](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->