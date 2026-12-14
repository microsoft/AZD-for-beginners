# နှစ်ခုဝန်ဆောင်မှုပေါင်း မိုက်ခရိုဆာဗစ်များ — Azure Container Apps

**အဆင့်:** အလယ်အလတ် · **အချိန်:** ၄၅–၆၀ မိနစ် setup အပါအဝင်

ဒီသင်ယူမှုနမူနာက **Node.js API Gateway** နဲ့ **ဖတ်-only Python ထုတ်ကုန်ဝန်ဆောင်မှု** ကိုမှီတည်တည်ဆောက်ထားပါတယ်။
အရင်းအမြစ်၊ Dockerfiles၊ Bicep၊ နဲ့ azd ကွန်ဖီးဂျူရေးရှင်းများပါဝင်ပါတယ်။
၎င်းမှာ ထုတ်လုပ်မှုအဆင့်မတက်သေးသည့် စနစ်ဖြစ်သည်။

## သင်ယူမည့်အချက်များ

- ဝန်ဆောင်မှုနှစ်ခုကို အလွတ်တန်းသိသာစွာ တင်သွင်းတည်ဆောက်ပါ။
- HTTPS မှတဆင့် အတွင်းပိုင်း backend FQDN ကိုသုံးပါ။
- အောင်မြင်မှု၊ မတွေ့ရှိခြင်းနှင့် ဝန်ဆောင်မှုမရရှိနိုင်ခြင်းဖြေကြားချက်များကို အတည်ပြုပါ။
- telemetry နှင့် သီးခြားတိုးချဲ့နိုင်မှု နယ်နိမိတ်များကို နားလည်ပါ။

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

ထုတ်ကုန် ကတ်တလာတွင် မှတ်ဉာဏ်ထဲတွင် သတ်မှတ်ထားသော ထုတ်ကုန်ငါးခု ပါဝင်သည်။ **POST, 
PUT, သို့မဟုတ် DELETE ကိုင်တွယ်မှု မရှိပါ**၊ ဒေတာဘေ့စ်၊ စားသုံးသူ့ဝန်ဆောင်မှု၊ အမိန့်/အသုံးပြုသူ/အသိပေးဝန်ဆောင်မှု၊ 
C# သို့မဟုတ် Go ကုတ်များ မပါဝင်ပါ။ ၎င်းတို့သည် အနာဂတ်ဖွံ့ဖြိုးတိုးတက်မှုအတွက် အကြံအစည်များဖြစ်ပြီး ပါဝင်သော အင်္ဂါရပ်များ မဟုတ်ပါ။
ဂိတ်ဝေးသည် အသုံးပြုသူများအား အတည်ပြုသည် မဟုတ်ပါ။ အတွင်းပိုင်း ဝင်ရောက်မှုသည် လျှောက်လွှာ အတည်ပြုခွင့်အစား ထည့်သွင်းခြင်း မဟုတ်ပါ။


## လိုအပ်ချက်များ

အရင်ဆုံး ပြီးစီးအောင်လုပ်ပါ [Flask API တစ်ခုတည်း](../../../../../examples/container-app/simple-flask-api) ကို။
လက်ရှိတည်ငြိမ်သော azd ကို ထည့်သွင်းပါ (2026-12-10 တွင် အတည်ပြုထားသော ထုတ်ဝေမှု: 1.40.1)၊ Azure CLI၊
နှင့် daemon လည်ပတ်နေသော Docker။ Azure subscription တစ်ခု၊ resource
ဖန်တီးခွင့်နှင့် role သတ်မှတ်ခွင့်များ၊ ထို့အပြင် Container Apps ဒေသဆိုင်ရာ quota လိုအပ်သည်။

```bash
azd version
az version
docker info
azd auth login
az login
```

CLI ကိရိယာနှစ်ခုစလုံးတွင် ဆော့စ်ကွန်းတူ subscription ကို အသုံးပြုပါ။ အောက်ပါ command များမှာ Bash ကိုသုံးထားသည်။

## တပ်ဆင်ခြင်းနှင့် အတည်ပြုခြင်း

ကုဒ်သိုလှောင်ထားသော root ဖိုလ်ဒါမှစ၍-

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

**အောင်မြင်မှု:** health 200; list 200 နှင့် **ငါး**ပစ္စည်း; ပစ္စည်း ၁ သည် Laptop ဖြစ်ပြီး
၉၉၉.၉၉ ဈေးနှုန်းနှင့် စတော့ ၅၀ ရှိသည်; မသိသော ပစ္စည်းသည် 404 ပြန်ပေးသည်။
ဖော်ပြချက်များသည် အကြောင်းပြန်စာများတွင် ပါဝင်သည်; အချိန်တံဆိပ်များ မတူကွဲပြားသည်။

စတင် ပေးပို့ခြင်းသည် 80 port ပေါ်ရှိ ပရိသတ်ကြီး hello-world image များကို အသုံးပြုသည်၊
ထိုကြောင့် ရှိမရှိမသိရှိ image များကို ကုဒ်သိုလှောင်မှုရာထဲမှ ဆွဲယူရန် မကြိုးစားပါ။
ဝန်ဆောင်မှုအလိုက် Bicep module များနှင့် parameter ဖိုင်များသည် ဘေးကင်း image နှင့် app port/probes များဖြင့်
`azd deploy` အတွင်း ပြောင်းလဲ ထားသည်။ အဓိက parameter များမှာ ထုတ်ပြန်ထားသော image အမည်များကို နောက်ဆုံးအတွက်

ပေါင်းစည်းမှုအတွက် အဓိကထည့်သွင်းချက်များမှာ ယခင်အတိုင်း `environmentName`, `location`,
`apiGatewayImage`၊ နှင့် `productServiceImage`။ ပုံတန်ဖိုးများ၏ ချိတ်ဆက်ရမည့်နေရာများမှာ
`SERVICE_API_GATEWAY_IMAGE_NAME` နှင့် `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
ဝန်ဆောင်မှု ပါရာမီတာများသည် `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`၊ နှင့် `PRODUCT_SERVICE_HOST` အထွက်များဖြစ်သည်။ မှတ်ပုံတင်စာရင်း endpoint
မှာ `AZURE_CONTAINER_REGISTRY_ENDPOINT`ဖြစ်သည်။ အများပြည်သူသုံး အတည်ပြုစစ်ဆေးရေး endpoint သည်
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` သည် အတွင်းပိုင်း HTTPS URL ဖြစ်သည်။
အသုံးပြုသူက ပေးအပ်ရမည့် အထောက်အထားများ သို့မဟုတ် provision လုပ်ရန် ပါရာမီတာအသစ်များ မရှိပါ။

## ဝန်ဆောင်မှုများနှင့် ကွန်ယက်ဆက်သွယ်မှု

| ဝန်ဆောင်မှု | ထွက်ရှိသည့် endpoint များ | မူရင်း အရင်းအမြစ်များ |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 မျိုးခွဲများ |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 မျိုးခွဲများ |

Product ingress တွင် `external: false` နှင့် `allowInsecure: false` ပါဝင်သည်။ Bicep သည်
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ကို gateway ထဲသို့ထည့်သည်။ HTTP သည်
ပြောင်းလဲရန်ဖြစ်မည်။ HTTPS သည် သတ်မှတ်ထားသော ingress ကို ကိုက်ညီသည်။ DNS အတိုကောက်အမည်သည်
**အစစ်ဖြစ်သော Container App အမည်နှင့်ကိုက်ညီရမည်**၊ မရှိမှ logical service key `product-service` မဟုတ်ပါ။
သင့် laptop မှ အတွင်းပိုင်း URL ကို တိုက်ရိုက်ခေါ်ရန် မကြိုးစားပါနှင့်။

ဂိတ်ဝေးတွင် product ခေါ်ဆိုမှုများအတွက် ၅ စက္ကန့် timeout ရှိသည်။ မရှိသော product ID များ
404 အဖြစ် ပြန်လည်ပို့ဆောင်သည်။ သယ်ယူပို့ဆောင်ရေး ချို့ယွင်းမှုများ/အခြား backend ချို့ယွင်းမှုများသည် 503 ကို ပြန်ပေးသည်။ ဂိတ်ဝေး
`/health` သည် ဂိတ်ဝေးကိုသာ စစ်ဆေးပြီး backend ရရှိနိုင်မှုကို မစစ်ဆေးပါ။
တုံ့ပြန်ချက်များတွင် backend လိပ်စာများ သို့မဟုတ် exception အသေးစိတ်များကို မဖော်ပြပါ။ ပုံစံမမှန်သော JSON
သည် 400 ကို ပြန်ပေးပြီး၊ အရွယ်အစားကန့်သတ်ချက်ကျော်သော JSON body သည် 413 ကို ပြန်ပေးကာ၊ မသိသော route များသည် JSON 404 ကို ပြန်ပေးသည်။

## ဖိုင်များနှင့် ဖွဲ့စည်းမှု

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

ထိုစာရွက်စာတမ်းများတွင် `infra/app/*.bicep` တွင် Scaling, CPU/memory, ports, နှင့် probes များကို သတ်မှတ်ထားသည်။ ပြောင်းလဲပါ
ဖိုင်များကို ပြုပြင်ပြီး `azd up` ကို ပြေး၍ အင်ဖရာစက်မှုလုပ်ငန်းများကို သက်ဆိုင်စွာ အသုံးပြု၍ ထပ်တိုး ပြန်တင်ပါ။ ဤနမူနာတွင်
`GATEWAY_MAX_REPLICAS` ပတ်ဝန်းကျင်-အပြောင်းအလဲ ပါရာမီတာ မရှိပါ။

သာ code ပြောင်းလဲမှုများအတွက်:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node image တွင် Node 26 LTS ကို အသုံးပြုပြီး၊ Python image တွင် Python 3.15 ကို အသုံးပြုထားကာ Microsoft OpenTelemetry ၏ သတ်မှတ်ချက်နှင့် ကိုက်ညီသည်
Microsoft OpenTelemetry 1.6.0 ၏ `Python >=3.10` လိုအပ်ချက်။ နှစ်ခုလုံးသည် root မဟုတ်သော အသုံးပြုသူများအဖြစ် လုပ်ဆောင်ပြီး
`0.0.0.0`. Ingress/စစ်ဆေးမှုများတွင် port 8080 ကို အသုံးပြုသည် (ဂိတ်ဝေး) နှင့် 8000 (ထုတ်ကုန်)အသီးသီး။
သီးသန့် image များကို ဆွဲယူရာတွင် registry အလိုက် ကန့်သတ်ထားသော သီးခြား managed identity များကို အသုံးပြုပြီး `AcrPull`,
registry စီမံခန့်ခွဲသူ စကားဝှက်များကို အသုံးမပြုပါ။ Registry စီမံခန့်ခွဲသူ အကောင့်ကို ပိတ်ထားသည်။

source regression tests များအတွက်၊ စက်တွင်းတွင် Python 3.15 နှင့် Node.js 26.12.1 သို့မဟုတ် 26.x ၏ ပိုမိုသစ်လွင်သော ဗားရှင်းကို အသုံးပြုပါ:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

မျှော်မှန်းချက် - ထုတ်ကုန်စမ်းသပ်မှု ၆ ခုနှင့် Node စမ်းသပ်မှုရလဒ် ၈ ခု အောင်မြင်သည်။ Gateway စမ်းသပ်မှုများ
သည် အချိန်ကုန်ဆုံးခြင်း၊ ချိတ်ဆက်မှုပြတ်တောက်ခြင်း၊ backend 500
၊ 404၊ ID မမှန်ခြင်း၊ JSON ပုံစံမမှန်ခြင်းနှင့် အရွယ်အစားကြီးလွန်းသော input တို့အပါအဝင် local test backend ကို စမ်းသပ်သည်။ Azure
အထောက်အထားများ မလိုအပ်ပါ။ ဖွင့်ထားသော telemetry ဆိုင်ရာ regression စမ်းသပ်မှုများတွင်လည်း အသစ်စတင်ထားသော process များအတွင်း အစစ်အမှန် SDK များကို စမ်းသပ်ပြီး
span များကို Azure သို့ ပို့မည့်အစား local တွင် ဖမ်းယူသည်။
ကြည့်ရှုရန် [ဗားရှင်းနှင့် HTTP စမ်းသပ်မှုလမ်းညွှန်](../README.md#versions-and-local-regression-checks)
တိကျသော stable release များ၊ တရားဝင်ရင်းမြစ်များနှင့် ရွေးချယ်နိုင်သော package-mirror build arguments များအတွက်။

## Docker ဖြင့် ဒေသဆိုင်ရာ ဖွံ့ဖြိုးတိုးတက်မှု

ဤဥပမာဖိုင်ထဲမှ ပိတ်ဆို့ထား၍ အသုံးပြုပါ။ အသုံးပြုသူသတ်မှတ်ထားသော ကွန်ရက်ကို အသုံးပြုပါ၊ **မဟုတ်ပါ `localhost`
ကို တစ်ခုတည်းသော ကွန်တိန်နာမှ တစ်ခုတည်းသို့ ရောက်ရှိရန်**:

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

မျှော်မှန်းထားသည်မှာ ကုန်ပစ္စည်းငါးခုဖြစ်သည်။ HTTP ကို ဒီဒေါက်ခါးကွန်ရက် ဒေသတွင်းတွင်သာ အသုံးပြုသည်။

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## စောင့်ကြည့်ခြင်း

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` portal မြင်ကွင်းကို ဖွင့်ပေးသည်၊ terminal မှတ်တမ်းများကို stream လုပ်ပေးခြင်း မဟုတ်ပါ။
Node SDK ကို စတင်ရမည် **Express နှင့် Axios ကို load မလုပ်မီ**. Application
Insights 3.17.1 သည် စမ်းသပ်အတည်ပြုထားသော Node.js 26.15.0 runtime ကို ပံ့ပိုးသည် (၎င်း၏ Node 26 engine
အပိုင်းအခြားမှာ `^26.12.1`). npm overrides များက ၎င်း၏ exporter ကို ရည်ရွယ်ချက်ရှိရှိ
`1.0.0-beta.47`, Azure Monitor 1.21.0 ၏ dependency နှင့် ကိုက်ညီစေရန်၊ OpenTelemetry API ကိုလည်း
တွင် `1.9.1`, SDK 2.x peer အပိုင်းအခြားအတွင်း ဖြစ်သည်။ Exporter `beta.48` သည် SDK 3.x
dependencies များကို မိတ်ဆက်ပေးသည်။ ဤ dependency graph တွင် API မျိုးဆက်နှစ်ခုလုံးကို ခွင့်ပြုခြင်းကြောင့် registration
အမှားများနှင့် အလုပ်မလုပ်သော tracer provider ဖြစ်ပေါ်ခဲ့သည်။ ဤ compatibility ကန့်သတ်ချက်များကို အောက်ပါအချိန်အထိ ထိန်းသိမ်းထားပါ—
SDK အပ်ဒိတ်တစ်ခုက ဖွင့်ထားသော telemetry regression စမ်းသပ်မှုကို အောင်မြင်သည်အထိ။
HTTP instrumentation override သည် `@opentelemetry/instrumentation-http` သို့
`0.222.0` ကို ဖြေရှင်းရန် [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
ဤ release သည် signed URL ကဲ့သို့သော သိရှိထားသည့် အထိခိုက်မခံ query parameter များကို
ဝင်လာသော request span များမှ ဖယ်ရှားပေးသည်။ telemetry regression စမ်းသပ်မှုသည် ဤ
ဖယ်ရှားမှုကို အထိခိုက်မခံသော query parameter များကို မပြောင်းလဲဘဲ ထိန်းသိမ်းထားစဉ် စစ်ဆေးသည်။

Node SDK သည် gateway request များကို စုဆောင်းသည်/dependency များ။ Python သည် ပံ့ပိုးထားသော
`microsoft-opentelemetry` distro ကို အသုံးပြုပြီး၊ သက်တမ်းကုန်သွားသော OpenCensus ကို မသုံးပါ။ Flask ကို မဖန်တီးမီ၊
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
အလိုအလျောက် Flask request instrumentation နှင့် ပံ့ပိုးထားသော dependency
instrumentation၊ application logs များကို စီစဉ်သတ်မှတ်သည်။ Import `Flask` **ပြီးနောက်** ထိုခေါ်ဆိုမှုကို: ထို
instrumentor သည် အစားထိုးသည် `flask.Flask`, ထို့ကြောင့် ယခင်က `from flask import Flask`
ထားရှိခဲ့သော class သည် logging နှင့် HTTP dependencies များ အလုပ်လုပ်နေသော်လည်း instrumentation မလုပ်ထားသည့်အတိုင်း ဆက်ရှိနေသည်။
distro သည် ဖတ်ယူသည်
`APPLICATIONINSIGHTS_CONNECTION_STRING` environment မှ ရယူထားပြီး၊ Bicep က
Container Apps secret အဖြစ် ထည့်သွင်းပေးထားသည်။ telemetry exporter ကို မစတင်သည့်အချိန်တွင် ထိုတန်ဖိုး
မရှိသည့်အတွက် local tests များကို offline အနေဖြင့် လုပ်ဆောင်နိုင်သည်။ Node နှင့် Python instrumentation တို့သည်
ပုံမှန် trace context ကို ဆက်လက်ပို့ဆောင်သင့်သည်။ Azure ingestion နှင့် service များအကြား correlation
တို့ကို deployment ပြုလုပ်ရာတွင် စစ်ဆေးအတည်ပြုရန် လိုအပ်နေသေးသည်။

ဝင်လာသော HTTP SERVER span များက ဖြည့်သွင်းသင့်သော `requests`; ထွက်သွားသော HTTP CLIENT
span များက ဖြည့်သွင်းသည် `dependencies`. Python `logger.info` message များက ဖြည့်သွင်းသည် `traces`,
မဟုတ်ဘဲ `requests`, ၎င်းတို့၏စာသားတွင် “Request” ဟု ဖော်ပြထားသည့်အခါတွင်ပင်။ Gateway `console.log`
message များသည် stdout log များအဖြစ်သာ ကျန်ရှိသည်။ console telemetry ကို ဖွင့်မထားပါ။ Sampling နှင့်
ingestion ကြန့်ကြာမှုတို့ကြောင့် ဤဇယားများတွင် row အရေအတွက် တူညီမည်ဟု မဆိုနိုင်ပါ။
မသတ်မှတ်ထားသော runtime `OTEL_SERVICE_NAME` သည်
`unknown_service:python3.15`ကဲ့သို့သော fallback role တစ်ခုကို ဖြစ်ပေါ်စေသည်။ ၎င်းတစ်ခုတည်းကြောင့် request tracing ပျက်နေသည်ဟု မဆိုလိုပါ။
ထို runtime variable ကို လက်ရှိတွင် Bicep က inject လုပ်ပေးထားခြင်းမရှိသကဲ့သို့ azd env မှလည်း map လုပ်ထားခြင်းမရှိပါ။

Application Insights Logs တွင်၊ requests များ ပြုလုပ်ပြီး စစ်ဆေးပါ။

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python application စာတိုများအတွက်။

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ingestion ကာလနှင့် sampling ကို ခွင့်ပြုပါ၊ တိတိကျကျ request အရေအတွက် သို့မဟုတ် အာမခံထားသော လေထုကြာချိန် မျှော်လင့်မထားပါနှင့်။ သုံးစွဲသူ alert များ သို့မဟုတ် dashboards များ မထည့်သွင်းထားပါ။


## လက်တွေ့ လေ့ကျင့်မှုများ

### လေ့ကျင့်မှု ၁: ကက်တယ်လော့ကို ပြင်ဆင်ပါ

**စတင်ရာနေရာ:** `src/product-service/main.py`။
**ရည်မှန်းချက်:** လွတ်လပ်သောဝန်ဆောင်မှုစွန့်ပစ်မှုကို အတည်ပြုသည်။
Laptop ရဲ့စာရင်းအင်းကို 50 မှ 49 သို့ပြောင်းပြင်ပြီး `products` စာရင်းဒေတာတွင်၊
`azd deploy product-service` ကိုပြေးပြီးနောက် `${GATEWAY_URL}/api/products/1` ကိုတောင်းဆိုပါ။

**အောင်မြင်မှုစံချိန် / ဖြေရှင်းနည်း:** HTTP 200 နှင့်အတူ `"stock":49` ရပါမည်။ ထပ်မံ 50 ကိုပြန်တည်ဆောက်၍ ထပ်တလဲလဲတင်ပါ။
**ပုံမှန်ပြဿနာ:** စာရင်းကိုင်မှုတို့ကိုပိုင်ဆိုင်သောဝန်ဆောင်မှုမဟုတ်ဘဲ gateway ကိုပြင်ဆင်နေခြင်း။
ဤကိစ္စသည် အရင်းအမြစ်ဒေတာကိုပြောင်းလဲခြင်းဖြစ်ပြီး ပုံမှန်မပြောင်းလဲသော စတော့အမျိုးအစားဒေတာဘေ့စ်မှာ မဟုတ်ပါ။

### လေ့ကျင့်မှု ၂: ဥပမာမော်ဒယ်ဖွဲ့စည်းမှုပြင်ဆင်မှုကို အတည်ပြုပါ

**စတင်နေရာ:** `infra/app/product-service.bicep`။
**ရည်ရွယ်ချက်:** autoscaling ကိုခန့်မှန်းခြေမပြုဘဲ အဆောက်အအုံပြောင်းလဲမှုကိုကြည့်ရန်။
`minReplicas: 1` ကို `minReplicas: 2` သို့ပြောင်းပြီး `azd up` ကိုပြေးပါ၊ ထို့နောက်

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**အောင်မြင်မှုစံနှုန်းများ:** ကုန်ကြမ်းထားသောအနည်းဆုံးသည် 2 ဖြစ်ပြီး အများဆုံးသည် 10 အဖြစ်မပြောင်းလဲပါ။
အနည်းဆုံးကို 1 ပြန်ထားပြီး `azd up` ကို စစ်ဆေးပါ။
**အထူးပြောရမည့် ပြဿနာ:** `azd deploy` သီးသန့်တက်သောအခါ မဆက်စပ်သောမျှဝေထားသောအရာများ အပေါ် ပြောင်းလဲမှု မပြုလုပ်ပါ။
နေရာအခြေခံအဆောက်အဦ။ ချိုးဖျက်မှုစမ်းသပ်မှုအဖြစ် `maxReplicas` ကို သုညတန်ဖိုးထားခြင်း မလုပ်ပါနဲ့။
ဒါဟာ configuration ကိုသာ အတည်ပြုပေးတာဖြစ်ပြီး load-test လုပ်ခြင်းမဟုတ်ပါ၊ ဒါမှ မဟုတ် ချက်ချက်ပုံအကြိမ်ရေကို အာမခံခြင်းမဟုတ်ပါ။

### လေ့ကျင့်ခန်း ၃: ဒေသခံတွင် unavailable-service ကို စမ်းသပ်ခြင်း

**အစပျိုးချက်:** အထက်ပါ ဒေသခံ Docker container နှစ်ခုလုံး တက်နေပြီဖြစ်တယ်။
**ရည်ရွယ်ချက်:** backend ပျက်ကွက်မှုကို ပစ္စည်းပျောက်မှုနှင့် ခြားနားစေနိုင်ရန်။
ပစ္စည်း container ကိုသာ ရပ်ပါ။

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**အောင်မြင်မှုအချက်အလက်:** ရပ်ထားရင်းမှာ gateway က 503 ကို ပြန်ပေးမယ်၊
`"error":"Product service unavailable"` ရှိပြီး; ပြန်စလိုက်ရင်စာရင်းက 200 ပြန်ရရှိမယ်။
လိုအပ်ဆိုရင် စတင်တက်နိုင်ချိန်နည်းနည်း ကြာသေးမှ ပြန်ကြိုးစားပါ။
**အထွေထွေပြဿနာ:** gateway ကို ရပ်လိုက်တဲ့အခါ မတူညီတဲ့ ချို့ယွင်းမှု (HTTP တုံ့ပြန်ချက် မရှိခြင်း) ကို စမ်းသပ်တာဖြစ်တတ်တယ်။

## ကုန်ကျစရိတ်များနှင့် ထုတ်လုပ်မှု အတားအဆီးများ

ပုံသေ အနည်းဆုံး အမိန့်များသည် ကွန်ပျူတာကို အလုပ်လုပ်နေစေသည်။ မှတ်တမ်းပုံသွင်းခြင်းနှင့် ကြည့်ရှုစောင့်ကြည့်ခြင်းတို့သည်လည်း
ကုန်ကျစရိတ်များဖြစ်စေသည်။ အတည်ပြုပြီးသား $50/လ တိတိရှိသည် မဟုတ်ပါ: ဒေသအလိုက် CPU/မှတ်ဥာဏ်,
မိတ္တူနာရီ အားလုံး, ဘောက်အော်ဒါများ, မှတ်ပုံတင်ခြင်းနှင့် မှတ်တမ်းသိမ်းဆည်းမှုကို
[Azure စျေးနူန်းတွက်ချက်သူ](https://azure.microsoft.com/pricing/calculator/) တွင် ခန့်မှန်းပါ။
သင်ယူမှုအရင်းအမြစ်များကို အမြန် ဖျက်ပစ်ပါ။

ထုတ်လုပ်ရေးလုပ်ငန်းတွင် အထောက်အထားစစ်ဆေးခြင်း ပါဝင်ပြီး/ခွင့်ပြုချက်စစ်ဆေးခြင်း၊ scope သတ်မှတ်ထားသော managed identities များ၊
တည်မြဲသောဒေတာ၊ ထည့်သွင်းမှု/တုံ့ပြန်မှု အတည်ပြုစစ်ဆေးခြင်း၊ စောင့်ကြည့်နိုင်မှု အတည်ပြုခြင်း၊
ဝန်ပမာဏ/နှင့် ပျက်ကွက်မှု စမ်းသပ်ခြင်း၊ CI/CD၊ သတိပေးချက်များနှင့် ပြန်လည်ရယူရေး လုပ်ထုံးလုပ်နည်းများ။ အော်ဒါ
ဝန်ဆောင်မှု၊ queue သို့မဟုတ် database တစ်ခုကို ထည့်သွင်းခြင်းသည် သီးခြားအကောင်အထည်ဖော်ရေးလုပ်ငန်းတစ်ခုဖြစ်ပြီး ပြီးဆုံးပြီးသား
လေ့ကျင့်ခန်းမဟုတ်ဘဲ ဤနေရာတွင် ရရှိပြီးသား အင်္ဂါရပ်လည်း မဟုတ်ပါ။

## ဆုံးဖြတ်ရန်အခက်အခဲများနှင့် ရှင်းလင်းရေး

- **ပထမဆုံး provision လုပ်စဉ် Image မတွေ့ပါ:** bootstrap သည် အများသုံး image ကို အသုံးပြုသင့်သည်။
  အဓိက image parameter ၏ မူလတန်ဖိုးများနှင့် deployment module mapping များကို စစ်ဆေးပါ။
- **503 ထုတ်ကုန်များ:** ထုတ်ကုန်မှတ်တမ်းများ၊ image revision နှင့် ထည့်သွင်းထားသော internal HTTPS URL ကို စစ်ဆေးပါ။
- **404 မမျှော်လင့်ထားသော လမ်းကြောင်း:** ထုတ်ကုန် API သည် ဖတ်ရန်သာဖြစ်သည်။ မရှိသော CRUD handler ကိုမဟုတ်ဘဲ route ကို စစ်ဆေးပါ။
- **Telemetry မရှိပါ:** runtime connection string များကို မဖော်ပြဘဲ စစ်ဆေးပြီး
  ingestion နှောင့်နှေးမှုကို ခွင့်ပြုပါ။ connection-string environment variable သည်
  စတင်မှုမတိုင်မီ ရှိနေကြောင်း အတည်ပြုပါ။ local run များတွင် telemetry ကို ရည်ရွယ်ချက်ရှိရှိ ပိတ်ထားသည်။
  SDK စတင်မှုကို framework import များမတိုင်မီထားပြီး commit လုပ်ထားသော lockfile ကို
  ဖြင့် `npm ci`ထည့်သွင်းပါ။ OpenTelemetry API မျိုးဆက်များ ရောနှောနေပါက
  Node provider ကို တိတ်တဆိတ် ပိတ်သွားစေနိုင်သည်။ trace မှတ်တမ်းများရှိရုံဖြင့် Flask request instrumentation ကို သက်သေမပြနိုင်ပါ။

ဤ နမူနာ ဖိုင်လမ်းကြောင်းမှ။

```bash
azd down
```

ဖျက်ရန် မှတုံ့ပြန်ချက်များကို ပြန်လည်ကြည့်ရှု၍ ပုံမှန် အထူးသတ်မှတ်ထားသော သယံဇာတအုပ်စု ဖျက်ပစ်ထားသည်ကို သေချာပါစေ။

[ခေတ္တ: Flask API](../../../../../examples/container-app/simple-flask-api) · [နောက်တစ်ခု: ဒေတာဘေ့စ် app](../../../../../examples/database-app) ·
[AI ဖွံ့ဖြိုးမှု](../../../docs/chapter-02-ai-development/README.md) ·
[သင်တန်း မူလစာမျက်နှာ](../../../README.md) · [ပြဿနာတင်ရန်](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->