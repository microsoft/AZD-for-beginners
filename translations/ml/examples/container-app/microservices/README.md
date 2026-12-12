# രണ്ടു-സേവന മൈക്രോസേവിസുകൾ — അസ്യൂർ കൺറ്റെയ്നർ ആപ്പുകൾ

**തരം:** ഇടക്കാല · **സമയം:** 45–60 മിനിറ്റ് ഒരുക്കലുകൾ ഉൾപ്പെടെ

ഈ പഠന സാമ്പിൾ ഒരു **Node.js API ഗേറ്റ്വേയും** ഒരു **വായനയ്‌ക്ക് മാത്രം ഉള്ള Python
പ്രോഡക്റ്റ് സർവീസും** നടപ്പാക്കിയിട്ടുണ്ട്. സോഴ്‌സ്, ഡോക്കർഫയലുകൾ, ബൈസിപ്, azd കോൺഫിഗറേഷൻ ഉൾപ്പെടുത്തി.
ഇത് ഒരു പ്രൊഡക്ഷൻ-ഹാർഡനുചെയ്യപ്പെട്ട സംവിധാനമല്ല.

## നിങ്ങൾക്കു പഠിക്കാനുണ്ടത്

- രണ്ട് സെർവിസുകളും സ്വതന്ത്രമായി വിന്യസിക്കുക.
- HTTPS മുഖാന്തിരം ഒരു ആന്തരിക ബക്എണ്ടും FQDN ഉപയോഗിക്കുക.
- വിജയകരം, കണ്ടെത്താനാകാത്ത, ലഭ്യമല്ലാത്ത-സെർവീസ് പ്രതികരണങ്ങൾ പരിശോധിക്കുക.
- ടെലിമെട്രി, സ്വതന്ത്ര സ്കെയിലിങ് പരിധികൾ മനസിലാക്കുക.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

ഉൽപ്പന്ന കാറ്റലോഗിൽ മെമ്മറിയിൽ നിശ്ചിത അഞ്ച് ഉൽപ്പന്നങ്ങൾ അടങ്ങിയിരിക്കുന്നു. **POST,
PUT, അല്ലെങ്കിൽ DELETE ഹാൻഡിലർമാരില്ല**, ഡാറ്റാബേസ്, സർവീസ് ബസ്, ഓർഡർ/ഉപയോക്താവ്/നോട്ടിഫിക്കേഷൻ സർവീസ്,
C#, അല്ലെങ്കിൽ Go കോഡ് ഇല്ല. അവ ഭാവിയിൽ വികസിപ്പിക്കാനുള്ള ആശയങ്ങളാണ്, ഉള്‍പ്പെടുത്തിയിട്ടില്ല.
ഗേറ്റ്വേ ഉപയോക്താക്കളെസ്ഥാപിക്കാറില്ല; ആന്തരിക ഇംഗ്രസ് അപേക്ഷാ അവകാശം നൽകുന്നതിനുള്ള പകരമല്ല.


## മുൻ‌മുഖ്യമെന്ന ആവശ്യങ്ങൾ

ആദ്യം പൂർത്തിയാക്കേണ്ടത് [ഒറ്റ Flask API](../../../../../examples/container-app/simple-flask-api) ആണ്.
നിലവിലെ സ്ഥിരതയുള്ള azd പതിപ്പ് ഇൻസ്റ്റാൾ ചെയ്യുക (2026-12-10-ന് സ്ഥിരീകരിച്ച പതിപ്പ്: 1.40.1), Azure CLI,
കൂടാതെ daemon പ്രവർത്തിക്കുന്ന Docker-ഉം. നിങ്ങൾക്ക് ഒരു Azure സബ്സ്ക്രിപ്ഷനും വിഭവ
സൃഷ്ടിക്കാനും റോൾ-അസൈൻമെന്റ് അനുമതികളും, കൂടാതെ Container Apps-ന്റെ പ്രാദേശിക ക്വാട്ടയും ആവശ്യമാണ്.

```bash
azd version
az version
docker info
azd auth login
az login
```

CLI രണ്ട് ഉപകരണങ്ങളിലും അതേ സബ്സ്ക്രിപ്ഷൻ ഉപയോഗിക്കുക. താഴെ കൊടുത്ത കമാൻഡുകൾ ബാഷ് ഉപയോഗിക്കുന്നു.

## വിന്യസിക്കുക ഒപ്പം ഉറപ്പാക്കുക

റിപ്പോസിറ്ററി റൂട്ടിൽ നിന്ന്:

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

**വിജയം:** ഹെൽത്ത് 200; ലിസ്റ്റ് 200 **അഞ്ച്** ഉത്പന്നങ്ങളോടൊപ്പം; ഉത്പന്നം 1 ആയത് ലാപ്‌ടോപ്പാണ്,
വില 999.99, സ്റ്റോക്ക് 50; അജ്ഞാത ഉത്പന്നം 404 റിട്ടേൺ ചെയ്യുന്നു.
വിവരങ്ങൾ മറുപടികളിൽ ഉൾക്കൊള്ളുന്നു; ടൈംസ്റ്റാമ്പുകൾ വ്യത്യാസപ്പെടാം.

പ്രാരംഭ പ്രൊവിഷൻ പൊതു ഹെലോ-വേൾഡ് ഇമേജുകൾ പോർട്ട് 80-ൽ ഉപയോഗിക്കുന്നു, ശൂന്യ റെജിസ്റ്ററിയിൽ നിന്ന്
നിലനിൽക്കുന്നില്ലാത്ത ഇമേജുകൾ പുൽ ചെയ്യാനിടയില്ല. സർവീസ്-നിർദ്ദിഷ്ട Bicep മോഡ്യൂളുകൾ
ആൻഡ് പാരാമീറ്റർ ഫയലുകൾ അവരെ നിർമ്മിച്ച ഇമേജുകളും ആപ്പ് പോർട്ടുകളും/പ്രോബുകളും ഉപയോഗിച്ച് മാറ്റുന്നു
`azd deploy`. പ്രധാന പാരാമീറ്ററുകൾ പ്രസിദ്ധീകരിച്ച ഇമേജ് പേരുകൾ പിന്നീട് പ്രൊവിഷനിങ്ങിന് നിലനിർത്തുന്നു.

ഏകീകരണത്തിനായി, പ്രധാന ഇൻപുട്ടുകളായി തുടരുന്നത് `environmentName`, `location`,
`apiGatewayImage`, കൂടാതെ `productServiceImage`. ഇമേജ് മൂല്യങ്ങൾ ബന്ധിപ്പിക്കുന്നത്
`SERVICE_API_GATEWAY_IMAGE_NAME` യും `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
സേവന പാരാമീറ്ററുകൾ ഉപയോഗിക്കുന്നത് `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, കൂടാതെ `PRODUCT_SERVICE_HOST` ഔട്ട്പുട്ടുകളാണ്. രജിസ്ട്രി എൻഡ്‌പോയിന്റ്
ആണ് `AZURE_CONTAINER_REGISTRY_ENDPOINT`; പൊതു പരിശോധനാ എൻഡ്‌പോയിന്റ്
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ഒരു ആന്തരിക HTTPS URL ആണ്.
ഉപയോക്താവ് നൽകുന്ന പുതിയ ക്രെഡൻഷ്യലുകളോ പ്രൊവിഷനിംഗ് പാരാമീറ്ററുകളോ ഇല്ല.

## സേവനങ്ങളും നെറ്റ്‌വർകിംഗും

| സേവനം |പ്രകടിപ്പിച്ച എൻഡ്‌പോയിന്റുകൾ | ചുമത്തിയ വിഭവങ്ങൾ |
|---|---|---|
| ഗേറ്റ്‌വേ | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 റിപ്ലിക്കാസുകൾ |
| പ്രൊഡക്‌ട് | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 റിപ്ലിക്കാസുകൾ |

ഉൽപ്പന്ന ഇൻഗ്രസിന് `external: false` ഉം `allowInsecure: false` ഉം ഉണ്ട്. ബൈസപ് 
ഗേറ്റ്വേക്കു എന്തെന്ന് `PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ഇൻജെക്ട് ചെയ്യുന്നു. HTTP 
റീഡയറക്ട് ചെയ്യും; HTTPS കോൺഫിഗർ ചെയ്ത ഇൻഗ്രസുമായി പൊരുത്തപ്പെടുന്നു. ഒരു ചെറിയ DNS പേര് 
**അസൽ കണ്ടെയ്‌നർ ആപ്പ് നാമം**ആവണം, ലൊജിക്കൽ സർവീസ് കീ ആയ `product-service` അല്ല. 
നിങ്ങളുടെ ലാപ്ടോപ്പിൽനിന്ന് നേരിട്ടുള്ള ഇന്റേണൽ URL വിളിക്കാൻ ശ്രമിക്കരുത്.

ഗേറ്റ്‌വേയ്ക്ക് ഉൽപ്പന്ന അഭ്യർത്ഥനകൾക്കായി അഞ്ച് സെക്കൻഡ് സമയപരിധിയുണ്ട്. കണ്ടെത്താനാകാത്ത ഉൽപ്പന്ന ഐഡികൾ
404 ആയി ലഭിക്കുന്നു; ഗതാഗത പരാജയങ്ങൾ/മറ്റ് ബാക്ക്‌എൻഡ് പരാജയങ്ങൾ 503 നൽകുന്നു. ഗേറ്റ്‌വേ
`/health` ഗേറ്റ്‌വേയെ മാത്രമാണ് പരിശോധിക്കുന്നത്, ബാക്ക്‌എൻഡ് ലഭ്യതയെയല്ല.
പ്രതികരണങ്ങൾ ബാക്ക്‌എൻഡ് വിലാസങ്ങളോ എക്സെപ്ഷൻ വിശദാംശങ്ങളോ വെളിപ്പെടുത്തുന്നില്ല. തെറ്റായ JSON
400 നൽകുന്നു; വലുപ്പപരിധി കവിഞ്ഞ JSON ബോഡി 413 നൽകുന്നു, അറിയാത്ത റൂട്ടുകൾ JSON 404 നൽകുന്നു.

## ഫയലുകളും കോൺഫിഗറേഷനും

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

സ്കെയിലിംഗ്, CPU/മെമ്മറി, പോർട്ടുകൾ, പ്ര probingൾസ് എന്നിവ `infra/app/*.bicep`ൽ ക്രമീകരിച്ചിരിക്കുന്നു. ആ   
ഫയലുകൾ മാറ്റി `azd up` പ്രവർത്തിപ്പിച്ച് ഇൻഫ്രാസ്ട്രക്ചർ പ്രയോഗിച്ച് പുനഃപ്രവർത്തിപ്പിക്കുക. ഈ സാമ്പിൾസിൽ 
`GATEWAY_MAX_REPLICAS` പരിസ്ഥിതി ചാരമാനിക പാരാമീറ്റർ ഇല്ല.

കോഡ്-മാത്രം മാറ്റങ്ങൾക്കായി:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node ഇമേജ് Node 26 LTS ഉപയോഗിക്കുന്നു; Python ഇമേജ് Python 3.15 ഉപയോഗിക്കുന്നു, ഇത്
Microsoft OpenTelemetry 1.6.0-ന്റെ `Python >=3.10` ആവശ്യകത നിറവേറ്റുന്നു. രണ്ടും റൂട്ട് അല്ലാത്ത ഉപയോക്താക്കളായി പ്രവർത്തിക്കുകയും
`0.0.0.0`. Ingress/പ്രോബുകൾ 8080 പോർട്ട് ഉപയോഗിക്കുന്നു (gateway) ഒപ്പം 8000 (product), യഥാക്രമം.
സ്വകാര്യ ഇമേജ് പുൾ ചെയ്യലുകൾക്കായി രജിസ്ട്രി-പരിധിയിലുള്ള `AcrPull`,
രജിസ്ട്രി അഡ്മിൻ പാസ്‌വേഡുകളല്ല ഉപയോഗിക്കുന്നത്. രജിസ്ട്രി അഡ്മിൻ അക്കൗണ്ട് പ്രവർത്തനരഹിതമാക്കിയിരിക്കുന്നു.

സോഴ്‌സ് റിഗ്രഷൻ ടെസ്റ്റുകൾക്കായി, പ്രാദേശികമായി Python 3.15-ഉം Node.js 26.12.1-ഉം അല്ലെങ്കിൽ അതിലും പുതിയ 26.x പതിപ്പും ഉപയോഗിക്കുക:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

പ്രതീക്ഷിക്കുന്നത്: ഉൽപ്പന്നത്തിന്റെ ആറ് പരിശോധനകളും Node പരിശോധനകളുടെ എട്ട് ഫലങ്ങളും വിജയിക്കും. Gateway പരിശോധനകൾ
പ്രാദേശിക test backend പരീക്ഷിക്കുന്നു; അതിൽ timeout, disconnection, backend 500,
404, അസാധുവായ IDs, തെറ്റായ JSON, അനുവദനീയമായതിലധികം വലുപ്പമുള്ള ഇൻപുട്ട് എന്നിവ ഉൾപ്പെടുന്നു. ഇവയ്ക്ക് Azure
credentials ആവശ്യമില്ല. ടെലിമെട്രി പ്രവർത്തനക്ഷമമാക്കിയുള്ള regressions, പുതിയ
processes-ൽ യഥാർത്ഥ SDK-കളെയും പരീക്ഷിക്കുന്നു; Azure-ലേക്ക് അയയ്ക്കാതെ spans പ്രാദേശികമായി ശേഖരിക്കുന്നു.
കാണുക [version, HTTP പരിശോധനാ മാർഗ്ഗനിർദ്ദേശം](../README.md#versions-and-local-regression-checks)
കൃത്യമായ സ്ഥിരമായ releases, ഔദ്യോഗിക ഉറവിടങ്ങൾ, ഐച്ഛിക package-mirror build arguments എന്നിവയ്ക്കായി.

## Docker ഉപയോഗിച്ച് പ്രാദേശിക വികസനം

ഈ ഉദാഹരണ ഡയറക്ടറിയിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക. ഒരു ഉപഭോക്തൃ നിർവചിച്ച നെറ്റ്വർക്കിനെ ഉപയോഗിക്കുക, **ഒരുകോണടെയ്‌നറിൽ നിന്ന് മറ്റൊരു കോണടെയ്‌നറിൽ എത്താൻ `localhost`
ഉപയോഗikkaruth**:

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

പ്രതീക്ഷിക്കുന്നത്: അഞ്ചു ഉത്പന്നങ്ങൾ. HTTP ഈ പ്രാദേശിക Docker നെറ്റ്‌വർക്ക് മാത്രമേ ഉപയോഗിക്കൂ.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## നിരീക്ഷണം

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` പോർട്ടൽ കാഴ്ച തുറക്കുന്നു; ടെർമിനൽ ലോഗുകൾ സ്ട്രീം ചെയ്യുന്നില്ല.
Node SDK ആരംഭിക്കണം **Express, Axios എന്നിവ ലോഡ് ചെയ്യുന്നതിന് മുമ്പ്**. ആപ്ലിക്കേഷൻ
Insights 3.17.1, പരീക്ഷിച്ച Node.js 26.15.0 റൺടൈമിനെ പിന്തുണയ്ക്കുന്നു (അതിന്റെ Node 26 എഞ്ചിൻ
പരിധി `^26.12.1`). npm overrides അതിന്റെ exporter-നെ മനഃപൂർവം
`1.0.0-beta.47`-ൽ നിലനിർത്തുന്നു; ഇത് Azure Monitor 1.21.0-ന്റെ dependency-യുമായി പൊരുത്തപ്പെടുന്നു. OpenTelemetry API
-ൽ `1.9.1`ആണ്; ഇത് SDK 2.x-ന്റെ peer പരിധിക്കുള്ളിലാണ്. Exporter `beta.48` SDK 3.x
ഡിപൻഡൻസികൾ അവതരിപ്പിക്കുന്നു; ഈ dependency graph-ൽ രണ്ട് API തലമുറകളും അനുവദിച്ചത് രജിസ്ട്രേഷൻ
പിശകുകൾക്കും no-op tracer provider-നും കാരണമായി. ഒരു SDK അപ്‌ഡേറ്റ് പ്രവർത്തനക്ഷമമാക്കിയ ടെലിമെട്രി റിഗ്രഷൻ പരിശോധനയിൽ വിജയിക്കുന്നതുവരെ ഈ പൊരുത്തപ്പെടുത്തൽ നിയന്ത്രണങ്ങൾ നിലനിർത്തുക.
പ്രവർത്തനക്ഷമമാക്കിയ ടെലിമെട്രി റിഗ്രഷൻ പരിശോധനയിൽ വിജയിക്കുന്നു.
HTTP instrumentation override പിൻ ചെയ്യുന്നത് `@opentelemetry/instrumentation-http` ആണ്
`0.222.0` പരിഹരിക്കാൻ [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
ഒപ്പിട്ട URL
ക്രെഡൻഷ്യലുകൾ പോലുള്ള അറിയപ്പെടുന്ന സെൻസിറ്റീവ് query പരാമീറ്ററുകൾ, ഇൻകമിംഗ് അഭ്യർത്ഥന സ്പാനുകളിൽ നിന്ന് ഈ റിലീസ് മറയ്ക്കുന്നു. ടെലിമെട്രി റിഗ്രഷൻ ഈ
മറയ്ക്കൽ പരിശോധിക്കുമ്പോഴും സെൻസിറ്റീവ് അല്ലാത്ത query പരാമീറ്ററുകൾ നിലനിർത്തുന്നു.

Node SDK ഗേറ്റ്‌വേ അഭ്യർത്ഥനകൾ ശേഖരിക്കുന്നു/ആശ്രിതത്വങ്ങൾ. Python പിന്തുണയ്ക്കുന്ന
`microsoft-opentelemetry` distro ആണ് ഉപയോഗിക്കുന്നത്, കാലഹരണപ്പെട്ട OpenCensus അല്ല. Flask സൃഷ്ടിക്കുന്നതിന് മുമ്പ്,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
സ്വയമേവയുള്ള Flask അഭ്യർത്ഥന ഇൻസ്ട്രുമെന്റേഷനും പിന്തുണയ്ക്കപ്പെടുന്ന ആശ്രിതത്വ
ഇൻസ്ട്രുമെന്റേഷനും ആപ്ലിക്കേഷൻ ലോഗുകളും ക്രമീകരിക്കുന്നു. ഇറക്കുമതി ചെയ്യുക `Flask` **ശേഷം** ആ വിളിക്കുശേഷം:
ഇൻസ്ട്രുമെന്റർ മാറ്റിസ്ഥാപിക്കുന്നു `flask.Flask`, അതിനാൽ മുമ്പത്തെ `from flask import Flask`
ലോഗിംഗും HTTP ആശ്രിതത്വങ്ങളും പ്രവർത്തിച്ചാലും, ഇൻസ്ട്രുമെന്റ് ചെയ്യാത്ത ക്ലാസ് നിലനിർത്തുന്നു.
distro വായിക്കുന്നത്
`APPLICATIONINSIGHTS_CONNECTION_STRING` പരിസ്ഥിതിയിൽ നിന്ന്, ഒരു
Bicep വഴി ചേർത്ത Container Apps secret ആയി. ആ മൂല്യം
ഇല്ലാത്തതിനാൽ ടെലിമെട്രി എക്‌സ്‌പോർട്ടർ ആരംഭിക്കില്ല; അതിനാൽ പ്രാദേശിക പരിശോധനകൾ ഓഫ്‌ലൈനായി പ്രവർത്തിക്കും. Node, Python ഇൻസ്ട്രുമെന്റേഷനുകൾ
സ്റ്റാൻഡേർഡ് ട്രേസ് കോൺടെക്സ്റ്റ് കൈമാറണം; Azure ഇൻജഷനും സേവനങ്ങൾക്കിടയിലെ കോറിലേഷനും
വിന്യാസ പരിശോധന ഇനിയും ആവശ്യമാണ്.

ഇൻകമിംഗ് HTTP SERVER സ്പാനുകൾ പൂരിപ്പിക്കേണ്ടത് `requests`; ഔട്ട്‌ഗോയിംഗ് HTTP CLIENT
സ്പാനുകൾ പൂരിപ്പിക്കുന്നു `dependencies`. Python `logger.info` സന്ദേശങ്ങൾ പൂരിപ്പിക്കുന്നു `traces`,
അല്ല `requests`, അവയുടെ ടെക്സ്റ്റിൽ “Request” എന്ന് പറയുന്നുണ്ടെങ്കിലും. Gateway `console.log`
സന്ദേശങ്ങൾ stdout ലോഗുകളായി തുടരുന്നു; console telemetry പ്രവർത്തനക്ഷമമാക്കിയിട്ടില്ല. Sampling-ഉം
ingestion വൈകുന്നതും കാരണം ഈ പട്ടികകളിലെ വരികളുടെ എണ്ണം ഒരുപോലെയായിരിക്കണമെന്നില്ല.
സജ്ജമാക്കാത്ത runtime `OTEL_SERVICE_NAME` ഇതുപോലൊരു fallback role സൃഷ്ടിക്കുന്നു
`unknown_service:python3.15`; ഇത് മാത്രം കൊണ്ട് request tracing തകരാറിലാണെന്ന് അർത്ഥമില്ല.
ആ runtime variable നിലവിൽ Bicep വഴി inject ചെയ്യുകയോ azd env-ൽ നിന്ന് map ചെയ്യുകയോ ചെയ്യുന്നില്ല.

Application Insights ലോഗുകളിൽ, അഭ്യർത്ഥനകൾ സൃഷ്‌ടിച്ച് പരിശോധിക്കുക:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python ആപ്ലിക്കേഷൻ സന്ദേശങ്ങൾക്ക്:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ഇൻജെക്ഷൻ വൈകിയതും സാമ്പിളിംഗ് അനുവദിക്കുക; കൃത്യമായ അഭ്യർത്ഥന എണ്ണവും
ഉറപ്പുള്ള വിമർശന സമയവും പ്രതീക്ഷിക്കരുത്. കരാറായ അലർട്ടുകളോ ഡാഷ്‌ബോർഡുകളോ ക്രമീകരിച്ചിട്ടില്ല.

## പ്രായോഗിക അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: കാറ്റലോഗ് മാറ്റുക

**ആരംഭിക സ്ഥലം:** `src/product-service/main.py`.
**ലക്ഷ്യം:** സ്വതന്ത്ര സേവന വിന്യാസം പരിശോധന.
Laptop സ്റ്റോക്ക് 50-ൽ നിന്നും 49-ആയി ക്രമീകരിച്ച `products` പട്ടികയിൽ മാറ്റം വരുത്തുക,
`azd deploy product-service` നിർവഹിച്ച്, പിന്നെ `${GATEWAY_URL}/api/products/1` അഭ്യർത്ഥിക്കുക.

**വിജയ മാനദണ്ഡങ്ങൾ / പരിഹാരം:** HTTP 200 കൂടാതെ `"stock":49`. 50 പുനസ്ഥാപിച്ച് വീണ്ടും വിന്യസിക്കുക.
**സാധാരണ പ്രശ്നം:** കാറ്റലോഗിന് പകരം അതിന്റെ സേവനം എഡിറ്റ് ചെയ്യുക.
ഇത് സ്രോതസ്സ് ഡാറ്റ മാറ്റുന്നു, സ്ഥിരമായ ഇൻവെന്ററി ഡേറ്റാബേസ് അല്ല.

### പരീക്ഷണം 2: റെപ്ലിക്ക കോൺഫിഗറേഷൻ പരിശോധന

**തുടക്കം പോയിന്റ്:** `infra/app/product-service.bicep`.
**ലക്ഷ്യം:** ഓട്ടോസ്കെയിലിംഗ് കരുതാതെ ഒരു ഇൻഫ്രാസ്ട്രക്ചർ മാറ്റം നിരീക്ഷിക്കുക.
`minReplicas: 1` ൽ നിന്ന് `minReplicas: 2` ആയി മാറ്റുക, `azd up` പ്രവർത്തിപ്പിക്കുക, ശേഷം:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**വിജയ മാനദണ്ഡങ്ങൾ:** കോൺഫിഗർ ചെയ്ത കുറഞ്ഞത് 2 ആയിരിക്കണം, മാക്സിമം 10 ആയിരിക്കും.
കുറഞ്ഞത് 1 പുനസ്ഥാപിച്ച് `azd up` പ്രവർത്തിപ്പിക്കുക.
**സാധാരണ പ്രശ്നം:** `azd deploy` ഒറ്റയ്ക്ക് ബന്ധപ്പെട്ടിട്ടില്ലാത്ത പങ്കുവെച്ച
ഇൻഫ്രാസ്ട്രക്ചറിലേക്ക് മാറ്റങ്ങൾ ബാധകമാക്കുന്നില്ല. പരാജയ സിമുലേഷനായി `maxReplicas` നുള്ളിലേക്ക് ക്രമീകരിക്കരുത്.
ഇത് കോൺഫിഗറേഷൻ പരിശോധിക്കുന്നു, ലോഡ്-ടെസ്റ്റ് അല്ല അല്ലെങ്കിൽ ഉറപ്പുള്ള തൽക്ഷണ റെപ്ലിക്കയുടെ എണ്ണം.

### പരീക്ഷണം 3: ലൊക്കലായി ലഭ്യമല്ലാത്ത-സേവനം കൈകാര്യം ചെയ്യൽ പരിശോധന

**തുടക്കം പോയിന്റ്:** മുകളിൽ ഉള്ള രണ്ട് ലൊക്കൽ ഡോക്കർ കണ്ടെയ്‌നറുകളും പ്രവർത്തിക്കുകയാണ.
**ലക്ഷ്യം:** ബാക്ക്എൻഡ് പരാജയം ഒരു നഷ്ടപ്പെട്ട ഉൽപന്നത്തിൽ നിന്നായി വേർതിരിക്കുക.
ഉൽപന്ന കണ്ടെയ്‌നർ മാത്രം നിർത്തുക:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**വിജയ മാനദണ്ഡങ്ങൾ:** നിർത്തിയിരിക്കുന്നപ്പോൾ, ഗേറ്റ്വേ 503 റിട്ടേൺ ചെയ്യുകയും
`"error":"Product service unavailable"` കൂടെ; പുനരാരംഭിച്ച ശേഷം, ലിസ്റ്റ് 200 റിട്ടേൺ ചെയ്യുക.
ആവശ്യമുണ്ടെങ്കിൽ ചെറിയ സ്റ്റാർട്ടപ്പ് വൈകിയ്ക്കൽക്ക് ശേഷം വീണ്ടും ശ്രമിക്കുക.
**സാധാരണ പ്രശ്നം:** ഗേറ്റ്വേ നിർത്തുന്നത് ഒരു മറ്റ് പരാജയം പരിശോധിക്കുന്നതാണ് (HTTP പ്രതികരണം ഇല്ല).

## ചെലവുകളും പ്രൊഡക്ഷൻ വ്യവസ്ഥകളും

ഡീഫോൾട് കുറഞ്ഞ റെപ്ലിക്കകൾ കമ്പ്യൂട്ട് പ്രവർത്തനക്ഷമമാക്കുന്നു. റെജിസ്ട്രിയും മോണിറ്ററിംഗും കൂടി
ചാർജുകൾ വരുന്നു. ഒട്ടുമിക്ക $50 / മാസം ആകെ ഉറപ്പിക്കപ്പെട്ടിട്ടില്ല: പ്രാദേശിക CPU / മെമ്മറി,
റെപ്ലിക്ക മണിക്കൂറുകൾ, അപേക്ഷകൾ, റെജിസ്ട്രി, ലോഗ് സൂക്ഷണമുള്‍പ്പടെ കണക്കാക്കുക.
[Azure വില നിരക്കുകളെ കാൽക്കുലേറ്റർ](https://azure.microsoft.com/pricing/calculator/).
പഠന വലയം ഔദ്യോഗികമായി മായ്ക്കുക.

പ്രൊഡക്ഷൻ ജോലിയിൽ പ്രാമാണീകരണം/അധികാരനിർണ്ണയം, പരിധിനിശ്ചയിച്ച മാനേജുചെയ്ത ഐഡന്റിറ്റികൾ,
സ്ഥിരമായ ഡാറ്റ, ഇൻപുട്ട്/പ്രതികരണ സാധൂകരണം, നിരീക്ഷണക്ഷമതാ പരിശോധന,
ലോഡ്/പരാജയ പരിശോധന, CI/CD, അലേർട്ടുകൾ, വീണ്ടെടുക്കൽ നടപടിക്രമങ്ങൾ. ഒരു ഓർഡർ
സേവനം, ക്യൂ, അല്ലെങ്കിൽ ഡാറ്റാബേസ് ചേർക്കുന്നത് വേറിട്ട നടപ്പാക്കൽ ജോലിയാണ്; അത് പൂർത്തിയായ
പരിശീലനമോ ഇതിനകം ഇവിടെ ലഭ്യമായ സവിശേഷതയോ അല്ല.

## പ്രശ്‌ന പരിഹാരവും ശുചിത്വവും

- **ആദ്യ provision സമയത്ത് ഇമേജ് കണ്ടെത്തിയില്ല:** bootstrap പൊതുവായി ലഭ്യമായ ഇമേജ് ഉപയോഗിക്കണം;
  പ്രധാന ഇമേജ് പാരാമീറ്ററിന്റെ സ്ഥിരസ്ഥിതികളും deployment module മാപ്പിങ്ങുകളും പരിശോധിക്കുക.
- **503 ഉൽപ്പന്നങ്ങൾ:** ഉൽപ്പന്ന ലോഗുകൾ, ഇമേജ് റിവിഷൻ, ഇൻജെക്റ്റ് ചെയ്ത ആന്തരിക HTTPS URL എന്നിവ പരിശോധിക്കുക.
- **404 അപ്രതീക്ഷിത പാത:** ഉൽപ്പന്ന API വായനയ്ക്ക് മാത്രമുള്ളതാണ്; നിലവിലില്ലാത്ത CRUD handler-നെയല്ല, route-നെയാണ് പരിശോധിക്കേണ്ടത്.
- **ടെലിമെട്രി ഇല്ല:** അവ പുറത്തുകാട്ടാതെ runtime connection string-കൾ പരിശോധിക്കുകയും
  ingestion വൈകാൻ സമയം അനുവദിക്കുകയും ചെയ്യുക. connection-string environment variable
  ആരംഭിക്കുന്നതിന് മുമ്പ് നിലവിലുണ്ടെന്ന് ഉറപ്പാക്കുക; പ്രാദേശിക റണ്ണുകളിൽ ടെലിമെട്രി ഉദ്ദേശ്യപൂർവം പ്രവർത്തനരഹിതമാക്കിയിരിക്കും.
  framework import-കൾക്ക് മുമ്പ് SDK ആരംഭിക്കുന്നുവെന്ന് ഉറപ്പാക്കുക; commit ചെയ്ത lockfile ഇൻസ്റ്റാൾ ചെയ്യുക
  ഉപയോഗിച്ച് `npm ci`; OpenTelemetry API-യുടെ വ്യത്യസ്ത തലമുറകൾ കലരുന്നത്
  Node provider-നെ നിശ്ശബ്ദമായി പ്രവർത്തനരഹിതമാക്കാം. trace-ുകൾ മാത്രം ലോഗ് ചെയ്യുന്നത് Flask request instrumentation ഉണ്ടെന്ന് തെളിയിക്കുന്നില്ല.

ഈ സാമ്പിൾ ഡയറക്ടറിയിൽ നിന്നും:

```bash
azd down
```

മായ്ക്കൽ പ്രോമ്പ്റ്റുകൾ അവലോകനം ചെയ്യുകയും സമർപ്പിച്ച റിസോഴ്‌സ് ഗ്രൂപ്പിൻറെ ഒഴിവാക്കൽ പൂർണമാണ് എങ്കിൽ ഉറപ്പാക്കുക.

[മുൻപ്: Flask API](../../../../../examples/container-app/simple-flask-api) · [അടുത്തത്: ഡേറ്റാബേസ് ആപ്പ്](../../../../../examples/database-app) ·
[AI വികസനം](../../../docs/chapter-02-ai-development/README.md) ·
[കോഴ്സ് മുഖപുസ്തകം](../../../README.md) · [ഒരു പ്രശ്‌നം റിപ്പോർട്ട് ചെയ്യുക](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->