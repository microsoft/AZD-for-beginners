# ಎರಡು-ಸೇವಾಸ್ವರೂಪ ಮೈಕ್ರೋಸೇವೆಗಳು — ಅಜ್ಯೂರ್ ಕಂಟೈನರ್ ಅಪ್ಸ್

**ಮಟ್ಟ:** ಮಧ್ಯಮ · **ಸಮಯ:** ಸೆಟ್ ಅಪ್ ಸೇರಿದಂತೆ 45–60 ನಿಮಿಷಗಳು

ಈ ತರಬೇತಿ نمೂನೆ ಒಂದು **Node.js API ಗೇಟ್ವೇ** ಮತ್ತು ಒಂದು **ಓದಲು ಮಾತ್ರ Python
ಉತ್ಪನ್ನ ಸೇವೆ** ಅನ್ನು ಅಳವಡಿಸಿದೆ. ಮೂಲ, ಡೋಕರ್ ಫೈಲ್‌ಗಳು, ಬೈಸಪ್ ಮತ್ತು azd ಕನ್ಫಿಗರೇಶನ್ ಸೇರಿವೆ.
ಇದು ಉತ್ಪಾದನಾ-ದುರೀಕರಣ ವ್ಯವಸ್ಥೆಯಾಗಿರಲ್ಲ.

## ನೀವು ಕಲಿಯುವದು

- ಎರಡು ಸೇವೆಗಳನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ನಿಯೋಜಿಸಿ.
- ಆಂತರಿಕ ಬ್ಯಾಕ್‌ಎಂಡ್ FQDN ಅನ್ನು HTTPS ಮೂಲಕ ಬಳಸಿ.
- ಯಶಸ್ಸು, ಕಂಡುಬರುವುದಿಲ್ಲ ಹಾಗೂ ಸೇವೆ ಲಭ್ಯವಿಲ್ಲದ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.
- ದೂರವಾಣಿ ಸಂವೇದನೆ ಮತ್ತು ಸ್ವತಂತ್ರ ಪರಿಮಾಣ ನಿಯಂತ್ರಣಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

ಉತ್ಪನ್ನ ಕ್ಯಾಟಲಾಗ್ ಒಂಭತ್ತು ನಿಗದಿತ ಉತ್ಪನ್ನಗಳನ್ನು ಸ್ಮೃತಿಯಲ್ಲಿ ಹೊಂದಿದೆ. **ಯಾವುದೇ POST,
PUT ಅಥವಾ DELETE ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು**, ಡೇಟಾಬೇಸ್, ಸರ್ವಿಸ್ ಬಸ್, ಆರ್ಡರ್/ಬಳಕೆದಾರ/ಮಾಹಿತಿ ಸೇವೆ,
C# ಅಥವಾ Go ಕೋಡ್ ಇಲ್ಲ. ಅವು ಭವಿಷ್ಯ ಅಭಿವೃದ್ಧಿ ಯೋಚನೆಗಳು, ಇದೀಗ ಸೇರಿಲ್ಲ.
ಗೇಟ್ವೇ ಬಳಕೆದಾರರನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ; ಆಂತರಿಕ ಇನ್ಗ್ರೆಸ್ಸ್ ಅಪ್ಲಿಕೇಶನ್ ಅನುಮತಿ ಬದಲಾವಣೆ ಅಲ್ಲ.


## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪೂರ್ಣಗೊಳಿಸಿ [ಒಂದೇ Flask API ಅನ್ನು](../../../../../examples/container-app/simple-flask-api) ಮೊದಲು.
ಪ್ರಸ್ತುತ ಸ್ಥಿರ azd ಅನ್ನು ಸ್ಥಾಪಿಸಿ (2026-12-10 ರಂದು ಪರಿಶೀಲಿಸಲಾದ ಬಿಡುಗಡೆ: 1.40.1), Azure CLI,
ಮತ್ತು ಡೀಮನ್ ಚಾಲನೆಯಲ್ಲಿರುವ Docker. ನಿಮಗೆ Azure subscription, ಸಂಪನ್ಮೂಲ
ರಚನೆ ಮತ್ತು ಪಾತ್ರ ನಿಯೋಜನೆ ಅನುಮತಿಗಳು, ಹಾಗೂ Container Apps ಪ್ರಾದೇಶಿಕ quota ಅಗತ್ಯವಿದೆ.

```bash
azd version
az version
docker info
azd auth login
az login
```

ಎರಡೂ CLI ಸಾಧನಗಳಲ್ಲಿ ಒಂದೇ ಸಬ್ಸ್ಕ್ರಿಪ್ಷನ್ ಬಳಸಿ. ಕೆಳಗಿನ ಆಜ್ಞೆಗಳು Bash ಅನ್ನು ಬಳಸುತ್ತವೆ.

## ನಿಯೋಜನೆಮಾಡಿ ಮತ್ತು ಪರಿಶೀಲಿಸಿ

ಸಂಗ್ರಹ ರುಟ್‌ನಿಂದ:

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

**ಯಶಸ್ಸು:** ಆರೋಗ್ಯ 200; ಪಟ್ಟಿ 200 ಮತ್ತು **ಐದು** ಉತ್ಪನ್ನಗಳೊಂದಿಗೆ; ಉತ್ಪನ್ನ 1 ಲ್ಯಾಪ್ಟಾಪ್
ಬೆಲೆ 999.99 ಮತ್ತು ಸ್ಟಾಕ್ 50; незನವು ಉತ್ಪನ್ನ 404 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.
ವಿವರಣೆಗಳು ಪ್ರತಿಕ್ರಿಯೆಗಳಲ್ಲಿ ಸೇರಿವೆ; ಸಮಯ ಗುರುತುಗಳು ವೈವಿಧ್ಯಮಯವಾಗಿರುತ್ತವೆ.

ಪ್ರಾರಂಭಿಕ ವ್ಯವಸ್ಥೆ ಸಾರ್ವಜನಿಕ hello-world ಚಿತ್ರಗಳನ್ನು ಪೋರ್ಟ್ 80 ರಲ್ಲಿ ಬಳಸುತ್ತದೆ ಆದ್ದರಿಂದ ಅದು ಖಾಲಿ ರೆಜಿಸ್ಟ್ರೀದಿಂದ ಅಸ್ತಿತ್ವದಲ್ಲ olmayan ಚಿತ್ರಗಳನ್ನು ಎಳೆದುಕೊಳ್ಳಲು ಪ್ರಯತ್ನಿಸುವುದಿಲ್ಲ.
ಸೇವಾ-ನಿರ್ದಿಷ್ಟ ಬೈಸೆಪ್ ಮೋಡ್ಯೂಲ್‌ಗಳು
ಮತ್ತು ಪರಿಮಾಣ ಫೈಲ್ಗಳು ಅವುಗಳನ್ನು ನಿರ್ಮಿತ ಚಿತ್ರಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಪೋರ್ಟ್‌ಗಳು/ಪ್ರೊಬ್‌ಗಳೊಂದಿಗೆ ಬದಲಿಸುತ್‌ವೆ
`azd deploy` ಸಮಯದಲ್ಲಿ. ಮುಖ್ಯ ಪರಿಮಾಣಗಳು ನಂತರದ ಒದಗಿಸಲು ಪ್ರಕಟಿತ ಚಿತ್ರದ ಹೆಸರುಗಳನ್ನು ಕಾಯ್ದುಕೊಳ್ಳುತ್ತವೆ.

ಸಂಯೋಜನೆಗಾಗಿ, ಮುಖ್ಯ ಇನ್‌ಪುಟ್‌ಗಳು ಇನ್ನೂ `environmentName`, `location`,
`apiGatewayImage`, ಮತ್ತು `productServiceImage`. ಚಿತ್ರದ ಮೌಲ್ಯಗಳು ಇದಕ್ಕೆ ಬದ್ಧವಾಗುತ್ತವೆ
`SERVICE_API_GATEWAY_IMAGE_NAME` ಮತ್ತು `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
ಸೇವೆಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು ಬಳಸುವವು `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, ಮತ್ತು `PRODUCT_SERVICE_HOST` ಔಟ್‌ಪುಟ್‌ಗಳು. ರಿಜಿಸ್ಟ್ರಿ ಎಂಡ್‌ಪಾಯಿಂಟ್
ಎಂದರೆ `AZURE_CONTAINER_REGISTRY_ENDPOINT`; ಸಾರ್ವಜನಿಕ ಪರಿಶೀಲನಾ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಎಂದರೆ
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ಆಂತರಿಕ HTTPS URL ಆಗಿದೆ.
ಬಳಕೆದಾರರು ಒದಗಿಸುವ ಹೊಸ ರುಜುವಾತುಗಳು ಅಥವಾ ಪ್ರೊವಿಷನಿಂಗ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಲ್ಲ.

## ಸೇವೆಗಳು ಮತ್ತು ನೆಟ್‌ವರ್ಕಿಂಗ್

| ಸೇವೆ | ಬಹಿರಂಗಗೊಳಿಸಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು | ಡೀಫಾಲ್ಟ್ ಸಂಪನ್ಮೂಲಗಳು |
|---|---|---|
| ಗೇಟ್‌ವೇ | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 ನಕಲೆಗಳು |
| ಉತ್ಪನ್ನ | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 ನಕಲೆಗಳು |

ಉತ್ಪನ್ನ ಪ್ರವೇಶದಲ್ಲಿ `external: false` ಮತ್ತು `allowInsecure: false` ಇವೆ. ಬೈಸೆಪ್ ಗೇಟ್‌ವೇಗೆ
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ಸೆರೆಯುತ್ತದೆ. HTTP ಇರುತ್ತದೆ
ರಿಡೈರೆಕ್ಟ್; HTTPS ಸ್ಥಳೀಯವಾಗಿ ಸಂರಚಿತ ಇಂಗ್ರೆಸ್ಸ್‌ಗೆ ಹೊಂದಿಕೊಳ್ಳುತ್ತದೆ. ಒಂದು ಚುಟುಕಿನ DNS ಹೆಸರು
**ವಾಸ್ತವಿಕ ಕಂಟೈನರ್ ಆಪ್ ಹೆಸರಿಗೆ** ಹೊಂದಬೇಕು, ಲಾಜಿಕಲ್ ಸರ್ವಿಸ್ ಕೀಅನ್ನು ಅಲ್ಲ `product-service`.
ನಿಮ್ಮ ಲ್ಯಾಪ್‌ಟಾಪಿನಿಂದ ನೇರವಾಗಿ ಒಳಗಿನ URL ಅನ್ನು ಕರೆ ನಡೆಸಲು ಪ್ರಯತ್ನಿಸಬೇಡಿ.

ಉತ್ಪನ್ನ ಕರೆಗಳಿಗಾಗಿ ಗೇಟ್‌ವೇಗೆ ಐದು ಸೆಕೆಂಡುಗಳ ಕಾಲಮಿತಿ ಇದೆ. ಉತ್ಪನ್ನ IDಗಳು ಕಾಣೆಯಾಗಿದ್ದರೆ
404 ಆಗಿ ಮುಂದಕ್ಕೆ ಸಾಗುತ್ತವೆ; ಸಾರಿಗೆ ವೈಫಲ್ಯಗಳು/ಇತರ ಬ್ಯಾಕೆಂಡ್ ವೈಫಲ್ಯಗಳು 503 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ. ಗೇಟ್‌ವೇ
`/health` ಗೇಟ್‌ವೇಯನ್ನು ಮಾತ್ರ ಪರಿಶೀಲಿಸುತ್ತದೆ, ಬ್ಯಾಕೆಂಡ್ ಲಭ್ಯತೆಯನ್ನು ಅಲ್ಲ.
ಪ್ರತಿಕ್ರಿಯೆಗಳು ಬ್ಯಾಕೆಂಡ್ ವಿಳಾಸಗಳನ್ನು ಅಥವಾ ವಿನಾಯಿತಿ ವಿವರಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸುವುದಿಲ್ಲ. ದೋಷಪೂರಿತ JSON
400 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಅತಿದೊಡ್ಡ JSON ಬಾಡಿ 413 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಮತ್ತು ಅಪರಿಚಿತ ಮಾರ್ಗಗಳು JSON 404 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ.

## ಕಡತಗಳು ಮತ್ತು ಸಂರಚನೆ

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

ಮಾಪನ, CPU/ಸ্মರಣೆ, ಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ಪ್ರೊಬ್‌ಗಳನ್ನು `infra/app/*.bicep` ನಲ್ಲಿ ಸೆಟ್ ಮಾಡಲಾಗಿದೆ. ಅವುಗಳನ್ನು ಬದಲಾಗಿದೆ
ಫೈಲ್‌ಗಳನ್ನು ಬದಲಿಸಿ ಮತ್ತು ಮೂಲಸೌಕರ್ಯವನ್ನು ಅನ್ವಯಿಸಲು ಮತ್ತು ಮರುವಿತರಣಾ ಮಾಡಲು `azd up` ಅನ್ನು ಚಾಲನೆ ಕಾರ್ಯಗತಗೊಳಿಸಿ. ಈ ಮಾದರಿಯಲ್ಲಿ
`GATEWAY_MAX_REPLICAS` ಪರಿಸರ-ಚರವಾಗಿ ಯಾವುದೇ ಪರಿಮಿತಿ ಇಲ್ಲ.

ಕೋಡ್-ಮಾತ್ರ ಬದಲಾವಣೆಗಳಿಗೆ:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node ಇಮೇಜ್ Node 26 LTS ಅನ್ನು ಬಳಸುತ್ತದೆ; Python ಇಮೇಜ್ Python 3.15 ಅನ್ನು ಬಳಸುತ್ತದೆ, ಇದು
Microsoft OpenTelemetry 1.6.0 ರ `Python >=3.10` ಅವಶ್ಯಕತೆಯನ್ನು ಪೂರೈಸುತ್ತದೆ. ಎರಡೂ root ಅಲ್ಲದ ಬಳಕೆದಾರರಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ ಮತ್ತು
`0.0.0.0`. Ingress/ಪ್ರೋಬ್‌ಗಳು 8080 ಪೋರ್ಟ್ ಅನ್ನು ಬಳಸುತ್ತವೆ (ಗೇಟ್‌ವೇ) ಮತ್ತು 8000 (ಉತ್ಪನ್ನ)ಗಳಿಗೆ, ಕ್ರಮವಾಗಿ.
ಖಾಸಗಿ ಇಮೇಜ್‌ಗಳನ್ನು ಪಡೆಯಲು, ರಿಜಿಸ್ಟ್ರಿ-ವ್ಯಾಪ್ತಿಯ ಪ್ರತ್ಯೇಕ ನಿರ್ವಹಿತ ಗುರುತುಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ `AcrPull`,
ರಿಜಿಸ್ಟ್ರಿ ನಿರ್ವಾಹಕರ ಪಾಸ್‌ವರ್ಡ್‌ಗಳನ್ನು ಅಲ್ಲ. ರಿಜಿಸ್ಟ್ರಿ ನಿರ್ವಾಹಕರ ಖಾತೆಯನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ.

ಮೂಲ ಕೋಡ್ ರಿಗ್ರೆಶನ್ ಪರೀಕ್ಷೆಗಳಿಗಾಗಿ, ಸ್ಥಳೀಯವಾಗಿ Python 3.15 ಮತ್ತು Node.js 26.12.1 ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೊಸ 26.x ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿ:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

ನಿರೀಕ್ಷಿತ: ಆರು ಉತ್ಪನ್ನ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಎಂಟು Node ಪರೀಕ್ಷಾ ಫಲಿತಾಂಶಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ. Gateway ಪರೀಕ್ಷೆಗಳು
ಸ್ಥಳೀಯ ಪರೀಕ್ಷಾ ಬ್ಯಾಕೆಂಡ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ; ಇದರಲ್ಲಿ timeout, disconnection, backend 500,
404, ಅಮಾನ್ಯ IDs, ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ JSON ಮತ್ತು ಮಿತಿಮೀರಿದ ಇನ್‌ಪುಟ್ ಸೇರಿವೆ. ಅವುಗಳಿಗೆ Azure
ಪ್ರಮಾಣೀಕರಣ ವಿವರಗಳ ಅಗತ್ಯವಿಲ್ಲ. ಸಕ್ರಿಯಗೊಳಿಸಿದ telemetry ಹಿಂಜರಿಕೆ ಪರೀಕ್ಷೆಗಳು ನೈಜ SDKಗಳನ್ನು ಹೊಸ
ಪ್ರಕ್ರಿಯೆಗಳಲ್ಲಿ ಪರೀಕ್ಷಿಸುತ್ತವೆ; Azureಗೆ ಕಳುಹಿಸುವ ಬದಲು spans ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ದಾಖಲಿಸುತ್ತವೆ.
ಇದನ್ನು ನೋಡಿ [ಆವೃತ್ತಿ ಮತ್ತು HTTP ಪರೀಕ್ಷಾ ಮಾರ್ಗದರ್ಶಿ](../README.md#versions-and-local-regression-checks)
ನಿಖರವಾದ ಸ್ಥಿರ ಆವೃತ್ತಿಗಳು, ಅಧಿಕೃತ ಮೂಲಗಳು ಮತ್ತು ಐಚ್ಛಿಕ package-mirror ನಿರ್ಮಾಣ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗಾಗಿ.

## ಡಾಕರ್‌ನೊಂದಿಗೆ ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿ

ಈ ಉದಾಹರಣಾ ಡೈರೆಕ್ಟರಿಯಿಂದ ಚಲಾಯಿಸಿ. ಬಳಕೆದಾರನಿಗ verlor ಅಲ್ಲದೆ ಜಾಲವನ್ನು ಬಳಸಿ, **ಎರಡು ಕಂಟೈನರ್‍ಗಳ ನಡುವಣ ಸಂಪರ್ಕಕ್ಕಾಗಿ `localhost`
ಬಳಸದಿರಿ**:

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

ನಿರೀಕ್ಷಿತ: ಐದು ಉತ್ಪನ್ನಗಳು. HTTP ಅನ್ನು ಈ ಸ್ಥಳೀಯ ಡೊಕರ್ ನೆಟ್ವರ್ಕ್ ಗಾಗಿ ಮಾತ್ರ ಬಳಸಲಾಗುತ್ತದೆ.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## ಮೇಲ್ವಿಚಾರಣೆ

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` ಇದು ಪೋರ್ಟಲ್ ವೀಕ್ಷಣೆಯನ್ನು ತೆರೆಯುತ್ತದೆ; ಇದು ಟರ್ಮಿನಲ್ ಲಾಗ್‌ಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡುವುದಿಲ್ಲ.
Node SDK ಅನ್ನು ಪ್ರಾರಂಭಿಸಬೇಕು **Express ಮತ್ತು Axios ಲೋಡ್ ಆಗುವ ಮೊದಲು**. Application
Insights 3.17.1 ಪರೀಕ್ಷಿಸಲಾದ Node.js 26.15.0 ರನ್‌ಟೈಮ್‌ಗೆ ಬೆಂಬಲ ನೀಡುತ್ತದೆ (ಅದರ Node 26 ಎಂಜಿನ್
ಆವೃತ್ತಿ ವ್ಯಾಪ್ತಿ `^26.12.1`). npm overrides ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಅದರ exporter ಅನ್ನು ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡುತ್ತವೆ
`1.0.0-beta.47`, Azure Monitor 1.21.0 ಅವಲಂಬನೆಗೆ ಹೊಂದಿಕೆಯಾಗುವಂತೆ, ಮತ್ತು OpenTelemetry API
ಆವೃತ್ತಿ `1.9.1`, SDK 2.x peer ವ್ಯಾಪ್ತಿಯೊಳಗೆ. Exporter `beta.48` SDK 3.x ಅವಲಂಬನೆಗಳನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ;
ಈ ಗ್ರಾಫ್‌ನಲ್ಲಿ ಎರಡೂ API ತಲೆಮಾರುಗಳಿಗೆ ಅವಕಾಶ ನೀಡುವುದರಿಂದ ನೋಂದಣಿ
ದೋಷಗಳು ಮತ್ತು no-op tracer provider ಉಂಟಾದವು. ಈ ಹೊಂದಾಣಿಕೆ ನಿರ್ಬಂಧಗಳನ್ನು
ಸಕ್ರಿಯಗೊಳಿಸಿದ telemetry regression ಪರೀಕ್ಷೆಯಲ್ಲಿ SDK ಅಪ್‌ಡೇಟ್ ಉತ್ತೀರ್ಣವಾಗುವವರೆಗೆ ಉಳಿಸಿಕೊಳ್ಳಿ.
HTTP instrumentation override ಪಿನ್ ಮಾಡುತ್ತದೆ `@opentelemetry/instrumentation-http` ಗೆ
`0.222.0` ಸರಿಪಡಿಸಲು [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
ಈ ಬಿಡುಗಡೆಯು ಸಹಿ ಮಾಡಲಾದ URL
ರುಜುವಾತುಗಳಂತಹ ತಿಳಿದಿರುವ ಸೂಕ್ಷ್ಮ query ನಿಯತಾಂಕಗಳನ್ನು ಒಳಬರುವ request spans ನಿಂದ ಮರೆಮಾಡುತ್ತದೆ. telemetry regression ಈ
ಸೂಕ್ಷ್ಮವಲ್ಲದ query ನಿಯತಾಂಕಗಳನ್ನು ಉಳಿಸಿಕೊಂಡೇ ಮರೆಮಾಡುವಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

Node SDK ಗೇಟ್‌ವೇ ವಿನಂತಿಗಳನ್ನು ಸಂಗ್ರಹಿಸುತ್ತದೆ/ಅವಲಂಬನೆಗಳನ್ನು. Python ಬೆಂಬಲಿತ
`microsoft-opentelemetry` distro ಅನ್ನು ಬಳಸುತ್ತದೆ, ನಿವೃತ್ತಿಗೊಳಿಸಲಾದ OpenCensus ಅನ್ನು ಅಲ್ಲ. Flask ರಚಿಸುವ ಮೊದಲು,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
ಸ್ವಯಂಚಾಲಿತ Flask ವಿನಂತಿ instrumentation, ಬೆಂಬಲಿತ dependency instrumentation ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಲಾಗ್‌ಗಳನ್ನು ಸಂರಚಿಸುತ್ತದೆ. ಆಮದುಮಾಡಿ
ಆಮದುಮಾಡಿ `Flask` **ನಂತರ** ಆ ಕರೆಯ:
instrumentor ಬದಲಾಯಿಸುತ್ತದೆ `flask.Flask`, ಆದ್ದರಿಂದ ಅದಕ್ಕೂ ಮುಂಚಿನ `from flask import Flask`
ಲಾಗಿಂಗ್ ಮತ್ತು HTTP ಅವಲಂಬನೆಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸಿದರೂ, instrument ಮಾಡದ ವರ್ಗವನ್ನೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ.
distro ಓದುತ್ತದೆ
`APPLICATIONINSIGHTS_CONNECTION_STRING` ಪರಿಸರದಿಂದ, ಇದನ್ನು Bicep ಮೂಲಕ Container Apps ರಹಸ್ಯವಾಗಿ ಸೇರಿಸಲಾಗುತ್ತದೆ.
Bicep ಮೂಲಕ Container Apps ರಹಸ್ಯವಾಗಿ. ಆ ಮೌಲ್ಯ ಇಲ್ಲದಿದ್ದಾಗ ಯಾವುದೇ telemetry exporter ಪ್ರಾರಂಭವಾಗುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಗಳು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ. Node ಮತ್ತು Python instrumentation ಮಾಡಬೇಕಾದದ್ದು
ಪ್ರಮಾಣಿತ trace context ಅನ್ನು ಹರಡುವುದು; Azure ingestion ಮತ್ತು ಸೇವೆಗಳ ನಡುವಿನ ಪರಸ್ಪರ ಸಂಬಂಧಕ್ಕೆ
ಇನ್ನೂ ನಿಯೋಜನಾ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ.
ಇನ್ನೂ ನಿಯೋಜನಾ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ.

ಒಳಬರುವ HTTP SERVER ಸ್ಪ್ಯಾನ್‌ಗಳು ದಾಖಲಾಗಬೇಕಾದ ಕೋಷ್ಟಕ `requests`; ಹೊರಹೋಗುವ HTTP CLIENT
ಸ್ಪ್ಯಾನ್‌ಗಳು ದಾಖಲಾಗುವ ಕೋಷ್ಟಕ `dependencies`. Python `logger.info` ಸಂದೇಶಗಳು ದಾಖಲಾಗುವ ಕೋಷ್ಟಕ `traces`,
ಅಲ್ಲ `requests`, ಅವುಗಳ ಪಠ್ಯದಲ್ಲಿ “Request” ಎಂದು ಇದ್ದರೂ. Gateway `console.log`
ಸಂದೇಶಗಳು stdout ಲಾಗ್‌ಗಳಾಗಿಯೇ ಉಳಿಯುತ್ತವೆ; console telemetry ಸಕ್ರಿಯಗೊಳಿಸಿಲ್ಲ. ಸ್ಯಾಂಪ್ಲಿಂಗ್ ಮತ್ತು
ingestion ವಿಳಂಬದಿಂದಾಗಿ ಈ ಕೋಷ್ಟಕಗಳಲ್ಲಿ ಸಾಲುಗಳ ಸಂಖ್ಯೆ ಒಂದೇ ಆಗಿರಬೇಕೆಂದಿಲ್ಲ.
ಸೆಟ್ ಮಾಡದ runtime `OTEL_SERVICE_NAME` ಇದರಿಂದ ಉದಾಹರಣೆಗೆ ಒಂದು fallback role ದೊರೆಯುತ್ತದೆ
`unknown_service:python3.15`; ಇದೊಂದರಿಂದಲೇ request tracing ಮುರಿದಿದೆ ಎಂದರ್ಥವಲ್ಲ.
ಆ runtime ವೇರಿಯಬಲ್ ಅನ್ನು ಪ್ರಸ್ತುತ Bicep ಮೂಲಕ inject ಮಾಡಲಾಗುವುದಿಲ್ಲ ಅಥವಾ azd env ನಿಂದ ಮ್ಯಾಪ್ ಮಾಡಲಾಗುವುದಿಲ್ಲ.

ಅಪ್ಲಿಕೇಶನ್ ಇನ್ಸೈಟ್ಸ್ ಲಾಗ್‌ಗಳಲ್ಲಿ, ವಿನಂತಿಗಳನ್ನು ರಚಿಸಿ ಮತ್ತು ಪರಿಶೀಲಿಸಿ:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

ಪೈಥಾನ್ ಅಪ್ಲಿಕೇಶನ್ ಸಂದೇಶಗಳಿಗಾಗಿ:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ಜೀರ್ಣೋತ್ಪಾದನೆ ವಿಳಂಬ ಮತ್ತು ಸ್ಯಾಂಪ್ಲಿಂಗ್‌ಗೆ ಅವಕಾಶ ನೀಡಿ; ನಿಖರ ವಿನಂತಿ ಎಣಿಕೆ ಅಥವಾ ಖಚಿತತೆಯ ದೈರ್ಘ್ಯ ನಿರೀಕ್ಷಿಸಬೇಡಿ.
ಯಾವುದೇ ಕಸ್ಟಮ್ ಅಲರ್ಟ್‌ಗಳು ಅಥವಾ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳು ಸಂರಚಿಸಲಾಗಿದೆ ಇಲ್ಲ.

## ಪ್ರಾಯೋಗಿಕ ವ್ಯಾಯಾಮಗಳು

### ವ್ಯಾಯಾಮ 1: ಕ್ಯಾಟಲಾಗ್‌ನ್ನು ತಿದ್ದುಪಡಿ ಮಾಡಿ

**ಪ್ರಾರಂಭಿಕ ಬಿಂದುವು:** `src/product-service/main.py`.
**ಗುರಿ:** ಸ್ವತಂತ್ರ ಸೇವಾ ನಿಯೋಜನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ.
ಪ್ರತಿಷ್ಠಿತ `products` ಪಟ್ಟಿ‌ನಲ್ಲಿ ಲ್ಯಾಪ್ಟಾಪಿನ ಷೇರುಗಳನ್ನು 50ರಿಂದ 49ಕ್ಕೆ ಬದಲಿಸಿ,
`azd deploy product-service` ಅನ್ನು ಚಾಲನೆ ಮಾಡಿ, ನಂತರ `${GATEWAY_URL}/api/products/1` ಕೇಳಿ.

**ಯಶಸ್ಸಿನ ಮಾನದಂಡ / ಪರಿಹಾರ:** `"stock":49` ಸಹಿತ HTTP 200. 50 ಅನ್ನು ಮರುಸ್ಥಾಪಿಸಿ ಮತ್ತು ಪುನಃ ನಿಯೋಜಿಸಿ.
**ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆ:** ಕ್ಯಾಟಲೋಗ್ಗೆ ಸಂಬಂಧಿಸಿದ ಸೇವೆಯನ್ನು ಬದಲಾಗಿ ಗೇಟ್ವೆಯನ್ನು ಸಂಪಾದಿಸುವುದು.
ಇದು ಮೂಲ ಡೇಟಾವನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ, ದೈಹಿಕ ಇನ್ವೆಂಟರಿ ಡೇಟಾಬೇಸ್ ಅನ್ನು ಅಲ್ಲ.

### ಅಭ್ಯಾಸ 2: ಪ್ರತಿಕೃತಿ ಸಂರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

**ಪ್ರಾರಂಭದ ಬಿಂದುವು:** `infra/app/product-service.bicep`.
**ಗುರಿ:** ಆಟೋಸ್ಕೇಲಿಂಗ್ ಅನ್ನು ಊಹಿಸದೆ ಮೂಲಸೌಕರ್ಯದ ಬದಲಾವಣೆಯನ್ನು ಗಮನಿಸಿ.
`minReplicas: 1` ಅನ್ನು `minReplicas: 2` ಗೆ ಬದಲಾಯಿಸಿ, `azd up` ಅನ್ನು চালಿಸಿ, ನಂತರ:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡ:** ಸಂರಚಿಸಲಾದ ಕನಿಷ್ಠ 2 ಆಗಿದ್ದು ಗರಿಷ್ಠ 10 ಆಗಿಯೇ ಉಳಿಯುತ್ತದೆ.
ಕನಿಷ್ಠ 1 ಅನ್ನು ಮರುಸ್ಥಾಪಿಸಿ ಮತ್ತು `azd up` ಅನ್ನು ಚಲಾಯಿಸಿ.
**ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆ:** `azd deploy` ಏಕಾಂಗಿಯಾಗಿ ಸಂಬಂಧಯುಕ್ತವಲ್ಲದ ಹಂಚಿಕೆಯಾಗಿರುವ
ಮೂಲಸೌಕರ್ಯಕ್ಕೆ ಬದಲಾವಣೆಗಳನ್ನು ಅನ್ವಯಿಸುವುದಿಲ್ಲ. ವಿಫಲತೆ ಅನುಕರಣವಾಗಿ `maxReplicas` ಅನ್ನು ಶೂನ್ಯಕ್ಕೆ ಸೆಟ್ ಮಾಡಬೇಡಿ.
ಇದು ಸಂರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ, ಲೋಡ್-ಟೆಸ್ಟ್ ಅಥವಾ ಖಚಿತವಾದ ಕ್ಷಣಿಕ ಪ್ರತಿಕೃತಿ ಸಂಖ್ಯೆಯನ್ನು ಅಲ್ಲ.

### ಅಭ್ಯಾಸ 3: ಲೊಕಲ್‌ನಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲದ-ಸೇವೆಯ ವ್ಯವಸ್ಥೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ

**ಪ್ರಾರಂಭದ ಬಿಂದುವು:** ಮೇಲಿನ ಎರಡು ಸ್ಥಳೀಯ ಡೋಕರ್ ಕಂಟೈನರ್‌ಗಳು പ്രവർത്തಿಸುತ್ತಿವೆ.
**ಗುರಿ:** ಬ್ಯಾಕ್‌ಎಂಡ್ ವಿಫಲತೆಯನ್ನು ತಪ್ಪಿರುವ ಉತ್ಪನ್ನದಿಂದ ವಿಭಿನ್ನವಾಗಿ ಗುರುತಿಸಿ.
ಉತ್ಪನ್ನ ಕಂಟೈನರ್ ಮಾತ್ರ ನಿಲ್ಲಿಸಿ:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡ:** ನಿಲ್ಲಿಸಿದಾಗ, ಗೇಟ್ವೇ 503 ಅನ್ನು
`"error":"Product service unavailable"` ಸಹಿತ 반환 ಮಾಡುತ್ತದೆ; ಮರುಪ್ರಾರಂಭದ ನಂತರ, ಪಟ್ಟಿ 200 ಅನ್ನು 반환 ಮಾಡುತ್ತದೆ.
ಅಗತ್ಯವಿದ್ದರೆ ಚುಲಿಕೆಯ ಪ್ರಾರಂಭ ವಿಳಂಬಕ್ಕೆ ನಂತರ ಪ್ರಯತ್ನಿಸಿ.
**ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆ:** ಗೇಟ್ವೇ ನಿಲ್ಲಿಸುವುದು ಬೇರೊಂದು ವಿಫಲತೆಯನ್ನು ಪರೀಕ್ಷಿಸುವುದಾಗಿದೆ (ಯಾವುದೇ HTTP ಪ್ರತಿಕ್ರಿಯೆ ಇಲ್ಲದುವುದು).

## ವ್ಯಯಗಳು ಮತ್ತು ಉತ್ಪಾದನಾ ಗ್ಯಾಪ್‌ಗಳು

ಡೀಫಾಲ್ಟ್ ಕನಿಷ್ಠ ಪ್ರತಿಕೃತಿಗಳು ಗಣನೆ ರನ್ ಆಗಿಸುವಂತೆ ಇಡುತ್ತವೆ. ರಿಜಿಸ್ಟ್ರಿ ಮತ್ತು ಮೇಲ್ಮನिटरಿಂಗ್ ಸಹ
ಶುಲ್ಕಗಳು. ಲೆಕ್ಕ ಹಾಕಲು ಯಾವುದೇ ನಿಶ್ಚಿತ $50/ತಿಂಗಳು ಮೊತ್ತವನ್ನು ಮಾನ್ಯಗೊಳಿಸಲಾಗಿಲ್ಲ: ಪ್ರಾದೇಶಿಕ CPU/ಸ್ಮೃತಿ,
ರೆಪ್ಲಿಕಾ ಘಂಟೆಗಳು, ವಿನಂತಿಗಳು, ರಿಜಿಸ್ಟ್ರಿ ಮತ್ತು ಲಾಗ್ ನಿರ್ವಹಣೆಯನ್ನು
[Azure ಬೆಲೆ ಗಣನೆ ಯಂತ್ರ](https://azure.microsoft.com/pricing/calculator/) ನಲ್ಲಿ ಅಂದಾಜು ಮಾಡಿ.
ಕಲಿಕೆ ಸಂಪನ್ಮೂಲಗಳನ್ನು ತಕ್ಷಣ ಅಳಿಸಿ.

ಉತ್ಪಾದನಾ ಕೆಲಸದಲ್ಲಿ ದೃಢೀಕರಣವೂ ಸೇರಿದೆ/ಅಧಿಕಾರ ನಿಯಂತ್ರಣ, ವ್ಯಾಪ್ತಿಗೊಳಿಸಿದ ನಿರ್ವಹಿತ ಗುರುತುಗಳು,
ಸ್ಥಿರ ಡೇಟಾ, ಇನ್‌ಪುಟ್/ಪ್ರತಿಕ್ರಿಯೆ ಮೌಲ್ಯೀಕರಣ, ಅವಲೋಕನೀಯತೆ ಪರಿಶೀಲನೆ,
ಲೋಡ್/ವಿಫಲತಾ ಪರೀಕ್ಷೆ, CI/CD, ಎಚ್ಚರಿಕೆಗಳು ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ ಕಾರ್ಯವಿಧಾನಗಳು. ಆರ್ಡರ್
ಸೇವೆ, ಕ್ಯೂ ಅಥವಾ ಡೇಟಾಬೇಸ್ ಸೇರಿಸುವುದು ಪ್ರತ್ಯೇಕ ಅನುಷ್ಠಾನ ಕಾರ್ಯವಾಗಿದ್ದು, ಪೂರ್ಣಗೊಂಡ
ಅಭ್ಯಾಸವಲ್ಲ ಅಥವಾ ಇಲ್ಲಿ ಈಗಾಗಲೇ ಲಭ್ಯವಿರುವ ವೈಶಿಷ್ಟ್ಯವಲ್ಲ.

## ಸಮಸ್ಯೆ ಪರಿಹಾರ ಮತ್ತು ಶುದ್ಧೀಕರಣ

- **ಮೊದಲ ಬಾರಿಯ ಪ್ರಾವಿಷನಿಂಗ್‌ನಲ್ಲಿ ಚಿತ್ರ ಕಂಡುಬಂದಿಲ್ಲ:** ಬೂಟ್‌ಸ್ಟ್ರ್ಯಾಪ್ ಸಾರ್ವಜನಿಕ ಚಿತ್ರವನ್ನು ಬಳಸಬೇಕು;
  ಮುಖ್ಯ ಚಿತ್ರ ಪ್ಯಾರಾಮೀಟರ್‌ನ ಡೀಫಾಲ್ಟ್‌ಗಳು ಮತ್ತು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಮಾಡ್ಯೂಲ್ ಮ್ಯಾಪಿಂಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.
- **503 ಉತ್ಪನ್ನಗಳು:** ಉತ್ಪನ್ನದ ಲಾಗ್‌ಗಳು, ಚಿತ್ರದ ಪರಿಷ್ಕರಣೆ ಮತ್ತು ಸೇರಿಸಲಾದ ಆಂತರಿಕ HTTPS URL ಪರಿಶೀಲಿಸಿ.
- **404 ಅನಿರೀಕ್ಷಿತ ಮಾರ್ಗ:** ಉತ್ಪನ್ನ API ಓದಲು ಮಾತ್ರ; ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ CRUD ಹ್ಯಾಂಡ್ಲರ್ ಬದಲಿಗೆ ಮಾರ್ಗವನ್ನು ಪರಿಶೀಲಿಸಿ.
- **ಟೆಲಿಮೆಟ್ರಿ ಇಲ್ಲ:** ಬಹಿರಂಗಪಡಿಸದೆ ರನ್‌ಟೈಮ್ ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು
  ಡೇಟಾ ಸ್ವೀಕರಣಕ್ಕೆ ವಿಳಂಬವಾಗಲು ಅವಕಾಶ ನೀಡಿ. ಸಂಪರ್ಕ-ಸ್ಟ್ರಿಂಗ್ ಪರಿಸರ ವೇರಿಯಬಲ್ ಇದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
  ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು; ಸ್ಥಳೀಯ ರನ್‌ಗಳಲ್ಲಿ ಟೆಲಿಮೆಟ್ರಿಯನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ನಿಷ್ಕ್ರಿಯವಾಗಿಯೇ ಇರಿಸಲಾಗುತ್ತದೆ.
  SDK ಪ್ರಾರಂಭವನ್ನು ಫ್ರೇಮ್‌ವರ್ಕ್ ಇಂಪೋರ್ಟ್‌ಗಳಿಗಿಂತ ಮೊದಲು ಇರಿಸಿ ಮತ್ತು ಕಮಿಟ್ ಮಾಡಲಾದ ಲಾಕ್‌ಫೈಲ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ
  ಇದರೊಂದಿಗೆ `npm ci`; OpenTelemetry APIಯ ಮಿಶ್ರ ತಲೆಮಾರುಗಳು ಇದನ್ನು ಮೌನವಾಗಿ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಬಹುದು
  Node ಪ್ರೊವೈಡರ್. ಟ್ರೇಸ್‌ಗಳನ್ನು ಮಾತ್ರ ಲಾಗ್ ಮಾಡುವುದು Flask ವಿನಂತಿ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್‌ಗೆ ಪುರಾವೆಯಾಗುವುದಿಲ್ಲ.

ಈ ಮಾದರಿ ಡೈರೆಕ್ಟರಿೆಯಿಂದ:

```bash
azd down
```

ಅಳಿಸುವಿಕೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಮೀಸಲಾದ ಸಂಪನ್ಮೂಲ ಗುಂಪು ಅಳಿಸಲ್ಪಟ್ಟದ್ದನ್ನು ದೃಢಪಡಿಸಿ.

[ಹಿಂದಿನದು: Flask API](../../../../../examples/container-app/simple-flask-api) · [ಮುಂದಿನದು: ಡೇಟಾಬೇಸ್ ಅಪ್ಲಿಕೇಶನ್](../../../../../examples/database-app) ·
[AI ಅಭಿವೃದ್ಧಿ](../../../docs/chapter-02-ai-development/README.md) ·
[ಕೋರ್ಸ್ ಮನೆ](../../../README.md) · [ಸಮಸ್ಯೆ ವರದಿಮಾಡಿ](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->