# Mga Halimbawa ng Pag-deploy ng Container App gamit ang AZD

Naglalaman ang direktoryong ito ng dalawang halimbawa sa pag-aaral na may source code, Dockerfiles,
Bicep infrastructure, at `azure.yaml`. Wala sa mga ito ang handa para sa produksyon.

## Pumili ng halimbawa

| Halimbawa | Ano ang naipatupad | Mga Kinakailangan |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Isang Python CRUD API, mga in-memory item, health probes, HTTP scaling | Pangunahing kaalaman sa CLI at HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | Node.js gateway, internal na read-only Python product service, telemetry at scaling | Kumpletuhin muna ang single-service sample |

Maglaan ng 30–60 minuto kasama na ang setup at beripikasyon. Nagkakaiba-iba ang oras ng provisioning sa Azure.

## Mga Kinakailangan

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) para sa mga utos ng beripikasyon
- Docker na may tumatakbong daemon para sa paggawa ng mga container images na ito
- Isang Azure subscription na may mga pahintulot sa paglikha ng resources at sapat na regional quota
- Bash para sa mga halimbawa ng shell, o katumbas na mga utos sa PowerShell

```bash
azd version
az version
docker info
azd auth login
az login
```

Magkahiwalay ang mga sesyon ng pag-login ng dalawang tool. Gumamit ng kasalukuyang stable na azd; ang kasalukuyang
bersiyong napatunayan sa oras ng pagsusuri (2026-12-10) ay 1.40.1. Ang mga mas lumang pahayag tungkol sa minimum na bersiyon ay hindi isang
garantiya ng pagiging tugma.

## Mabilisang pagsisimula

Mula sa root ng repository:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Inaasahan: HTTP 200 na may `"status": "healthy"`. Sundin ang README ng sample para gumawa,
magbasa, mag-update, at mag-delete ng isang item, at para suriin ang mga log.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Ang unang provisioning ay gumagamit ng isang public hello-world image sa port 80. Pinapayagan ng mga service-specific
Bicep parameter files ang `azd deploy` na palitan ito ng built application image
at ang tamang app port/probes (8000 para sa Flask/product, 8080 para sa gateway).
Panatilihin ang mga file na ito kasama ang kanilang `azure.yaml` `module` settings.

## Pagkonpigurasyon: ano ang nagbabago ng ano

Pinipili ng `azure.yaml` ang mga source directory, mga wika, mga host, at mga deployment module.
Ang CPU/memory ng container, ingress, mga probe, bilang ng replica, at mga scale rule ay tinutukoy
sa **Bicep**, hindi sa mga arbitraryong `resources`, `scale`, o `regions` service properties.

Nagtatago ang `azd env set SOME_VALUE ...` ng isang halaga nang lokal. Binabago lamang nito ang isang na-deploy
na resource kapag ang isang parameter, environment mapping, o hook ay tahasang kumokonsumo ng halagang iyon.
Hindi kumokonsumo ang mga halimbawang ito ng `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, o custom na canary settings mula sa mga halaga ng azd environment.
I-edit ang kaukulang Bicep at patakbuhin ang `azd up` para muling mag-provision at mag-deploy.

Huwag ilagay ang source ng application sa ilalim ng `infra/`. Dapat ituro ng `project` ang source
directory na naglalaman ng Dockerfile at dependency manifest.

## Monitoring at gastos

- `azd monitor --logs` nagbubukas ng view sa portal; hindi ito terminal log stream.
  Gamitin `az containerapp logs show --follow` kasama ang aktuwal na pangalan ng resource.
- Isinusulat ng simpleng API ang mga stdout log na kinokolekta sa pamamagitan ng Container Apps/Log Analytics.
  Hindi awtomatikong ini-instrument ang na-provision nitong Application Insights resource.
- Ginagamit ng microservices gateway ang Node.js Application Insights SDK; ang Python
  service ay gumagamit ng sinusuportahang Microsoft OpenTelemetry distro para sa mga kahilingan sa Flask,
  mga sinusuportahang dependency, at mga application log kapag nakatakda ang connection string nito.
- Maaaring bawasan ng Scale-to-zero ang mga singil sa compute, ngunit ang registry at pag-ingest ng log/storage
  ay maaari pa ring magastos. Pinananatiling tumatakbo ng mga default na setting ng microservices ang mga replica.
  Tantiyahin ang iyong rehiyon at paggamit sa
  [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

## Mga Advanced na pattern — hindi kabilang ang mga implementasyon

Ito ay mga direksyon sa disenyo, hindi mga karagdagang lokal na proyekto o copy-and-run snippets:

- **Persistent data at authentication:** palitan ang in-memory stores at magdagdag
  ng Microsoft Entra ID authentication/authorization bago ang produksyon.
- **Blue-green/canary:** gamitin ang Container Apps multiple-revision mode, revision
  labels, traffic weights, health verification, at rollback procedures.
  Walang `deploymentStrategy: canary` azd configuration sa mga halimbawang ito.
  Tingnan ang [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** lumikha ng hiwalay na environment at apps sa Bicep at idisenyo ang
  global routing at data consistency. Ang listahan ng serbisyo na `regions` ay hindi isang azd
  deployment mechanism.
- **Queue workers:** magdagdag ng worker source, dependencies, queue resources, isang managed
  identity na may mga data-plane roles, at isang authenticated scale rule. Huwag kopyahin
  ang isang walang laman na `src/worker` path at asahan ang isang tumatakbong proyekto.
- **Dapr:** mag-provision ng mga component, i-configure ang sidecar, i-install ang angkop na SDK,
  at ipatupad ang state/pub-sub error handling.
- **Secrets:** gumamit ng managed identity at role assignments kung maaari. Ang simpleng
  paggawa ng Key Vault ay hindi awtomatikong nagbibigay ng access sa mga application o naglo-load ng mga lihim.

## Mga Bersyon at mga lokal na pagsusuri ng regresyon

Gumagamit ang mga image ng Node.js 26 LTS at Python 3.15. Microsoft OpenTelemetry 1.6.0
nagsasaad `Python >=3.10` nang walang pinakamataas na limitasyon; kasalukuyang nagtatala ang mga PyPI classifier nito
ng mga bersyon hanggang 3.14, na hindi tahasang nag-aalis sa 3.15.
Nakatakda ang mga dependency sa mga stable na release na na-verify noong 2026-12-10.

• **Mga API ng Python**: Flask 3.1.3, Werkzeug 3.1.9, at Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0, at Application Insights 3.17.1.
  `npm ci` ay gumagamit ng isinamang lockfile na nasuri ang integridad.
  Pinananatili ng mga override para sa compatibility ang exporter `1.0.0-beta.47` at ang OpenTelemetry API
  `1.9.1` para sa OpenTelemetry 2.x graph ng SDK; ang exporter `beta.48` ay nagsasama ng
  hindi compatible na 3.x graph. Pinoprotektahan ng regression test para sa aktuwal na naka-enable na SDK ang hanggahang ito.
• **Telemetry ng Python**: `microsoft-opentelemetry` pinapalitan ng 1.6.0 ang hindi na ginagamit na
  `opencensus-ext-azure`. Kabilang sa stable na distribution nito ang mga upstream prerelease
  instrumentation ng OpenTelemetry/at exporter; ito ang
  hanay ng mga dependency ng suportadong package, hindi pahayag na GA na ang bawat transitive package.
• **Mga pag-pull ng image**: may sariling user-assigned managed identity ang bawat app na may
  saklaw sa registry `AcrPull`; hindi pinagana ang mga password ng registry admin. Ang principal na nagde-deploy
  ay nangangailangan ng pahintulot na gumawa ng mga role assignment gayundin ng mga resource.
  `LegacyRegistryPermissions` tahasang pinipili ang RBAC mode ng ACR para sa `AcrPull`;
  ang paglipat sa ABAC ay nangangailangan ng ibang mga role sa repository.

Sundin muna ang mga source-test command ng bawat sample. Pagkatapos, mula sa root ng repository,
patakbuhin ang mga shared HTTP smoke test laban sa **mga lokal mo lang na container**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

I-publish ang product port 8000 bilang host port 8001 para sa mga direktang pagsusuri ng produkto.
Kapag hindi nakatakda ang mga URL, lalaktawan ang sample na iyon. Ihinto lang ang iyong product container, pagkatapos ay subukan ang paghawak sa pagkabigo
gamit ang `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
at ang parehong unittest command (iwan `PRODUCT_URL` na hindi nakatakda). I-restart ito pagkatapos.
Saklaw ng mga pagsusuri ang aktuwal na CRUD, mga read-only na produkto, pagpapasa ng gateway, at mga error na na-sanitize
503. Hindi kailangan ang mga operasyon o kredensyal ng Azure.

Mga opisyal na sanggunian: [Siklo ng buhay ng Python](https://devguide.python.org/versions/),
[Mga release ng Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Suporta sa API at runtime ng Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[Kasaysayan ng mga upstream release](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
at [Rekomendasyon ng Microsoft para sa onboarding](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Bilang default, gumagamit ang mga Docker build ng pampublikong PyPI/npm. Kung gumagamit ang iyong environment ng aprubadong
anonymous na mirror, ipasa `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` o
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Huwag kailanman maglagay ng mga kredensyal sa build
arguments, lockfiles, `.env` mga file, o source code na naka-commit. Buuing muli ang npm lock
gamit ang `npm install --package-lock-only --omit-lockfile-registry-resolved` upang
environment-specific na feed/account URL ay hindi naitatala; nananatili ang mga integrity hash.

Gumagamit ang mga template ng Bicep ng mga stable na API:
[Container Apps/mga environment 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
at [mga resource group 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Hindi pinatutunayan ng lokal na compilation ang tagumpay ng deployment; maaaring
magbabala ang mas lumang mga bundle ng uri ng Bicep na hindi available ang pinakabagong schema ng Registry.

### Snapshot ng pagpapatunay — 2026-12-10

Matagumpay na na-build ang gateway image sa lokal na ARM64 Docker engine
(Node.js 26.15.0). Muling na-build at nasubukan ang dalawang Python image gamit ang
`--platform linux/amd64`, na nagpapatakbo ng Python 3.15.3. Tumatakbo ang lahat ng image bilang UID 1000. Gumamit ng aprubadong anonymous
package mirror dahil nabigo ang TLS handshake ng pampublikong package CDN sa
kapaligiran ng pagsubok; walang certificate check na hindi pinagana at walang bersyong ibinaba.
`azd` itinatakda bilang default ng Container Apps ang AMD64 para sa mga image build; hindi
kapalit ng pagpapatunay sa deployment at pag-ingest ng telemetry sa Azure ang mga lokal na image test.

• **Mga source test**: Flask 5/5, produkto 6/6, gateway 8/8 ang pumasa, kabilang ang isang totoong
  limang segundong timeout sa bawat ruta ng produkto ng gateway. Pumasa ang parehong Python image
  `python -m pip check`; walang `npm ls --omit=dev` naiulat na problema ang gateway.
• **Mga HTTP smoke test**: pumasa ang lahat ng tatlong suite laban sa mga binuong container sa
  mga loopback port na itinalaga nang pabago-bago. Nang ihinto lamang ang container ng produkto,
  nagbalik ang gateway ng mga ni-sanitize na 503 response; nang simulan itong muli, nagbalik ito ng 200 response.
  Ang mga pagsusuring isinagawa habang nakahinto ito at/matapos itong simulan muli ay sadyang lumaktaw sa dalawang hindi kaugnay na suite.
  Noong una, gumamit ang mga full-stack check na iyon ng Python 3.14; matapos itong i-update sa 3.15.3,
  pumasa ang parehong Python image sa mga source test, pagsusuri ng dependency, at totoong
  mga pagsusuri ng Gunicorn HTTP CRUD na/read-only muli sa AMD64.
• **Pagsisimula ng telemetry**: naglabas offline ng totoong Flask request span ang console exporter ng naka-install na Microsoft distro
  Hindi sinubukan ang pag-export at pag-ingest sa Azure.
  Nang maglaon, sa mga regression test na naka-enable ang telemetry, muling nakita ang nawawalang
  mga SERVER span bago inayos ang pagkakasunod-sunod ng pag-import ng framework. Kinailangan din ng Node ng malinis at
  tugmang dependency graph ng OpenTelemetry: dahil sa dating magkakahalong bersyon ng API nito, naging no-op ang provider kahit pumasa ang mga HTTP-only test. Ang inayos na lock
  ay nabubuo nang walang dating mga babala sa paglutas ng peer dependency, at ang totoong SDK
  ay nag-e-export na ngayon ng mga lokal na nakuhang
  span ng dependency ng request na may iisang trace ID./ngayon ay nag-e-export ng mga lokal na nakuhang request span ng dependency na may iisang trace ID.
• **Imprastraktura**: sina-compile ng mga lokal na command na ito ang dalawang pangunahing template
  at ang mga module ng serbisyo ng mga ito gamit ang Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Nagbabala ang compiler `BCP081` para sa Registry API 2026-11-01 (mga uri na wala pa sa
lokal na bundle ng compiler na iyon) at nag-anunsyo ng mas bagong Bicep; walang global na tool ang
na-update. `git diff --check -- examples/container-app` matagumpay. Ang repository
offline na tagasuri ng link ay nag-validate sa lahat ng tatlong na-edit na README: 15 lokal na link, zero
pagkabigo (isinagawa sa isang pansamantalang container dahil walang Markdown ang host).
Walang Azure resource
operation, deployment sa cloud, pag-publish ng image, o live na pag-verify ng telemetry
ang isinagawa para sa mga halimbawang ito. Pag-provision/pag-deploy at pagpapalaganap ng Azure RBAC
ay nananatiling magkakahiwalay na integration check.

## Paglilinis

Mula sa sample directory:

```bash
azd down
```

Suriin ang mga prompt ng pagtanggal at kumpirmahin na natanggal ang dedikadong resource group.
Huwag gamitin ang mga halimbawang ito bilang baseline sa produksyon nang walang karagdagang disenyo at pagsusuri.

[Index ng mga halimbawa](../README.md) · [Bahay ng kurso](../../README.md) ·
[Dokumentasyon ng Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[I-report ang isang isyu](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->