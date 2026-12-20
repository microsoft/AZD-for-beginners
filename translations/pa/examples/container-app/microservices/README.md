# ਦੋ-ਸੇਵਾ ਮਾਈਕ੍ਰੋਸਰਵਿਸਿਜ਼ — Azure Container Apps

**ਪੱਧਰ:** ਦਰਮਿਆਨਾ · **ਸਮਾਂ:** ਸੈੱਟਅੱਪ ਸਮੇਤ 45–60 ਮਿੰਟ

ਇਹ ਸਿੱਖਣ ਵਾਲਾ ਨਮੂਨਾ ਇੱਕ **Node.js API Gateway** ਅਤੇ ਇੱਕ **ਸਿਰਫ਼ ਪੜ੍ਹਨਯੋਗ Python
Product Service**. ਸਰੋਤ ਕੋਡ, Dockerfiles, Bicep ਅਤੇ azd ਸੰਰਚਨਾ ਸ਼ਾਮਲ ਹਨ।
ਇਹ ਉਤਪਾਦਨ ਲਈ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸੁਰੱਖਿਅਤ ਪ੍ਰਣਾਲੀ ਨਹੀਂ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

- ਦੋ ਸੇਵਾਵਾਂ ਨੂੰ ਸੁਤੰਤਰ ਤੌਰ ’ਤੇ ਡਿਪਲੌਇ ਕਰੋ।
- HTTPS ਰਾਹੀਂ ਅੰਦਰੂਨੀ ਬੈਕਐਂਡ FQDN ਵਰਤੋ।
- ਸਫਲਤਾ, ਨਾ ਮਿਲਣ ਅਤੇ ਸੇਵਾ ਉਪਲਬਧ ਨਾ ਹੋਣ ਵਾਲੇ ਜਵਾਬਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।
- ਟੈਲੀਮੈਟਰੀ ਅਤੇ ਸੁਤੰਤਰ ਸਕੇਲਿੰਗ ਦੀਆਂ ਹੱਦਾਂ ਸਮਝੋ।

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

ਉਤਪਾਦ ਕੈਟਾਲਾਗ ਵਿੱਚ ਮੈਮੋਰੀ ਅੰਦਰ ਪੰਜ ਨਿਸ਼ਚਿਤ ਉਤਪਾਦ ਹਨ। ਇੱਥੇ **ਕੋਈ POST,
PUT ਜਾਂ DELETE ਹੈਂਡਲਰ ਨਹੀਂ ਹਨ**, ਡਾਟਾਬੇਸ, Service Bus, ਆਰਡਰ/ਯੂਜ਼ਰ/ਨੋਟੀਫਿਕੇਸ਼ਨ ਸੇਵਾ,
C#ਜਾਂ Go ਕੋਡ ਨਹੀਂ ਹੈ। ਇਹ ਭਵਿੱਖੀ ਵਿਕਾਸ ਦੇ ਵਿਚਾਰ ਹਨ, ਸ਼ਾਮਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨਹੀਂ।
ਗੇਟਵੇ ਯੂਜ਼ਰਾਂ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ; ਅੰਦਰੂਨੀ ਇਨਗ੍ਰੈੱਸ ਇਸਦਾ ਬਦਲ ਨਹੀਂ ਹੈ
ਐਪਲੀਕੇਸ਼ਨ ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ ਲਈ।

## ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

ਪਹਿਲਾਂ [ਇੱਕਲ API Flask](../../../../../examples/container-app/simple-flask-api) ਪੂਰਾ ਕਰੋ।
ਮੌਜੂਦਾ ਸਥਿਰ azd (ਵਰਜਨ ਸਥਿਰਤਾ ਦੀ ਜਾਂਚ 2026-12-10 ਨੂੰ ਕੀਤੀ: 1.40.1)Azure CLI,
ਅਤੇ Docker ਲਗਾਓ ਅਤੇ ਡੈਮਨ ਚੱਲਦਾ ਹੋਵੇ। ਤੁਹਾਨੂੰ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਸਰੋਤ
ਬਣਾਉਣ ਅਤੇ ਰੋਲ ਅਸਾਈਨ ਕਰਨ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ, ਅਤੇ Container Apps ਲਈ ਖੇਤਰੀ ਕੋਟਾ ਚਾਹੀਦਾ ਹੈ।

```bash
azd version
az version
docker info
azd auth login
az login
```

ਦੋਵਾਂ CLI ਟੂਲਾਂ ਵਿੱਚ ਇੱਕੋ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਵਰਤੋ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ Bash ਵਰਤਦੀਆਂ ਹਨ।

## ਡਿਪਲੌਇ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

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

**ਸਫਲਤਾ:** health 200; ਸੂਚੀ 200 ਅਤੇ ਇਸ ਵਿੱਚ **ਪੰਜ** ਉਤਪਾਦ; ਉਤਪਾਦ 1 ਇੱਕ Laptop ਹੈ
ਜਿਸਦੀ ਕੀਮਤ 999.99 ਅਤੇ ਸਟਾਕ 50 ਹੈ; ਅਣਜਾਣ ਉਤਪਾਦ 404 ਦਿੰਦਾ ਹੈ।
ਜਵਾਬਾਂ ਵਿੱਚ ਵੇਰਵੇ ਸ਼ਾਮਲ ਹਨ; ਟਾਈਮਸਟੈਂਪ ਬਦਲਦੇ ਰਹਿੰਦੇ ਹਨ।

ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਵੀਜ਼ਨਿੰਗ ਪੋਰਟ 80 ਉੱਤੇ ਜਨਤਕ hello-world ਇਮੇਜਾਂ ਵਰਤਦੀ ਹੈ, ਤਾਂ ਜੋ ਇਹ
ਖਾਲੀ ਰਜਿਸਟਰੀ ਤੋਂ ਗੈਰ-ਮੌਜੂਦ ਇਮੇਜਾਂ ਖਿੱਚਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਨਾ ਕਰੇ। ਸੇਵਾ-ਵਿਸ਼ੇਸ਼ Bicep ਮੋਡੀਊਲ
ਅਤੇ ਪੈਰਾਮੀਟਰ ਫਾਈਲਾਂ ਇਨ੍ਹਾਂ ਦੀ ਥਾਂ ਬਣਾਈਆਂ ਇਮੇਜਾਂ ਅਤੇ ਐਪ ਪੋਰਟਾਂ ਲਗਾਉਂਦੀਆਂ ਹਨ/ਪ੍ਰੋਬਾਂ ਦੌਰਾਨ
`azd deploy`। ਮੁੱਖ ਪੈਰਾਮੀਟਰ ਬਾਅਦ ਦੀ ਪ੍ਰੋਵੀਜ਼ਨਿੰਗ ਲਈ ਪ੍ਰਕਾਸ਼ਿਤ ਇਮੇਜ ਨਾਂ ਬਰਕਰਾਰ ਰੱਖਦੇ ਹਨ।

ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਲਈ ਮੁੱਖ ਇਨਪੁੱਟ ਇਹੀ ਰਹਿੰਦੇ ਹਨ `environmentName`, `location`,
`apiGatewayImage`, ਅਤੇ `productServiceImage`। ਇਮੇਜ ਮੁੱਲ ਇਨ੍ਹਾਂ ਨਾਲ ਜੁੜਦੇ ਹਨ
`SERVICE_API_GATEWAY_IMAGE_NAME` ਅਤੇ `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
ਸੇਵਾ ਪੈਰਾਮੀਟਰ ਇਨ੍ਹਾਂ ਨੂੰ ਵਰਤਦੇ ਹਨ `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, ਅਤੇ `PRODUCT_SERVICE_HOST` ਆਉਟਪੁੱਟ। ਰਜਿਸਟਰੀ ਐਂਡਪੌਇੰਟ
ਹੈ `AZURE_CONTAINER_REGISTRY_ENDPOINT`; ਜਨਤਕ ਪੁਸ਼ਟੀ ਐਂਡਪੌਇੰਟ
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ਇੱਕ ਅੰਦਰੂਨੀ HTTPS URL ਹੈ।
ਕੋਈ ਨਵੇਂ ਯੂਜ਼ਰ-ਦਿੱਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜਾਂ ਪ੍ਰੋਵੀਜ਼ਨਿੰਗ ਪੈਰਾਮੀਟਰ ਨਹੀਂ ਹਨ।

## ਸੇਵਾਵਾਂ ਅਤੇ ਨੈੱਟਵਰਕਿੰਗ

| ਸੇਵਾ | ਉਪਲਬਧ ਐਂਡਪੌਇੰਟ | ਮੂਲ ਸਰੋਤ |
|---|---|---|
| ਗੇਟਵੇ | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 ਰੈਪਲਿਕਾ |
| ਉਤਪਾਦ | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 ਰੈਪਲਿਕਾ |

ਉਤਪਾਦ ਇਨਗ੍ਰੈੱਸ ਵਿੱਚ `external: false` ਅਤੇ `allowInsecure: false`ਹਨ। Bicep ਇਹ ਇੰਜੈਕਟ ਕਰਦਾ ਹੈ
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ਗੇਟਵੇ ਵਿੱਚ। HTTP ਰੀਡਾਇਰੈਕਟ ਕਰੇਗਾ;
HTTPS ਸੰਰਚਿਤ ਇਨਗ੍ਰੈੱਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ। ਛੋਟਾ DNS ਨਾਂ ਇਸ ਨਾਲ ਮੇਲ ਖਾਣਾ ਚਾਹੀਦਾ ਹੈ
**ਅਸਲ Container App ਨਾਂ ਨਾਲ**, ਨਾ ਕਿ ਤਾਰਕਿਕ ਸੇਵਾ ਕੁੰਜੀ ਨਾਲ `product-service`.
ਆਪਣੇ ਲੈਪਟਾਪ ਤੋਂ ਅੰਦਰੂਨੀ URL ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਨਾ ਕਰੋ।

ਗੇਟਵੇ ਉਤਪਾਦ ਕਾਲਾਂ ਲਈ ਪੰਜ ਸਕਿੰਟ ਦੀ ਸਮਾਂ-ਸੀਮਾ ਰੱਖਦਾ ਹੈ। ਗੁੰਮ ਉਤਪਾਦ ID
404 ਵਜੋਂ ਅੱਗੇ ਭੇਜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ; ਟ੍ਰਾਂਸਪੋਰਟ ਅਸਫਲਤਾਵਾਂ/ਅਤੇ ਬੈਕਐਂਡ ਦੀਆਂ ਹੋਰ ਅਸਫਲਤਾਵਾਂ 503 ਦਿੰਦੀਆਂ ਹਨ। ਗੇਟਵੇ
`/health` ਸਿਰਫ਼ ਗੇਟਵੇ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਬੈਕਐਂਡ ਦੀ ਉਪਲਬਧਤਾ ਦੀ ਨਹੀਂ।
ਜਵਾਬਾਂ ਵਿੱਚ ਬੈਕਐਂਡ ਪਤੇ ਜਾਂ ਅਪਵਾਦ ਦੇ ਵੇਰਵੇ ਸਾਹਮਣੇ ਨਹੀਂ ਆਉਂਦੇ। ਗਲਤ JSON
400 ਦਿੰਦਾ ਹੈ, ਹੱਦ ਤੋਂ ਵੱਡੀ JSON ਬਾਡੀ 413 ਦਿੰਦੀ ਹੈ, ਅਤੇ ਅਣਜਾਣ ਰੂਟ JSON 404 ਦਿੰਦੇ ਹਨ।

## ਫਾਈਲਾਂ ਅਤੇ ਸੰਰਚਨਾ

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

ਸਕੇਲਿੰਗ, CPU/ਮੈਮੋਰੀ, ਪੋਰਟ ਅਤੇ ਪ੍ਰੋਬ ਇੱਥੇ ਸੈੱਟ ਕੀਤੇ ਗਏ ਹਨ `infra/app/*.bicep`। ਇਨ੍ਹਾਂ
ਫਾਈਲਾਂ ਨੂੰ ਬਦਲੋ ਅਤੇ ਚਲਾਓ `azd up` ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਲਾਗੂ ਕਰਨ ਅਤੇ ਮੁੜ ਡਿਪਲੌਇ ਕਰਨ ਲਈ। ਇੱਥੇ ਕੋਈ
`GATEWAY_MAX_REPLICAS` ਵਾਤਾਵਰਣ-ਵੇਰੀਏਬਲ ਪੈਰਾਮੀਟਰ ਨਹੀਂ ਹੈ।

ਸਿਰਫ਼ ਕੋਡ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਲਈ:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node ਇਮੇਜ Node 26 LTS ਵਰਤਦੀ ਹੈ; Python ਇਮੇਜ Python 3.15 ਵਰਤਦੀ ਹੈ, ਜੋ ਪੂਰਾ ਕਰਦੀ ਹੈ
Microsoft OpenTelemetry 1.6.0 ਦੀ `Python >=3.10` ਲੋੜ। ਦੋਵੇਂ ਗੈਰ-ਰੂਟ ਯੂਜ਼ਰਾਂ ਵਜੋਂ ਚੱਲਦੀਆਂ ਹਨ ਅਤੇ ਬਾਈਂਡ ਕਰਦੀਆਂ ਹਨ
`0.0.0.0`। ਇਨਗ੍ਰੈੱਸ/ਪ੍ਰੋਬਾਂ ਪੋਰਟ 8080 (ਗੇਟਵੇ) ਅਤੇ 8000 (ਉਤਪਾਦ)ਵਰਤਦੀਆਂ ਹਨ।
ਨਿੱਜੀ ਇਮੇਜ ਖਿੱਚਣ ਲਈ ਰਜਿਸਟਰੀ-ਸੀਮਿਤ ਵੱਖਰੀਆਂ ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀਆਂ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, `AcrPull`,
ਰਜਿਸਟਰੀ ਐਡਮਿਨ ਪਾਸਵਰਡ ਨਹੀਂ। ਰਜਿਸਟਰੀ ਐਡਮਿਨ ਖਾਤਾ ਬੰਦ ਹੈ।

ਸਰੋਤ ਰਿਗ੍ਰੈਸ਼ਨ ਟੈਸਟਾਂ ਲਈ, ਸਥਾਨਕ ਤੌਰ ’ਤੇ Python 3.15 ਅਤੇ Node.js 26.12.1 ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ 26.x ਵਰਤੋ:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

ਉਮੀਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਕਿ ਛੇ ਉਤਪਾਦ ਟੈਸਟ ਅਤੇ ਅੱਠ Node ਟੈਸਟ ਨਤੀਜੇ ਪਾਸ ਹੋਣਗੇ। ਗੇਟਵੇ ਟੈਸਟ
ਸਥਾਨਕ ਟੈਸਟ ਬੈਕਐਂਡ ਵਰਤ ਕੇ ਟਾਈਮਆਉਟ, ਡਿਸਕਨੈਕਸ਼ਨ, ਬੈਕਐਂਡ 500,
404, ਗਲਤ ID, ਗਲਤ JSON ਅਤੇ ਹੱਦ ਤੋਂ ਵੱਡੇ ਇਨਪੁੱਟ ਸਮੇਤ ਜਾਂਚਦੇ ਹਨ। ਇਨ੍ਹਾਂ ਲਈ Azure
ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ। ਟੈਲੀਮੈਟਰੀ ਚਾਲੂ ਹੋਣ ਦੀਆਂ ਰਿਗ੍ਰੈਸ਼ਨ ਜਾਂਚਾਂ ਵੀ ਨਵੇਂ
ਪ੍ਰੋਸੈੱਸਾਂ ਵਿੱਚ ਅਸਲ SDK ਦੀ ਜਾਂਚ ਕਰਦੀਆਂ ਹਨ ਅਤੇ Azure ਨੂੰ ਭੇਜਣ ਦੀ ਥਾਂ ਸਪੈਨ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਇਕੱਠੇ ਕਰਦੀਆਂ ਹਨ।
ਸਹੀ ਸਥਿਰ ਰਿਲੀਜ਼ਾਂ, [ਵਰਜਨ ਅਤੇ HTTP ਟੈਸਟ ਗਾਈਡ](../README.md#versions-and-local-regression-checks)
ਅਧਿਕਾਰਤ ਸਰੋਤਾਂ ਅਤੇ ਵਿਕਲਪਿਕ ਪੈਕੇਜ-ਮਿਰਰ ਬਿਲਡ ਆਰਗੂਮੈਂਟਾਂ ਲਈ ਵੇਖੋ।

## Docker ਨਾਲ ਸਥਾਨਕ ਵਿਕਾਸ

ਇਸ ਉਦਾਹਰਨ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ। ਯੂਜ਼ਰ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਨੈੱਟਵਰਕ ਵਰਤੋ, **ਨਾ ਕਿ `localhost`
ਇੱਕ ਕੰਟੇਨਰ ਤੋਂ ਦੂਜੇ ਤੱਕ ਪਹੁੰਚਣ ਲਈ**:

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

ਉਮੀਦਿਤ ਨਤੀਜਾ: ਪੰਜ ਉਤਪਾਦ। HTTP ਸਿਰਫ਼ ਇਸ ਸਥਾਨਕ Docker ਨੈੱਟਵਰਕ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## ਨਿਗਰਾਨੀ

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` ਪੋਰਟਲ ਦ੍ਰਿਸ਼ ਖੋਲ੍ਹਦਾ ਹੈ; ਇਹ ਟਰਮੀਨਲ ਲੌਗ ਲਾਈਵ ਨਹੀਂ ਦਿਖਾਉਂਦਾ।
Node SDK ਨੂੰ ਸ਼ੁਰੂ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ **Express ਅਤੇ Axios ਲੋਡ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ**. ਐਪਲੀਕੇਸ਼ਨ
Insights 3.17.1 ਟੈਸਟ ਕੀਤੇ Node.js 26.15.0 ਰਨਟਾਈਮ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ (ਇਸਦੀ Node 26 ਇੰਜਣ
ਹੱਦ ਹੈ `^26.12.1`)। npm ਓਵਰਰਾਈਡ ਜਾਣ-ਬੁੱਝ ਕੇ ਇਸਦੇ ਐਕਸਪੋਰਟਰ ਨੂੰ ਰੱਖਦੇ ਹਨ
`1.0.0-beta.47`’ਤੇ, ਜੋ Azure Monitor 1.21.0 ਦੀ ਡਿਪੈਂਡੈਂਸੀ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਅਤੇ OpenTelemetry API ਨੂੰ
’ਤੇ `1.9.1`ਰੱਖਦੇ ਹਨ, ਜੋ SDK 2.x ਪੀਅਰ ਹੱਦ ਦੇ ਅੰਦਰ ਹੈ। ਐਕਸਪੋਰਟਰ `beta.48` SDK 3.x
ਡਿਪੈਂਡੈਂਸੀਆਂ ਲਿਆਉਂਦਾ ਹੈ; ਇਸ ਗ੍ਰਾਫ਼ ਵਿੱਚ API ਦੀਆਂ ਦੋਵੇਂ ਪੀੜ੍ਹੀਆਂ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦੇਣ ਨਾਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ
ਗਲਤੀਆਂ ਅਤੇ no-op tracer provider ਬਣਿਆ। ਜਦ ਤੱਕ
SDK ਅੱਪਡੇਟ ਟੈਲੀਮੈਟਰੀ ਚਾਲੂ ਵਾਲੀ ਰਿਗ੍ਰੈਸ਼ਨ ਜਾਂਚ ਪਾਸ ਨਾ ਕਰੇ, ਇਹ ਅਨੁਕੂਲਤਾ ਪਾਬੰਦੀਆਂ ਬਰਕਰਾਰ ਰੱਖੋ।
HTTP ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਓਵਰਰਾਈਡ ਇਸਨੂੰ ਪਿਨ ਕਰਦਾ ਹੈ `@opentelemetry/instrumentation-http` ਤੱਕ
`0.222.0` ਠੀਕ ਕਰਨ ਲਈ [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
ਇਹ ਰਿਲੀਜ਼ ਆਉਣ ਵਾਲੇ ਰਿਕਵੈਸਟ ਸਪੈਨਾਂ ਵਿੱਚੋਂ ਜਾਣੇ-ਪਛਾਣੇ ਸੰਵੇਦਨਸ਼ੀਲ ਕਵੇਰੀ ਪੈਰਾਮੀਟਰਾਂ, ਜਿਵੇਂ ਸਾਈਨ ਕੀਤੇ URL ਦੇ
ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਹਟਾਉਂਦੀ ਹੈ। ਟੈਲੀਮੈਟਰੀ ਰਿਗ੍ਰੈਸ਼ਨ ਇਸ
ਹਟਾਉਣ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ ਅਤੇ ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ ਕਵੇਰੀ ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ।

Node SDK ਗੇਟਵੇ ਰਿਕਵੈਸਟਾਂ/ਅਤੇ ਡਿਪੈਂਡੈਂਸੀਆਂ ਇਕੱਠੀਆਂ ਕਰਦਾ ਹੈ। Python ਸਮਰਥਿਤ
`microsoft-opentelemetry` distro ਵਰਤਦਾ ਹੈ, ਪੁਰਾਣਾ OpenCensus ਨਹੀਂ। Flask ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
ਆਟੋਮੈਟਿਕ Flask ਰਿਕਵੈਸਟ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ, ਸਮਰਥਿਤ ਡਿਪੈਂਡੈਂਸੀ
ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਲੌਗ ਸੰਰਚਿਤ ਕਰਦਾ ਹੈ। ਇੰਪੋਰਟ ਕਰੋ `Flask` **ਇਸ ਤੋਂ** ਬਾਅਦ:
ਇੰਸਟਰੂਮੈਂਟਰ ਇਸਨੂੰ ਬਦਲ ਦਿੰਦਾ ਹੈ `flask.Flask`; ਇਸ ਲਈ ਪਹਿਲਾਂ ਕੀਤਾ `from flask import Flask`
ਇੰਪੋਰਟ ਬਿਨਾਂ ਇੰਸਟਰੂਮੈਂਟ ਕੀਤੀ ਕਲਾਸ ਰੱਖਦਾ ਹੈ, ਭਾਵੇਂ ਲੌਗਿੰਗ ਅਤੇ HTTP ਡਿਪੈਂਡੈਂਸੀਆਂ ਕੰਮ ਕਰਦੀਆਂ ਹੋਣ।
distro ਇਹ ਪੜ੍ਹਦਾ ਹੈ
`APPLICATIONINSIGHTS_CONNECTION_STRING` ਵਾਤਾਵਰਣ ਤੋਂ, ਜਿਸਨੂੰ Bicep ਵੱਲੋਂ
Container Apps ਸੀਕ੍ਰੇਟ ਵਜੋਂ ਇੰਜੈਕਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਜੇ ਇਹ ਮੁੱਲ ਮੌਜੂਦ ਨਾ ਹੋਵੇ ਤਾਂ ਕੋਈ ਟੈਲੀਮੈਟਰੀ ਐਕਸਪੋਰਟਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਸਥਾਨਕ ਟੈਸਟ ਔਫਲਾਈਨ ਕੰਮ ਕਰਦੇ ਹਨ। Node ਅਤੇ Python ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਨੂੰ
ਮਿਆਰੀ ਟ੍ਰੇਸ ਸੰਦਰਭ ਅੱਗੇ ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ; Azure ਵਿੱਚ ਡਾਟਾ ਪਹੁੰਚਣ ਅਤੇ ਸੇਵਾਵਾਂ ਦਰਮਿਆਨ ਸੰਬੰਧ ਦੀ ਪੁਸ਼ਟੀ
ਲਈ ਫਿਰ ਵੀ ਡਿਪਲੌਇਮੈਂਟ ਜਾਂਚ ਲੋੜੀਂਦੀ ਹੈ।
ਆਉਣ ਵਾਲੇ HTTP SERVER ਸਪੈਨਾਂ ਵਿੱਚ ਇਹ ਭਰਿਆ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ

; ਬਾਹਰ ਜਾਣ ਵਾਲੇ HTTP CLIENT `requests`ਸਪੈਨਾਂ ਵਿੱਚ ਇਹ ਭਰਿਆ ਹੁੰਦਾ ਹੈ
। Python `dependencies`ਸੁਨੇਹੇ ਇਹ ਭਰਦੇ ਹਨ `logger.info` ਨਾ ਕਿ `traces`,
; ਭਾਵੇਂ ਉਨ੍ਹਾਂ ਦੇ ਟੈਕਸਟ ਵਿੱਚ “Request” ਲਿਖਿਆ ਹੋਵੇ। ਗੇਟਵੇ `requests`ਸੁਨੇਹੇ stdout ਲੌਗ ਹੀ ਰਹਿੰਦੇ ਹਨ; ਕੰਸੋਲ ਟੈਲੀਮੈਟਰੀ ਚਾਲੂ ਨਹੀਂ ਹੈ। ਸੈਂਪਲਿੰਗ ਅਤੇ `console.log`
ਡਾਟਾ ਪਹੁੰਚਣ ਵਿੱਚ ਦੇਰੀ ਕਾਰਨ ਇਨ੍ਹਾਂ ਟੇਬਲਾਂ ਵਿੱਚ ਕਤਾਰਾਂ ਦੀ ਗਿਣਤੀ ਬਰਾਬਰ ਹੋਣੀ ਲਾਜ਼ਮੀ ਨਹੀਂ।
ਜੇ ਰਨਟਾਈਮ
ਸੈੱਟ ਨਾ ਹੋਵੇ ਤਾਂ `OTEL_SERVICE_NAME` ਵਰਗਾ ਫਾਲਬੈਕ ਰੋਲ ਬਣਦਾ ਹੈ; ਸਿਰਫ਼ ਇਸਦਾ ਮਤਲਬ ਇਹ ਨਹੀਂ ਕਿ ਰਿਕਵੈਸਟ ਟ੍ਰੇਸਿੰਗ ਟੁੱਟੀ ਹੋਈ ਹੈ।
`unknown_service:python3.15`ਇਹ ਰਨਟਾਈਮ ਵੇਰੀਏਬਲ ਇਸ ਵੇਲੇ Bicep ਵੱਲੋਂ ਇੰਜੈਕਟ ਜਾਂ azd env ਤੋਂ ਮੈਪ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ।
Application Insights Logs ਵਿੱਚ ਰਿਕਵੈਸਟਾਂ ਬਣਾਓ ਅਤੇ ਜਾਂਚੋ:

Python ਐਪਲੀਕੇਸ਼ਨ ਸੁਨੇਹਿਆਂ ਲਈ:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

ਡਾਟਾ ਪਹੁੰਚਣ ਦੀ ਦੇਰੀ ਅਤੇ ਸੈਂਪਲਿੰਗ ਲਈ ਸਮਾਂ ਦਿਓ; ਰਿਕਵੈਸਟਾਂ ਦੀ ਬਿਲਕੁਲ ਸਹੀ ਗਿਣਤੀ ਜਾਂ

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ਪੱਕੀ ਲੈਟੈਂਸੀ ਦੀ ਉਮੀਦ ਨਾ ਕਰੋ। ਕੋਈ ਕਸਟਮ ਅਲਰਟ ਜਾਂ ਡੈਸ਼ਬੋਰਡ ਸੰਰਚਿਤ ਨਹੀਂ ਹਨ।
ਅਮਲੀ ਅਭਿਆਸ

## ਅਭਿਆਸ 1: ਕੈਟਾਲਾਗ ਬਦਲੋ

### ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ

**ਉਦੇਸ਼:** `src/product-service/main.py`.
**ਸੁਤੰਤਰ ਸੇਵਾ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨਾ।:** ਨਿਸ਼ਚਿਤ
ਸੂਚੀ ਵਿੱਚ Laptop ਦਾ ਸਟਾਕ 50 ਤੋਂ 49 ਕਰੋ, ਚਲਾਓ `products` ਅਤੇ ਫਿਰ ਬੇਨਤੀ ਕਰੋ
`azd deploy product-service`। `${GATEWAY_URL}/api/products/1`.

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ / HTTP 200 ਅਤੇ:** । 50 ਮੁੜ ਬਹਾਲ ਕਰੋ ਅਤੇ ਮੁੜ ਡਿਪਲੌਇ ਕਰੋ। `"stock":49`ਆਮ ਸਮੱਸਿਆ
**ਕੈਟਾਲਾਗ ਦੀ ਮਾਲਕ ਸੇਵਾ ਦੀ ਥਾਂ ਗੇਟਵੇ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰਨਾ।:** ਇਸ ਨਾਲ ਸਰੋਤ ਡਾਟਾ ਬਦਲਦਾ ਹੈ, ਸਥਾਈ ਇਨਵੈਂਟਰੀ ਡਾਟਾਬੇਸ ਨਹੀਂ।
ਅਭਿਆਸ 2: ਰੈਪਲਿਕਾ ਸੰਰਚਨਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

### ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ

**ਉਦੇਸ਼:** `infra/app/product-service.bicep`.
**ਆਟੋਸਕੇਲਿੰਗ ਬਾਰੇ ਅਟਕਲਾਂ ਲਗਾਏ ਬਿਨਾਂ ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਤਬਦੀਲੀ ਵੇਖਣਾ।:** ਬਦਲੋ
ਨੂੰ `minReplicas: 1` ’ਤੇ, ਚਲਾਓ `minReplicas: 2`ਅਤੇ ਫਿਰ: `azd up`।

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:** ਸੰਰਚਿਤ ਘੱਟੋ-ਘੱਟ ਗਿਣਤੀ 2 ਹੈ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ 10 ਹੀ ਰਹਿੰਦੀ ਹੈ।
ਘੱਟੋ-ਘੱਟ ਗਿਣਤੀ ਮੁੜ 1 ਕਰੋ ਅਤੇ ਚਲਾਓ `azd up`.
**ਆਮ ਸਮੱਸਿਆ:** `azd deploy` ਇਕੱਲਾ ਹੀ ਅਸੰਬੰਧਿਤ ਸਾਂਝੇ
ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ। `maxReplicas` ਨੂੰ ਅਸਫਲਤਾ ਦੀ ਨਕਲ ਵਜੋਂ ਸਿਫ਼ਰ ਨਾ ਕਰੋ।
ਇਸ ਨਾਲ ਸੰਰਚਨਾ ਦੀ ਪੁਸ਼ਟੀ ਹੁੰਦੀ ਹੈ, ਲੋਡ ਟੈਸਟ ਜਾਂ ਤੁਰੰਤ ਰੈਪਲਿਕਾ ਗਿਣਤੀ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ।

### ਅਭਿਆਸ 3: ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਸੇਵਾ-ਅਣਉਪਲਬਧਤਾ ਸੰਭਾਲ ਦੀ ਜਾਂਚ ਕਰੋ

**ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ:** ਉੱਪਰ ਦਿੱਤੇ ਦੋਵੇਂ ਸਥਾਨਕ Docker ਕੰਟੇਨਰ ਚੱਲ ਰਹੇ ਹਨ।
**ਉਦੇਸ਼:** ਬੈਕਐਂਡ ਅਸਫਲਤਾ ਅਤੇ ਗੁੰਮ ਉਤਪਾਦ ਵਿੱਚ ਫ਼ਰਕ ਪਛਾਣਨਾ।
ਸਿਰਫ਼ ਉਤਪਾਦ ਕੰਟੇਨਰ ਰੋਕੋ:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:** ਰੁਕੇ ਹੋਣ ਦੌਰਾਨ, ਗੇਟਵੇ 503 ਦਿੰਦਾ ਹੈ ਅਤੇ
`"error":"Product service unavailable"`; ਮੁੜ ਚਾਲੂ ਕਰਨ ਤੋਂ ਬਾਅਦ ਸੂਚੀ 200 ਦਿੰਦੀ ਹੈ।
ਲੋੜ ਪੈਣ ’ਤੇ ਸ਼ੁਰੂਆਤ ਦੀ ਥੋੜ੍ਹੀ ਦੇਰੀ ਤੋਂ ਬਾਅਦ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ।
**ਆਮ ਸਮੱਸਿਆ:** ਗੇਟਵੇ ਰੋਕਣ ਨਾਲ ਇੱਕ ਵੱਖਰੀ ਅਸਫਲਤਾ ਦੀ ਜਾਂਚ ਹੁੰਦੀ ਹੈ (—ਕੋਈ HTTP ਜਵਾਬ ਨਹੀਂ).

## ਲਾਗਤਾਂ ਅਤੇ ਉਤਪਾਦਨ ਦੀਆਂ ਕਮੀਆਂ

ਮੂਲ ਘੱਟੋ-ਘੱਟ ਰੈਪਲਿਕਾ ਕੰਪਿਊਟ ਨੂੰ ਚੱਲਦਾ ਰੱਖਦੀਆਂ ਹਨ। ਰਜਿਸਟਰੀ ਅਤੇ ਨਿਗਰਾਨੀ ਦੇ ਵੀ
ਖਰਚੇ ਹਨ। ਕੋਈ ਪ੍ਰਮਾਣਿਤ ਨਿਸ਼ਚਿਤ $50/ਮਹੀਨਾਵਾਰ ਕੁੱਲ ਨਹੀਂ: ਖੇਤਰੀ CPU/ਮੈਮੋਰੀ,
ਰੈਪਲਿਕਾ ਘੰਟਿਆਂ, ਬੇਨਤੀਆਂ, ਰਜਿਸਟਰੀ ਅਤੇ ਲੌਗ ਰੱਖਣ ਦੀ ਲਾਗਤ ਦਾ ਅੰਦਾਜ਼ਾ
[Azure ਕੀਮਤ ਕੈਲਕੁਲੇਟਰ](https://azure.microsoft.com/pricing/calculator/).
ਵਿੱਚ ਲਗਾਓ। ਸਿੱਖਣ ਲਈ ਬਣਾਏ ਸਰੋਤਾਂ ਨੂੰ ਜਲਦੀ ਮਿਟਾਓ।

ਉਤਪਾਦਨ ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ/ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ, ਸੀਮਿਤ ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀਆਂ,
ਸਥਾਈ ਡਾਟਾ, ਇਨਪੁੱਟ/ਅਤੇ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ, ਨਿਗਰਾਨੀ ਦੀ ਤਸਦੀਕ,
ਲੋਡ/ਅਤੇ ਅਸਫਲਤਾ ਟੈਸਟਿੰਗ, CI/CD, ਅਲਰਟ ਅਤੇ ਰਿਕਵਰੀ ਪ੍ਰਕਿਰਿਆਵਾਂ ਦੀ ਲੋੜ ਹੈ। ਆਰਡਰ
ਸੇਵਾ, ਕਤਾਰ ਜਾਂ ਡਾਟਾਬੇਸ ਜੋੜਨਾ ਇੱਕ ਵੱਖਰਾ ਲਾਗੂਕਰਨ ਕੰਮ ਹੈ, ਪੂਰਾ ਹੋਇਆ
ਅਭਿਆਸ ਜਾਂ ਇੱਥੇ ਪਹਿਲਾਂ ਤੋਂ ਉਪਲਬਧ ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਅਤੇ ਸਫ਼ਾਈ

- **ਪਹਿਲੀ ਪ੍ਰੋਵੀਜ਼ਨਿੰਗ ਦੌਰਾਨ ਇਮੇਜ ਨਹੀਂ ਮਿਲੀ:** ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ ਵਿੱਚ ਜਨਤਕ ਇਮੇਜ ਵਰਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ;
  ਮੁੱਖ ਇਮੇਜ ਪੈਰਾਮੀਟਰ ਦੇ ਮੂਲ ਮੁੱਲਾਂ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਮੋਡੀਊਲ ਮੈਪਿੰਗਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।
- **503 ਉਤਪਾਦ:** ਉਤਪਾਦ ਲੌਗ, ਇਮੇਜ ਰੀਵਿਜ਼ਨ ਅਤੇ ਇੰਜੈਕਟ ਕੀਤੇ ਅੰਦਰੂਨੀ HTTPS URL ਦੀ ਜਾਂਚ ਕਰੋ।
- **404 ਅਣਉਮੀਦ ਰਸਤਾ:** ਉਤਪਾਦ API ਸਿਰਫ਼ ਪੜ੍ਹਨਯੋਗ ਹੈ; ਮੌਜੂਦ ਨਾ ਹੋਣ ਵਾਲੇ CRUD ਹੈਂਡਲਰ ਦੀ ਥਾਂ ਰੂਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।
- **ਟੈਲੀਮੈਟਰੀ ਨਹੀਂ:** ਰਨਟਾਈਮ ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ ਨੂੰ ਉਜਾਗਰ ਕੀਤੇ ਬਿਨਾਂ ਜਾਂਚੋ ਅਤੇ
  ਡਾਟਾ ਪਹੁੰਚਣ ਲਈ ਸਮਾਂ ਦਿਓ। ਸ਼ੁਰੂਆਤ ਤੋਂ ਪਹਿਲਾਂ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਕਨੈਕਸ਼ਨ-ਸਟ੍ਰਿੰਗ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ
  ਮੌਜੂਦ ਹੈ; ਸਥਾਨਕ ਰਨ ਵਿੱਚ ਜਾਣ-ਬੁੱਝ ਕੇ ਟੈਲੀਮੈਟਰੀ ਬੰਦ ਰਹਿੰਦੀ ਹੈ।
  SDK ਦੀ ਸ਼ੁਰੂਆਤ ਨੂੰ ਫ੍ਰੇਮਵਰਕ ਇੰਪੋਰਟਾਂ ਤੋਂ ਪਹਿਲਾਂ ਰੱਖੋ ਅਤੇ ਕਮਿਟ ਕੀਤੀ ਲੌਕਫਾਈਲ ਨੂੰ
  ਸਮੇਤ `npm ci`ਇੰਸਟਾਲ ਕਰੋ; OpenTelemetry API ਦੀਆਂ ਮਿਲੀਆਂ-ਜੁਲੀਆਂ ਪੀੜ੍ਹੀਆਂ Node ਪ੍ਰੋਵਾਈਡਰ ਨੂੰ ਚੁੱਪਚਾਪ ਬੰਦ ਕਰ ਸਕਦੀਆਂ ਹਨ।
  ਸਿਰਫ਼ ਲੌਗ ਟ੍ਰੇਸ Flask ਰਿਕਵੈਸਟ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਸਾਬਤ ਨਹੀਂ ਕਰਦੇ।

ਇਸ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਤੋਂ:

```bash
azd down
```

ਮਿਟਾਉਣ ਦੇ ਪ੍ਰੌੰਪਟਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਮਰਪਿਤ ਸਰੋਤ ਸਮੂਹ ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ।

[ਪਿਛਲਾ: Flask API](../../../../../examples/container-app/simple-flask-api) · [ਅਗਲਾ: ਡਾਟਾਬੇਸ ਐਪ](../../../../../examples/database-app) ·
[AI ਵਿਕਾਸ](../../../docs/chapter-02-ai-development/README.md) ·
[ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ](../../../README.md) · [ਸਮੱਸਿਆ ਦੀ ਰਿਪੋਰਟ ਕਰੋ](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->