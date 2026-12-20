# ឧទាហរណ៍ដាក់ពង្រាយ Container App ជាមួយ AZD

ថតនេះមានគំរូសិក្សាចំនួនពីរ រួមទាំងកូដប្រភព និង Dockerfiles
ហេដ្ឋារចនាសម្ព័ន្ធ Bicep និង `azure.yaml`។ គំរូទាំងពីរនេះមិនទាន់បានពង្រឹងសុវត្ថិភាពសម្រាប់ប្រើក្នុងផលិតកម្មទេ។

## ជ្រើសរើសឧទាហរណ៍មួយ

| គំរូ | អ្វីដែលបានអនុវត្ត | លក្ខខណ្ឌតម្រូវជាមុន |
|---|---|---|
| [Flask API សាមញ្ញ](../../../../examples/container-app/simple-flask-api) | Python CRUD API តែមួយ, ធាតុក្នុងអង្គចងចាំ, health probes, ការធ្វើមាត្រដ្ឋាន HTTP | ចំណេះដឹងមូលដ្ឋានអំពី CLI និង HTTP |
| [មីក្រូសេវាកម្មពីរ](../../../../examples/container-app/microservices) | Gateway របស់ Node.js, សេវាកម្មផលិតផល Python សម្រាប់អានតែប៉ុណ្ណោះនៅខាងក្នុង, telemetry និងការធ្វើមាត្រដ្ឋាន | បញ្ចប់គំរូសេវាកម្មតែមួយជាមុនសិន |

ទុកពេល 30–60 នាទី រួមទាំងការរៀបចំ និងការផ្ទៀងផ្ទាត់។ ពេលវេលាផ្តល់ធនធាន Azure ខុសគ្នាទៅតាមតំបន់។

## លក្ខខណ្ឌតម្រូវជាមុន

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) សម្រាប់ពាក្យបញ្ជាផ្ទៀងផ្ទាត់
- Docker ដែល daemon របស់វាកំពុងដំណើរការ ដើម្បីបង្កើតរូបភាព container ទាំងនេះ
- ការជាវ Azure ដែលមានសិទ្ធិបង្កើតធនធាន និងកូតាតំបន់គ្រប់គ្រាន់
- Bash សម្រាប់ឧទាហរណ៍ shell ឬពាក្យបញ្ជា PowerShell ដែលមានមុខងារស្មើគ្នា

```bash
azd version
az version
docker info
azd auth login
az login
```

ឧបករណ៍ទាំងពីរមានសម័យចូលគណនីដាច់ដោយឡែកពីគ្នា។ ប្រើ azd កំណែស្ថិរភាពបច្ចុប្បន្ន; កំណែបច្ចុប្បន្ន
ដែលបានផ្ទៀងផ្ទាត់នៅពេលពិនិត្យ (2026-12-10) គឺ 1.40.1។ ការអះអាងអំពីកំណែអប្បបរមាចាស់ៗ មិនមែនជា
ការធានាភាពឆបគ្នាទេ។

## ចាប់ផ្ដើមរហ័ស

ពីថត root របស់ឃ្លាំងកូដ៖

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

លទ្ធផលដែលរំពឹងទុក៖ HTTP 200 ជាមួយ `"status": "healthy"`។ អនុវត្តតាម README របស់គំរូ ដើម្បីបង្កើត
អាន ធ្វើបច្ចុប្បន្នភាព និងលុបធាតុមួយ ព្រមទាំងពិនិត្យកំណត់ហេតុ។

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

ការផ្តល់ធនធានដំបូងប្រើរូបភាព hello-world សាធារណៈនៅលើ port 80។ ឯកសារប៉ារ៉ាម៉ែត្រ Bicep ជាក់លាក់តាមសេវាកម្ម អនុញ្ញាតឱ្យ
ជំនួសវាដោយរូបភាពកម្មវិធីដែលបានបង្កើត `azd deploy` និង port របស់កម្មវិធីដែលត្រឹមត្រូវ
និង/សម្រាប់ការត្រួតពិនិត្យ (8000 សម្រាប់ Flask/ផលិតផល, 8080 សម្រាប់ gateway).
រក្សាឯកសារទាំងនេះជាមួយការកំណត់របស់ `azure.yaml` `module` ពួកវា។

## ការកំណត់រចនាសម្ព័ន្ធ៖ អ្វីដែលកែប្រែអ្វី

`azure.yaml` ជ្រើសរើសថតប្រភព ភាសា host និងម៉ូឌុលដាក់ពង្រាយ។
CPU របស់ container/អង្គចងចាំ, ingress, probes, ចំនួន replica និងច្បាប់ធ្វើមាត្រដ្ឋាន ត្រូវបានកំណត់
ក្នុង **Bicep**, មិនមែនជា `resources`, `scale`តាមអំពើចិត្តទេ ឬជា `regions` លក្ខណៈសម្បត្តិសេវាកម្មនោះទេ។

`azd env set SOME_VALUE ...` រក្សាទុកតម្លៃមួយក្នុងមូលដ្ឋាន។ វាផ្លាស់ប្តូរ
ធនធានដែលបានដាក់ពង្រាយ លុះត្រាតែប៉ារ៉ាម៉ែត្រ ការផ្គូផ្គង environment ឬ hook ប្រើប្រាស់តម្លៃនោះយ៉ាងច្បាស់។
ឧទាហរណ៍ទាំងនេះមិនប្រើប្រាស់ `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`ឬការកំណត់ canary ផ្ទាល់ខ្លួនពីតម្លៃ environment របស់ azd ទេ។
កែសម្រួល Bicep ដែលពាក់ព័ន្ធ ហើយដំណើរការ `azd up` ដើម្បីផ្តល់ធនធានឡើងវិញ និងដាក់ពង្រាយ។

កុំដាក់កូដប្រភពកម្មវិធីនៅក្រោម `infra/`. `project` ត្រូវចង្អុលទៅថតប្រភព
ដែលមាន Dockerfile និង manifest នៃ dependency។

## ការត្រួតពិនិត្យ និងថ្លៃចំណាយ

- `azd monitor --logs` បើកទិដ្ឋភាពក្នុង portal; វាមិនមែនជាការផ្សាយកំណត់ហេតុក្នុង terminal ទេ។
  ប្រើ `az containerapp logs show --follow` ជាមួយឈ្មោះធនធានជាក់ស្តែង។
- API សាមញ្ញសរសេរកំណត់ហេតុ stdout ដែលប្រមូលតាមរយៈ Container Apps/Log Analytics។
  ធនធាន Application Insights ដែលបានផ្តល់មក មិនត្រូវបានបំពាក់ instrumentation ដោយស្វ័យប្រវត្តិទេ។
- Gateway របស់មីក្រូសេវាកម្មប្រើ Node.js Application Insights SDK; សេវាកម្ម Python
  ប្រើ Microsoft OpenTelemetry distro ដែលគាំទ្រ សម្រាប់សំណើ Flask, dependency ដែលគាំទ្រ
  និងកំណត់ហេតុកម្មវិធី នៅពេលកំណត់ connection string របស់វា។
- ការធ្វើមាត្រដ្ឋានចុះដល់សូន្យអាចកាត់បន្ថយថ្លៃ compute ប៉ុន្តែការផ្ទុក និងការបញ្ចូលកំណត់ហេតុក្នុង registry/នៅតែ
  អាចមានថ្លៃចំណាយ។ ការកំណត់លំនាំដើមរបស់មីក្រូសេវាកម្មរក្សា replica ឱ្យដំណើរការ។
  ប៉ាន់ប្រមាណតំបន់ និងការប្រើប្រាស់របស់អ្នកក្នុង
  [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

## លំនាំកម្រិតខ្ពស់ — មិនមានការអនុវត្តជាក់ស្តែងរួមបញ្ចូលទេ

ទាំងនេះជាទិសដៅរចនា មិនមែនជាគម្រោងមូលដ្ឋានបន្ថែម ឬ snippet ដែលអាចចម្លងហើយដំណើរការបានភ្លាមៗទេ៖

- **ទិន្នន័យជាប់លាប់ និងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ:** ជំនួសឃ្លាំងទិន្នន័យក្នុងអង្គចងចាំ ហើយបន្ថែម
  ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Microsoft Entra ID/និងការអនុញ្ញាត មុនប្រើក្នុងផលិតកម្ម។
- **Blue-green/canary:** ប្រើរបៀប multiple-revision របស់ Container Apps, revision
  labels, traffic weights, ការផ្ទៀងផ្ទាត់សុខភាព និងនីតិវិធី rollback។
  មិនមាន `deploymentStrategy: canary` ការកំណត់រចនាសម្ព័ន្ធ azd នៅក្នុងគំរូទាំងនេះទេ។
  មើល [ការគ្រប់គ្រង revision](https://learn.microsoft.com/azure/container-apps/revisions).
- **ច្រើនតំបន់:** បង្កើត environment និង app ដាច់ដោយឡែកក្នុង Bicep ហើយរចនា
  ការបញ្ជូនចរាចរណ៍សកល និងភាពស៊ីសង្វាក់គ្នានៃទិន្នន័យ។ បញ្ជីសេវាកម្ម `regions` មិនមែនជា
  យន្តការដាក់ពង្រាយរបស់ azd ទេ។
- **កម្មករ Queue:** បន្ថែមកូដប្រភព worker, dependency, ធនធាន queue, managed
  identity ដែលមានតួនាទី data-plane និងច្បាប់ធ្វើមាត្រដ្ឋានដែលបានផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។ កុំចម្លង
  ផ្លូវ `src/worker` ទទេមួយ ហើយរំពឹងថានឹងក្លាយជាគម្រោងដែលអាចដំណើរការបាន។
- **Dapr:** ផ្តល់ components, កំណត់ sidecar, ដំឡើង SDK ដែលត្រូវគ្នា
  និងអនុវត្តការគ្រប់គ្រង state/និងកំហុស pub-sub។
- **អាថ៌កំបាំង:** ប្រើ managed identity និងការកំណត់ role assignment នៅកន្លែងដែលអាចធ្វើបាន។ គ្រាន់តែ
  បង្កើត Key Vault មិនផ្តល់សិទ្ធិចូលប្រើឱ្យកម្មវិធី ឬផ្ទុកអាថ៌កំបាំងទេ។

## កំណែ និងការត្រួតពិនិត្យ regression ក្នុងមូលដ្ឋាន

រូបភាពប្រើ Node.js 26 LTS និង Python 3.15។ Microsoft OpenTelemetry 1.6.0
ប្រកាសថាគាំទ្រ `Python >=3.10` ដោយមិនកំណត់ព្រំដែនខាងលើ; បច្ចុប្បន្ន classifiers របស់ PyPI
រាយបញ្ជីកំណែរហូតដល់ 3.14 ដែលមិនមែនជាការដក 3.15 ចេញយ៉ាងច្បាស់លាស់ទេ។
Dependency ត្រូវបានកំណត់ជាប់នឹងកំណែ stable ដែលបានផ្ទៀងផ្ទាត់នៅថ្ងៃទី 2026-12-10។

• **Python APIs**: Flask 3.1.3, Werkzeug 3.1.9 និង Gunicorn 27.0.1។
• **Gateway**: Express 5.3.0, Axios 1.22.0 និង Application Insights 3.17.1។
  `npm ci` ប្រើ lockfile ដែលបាន commit និងពិនិត្យភាពត្រឹមត្រូវរួច។
  ការបង្ខំកំណែឱ្យឆបគ្នារក្សា exporter `1.0.0-beta.47` និង OpenTelemetry API
  `1.9.1` សម្រាប់ក្រាហ្វ OpenTelemetry 2.x របស់ SDK; exporter `beta.48` នាំចូលក្រាហ្វ 3.x ដែល
  មិនឆបគ្នា។ ការត្រួតពិនិត្យ regression ដោយបើក SDK ពិតប្រាកដ ការពារព្រំដែននេះ។
• **Python telemetry**: `microsoft-opentelemetry` 1.6.0 ជំនួស
  `opencensus-ext-azure`ដែលត្រូវបានលែងប្រើ។ កញ្ចប់ stable របស់វារួមបញ្ចូល prerelease ពី upstream
  OpenTelemetry instrumentations/និង exporters; នេះជាសំណុំ dependency របស់កញ្ចប់ដែលគាំទ្រ
  មិនមែនជាការអះអាងថាកញ្ចប់ transitive ទាំងអស់ជា GA ទេ។
• **ការទាញយករូបភាព**: app នីមួយៗមាន managed identity ដែលកំណត់ដោយអ្នកប្រើផ្ទាល់ខ្លួន
  ដែលកំណត់វិសាលភាពត្រឹម registry `AcrPull`; ពាក្យសម្ងាត់ admin របស់ registry ត្រូវបានបិទ។ Principal ដែលដាក់ពង្រាយ
  ត្រូវការសិទ្ធិបង្កើត role assignment បន្ថែមលើសិទ្ធិបង្កើតធនធាន។
  `LegacyRegistryPermissions` ជ្រើសរើសរបៀប RBAC របស់ ACR យ៉ាងច្បាស់សម្រាប់ `AcrPull`;
  ការប្ដូរទៅ ABAC តម្រូវឱ្យប្រើ repository role ផ្សេង។

អនុវត្តតាមពាក្យបញ្ជាតេស្ត source របស់គំរូនីមួយៗជាមុនសិន។ បន្ទាប់មក ពីថត root របស់ឃ្លាំងកូដ
ដំណើរការតេស្ត HTTP smoke រួមជាមួយ **តែ container មូលដ្ឋានរបស់អ្នកប៉ុណ្ណោះ**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

បោះពុម្ព port 8000 របស់ product ទៅជា host port 8001 សម្រាប់ការត្រួតពិនិត្យ product ដោយផ្ទាល់។
URL ដែលមិនបានកំណត់ នឹងរំលងគំរូនោះ។ បញ្ឈប់តែ container product របស់អ្នកប៉ុណ្ណោះ រួចសាកល្បងការគ្រប់គ្រងកំហុស
ដោយប្រើ `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
និងពាក្យបញ្ជា unittest ដូចគ្នា (ទុកឱ្យនៅ `PRODUCT_URL` មិនបានកំណត់)។ បន្ទាប់មកចាប់ផ្ដើមវាឡើងវិញ។
តេស្តគ្របដណ្ដប់លើ CRUD ពិតប្រាកដ, ផលិតផលអានតែប៉ុណ្ណោះ, ការបញ្ជូនបន្តរបស់ gateway និងកំហុស 503 ដែលបានលាក់ព័ត៌មានរសើប
។ មិនត្រូវការប្រតិបត្តិការ Azure ឬព័ត៌មានសម្ងាត់ទេ។

ឯកសារយោងផ្លូវការ៖ [វដ្តជីវិត Python](https://devguide.python.org/versions/),
[ការចេញផ្សាយ Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[API និងការគាំទ្រ runtime របស់ Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[ប្រវត្តិការចេញផ្សាយ upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
និង [អនុសាសន៍ណែនាំការចាប់ផ្ដើមប្រើប្រាស់របស់ Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker builds កំណត់លំនាំដើមប្រើ PyPI សាធារណៈ/និង npm។ ប្រសិនបើបរិស្ថានរបស់អ្នកប្រើ mirror ដែលបានអនុម័ត
ដោយមិនបាច់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ សូមបញ្ជូន `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` ឬ
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`។ កុំដាក់ព័ត៌មានសម្ងាត់ក្នុង build
arguments, lockfiles, `.env` ឯកសារ ឬកូដប្រភពដែលបាន commit។ បង្កើត npm lock ឡើងវិញ
ដោយប្រើ `npm install --package-lock-only --omit-lockfile-registry-resolved` ដើម្បីឱ្យ
URL គណនី feed ជាក់លាក់តាមបរិស្ថាន/មិនត្រូវបានកត់ត្រាទេ; hash សម្រាប់ពិនិត្យភាពត្រឹមត្រូវនៅដដែល។

គំរូ Bicep ប្រើ API ដែលមានស្ថិរភាព៖
[Container Apps/environments 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
និង [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
ការចងក្រងក្នុងមូលដ្ឋានមិនបញ្ជាក់ថាការដាក់ពង្រាយនឹងជោគជ័យទេ; កញ្ចប់ប្រភេទ Bicep ចាស់ៗអាច
ព្រមានថា schema Registry ថ្មីបំផុតមិនមានទេ។

### សេចក្ដីសង្ខេបលទ្ធផលផ្ទៀងផ្ទាត់ — 2026-12-10

រូបភាព gateway បាន build ដោយជោគជ័យលើ Docker engine ARM64 ក្នុងមូលដ្ឋាន
(Node.js 26.15.0)។ រូបភាព Python ទាំងពីរត្រូវបាន build ឡើងវិញ និងតេស្តដោយប្រើ
`--platform linux/amd64`ដោយដំណើរការ Python 3.15.3។ រូបភាពទាំងអស់ដំណើរការជា UID 1000។ បានប្រើ mirror កញ្ចប់អនាមិកដែលបានអនុម័ត
ព្រោះ TLS handshake ទៅកាន់ CDN កញ្ចប់សាធារណៈបរាជ័យក្នុងបរិស្ថានតេស្ត
; មិនបានបិទការពិនិត្យ certificate ឬបន្ថយកំណែទេ។
`azd` កំណត់ Container Apps ជាលំនាំដើមឱ្យ build រូបភាពជា AMD64; តេស្តរូបភាពក្នុងមូលដ្ឋានមិនមែនជា
ជំនួសការផ្ទៀងផ្ទាត់ការដាក់ពង្រាយ និងការបញ្ចូល telemetry ក្នុង Azure ទេ។

• **តេស្ត source**: Flask 5/5, product 6/6, gateway 8/8 បានជោគជ័យ រួមទាំង
  ការអស់ពេលពិតប្រាកដរយៈពេលប្រាំវិនាទីលើ route product នីមួយៗរបស់ gateway។ រូបភាព Python ទាំងពីរបានឆ្លង
  `python -m pip check`; gateway `npm ls --omit=dev` រាយការណ៍ថាគ្មានបញ្ហា។
• **តេស្ត HTTP smoke**: ឈុតតេស្តទាំងបីបានជោគជ័យជាមួយ container ដែលបាន build លើ
  port loopback ដែលកំណត់ដោយថាមវន្ត។ ការបញ្ឈប់តែ container product មួយ
  បានបង្កើតការឆ្លើយតប 503 របស់ gateway ដែលលាក់ព័ត៌មានរសើប; ការចាប់ផ្ដើមវាឡើងវិញ ធ្វើឱ្យការឆ្លើយតប 200 ត្រឡប់មកវិញ។
  ការតេស្តបញ្ឈប់/និងចាប់ផ្ដើមឡើងវិញ បានរំលងឈុតតេស្តពីរដែលមិនពាក់ព័ន្ធដោយចេតនា។
  ការត្រួតពិនិត្យ full-stack ទាំងនេះដំបូងប្រើ Python 3.14; បន្ទាប់ពីធ្វើបច្ចុប្បន្នភាពទៅ 3.15.3
  រូបភាព Python ទាំងពីរបានឆ្លងតេស្ត source ការត្រួតពិនិត្យ dependency និង
  ការត្រួតពិនិត្យ HTTP CRUD របស់ Gunicorn/និងការត្រួតពិនិត្យអានតែប៉ុណ្ណោះពិតប្រាកដម្តងទៀតលើ AMD64។
• **ការចាប់ផ្ដើម telemetry**: console exporter របស់ distro Microsoft ដែលបានដំឡើង
  បានបញ្ចេញ Flask request span ពិតប្រាកដក្រៅបណ្ដាញ។ ការនាំចេញទៅ Azure និងការបញ្ចូលទិន្នន័យ
  មិនត្រូវបានសាកល្បងទេ។ ការត្រួតពិនិត្យ regression បើក telemetry ជាបន្តបន្ទាប់ បានបង្ហាញថា SERVER span បាត់
  មុនពេលកែតម្រូវលំដាប់ import របស់ framework។ Node ក៏ត្រូវការក្រាហ្វ dependency OpenTelemetry ដែលស្អាត និង
  ឆបគ្នាផងដែរ៖ កំណែ API ចម្រុះពីមុន
  បានធ្វើឱ្យ provider មិនដំណើរការ ទោះបីតេស្តតែ HTTP បានជោគជ័យក៏ដោយ។ Lock ដែលបានកែតម្រូវ
  បង្កើតបានដោយគ្មានការព្រមាន peer-resolution ពីមុន ហើយ SDK ពិតប្រាកដ
  ឥឡូវនាំចេញ request span ដែលបានចាប់យកក្នុងមូលដ្ឋាន/និង dependency span ដែលមាន trace ID ដូចគ្នា។
• **ហេដ្ឋារចនាសម្ព័ន្ធ**: ពាក្យបញ្ជាទាំងនេះដែលដំណើរការតែក្នុងមូលដ្ឋាន បានចងក្រង template សំខាន់ទាំងពីរ
  និងម៉ូឌុលសេវាកម្មរបស់វាដោយប្រើ Bicep 0.48.1៖

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

កម្មវិធីចងក្រងបានព្រមាន `BCP081` ថាប្រភេទ Registry API 2026-11-01 (មិនទាន់មានក្នុង
កញ្ចប់កម្មវិធីចងក្រងក្នុងមូលដ្ឋាននោះនៅឡើយ) និងបានបង្ហាញ Bicep កំណែថ្មីជាងនេះ; មិនបានធ្វើបច្ចុប្បន្នភាពឧបករណ៍សកលទេ។
បានជោគជ័យ។ កម្មវិធីពិនិត្យតំណក្រៅបណ្ដាញរបស់ឃ្លាំងកូដ បានផ្ទៀងផ្ទាត់ README ទាំងបីដែលបានកែសម្រួល៖ តំណក្នុងមូលដ្ឋាន 15 តំណ និងបរាជ័យសូន្យ `git diff --check -- examples/container-app` ការត្រួតពិនិត្យតំណបាន
ដំណើរការក្នុង container បណ្ដោះអាសន្ន ព្រោះ host មិនមាន Markdown
ទេ។ មិនមានប្រតិបត្តិការ (Azure ធនធាន).
ការដាក់ពង្រាយ cloud ការបោះពុម្ពរូបភាព ឬការផ្ទៀងផ្ទាត់ telemetry ផ្ទាល់
ត្រូវបានអនុវត្តសម្រាប់គំរូទាំងនេះទេ។ ការផ្តល់ធនធាន
ការដាក់ពង្រាយ និងការផ្សព្វផ្សាយ RBAC របស់ Azure/នៅតែជាការត្រួតពិនិត្យ integration ដាច់ដោយឡែក។
នៅតែជាការត្រួតពិនិត្យ integration ដាច់ដោយឡែក។

## ការសម្អាត

ពីថតគំរូ៖

```bash
azd down
```

ពិនិត្យសំណើលុប ហើយបញ្ជាក់ថា resource group ដែលឧទ្ទិសសម្រាប់គោលបំណងនេះ ត្រូវបានលុបចេញ។
កុំប្រើគំរូទាំងនេះជាមូលដ្ឋានសម្រាប់ផលិតកម្ម ដោយមិនបន្ថែមការរចនា និងតេស្ត។

[លិបិក្រមឧទាហរណ៍](../README.md) · [ទំព័រដើមវគ្គសិក្សា](../../README.md) ·
[ឯកសារ Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[រាយការណ៍បញ្ហា](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->