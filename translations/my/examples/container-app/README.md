# AZD ဖြင့် Container App တင်သွင်းခြင်း နမူနာများ

ဤလမ်းညွှန်တွင် source code၊ Dockerfile များ၊
Bicep အခြေခံအဆောက်အအုံနှင့် `azure.yaml`တို့ပါဝင်သော လေ့လာရေးနမူနာနှစ်ခု ရှိသည်။ ၎င်းတို့အနက် မည်သည့်နမူနာမျှ ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အပြည့်အဝပြင်ဆင်ထားခြင်း မရှိပါ။

## နမူနာတစ်ခု ရွေးပါ

| နမူနာ | အကောင်အထည်ဖော်ထားသည့်အရာ | လိုအပ်ချက် |
|---|---|---|
| [ရိုးရှင်းသော Flask API](../../../../examples/container-app/simple-flask-api) | Python CRUD API တစ်ခု၊ မှတ်ဉာဏ်အတွင်းရှိ ပစ္စည်းများ၊ ကျန်းမာရေးစစ်ဆေးမှုများ၊ HTTP အခြေပြု အတိုင်းအတာချဲ့ထွင်ခြင်း | CLI နှင့် HTTP အခြေခံဗဟုသုတ |
| [ဝန်ဆောင်မှုနှစ်ခုပါ မိုက်ခရိုဝန်ဆောင်မှုများ](../../../../examples/container-app/microservices) | Node.js gateway၊ အတွင်းပိုင်းမှသာ ဖတ်ရှုနိုင်သော Python product service၊ telemetry နှင့် အတိုင်းအတာချဲ့ထွင်ခြင်း | ဝန်ဆောင်မှုတစ်ခုတည်းပါ နမူနာကို အရင်ပြီးအောင်လုပ်ပါ |

စတင်ပြင်ဆင်ခြင်းနှင့် အတည်ပြုစစ်ဆေးခြင်းအပါအဝင် ၃၀–၆၀ မိနစ်ခန့် ခွင့်ပြုထားပါ။ Azure ပံ့ပိုးပေးချိန်များ ကွဲပြားနိုင်သည်။

## လိုအပ်ချက်များ

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) အတည်ပြုစစ်ဆေးရေး command များအတွက်
- ဤ container image များ တည်ဆောက်ရန် daemon လည်ပတ်နေသော Docker
- အရင်းအမြစ်များ ဖန်တီးခွင့်နှင့် ဒေသဆိုင်ရာ quota လုံလောက်မှုရှိသော Azure subscription
- shell နမူနာများအတွက် Bash သို့မဟုတ် တူညီသော PowerShell command များ

```bash
azd version
az version
docker info
azd auth login
az login
```

ကိရိယာနှစ်ခုတွင် login session သီးခြားစီ ရှိသည်။ လက်ရှိတည်ငြိမ်သော azd ကို အသုံးပြုပါ။ ယခု
သုံးသပ်ချိန်တွင် အတည်ပြုထားသော ထုတ်ဝေမှု (2026-12-10) သည် 1.40.1 ဖြစ်သည်။ ယင်းထက်ဟောင်းသော အနည်းဆုံးဗားရှင်းဆိုသည့် အဆိုများသည်
လိုက်ဖက်ညီမှုကို အာမခံခြင်း မဟုတ်ပါ။

## အမြန်စတင်ရန်

repository ၏ ပင်မလမ်းညွှန်မှ စတင်ပါ-

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

မျှော်မှန်းရလဒ်- HTTP 200 နှင့် `"status": "healthy"`ဖြစ်သည်။ ပစ္စည်းတစ်ခု ဖန်တီးရန်၊
ဖတ်ရန်၊ ပြင်ဆင်ရန်နှင့် ဖျက်ရန်အပြင် မှတ်တမ်းများကို စစ်ဆေးရန် နမူနာ README ကို လိုက်နာပါ။

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

ကနဦးပံ့ပိုးပေးမှုတွင် port 80 ရှိ အများသုံး hello-world image ကို အသုံးပြုသည်။ ဝန်ဆောင်မှုအလိုက်
Bicep parameter ဖိုင်များက `azd deploy` ၎င်းကို တည်ဆောက်ထားသော အက်ပ်လီကေးရှင်း image ဖြင့်
နှင့် မှန်ကန်သော app port နှင့်/စစ်ဆေးမှုများဖြင့် အစားထိုးခွင့်ပြုသည်။ (Flask အတွက် 8000/product အတွက်၊ gateway အတွက် 8080).
ဤဖိုင်များကို ၎င်းတို့၏ `azure.yaml` `module` ဆက်တင်များနှင့်အတူ ထားပါ။

## ဖွဲ့စည်းပုံ- ဘယ်အရာက ဘာကို ပြောင်းလဲသလဲ

`azure.yaml` source လမ်းညွှန်များ၊ ဘာသာစကားများ၊ host များနှင့် deployment module များကို ရွေးချယ်ပေးသည်။
Container CPU/မှတ်ဉာဏ်၊ ingress၊ စစ်ဆေးမှုများ၊ replica အရေအတွက်နှင့် scale စည်းမျဉ်းများကို
တွင် သတ်မှတ်ထားသည်။ **Bicep**, စိတ်ကြိုက်သတ်မှတ်၍မရသော `resources`, `scale`သို့မဟုတ် `regions` ဝန်ဆောင်မှုဆိုင်ရာ ဂုဏ်သတ္တိများ မဟုတ်ပါ။

`azd env set SOME_VALUE ...` တန်ဖိုးတစ်ခုကို စက်တွင်းတွင် သိမ်းဆည်းသည်။ parameter၊ ပတ်ဝန်းကျင် mapping သို့မဟုတ် hook က အတိအလင်း အသုံးမပြုပါက ၎င်းသည် deployment လုပ်ထားသော
အရင်းအမြစ်ကို ပြောင်းလဲမည် မဟုတ်ပါ။ ဤနမူနာများတွင်
သို့မဟုတ် azd ပတ်ဝန်းကျင်တန်ဖိုးများမှ သတ်မှတ်ထားသော canary ဆက်တင်များကို `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`အသုံးမပြုပါ။
သက်ဆိုင်ရာ Bicep ကို ပြင်ဆင်ပြီး `azd up` ပြန်လည်ပံ့ပိုးပေးကာ တင်သွင်းရန် လုပ်ဆောင်ပါ။

အက်ပ်လီကေးရှင်း source ကို `infra/`. `project` အောက်တွင် မထားပါနှင့်။ ၎င်းသည် source
လမ်းညွှန်၊ Dockerfile နှင့် dependency manifest ပါဝင်သည့်နေရာကို ညွှန်ပြရမည်။

## စောင့်ကြည့်ခြင်းနှင့် ကုန်ကျစရိတ်များ

- `azd monitor --logs` portal မြင်ကွင်းကို ဖွင့်ပေးခြင်းဖြစ်ပြီး terminal မှတ်တမ်းစီးကြောင်း မဟုတ်ပါ။
  အမှန်တကယ် resource အမည်ဖြင့် `az containerapp logs show --follow` ကို အသုံးပြုပါ။
- ရိုးရှင်းသော API သည် stdout မှတ်တမ်းများကို ရေးသားပြီး ၎င်းတို့ကို Container Apps/Log Analytics မှတစ်ဆင့် စုဆောင်းသည်။
  ပံ့ပိုးပေးထားသော ၎င်း၏ Application Insights resource တွင် အလိုအလျောက် instrumentation လုပ်ထားခြင်း မရှိပါ။
- မိုက်ခရိုဝန်ဆောင်မှုများ၏ gateway သည် Node.js Application Insights SDK ကို အသုံးပြုသည်။ Python
  ဝန်ဆောင်မှုသည် Flask တောင်းဆိုမှုများ၊ ပံ့ပိုးထားသော dependency များနှင့် အက်ပ်လီကေးရှင်းမှတ်တမ်းများအတွက် ပံ့ပိုးထားသော Microsoft OpenTelemetry distro ကို
  ၎င်း၏ connection string သတ်မှတ်ထားချိန်တွင် အသုံးပြုသည်။
- သုညအထိ လျှော့ချခြင်းက compute ကုန်ကျစရိတ်ကို လျှော့ချနိုင်သော်လည်း registry နှင့် မှတ်တမ်းထည့်သွင်းမှု/သိုလှောင်မှု
  အတွက် ကုန်ကျစရိတ်ရှိနေဆဲ ဖြစ်နိုင်သည်။ မိုက်ခရိုဝန်ဆောင်မှုများ၏ မူလဆက်တင်များတွင် replica များ ဆက်လက်လည်ပတ်နေသည်။
  သင့်ဒေသနှင့် အသုံးပြုမှုပမာဏကို
  [Azure ကုန်ကျစရိတ်တွက်ချက်စက်](https://azure.microsoft.com/pricing/calculator/).

## တွင် ခန့်မှန်းပါ။

အဆင့်မြင့်ပုံစံများ — အကောင်အထည်ဖော်ထားခြင်း မပါဝင်ပါ

- **တည်မြဲသောဒေတာနှင့် အထောက်အထားစစ်ဆေးခြင်း:** မှတ်ဉာဏ်အတွင်းရှိ store များကို အစားထိုးပြီး
  Microsoft Entra ID အထောက်အထားစစ်ဆေးခြင်းနှင့်/ထုတ်လုပ်မှုပတ်ဝန်းကျင်မတိုင်မီ ခွင့်ပြုချက်စစ်ဆေးခြင်းတို့ကို ထည့်ပါ။
- **Blue-green/canary:** ပုံစံများတွင် Container Apps multiple-revision mode၊ revision
  label များ၊ traffic weight များ၊ ကျန်းမာရေးအတည်ပြုစစ်ဆေးခြင်းနှင့် rollback လုပ်ထုံးလုပ်နည်းများကို အသုံးပြုပါ။
  ဤနမူနာများတွင် `deploymentStrategy: canary` azd ဖွဲ့စည်းပုံ မရှိပါ။
  ကြည့်ရန် [revision စီမံခန့်ခွဲမှု](https://learn.microsoft.com/azure/container-apps/revisions).
- **ဒေသစုံ:** Bicep တွင် သီးခြားပတ်ဝန်းကျင်များနှင့် app များ ဖန်တီးပြီး
  ကမ္ဘာလုံးဆိုင်ရာ လမ်းကြောင်းသတ်မှတ်ခြင်းနှင့် ဒေတာတစ်သမတ်တည်းရှိစေရေးကို ပုံစံချပါ။ ဝန်ဆောင်မှု `regions` စာရင်းသည် azd ၏
  deployment ယန္တရား မဟုတ်ပါ။
- **Queue worker များ:** worker source၊ dependency များ၊ queue resource များ၊ စီမံခန့်ခွဲထားသော
  data-plane role များပါသည့် identity နှင့် အထောက်အထားစစ်ဆေးထားသော scale စည်းမျဉ်းတို့ကို ထည့်ပါ။
  ဗလာ `src/worker` လမ်းကြောင်းကို ကူးယူရုံဖြင့် လည်ပတ်နိုင်သော project ရမည်ဟု မမျှော်လင့်ပါနှင့်။
- **Dapr:** component များ ပံ့ပိုးပေးပါ၊ sidecar ကို ပြင်ဆင်ပါ၊ ကိုက်ညီသည့် SDK ကို ထည့်သွင်းပါ၊
  နှင့် state/pub-sub အမှားကိုင်တွယ်မှုကို အကောင်အထည်ဖော်ပါ။
- **လျှို့ဝှက်ချက်များ:** ဖြစ်နိုင်သမျှ managed identity နှင့် role assignment များကို အသုံးပြုပါ။
  Key Vault တစ်ခု ဖန်တီးရုံဖြင့် အက်ပ်လီကေးရှင်းများကို ဝင်ရောက်ခွင့်ပေးခြင်း သို့မဟုတ် လျှို့ဝှက်ချက်များ တင်ပေးခြင်း မဖြစ်ပါ။

## ဗားရှင်းများနှင့် စက်တွင်း regression စစ်ဆေးမှုများ

image များတွင် Node.js 26 LTS နှင့် Python 3.15 ကို အသုံးပြုထားသည်။ Microsoft OpenTelemetry 1.6.0 သည်
အပေါ် ကန့်သတ်ချက်မပါဘဲ `Python >=3.10` ကို သတ်မှတ်ထားသည်။ ၎င်း၏ PyPI classifier များတွင် လက်ရှိ
ဗားရှင်း 3.14 အထိ ဖော်ပြထားသော်လည်း၊ ၎င်းသည် 3.15 ကို အတိအလင်း ဖယ်ထုတ်ထားခြင်း မဟုတ်ပါ။
Dependency များကို 2026-12-10 တွင် အတည်ပြုထားသော တည်ငြိမ်သည့် ထုတ်ဝေမှုများဖြင့် သတ်မှတ်ထားသည်။

• **Python API များ**: Flask 3.1.3၊ Werkzeug 3.1.9 နှင့် Gunicorn 27.0.1။
• **Gateway**: Express 5.3.0၊ Axios 1.22.0 နှင့် Application Insights 3.17.1။
  `npm ci` commit လုပ်ထားပြီး integrity စစ်ဆေးထားသော lockfile ကို အသုံးပြုသည်။
  လိုက်ဖက်ညီမှုအတွက် override များက exporter `1.0.0-beta.47` နှင့် OpenTelemetry API ကို
  `1.9.1` SDK ၏ OpenTelemetry 2.x dependency graph အတွက် ထိန်းသိမ်းထားသည်။ exporter `beta.48` က
  မကိုက်ညီသော 3.x graph ကို ထည့်သွင်းသည်။ SDK ဖွင့်ထားသည့်အခြေအနေကို စစ်ဆေးသည့် regression test က ဤကန့်သတ်ချက်ကို အမှန်တကယ် စစ်ဆေးသည်။
• **Python telemetry**: `microsoft-opentelemetry` 1.6.0 သည် အသုံးမပြုတော့သော
  `opencensus-ext-azure`ကို အစားထိုးသည်။ ၎င်း၏တည်ငြိမ်သော distribution တွင် upstream ကြိုတင်ထုတ်ဝေမှု
  OpenTelemetry instrumentation များနှင့်/exporter များ ပါဝင်သည်။ ဤသည်မှာ ပံ့ပိုးထားသော package ၏
  dependency အစုအဝေးသာဖြစ်ပြီး၊ transitive package တစ်ခုချင်းစီတိုင်း GA ဖြစ်သည်ဟု ဆိုလိုခြင်း မဟုတ်ပါ။
• **Image ဆွဲယူခြင်း**: app တစ်ခုချင်းစီတွင် သီးခြားသတ်မှတ်ပေးထားသော managed identity တစ်ခုစီ ရှိပြီး၊ ၎င်းတွင်
  registry အတိုင်းအတာသတ်မှတ်ထားသော `AcrPull`ခွင့်ပြုချက် ပါဝင်သည်။ registry admin စကားဝှက်များကို ပိတ်ထားသည်။ deployment လုပ်သော
  principal သည် resource များအပြင် role assignment များ ဖန်တီးခွင့်လည်း လိုအပ်သည်။
  `LegacyRegistryPermissions` သည် ACR ၏ RBAC mode ကို အတိအလင်း ရွေးချယ်ထားပြီး `AcrPull`;
  ABAC သို့ ပြောင်းရန် မတူညီသော repository role များ လိုအပ်သည်။

နမူနာတစ်ခုချင်းစီ၏ source-test command များကို အရင်လုပ်ဆောင်ပါ။ ထို့နောက် repository ၏ ပင်မလမ်းညွှန်မှ
မျှဝေထားသော HTTP smoke test များကို **သင့်စက်တွင်း container များအပေါ်သာ လုပ်ဆောင်ပါ။**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

တိုက်ရိုက် product စစ်ဆေးမှုများအတွက် product port 8000 ကို host port 8001 အဖြစ် ဖွင့်ပါ။
URL များကို သတ်မှတ်မထားပါက ထိုနမူနာကို ကျော်သွားမည်။ သင့် product container တစ်ခုတည်းကိုသာ ရပ်ပြီး၊ ထို့နောက် အမှား
ကိုင်တွယ်မှုကို `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
နှင့် တူညီသော unittest command ဖြင့် (စစ်ဆေးပါ။ `PRODUCT_URL` ကို သတ်မှတ်မထားဘဲ)ထားပါ။ ထို့နောက် ပြန်လည်စတင်ပါ။
စမ်းသပ်မှုများတွင် အမှန်တကယ် CRUD၊ ဖတ်ရှုရန်သာ product များ၊ gateway မှတစ်ဆင့် လမ်းကြောင်းပို့ခြင်းနှင့် သန့်ရှင်းစွာ ပြင်ဆင်ထားသော
503 အမှားတုံ့ပြန်မှုများ ပါဝင်သည်။ Azure လုပ်ဆောင်ချက် သို့မဟုတ် အထောက်အထားများ မလိုအပ်ပါ။

တရားဝင် ကိုးကားချက်များ- [Python lifecycle](https://devguide.python.org/versions/),
[Node.js ထုတ်ဝေမှုများ](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API နှင့် runtime ပံ့ပိုးမှု](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[upstream ထုတ်ဝေမှုမှတ်တမ်း](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
နှင့် [Microsoft ၏ စတင်အသုံးပြုရန် အကြံပြုချက်](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker build များတွင် မူလအားဖြင့် အများသုံး PyPI/နှင့် npm ကို အသုံးပြုသည်။ သင့်ပတ်ဝန်းကျင်တွင် အတည်ပြုထားသော
အမည်မဖော်ဘဲ အသုံးပြုနိုင်သည့် mirror ကို အသုံးပြုပါက `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` သို့မဟုတ်
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`ကို ပေးပို့ပါ။ အထောက်အထားများကို build
argument များ၊ lockfile များ၊ `.env` ဖိုင်များ သို့မဟုတ် commit လုပ်ထားသော source တွင် ဘယ်တော့မှ မထည့်ပါနှင့်။ npm lock ကို
ဖြင့် ပြန်လည်ထုတ်လုပ်ပါ၊ `npm install --package-lock-only --omit-lockfile-registry-resolved` သို့မှသာ
ပတ်ဝန်းကျင်အလိုက် feed/အကောင့် URL များကို မှတ်တမ်းတင်မထားဘဲ integrity hash များကို ထိန်းသိမ်းထားနိုင်မည်။

Bicep template များတွင် တည်ငြိမ်သော API များကို အသုံးပြုထားသည်-
[Container Apps/environments 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
နှင့် [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
စက်တွင်း compilation အောင်မြင်ခြင်းသည် deployment အောင်မြင်ကြောင်း သက်သေမပြပါ။ Bicep type bundle အဟောင်းများက Registry schema အသစ်ဆုံးကို မရရှိနိုင်ကြောင်း
သတိပေးနိုင်သည်။

### အတည်ပြုစစ်ဆေးမှုအခြေအနေ — 2026-12-10

gateway image ကို စက်တွင်း ARM64 Docker engine တွင် အောင်မြင်စွာ တည်ဆောက်နိုင်ခဲ့သည်။
(Node.js 26.15.0)ဖြစ်သည်။ Python image နှစ်ခုလုံးကို
`--platform linux/amd64`ဖြင့် ပြန်လည်တည်ဆောက်ပြီး စမ်းသပ်ခဲ့ကာ Python 3.15.3 ကို အသုံးပြုခဲ့သည်။ Image အားလုံးသည် UID 1000 ဖြင့် လည်ပတ်သည်။ အတည်ပြုထားသော အမည်မဖော်
နိုင်သည့် package mirror ကို အသုံးပြုခဲ့ရခြင်းမှာ စမ်းသပ်ပတ်ဝန်းကျင်တွင် အများသုံး package CDN ၏ TLS handshake မအောင်မြင်ခဲ့သောကြောင့် ဖြစ်သည်။
Certificate စစ်ဆေးမှုများကို မပိတ်ထားသကဲ့သို့ ဗားရှင်းများကိုလည်း အဟောင်းသို့ လျှော့ချထားခြင်း မရှိပါ။
`azd` သည် Container Apps image build များတွင် မူလအားဖြင့် AMD64 ကို သတ်မှတ်သည်။ စက်တွင်း image စမ်းသပ်မှုများသည်
Azure တွင် deployment နှင့် telemetry ထည့်သွင်းမှုကို အတည်ပြုစစ်ဆေးခြင်းအစား မဖြစ်နိုင်ပါ။

• **Source စမ်းသပ်မှုများ**: Flask 5/5၊ product 6/6၊ gateway 8/8 ခု အောင်မြင်ခဲ့ပြီး၊ gateway product route တစ်ခုစီတွင် အမှန်တကယ် ငါးစက္ကန့်
  timeout စမ်းသပ်မှု ပါဝင်သည်။ Python image နှစ်ခုလုံး အောင်မြင်ခဲ့ပြီး
  `python -m pip check`၊ gateway `npm ls --omit=dev` တွင် ပြဿနာမတွေ့ရှိခဲ့ပါ။
• **HTTP smoke test များ**: suite သုံးခုလုံးသည် တည်ဆောက်ထားသော container များအပေါ် ဒိုင်းနမစ်သတ်မှတ်ထားသော loopback port များဖြင့် အောင်မြင်ခဲ့သည်။
  product container တစ်ခုတည်းကို ရပ်လိုက်သည့်အခါ
  gateway မှ သန့်ရှင်းစွာ ပြင်ဆင်ထားသော 503 တုံ့ပြန်မှုများ ရရှိခဲ့ပြီး၊ ၎င်းကို ပြန်စတင်လိုက်သောအခါ 200 တုံ့ပြန်မှုများ ပြန်လည်ရရှိခဲ့သည်။
  ရပ်ပြီးနောက်/ပြန်စတင်စမ်းသပ်မှုများတွင် မသက်ဆိုင်သော suite နှစ်ခုကို ရည်ရွယ်ချက်ရှိရှိ ကျော်သွားခဲ့သည်။
  အစောပိုင်း full-stack စစ်ဆေးမှုများတွင် Python 3.14 ကို အသုံးပြုခဲ့သည်။ 3.15.3 သို့ အဆင့်မြှင့်ပြီးနောက်
  Python image နှစ်ခုလုံးသည် source test၊ dependency စစ်ဆေးမှုနှင့် အမှန်တကယ်
  Gunicorn HTTP CRUD/ဖတ်ရှုရန်သာ စစ်ဆေးမှုများကို AMD64 တွင် ထပ်မံအောင်မြင်ခဲ့သည်။
• **Telemetry စတင်မှု**: တပ်ဆင်ထားသော Microsoft distro ၏ console exporter သည်
  အင်တာနက်မချိတ်ဆက်ဘဲ Flask တောင်းဆိုမှု span အစစ်ကို ထုတ်ပေးခဲ့သည်။ Azure သို့ export လုပ်ခြင်းနှင့် ထည့်သွင်းခြင်းကို
  မစမ်းသပ်ခဲ့ပါ။ ထပ်မံစမ်းသပ်ထားသော telemetry ဖွင့်ထားသည့် regression test များတွင် framework import အစီအစဉ်ကို မပြင်မီ SERVER span များ
  ပျောက်နေကြောင်း ထပ်မံတွေ့ရှိခဲ့သည်။ Node အတွက်လည်း သန့်ရှင်းပြီး
  လိုက်ဖက်ညီသော OpenTelemetry dependency graph လိုအပ်ခဲ့သည်။ ယခင်က ရောနှောနေသော API ဗားရှင်းများကြောင့်
  HTTP သာ စမ်းသပ်မှုများ အောင်မြင်ခဲ့သော်လည်း no-op provider ကို ဖြစ်စေခဲ့သည်။ ပြုပြင်ထားသော lock သည်
  ယခင် peer-resolution သတိပေးချက်များမရှိဘဲ ဖန်တီးနိုင်ပြီး၊ SDK အစစ်သည်
  ယခု စက်တွင်းဖမ်းယူထားသော request/dependency span များကို မျှဝေထားသည့် trace ID ဖြင့် export လုပ်သည်။
• **အခြေခံအဆောက်အအုံ**: စက်တွင်းတွင်သာ လုပ်ဆောင်ခဲ့သော ဤ command များသည် ပင်မ template နှစ်ခုလုံး
  နှင့် ၎င်းတို့၏ ဝန်ဆောင်မှု module များကို Bicep 0.48.1 ဖြင့် compile လုပ်ခဲ့သည်-

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Compiler က `BCP081` Registry API 2026-11-01 အတွက် (type များသည်
ထိုစက်တွင်း compiler bundle တွင် မပါဝင်သေးကြောင်း) သတိပေးခဲ့ပြီး ပိုသစ်သော Bicep ကို ကြော်ငြာခဲ့သည်။ ကမ္ဘာလုံးဆိုင်ရာ ကိရိယာများကို
အဆင့်မြှင့်မထားပါ။ `git diff --check -- examples/container-app` အောင်မြင်ခဲ့သည်။ repository ၏
အော့ဖ်လိုင်း link စစ်ဆေးကိရိယာသည် ပြင်ဆင်ထားသော README သုံးခုလုံးတွင် local link ၁၅ ခုကို စစ်ဆေးခဲ့ပြီး အမှား
မရှိခဲ့ပါ။ (Host တွင် Markdown).
မရှိသောကြောင့် တစ်ကြိမ်သုံး container တစ်ခုတွင် လုပ်ဆောင်ခဲ့သည်။ Azure resource
လုပ်ဆောင်မှု၊ cloud deployment၊ image ထုတ်ဝေမှု သို့မဟုတ် တိုက်ရိုက် telemetry အတည်ပြုမှုတို့ကို ဤနမူနာများအတွက် မလုပ်ဆောင်ခဲ့ပါ။
ပံ့ပိုးပေးခြင်း၊/deployment လုပ်ခြင်းနှင့် Azure RBAC အကျိုးသက်ရောက်လာမှု
တို့သည် သီးခြား integration စစ်ဆေးမှုများအဖြစ် ကျန်ရှိနေသည်။

## ရှင်းလင်းဖယ်ရှားခြင်း

နမူနာလမ်းညွှန်မှ-

```bash
azd down
```

ဖျက်ရန် အတည်ပြုမေးမြန်းချက်များကို စစ်ဆေးပြီး သီးသန့် resource group ကို ဖယ်ရှားကြောင်း အတည်ပြုပါ။
ထပ်မံဒီဇိုင်းဆွဲခြင်းနှင့် စမ်းသပ်ခြင်းများ မပြုလုပ်ဘဲ ဤနမူနာများကို ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အခြေခံအဖြစ် မသုံးပါနှင့်။

[နမူနာများအညွှန်း](../README.md) · [သင်တန်းပင်မစာမျက်နှာ](../../README.md) ·
[Container Apps စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/container-apps/) ·
[ပြဿနာတစ်ခု တင်ပြရန်](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->