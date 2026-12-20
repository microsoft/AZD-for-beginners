# ਸਧਾਰਨ Flask API — Azure Container Apps

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ · **ਸਮਾਂ:** ਸੈੱਟਅੱਪ ਸਮੇਤ 30–45 ਮਿੰਟ

Azure Developer CLI ਨਾਲ Python Flask CRUD API ਡਿਪਲੌਇ ਕਰੋ (azd). ਸਰੋਤ, Dockerfile,
Bicep ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਪੈਰਾਮੀਟਰ ਸ਼ਾਮਲ ਹਨ। ਇਹ ਇੱਕ **ਸਿੱਖਣ ਲਈ ਨਮੂਨਾ**, ਨਾ ਕਿ
ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ API ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

- azd ਰਾਹੀਂ ਕੰਟੇਨਰ ਬਣਾਓ ਅਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ।
- ਇਨਗ੍ਰੈੱਸ ਅਤੇ ਲਾਈਵਨੈੱਸ/ਰੀਡੀਨੈੱਸ ਪ੍ਰੋਬਾਂ ਨੂੰ ਕੌਂਫਿਗਰ ਕਰੋ।
- CRUD ਜਵਾਬਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਲੌਗਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।
- ਸਮਝੋ ਕਿ ਇਨ-ਮੈਮੋਰੀ ਡਾਟਾ ਟਿਕਾਊ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਕਿਉਂ ਢੁਕਵਾਂ ਨਹੀਂ ਹੈ।

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**ਮਹੱਤਵਪੂਰਨ:** ਆਈਟਮਾਂ ਇੱਕੋ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਰੱਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਮੂਲ ਸੈਟਿੰਗ ਹੈ **ਇੱਕ Gunicorn worker,
0–1 ਰਿਪਲਿਕਾਵਾਂ**, workers ਅਤੇ/ਰਿਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ ਅਸੰਗਤ ਡਾਟਾ ਬਣਨ ਤੋਂ ਜਾਣਬੁੱਝ ਕੇ ਬਚਦੇ ਹੋਏ।
ਰੀਸਟਾਰਟ, ਰਿਵਿਜ਼ਨ ਬਦਲਣ ਜਾਂ ਸਕੇਲ-ਟੂ-ਜ਼ੀਰੋ ਹੋਣ 'ਤੇ ਆਈਟਮਾਂ ਮਿਟ ਜਾਂਦੀਆਂ ਹਨ। ਰਿਪਲਿਕਾਵਾਂ ਦੀ ਗਿਣਤੀ ਵਧਾਉਣ ਲਈ
ਸਾਂਝੀ ਸਥਾਈ ਸਟੋਰੇਜ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। API ਵਿੱਚ ਪ੍ਰਮਾਣਿਕਤਾ ਜਾਂ ਅਧਿਕਾਰ-ਨਿਰਧਾਰਨ ਨਹੀਂ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

- [azd ਦਾ ਮੌਜੂਦਾ ਸਥਿਰ ਸੰਸਕਰਣ](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (ਸਮੀਖਿਆ ਵੇਲੇ ਜਾਂਚਿਆ ਗਿਆ ਸੰਸਕਰਣ, 2026-12-10: 1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ਪੁਸ਼ਟੀ ਲਈ।
- Docker ਅਤੇ ਚੱਲਦਾ ਹੋਇਆ ਇਸਦਾ ਡੈਮਨ; ਮੂਲ ਲੋਕਲ ਇਮੇਜ ਬਿਲਡ ਲਈ ਇਹ ਲਾਜ਼ਮੀ ਹੈ।
- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਸਰੋਤ ਬਣਾਉਣ ਅਤੇ ਰੋਲ ਅਸਾਈਨਮੈਂਟ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ, ਅਤੇ Container Apps ਦਾ ਖੇਤਰੀ ਕੋਟਾ।
- ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਲਈ Bash (ਜਾਂ ਇਸਦੇ ਬਰਾਬਰ PowerShell).
- ਵਿਕਲਪਿਕ ਲੋਕਲ ਵਿਕਾਸ ਲਈ Python 3.15।

```bash
azd version
az version
docker info
azd auth login
az login
```

CLI ਟੂਲਾਂ ਦੇ ਲੌਗਇਨ ਸੈਸ਼ਨ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ। ਦੋਵਾਂ ਵਿੱਚ ਇੱਕੋ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਵਰਤੋ।

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ: HTTP 200 ਅਤੇ JSON, ਜਿਸ ਵਿੱਚ `"status":"healthy"`,
`"service":"simple-flask-api"`ਅਤੇ ਮੌਜੂਦਾ UTC ਸਮਾਂ-ਮੋਹਰ ਹੋਵੇ।
ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਅਤੇ ਇਮੇਜ ਬਣਾਉਣ ਵਿੱਚ ਆਮ ਤੌਰ 'ਤੇ ਕਈ ਮਿੰਟ ਲੱਗਦੇ ਹਨ; ਸਮਾਂ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ।

ਸ਼ੁਰੂਆਤੀ ਵਿਵਸਥਾ ਵਿੱਚ ਪੋਰਟ 80 'ਤੇ ਸੁਣਨ ਵਾਲੀ ਜਨਤਕ hello-world ਇਮੇਜ ਵਰਤੀ ਜਾਂਦੀ ਹੈ।
`azure.yaml` ਚੁਣਦਾ ਹੈ `infra/app/api.bicep` ਅਤੇ ਇਸਦੀ ਮੇਲ ਖਾਂਦੀ ਪੈਰਾਮੀਟਰ ਫ਼ਾਈਲ
ਸੇਵਾ ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਜੋ ਇਮੇਜ, ਇਨਗ੍ਰੈੱਸ ਅਤੇ ਪ੍ਰੋਬਾਂ ਨੂੰ ਪੋਰਟ 8000 'ਤੇ ਬਦਲ ਦਿੰਦੀ ਹੈ।
ਉਹ ਡਿਪਲੌਇਮੈਂਟ ਪੈਰਾਮੀਟਰ ਨਾ ਮਿਟਾਓ।

ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਲਈ, ਮੁੱਖ Bicep ਇਨਪੁੱਟ ਇਸੇ ਤਰ੍ਹਾਂ ਰਹਿੰਦੇ ਹਨ `environmentName`, `location`,
ਅਤੇ ਵਿਕਲਪਿਕ `apiImage`. `main.parameters.json` ਉਹਨਾਂ ਨੂੰ ਇਸ ਨਾਲ ਜੋੜਦਾ ਹੈ `AZURE_ENV_NAME`,
`AZURE_LOCATION`, ਅਤੇ `SERVICE_API_IMAGE_NAME` (ਬੂਟਸਟਰੈਪ ਫਾਲਬੈਕ ਨਾਲ).
ਸੇਵਾ ਡਿਪਲੌਇਮੈਂਟ ਮੁੱਖ ਆਉਟਪੁੱਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`, ਅਤੇ `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
ਵਰਤੋ `API_NAME`, `API_ENDPOINT`, ਅਤੇ `AZURE_RESOURCE_GROUP` ਪੁਸ਼ਟੀ ਲਈ।
ਇੱਥੇ ਕੋਈ ਨਵੀਂ ਯੂਜ਼ਰ-ਵੱਲੋਂ ਦਿੱਤੀ ਜਾਣ ਵਾਲੀ ਪ੍ਰਮਾਣ-ਜਾਣਕਾਰੀ ਜਾਂ ਵਿਵਸਥਾ ਪੈਰਾਮੀਟਰ ਨਹੀਂ ਹਨ।

## CRUD ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਇੱਕੋ ਰਿਪਲਿਕਾ ਸਰਗਰਮ ਰਹਿਣ ਦੌਰਾਨ ਹੇਠ ਲਿਖੀਆਂ ਕਮਾਂਡਾਂ ਕ੍ਰਮਵਾਰ ਚਲਾਓ:

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

ਸਫਲਤਾ: POST 201, ਪੜ੍ਹਨ ਲਈ/PUT 200, ਬਿਨਾਂ ਬਾਡੀ ਵਾਲਾ DELETE 204, ਫਿਰ ਗੈਰ-ਮੌਜੂਦ ਆਈਟਮ ਲਈ 404।
ਗਲਤ ਬਣਿਆ/ਗੈਰ-ਆਬਜੈਕਟ JSON, ਖਾਲੀ/ਗੈਰ-ਸਟ੍ਰਿੰਗ ਨਾਮ, ਜਾਂ ਗੈਰ-ਸਟ੍ਰਿੰਗ ਵੇਰਵਾ
400 ਦਿੰਦਾ ਹੈ। ਗਲਤ ਬੇਨਤੀਆਂ ਆਈਟਮਾਂ ਬਣਾਉਂਦੀਆਂ ਜਾਂ ਬਦਲਦੀਆਂ ਨਹੀਂ ਹਨ।
ਜੇ ਬੇਨਤੀਆਂ ਦੇ ਵਿਚਕਾਰ ਕੋਈ ਆਈਟਮ ਗਾਇਬ ਹੋ ਜਾਵੇ, ਤਾਂ ਰੀਸਟਾਰਟ ਜਾਂ ਸਕੇਲ-ਟੂ-ਜ਼ੀਰੋ ਦੀ ਜਾਂਚ ਕਰੋ;
ਇਹ ਜਾਣਬੁੱਝ ਕੇ ਰੱਖੀ ਗਈ ਇਨ-ਮੈਮੋਰੀ ਸੀਮਾ ਹੈ, ਸਥਾਈ ਸਟੋਰੇਜ ਨਹੀਂ।

| ਐਂਡਪੌਇੰਟ | ਵਿਧੀਆਂ |
|---|---|
| `/` | GET — ਸੇਵਾ ਦੀ ਜਾਣਕਾਰੀ |
| `/health` | GET — ਲਾਈਵਨੈੱਸ/ਰੀਡੀਨੈੱਸ |
| `/api/items` | GET, POST |
| `/api/items/{id}` | GET, PUT, DELETE |

## ਲੌਗ ਅਤੇ ਕੌਂਫਿਗਰੇਸ਼ਨ

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ: Gunicorn ਸ਼ੁਰੂਆਤ, ਬੇਨਤੀ ਐਕਸੈੱਸ ਲੌਗ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਸੁਨੇਹੇ।
`azd monitor --logs` ਪੋਰਟਲ ਦ੍ਰਿਸ਼ ਖੋਲ੍ਹਦਾ ਹੈ; ਇਹ ਟਰਮੀਨਲ 'ਤੇ ਲਾਈਵ ਲੌਗ ਨਹੀਂ ਦਿਖਾਉਂਦਾ।
Application Insights ਦੀ ਵਿਵਸਥਾ ਕੀਤੀ ਗਈ ਹੈ, ਪਰ **ਇਸ Flask ਕੋਡ ਵਿੱਚ ਇਸਦੀ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਨਹੀਂ ਕੀਤੀ ਗਈ**;
stdout ਲੌਗਾਂ ਲਈ Container Apps/Log Analytics ਵਰਤੋ।

ਸੰਪਾਦਿਤ ਕਰੋ `infra/app/api.bicep` CPU/ਮੈਮੋਰੀ, ਰਿਪਲਿਕਾ ਹੱਦਾਂ ਜਾਂ ਸਕੇਲ ਨਿਯਮਾਂ ਲਈ, ਫਿਰ
ਚਲਾਓ `azd up`. ਮੂਲ ਸੈਟਿੰਗਾਂ 0.5 vCPU, 1 GiB, ਘੱਟੋ-ਘੱਟ 0 / ਵੱਧ ਤੋਂ ਵੱਧ 1 ਰਿਪਲਿਕਾ, ਅਤੇ
50 ਇਕੱਠੀਆਂ ਬੇਨਤੀਆਂ ਦੀ HTTP ਹੱਦ ਹਨ। ਸਕੇਲ-ਟੂ-ਜ਼ੀਰੋ ਨਾਲ ਸ਼ੁਰੂਆਤੀ ਦੇਰੀ ਹੋ ਸਕਦੀ ਹੈ।

ਰਜਿਸਟਰੀ ਦੇ ਐਡਮਿਨ ਪਾਸਵਰਡ ਬੰਦ ਹਨ। ਐਪ ਆਪਣੀ
ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਅਤੇ ਰਜਿਸਟਰੀ-ਸੀਮਿਤ `AcrPull` ਅਸਾਈਨਮੈਂਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਨਿੱਜੀ ਇਮੇਜਾਂ ਖਿੱਚਦੀ ਹੈ। ਪਛਾਣ
ਅਤੇ ਰੋਲ ਅਸਾਈਨਮੈਂਟ ਨੂੰ ਐਪ ਮੋਡੀਊਲ ਨਾਲ ਹੀ ਰੱਖੋ ਜਦੋਂ ਤੁਸੀਂ ਇਸ ਉਦਾਹਰਨ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਉਂਦੇ ਹੋ।
ਵਾਤਾਵਰਣ ਦੇ ਨਾਂ 25 ਅੱਖਰਾਂ ਤੱਕ ਸੀਮਿਤ ਹਨ, ਤਾਂ ਜੋ ਬਣਾਇਆ ਗਿਆ ਐਪ ਨਾਮ
Container Apps ਦੀ 32-ਅੱਖਰਾਂ ਦੀ ਹੱਦ ਵਿੱਚ ਆ ਸਕੇ।

ਮਨਮਾਨੇ `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`, ਜਾਂ
`SCALE_TO_ZERO_TIMEOUT` ਮੁੱਲ **ਇਸ ਟੈਂਪਲੇਟ ਜਾਂ ਐਪ ਨਾਲ ਨਹੀਂ ਜੋੜੇ ਗਏ ਹਨ**.
ਕੋਈ ਮੁੱਲ ਸੈੱਟ ਕਰਨ ਨਾਲ ਉਹ ਆਪਣੇ ਆਪ ਰਨਟਾਈਮ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਨਹੀਂ ਬਣ ਜਾਂਦਾ।
ਇਮੇਜ ਪੋਰਟ 8000 ਨਾਲ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਬੱਝਦੀ ਹੈ; ਪੋਰਟ ਬਦਲਣ 'ਤੇ Dockerfile, Bicep ਇਨਗ੍ਰੈੱਸ ਅਤੇ ਪ੍ਰੋਬਾਂ ਨੂੰ
ਇਕੱਠੇ ਅੱਪਡੇਟ ਕਰੋ।

## ਫ਼ਾਈਲਾਂ

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## ਲੋਕਲ ਵਿਕਾਸ

ਇਸ ਉਦਾਹਰਨ ਡਾਇਰੈਕਟਰੀ ਤੋਂ:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ, ਜਾਂਚੋ `http://localhost:8000/health` ਅਤੇ CRUD ਐਂਡਪੌਇੰਟਾਂ ਦੀ।
ਜਾਂ ਅਸਲ ਇਮੇਜ ਬਣਾਓ ਅਤੇ ਚਲਾਓ:

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

ਉਮੀਦ ਕੀਤਾ ਸਰੋਤ-ਟੈਸਟ ਨਤੀਜਾ: ਪੰਜ ਟੈਸਟ ਪਾਸ ਹੁੰਦੇ ਹਨ। ਇਹ CRUD, ਗਲਤ ਬਣੇ JSON,
ਬਿਨਾਂ ਤਬਦੀਲੀ ਕੀਤੇ ਗਲਤ ਇਨਪੁੱਟ, ਹੈਲਥ ਅਤੇ ਗੈਰ-ਮੌਜੂਦ ਰੂਟਾਂ ਨੂੰ ਕਵਰ ਕਰਦੇ ਹਨ। ਇਮੇਜ ਇੱਕ
ਗੈਰ-ਰੂਟ ਯੂਜ਼ਰ ਅਤੇ ਇੱਕ Gunicorn worker ਵਜੋਂ ਚੱਲਦੀ ਹੈ; ਬਦਲਣ ਤੋਂ ਬਿਨਾਂ workers ਦੀ ਗਿਣਤੀ
ਨਾ ਵਧਾਓ। ਵੇਖੋ [ਵਰਜਨ ਅਤੇ HTTP ਟੈਸਟ ਗਾਈਡ](../README.md#versions-and-local-regression-checks)
ਪਿੰਨ ਕੀਤੇ ਰਿਲੀਜ਼ਾਂ, ਅਧਿਕਾਰਤ ਹਵਾਲਿਆਂ, ਮਿਰਰ ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਅਸਲ-ਕੰਟੇਨਰ ਟੈਸਟਾਂ ਲਈ।

ਪਹਿਲੀ ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਬਾਅਦ ਸਿਰਫ਼ ਕੋਡ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਲਈ, ਚਲਾਓ `azd deploy api`.
Bicep ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਲਈ, ਚਲਾਓ `azd up` ਦੁਬਾਰਾ ਵਿਵਸਥਾ ਕਰਨ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨ ਲਈ।

## ਅਮਲੀ ਅਭਿਆਸ

### 1. ਇਨਪੁੱਟ ਅਸਵੀਕਾਰ ਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ

**ਸ਼ੁਰੂਆਤੀ ਸਥਿਤੀ:** ਡਿਪਲੌਇ ਕੀਤੀ API, `API_URL` ਉੱਪਰ ਦਿੱਤੀ ਹੋਈ।
**ਟੀਚਾ:** ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ API ਗਲਤ JSON ਰੂਪਾਂ ਅਤੇ ਗੁੰਮ ਨਾਂ ਨੂੰ ਅਸਵੀਕਾਰ ਕਰਦੀ ਹੈ।

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ / ਹੱਲ:** ਦੋਵੇਂ JSON ਗਲਤੀ ਨਾਲ 400 ਦੇਣ, 500 ਨਹੀਂ।
**ਆਮ ਸਮੱਸਿਆ:** JSON content-type ਹੈਡਰ ਨਾ ਦੇਣਾ।

### 2. ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲਾ ਵਰਜਨ ਐਂਡਪੌਇੰਟ ਸ਼ਾਮਲ ਕਰੋ

**ਸ਼ੁਰੂਆਤੀ ਸਥਿਤੀ:** `src/app.py`. **ਟੀਚਾ:** API ਨੂੰ ਵਧਾਓ ਅਤੇ ਮੁੜ ਡਿਪਲੌਇ ਕਰੋ।
ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਇਹ ਸ਼ਾਮਲ ਕਰੋ `if __name__ == '__main__':` ਬਲਾਕ:

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

ਚਲਾਓ `azd deploy api`, ਫਿਰ `curl --fail-with-body "${API_URL}/version"`.
**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:** HTTP 200 ਅਤੇ `{"version":"1.0.0"}`.
**ਆਮ ਸਮੱਸਿਆ:** ਰੋਕਣ ਵਾਲੀ `app.run()` ਕਾਲ ਤੋਂ ਬਾਅਦ ਰੂਟ ਰੱਖਣਾ, ਜਦੋਂ
ਨਾਲ ਜਾਂਚ ਕਰ ਰਹੇ ਹੋ `python src/app.py`.

### ਗਿਆਨ ਜਾਂਚ

ਟਿਕਾਊ ਡਾਟੇ ਲਈ ਇੱਕ worker ਕਾਫ਼ੀ ਕਿਉਂ ਨਹੀਂ? ਕਿਉਂਕਿ ਇੱਕੋ ਪ੍ਰਕਿਰਿਆ ਵੀ ਰੀਸਟਾਰਟ ਹੋਣ 'ਤੇ
ਆਪਣਾ ਡਿਕਸ਼ਨਰੀ ਡਾਟਾ ਗੁਆ ਦਿੰਦੀ ਹੈ। ਉਤਪਾਦਨ-ਵਰਜਨ ਲਈ ਸਥਾਈ ਸਾਂਝੀ ਸਟੋਰੇਜ,
ਪ੍ਰਮਾਣਿਕਤਾ, ਅਧਿਕਾਰ-ਨਿਰਧਾਰਨ, ਮਾਈਗ੍ਰੇਸ਼ਨਾਂ, ਟੈਸਟਾਂ ਅਤੇ ਕਾਰਜ-ਨਿਗਰਾਨੀ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

## ਲਾਗਤਾਂ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਨ

ਇਹ ਪੱਕੇ ਤੌਰ 'ਤੇ $0 ਲਾਗਤ ਵਾਲੀ ਡਿਪਲੌਇਮੈਂਟ ਨਹੀਂ ਹੈ: Basic ਰਜਿਸਟਰੀ ਅਤੇ ਲੌਗ ਸਟੋਰੇਜ/ਇੰਜੈਸ਼ਨ
ਖਰਚੇ ਲਾ ਸਕਦੇ ਹਨ, ਭਾਵੇਂ ਐਪ ਦਾ ਕੰਪਿਊਟ ਜ਼ੀਰੋ ਹੋਵੇ। ਆਪਣੇ ਖੇਤਰ ਲਈ
[ਕੀਮਤ ਕੈਲਕੁਲੇਟਰ](https://azure.microsoft.com/pricing/calculator/) ਵਰਤੋ।

- **Docker ਬਿਲਡ ਅਸਫਲਤਾ:** ਪੁਸ਼ਟੀ ਕਰੋ `docker info`, ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਅਤੇ ਡਿਪੈਂਡੈਂਸੀਆਂ ਦੀ।
- **ਐਪ ਅਨਹੈਲਥੀ:** ਕੰਸੋਲ/ਸਿਸਟਮ ਲੌਗ ਜਾਂਚੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਇਮੇਜ ਪੋਰਟ, ਇਨਗ੍ਰੈੱਸ,
  ਅਤੇ ਪ੍ਰੋਬਾਂ ਦੀ ਸੈਟਿੰਗ ਆਪਸ ਵਿੱਚ ਮੇਲ ਖਾਂਦੀ ਹੈ। ਪਲੇਸਹੋਲਡਰ ਨੂੰ Flask ਪੋਰਟ 'ਤੇ ਪ੍ਰੋਬ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ।
- **403/ਇਜਾਜ਼ਤਾਂ:** ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਸਰੋਤ ਬਣਾਉਣ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।
- **ਆਈਟਮਾਂ ਗਾਇਬ ਹੋ ਜਾਂਦੀਆਂ ਹਨ:** ਰੀਸਟਾਰਟ ਹੋਣ 'ਤੇ ਇਨ-ਮੈਮੋਰੀ ਸਥਿਤੀ ਰੀਸੈੱਟ ਹੁੰਦੀ ਹੈ/ਜਾਂ ਸਕੇਲ-ਟੂ-ਜ਼ੀਰੋ; ਡਾਟਾਬੇਸ ਜੋੜੋ
  ਟਿਕਾਊ ਵਿਹਾਰ ਲਈ।

## ਸਫ਼ਾਈ ਅਤੇ ਅਗਲੇ ਕਦਮ

```bash
azd down
```

ਮਿਟਾਉਣ ਵਾਲੇ ਪ੍ਰੌਂਪਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਮਰਪਿਤ ਸਰੋਤ ਸਮੂਹ ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ।
ਅਜਿਹੇ ਸਰੋਤ ਸਮੂਹ 'ਤੇ ਵਿਨਾਸ਼ਕਾਰੀ ਸਫ਼ਾਈ ਨਾ ਕਰੋ ਜਿਸ ਵਿੱਚ ਗੈਰ-ਸੰਬੰਧਿਤ ਡਾਟਾ ਹੋਵੇ।

[ਅਗਲਾ: ਡਾਟਾਬੇਸ ਐਪ](../../../../../examples/database-app) · [ਮਾਈਕ੍ਰੋਸੇਵਾਵਾਂ](../../../../../examples/container-app/microservices) ·
[ਕੰਟੇਨਰ ਬਾਰੇ ਜਾਣਕਾਰੀ](../README.md) · [ਕੋਰਸ ਮੁੱਖ-ਪੰਨਾ](../../../README.md) ·
[ਸਮੱਸਿਆ ਦੀ ਰਿਪੋਰਟ ਕਰੋ](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->