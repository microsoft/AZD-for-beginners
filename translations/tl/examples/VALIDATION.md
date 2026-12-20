# Talaan ng sample validation

Petsa ng pagsusuri: **Disyembre 10, 2026**. Inihihiwalay ng talaang ito ang mga lokal na
na application na naipapatupad mula sa mga scaffold ng imprastraktura, mga halimbawang bahagi ng aralin, at
mga panlabas na proyekto. Hindi pinatutunayan ng matagumpay na build o mocked test ang deployment.

## Baseline ng plano at release

1. Suriin ang pampublikong metadata ng release at mga lifecycle ng sinusuportahang/runtime model.
2. I-update kung kinakailangan ang apat na lokal na application at imprastraktura ng retail.
3. Magpatakbo ng mga nakatuong test ng application, container build, validation ng imprastraktura,
   pagsusuri ng mga link sa English, at mahigpit na workshop build.
4. Magsagawa ng mga nakabukod na Azure test kung pinahihintulutan ng authentication, quota ng rehiyon, at access sa
   network; tahasang itala ang mga hadlang.
5. Suriin kung may mga kredensyal sa diff bago isumite ang pull request.

Ang kasalukuyang stable na azd release ay
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Itinatakda ng dev container ang pangunahing bersyong ito ng CLI; ang `azd:0` feature tag ay isang
hiwalay na bersyon. Ang minimum na pangunahing bersyon para sa Foundry bundle, **1.37.0**, ay
isang minimum, hindi pahayag na ito ang pinakabagong release.

Pinananatili ng Release 1.40.2 ang mga panipi, backslash, at bagong linya habang isinasagawa ang pagpapalit ng environment sa Bicep/at Terraform
Muling patakbuhin ang `azd pipeline config` para sa mga kasalukuyang pipeline
at suriin ang muling nabuong pangangasiwa ng variable. Ang suporta sa extension provider sa
`azd infra generate` ay **preview**, hindi kinakailangan para sa mga sample na ito.

| Dependency | Kasalukuyang release na sinuri | Pinagmulan sa upstream |
|---|---|---|
| Python | 3.15.3 sa mga sinuring image ng application | [Mga download ng Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Mga release ng Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Hindi patunay ng pag-install ang metadata ng registry. Sa unang pag-install ng dependency, ginamit ang
isang index na walang mga kamakailang bersyon ng OpenAI. Nakatala sa pampublikong PyPI ang 3.66.0, ngunit nabigo sa TLS handshake ang endpoint para
sa metadata/ng pag-download nito mula sa validation host.
Matagumpay na na-install ang kaparehong **opisyal na GitHub release tag na 3.66.0** at pumasa ito sa
`pip check`, anim na mocked regression, at live inference. Walang certificate check na
na-disable. Nakasalalay pa rin ang karaniwang proseso ng pag-install mula sa PyPI sa access ng inyong
network sa CDN ng package.

## Matrix ng application at imprastraktura

| Sample | Saklaw | Katayuan ng validation |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | In-memory na CRUD application | Pumasa ang Python 3.15 AMD64 image, nakatuong CRUD regression, totoong lokal at naka-deploy na CRUD HTTP, pagkakapare-pareho ng dependency, Bicep, azd preview, at buong Azure deployment |
| [Microservices](../../../examples/container-app/microservices) | Gateway at read-only na product API | Node 26/Mga Python 3.15 image, nakatuong regression, totoong HTTP/pagbawi mula sa pagkabigo, Bicep, Azure preview/pumasa ang mga deployment, aktuwal na pag-ingest ng mga kahilingan sa server, at tatlong operasyong may ugnayan sa iba't ibang serbisyo |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 container regression, native ODBC 18, non-root na Gunicorn, Bicep/pumasa ang schema, Azure preview at deployment sa West US 3. Pumasa rin ang dalawang bootstrap run, pag-verify sa bagong koneksiyon ng limang nakaimbak na produkto at tamang SQL identity, at aktuwal na HTTP read gamit ang managed identity |
| [Chat](../../../examples/azure-openai-chat) | Lokal na CLI, proyektong Foundry na walang password/model | Anim na regression, pagkakapare-pareho ng dependency, Bicep, validation ng Azure template, azd 1.40.2 preview/package/pumasa ang provision, live inference, at history ng pag-uusap |
| [Retail](../../../examples/retail-multiagent-arm-template) | Mga placeholder para sa imprastraktura at hello-world | Standard/pumasa ang deployment sa iisang rehiyon ng West US 3 at ang dalawang HTTP check ng placeholder. Follow-up: 11 regression sa privacy ng tugon ng model/tugon/at aktuwal na inference ng embedding ng imbentaryo/pumasa; nananatiling nahahadlangan ang kumpletong multi-region provisioning gaya ng inilalarawan sa ibaba |

Ang default na model para sa chat `gpt-6.1-sol` (`2026-09-29`) at default na imbentaryo ng retail
`gpt-5.4-mini` (`2026-03-17`) ay nakalista bilang `GenerallyAvailable` sa catalog ng East US 2
Gumagamit ang mga embedding ng retail ng bersyong `text-embedding-3-small` bersyon `1`, hindi ng lumang
Ada embedding model. Obserbasyon ito na may petsa, hindi pangakong magiging available ito
sa bawat rehiyon o subscription. Suriin nang magkakahiwalay ang bawat rehiyon at huwag isama ang mga
hindi na ginagamit na/bersyon bago mag-provision.

Matagumpay na na-provision ang bagong nakalaang Foundry account/at proyekto/ng model. Ibinalik ng aktuwal na v1 inference na walang password ang hinihinging salita na may iniulat na 31 token;
Tamang ginamit ng ikalawang kahilingan ang naunang konteksto ng pag-uusap. Iniulat ng account
na
`disableLocalAuth: true`. Walang API key na kinuha o inimbak.

Ipinakikita ng retail test kung bakit hindi garantiya ng kapasidad ang matagumpay na ARM validation at quota ng model: nagbalik ang Search sa East US 2 ng
Ang nabigong operasyon ay siniyasat. Sa tahasang pag-apruba ng user, matagumpay na na-provision ang hiwalay na `InsufficientResourcesAvailable`.
standard na test sa iisang rehiyon ng West US 3
pagkatapos. Sinuri ang mga endpoint ng placeholder sa parehong test, at iniulat ng Search resource sa kumpletong muling pagsubok na matagumpay ang provisioning sa standard tier. Hindi/nina-validate ng mga unang test na iyon ang multi-region provisioning, inference ng embedding ng imbentaryo,
o gumaganang
agent application. Idinadagdag ng follow-up sa ibaba ang aktuwal na mga tawag sa imbentaryo at embedding
ngunit hindi nito sinasabing gumagana ang agent application./Natukoy din sa buong default model gate ang mga totoong depekto sa configuration: wala sa West US 2 ang kasalukuyang inventory model, at wala sa France Central ang napiling regional embedding SKU. Ginagamit na ngayon ng mga default ang West US 3 para sa imbentaryo at
para sa mga embedding. Pumasa ang mga pagsusuri ng bersyon ng lahat ng apat na default na model,
SKU at pinagsama-samang quota sa tatlong naka-configure na rehiyon. Hindi nangangahulugan ang global processing na sa rehiyon ng account nagaganap ang pagproseso.

Hindi lamang pag-upgrade ng dependency ang telemetry update; kailangang magsimula ang mga SDK
bago i-import ang kanilang mga web framework. Kinailangan din ng transitive graph ng OpenTelemetry ng Node ang mga dokumentadong compatible na override ng API
at exporter; kapag basta pinagsama ang magkakaibang henerasyon ng provider, walang nagagawang tracing. Sumasaklaw na rito ang mga totoong SDK span regression, at naglabas ang muling binuong Azure image ng mga server span ng parehong serbisyo na may magkakaparehong operation ID. stdout lamang ang ginagamit ng simpleng Flask sample; hindi awtomatikong ini-instrument ng Insights resource ang application na iyon.
`GlobalStandard` 1,536 dimensiyon/bersyon/mga pagsusuri ng SKU at pinagsama-samang
quota sa tatlong naka-configure na rehiyon. Hindi nangangahulugan ang global processing na sa rehiyon ng account nagaganap ang pagproseso.
Hindi nangangahulugan ang global processing na sa rehiyon ng account nagaganap ang pagproseso.

Natuklasan sa SQL cloud test ang dalawang depektong hindi nakita sa mga mocked read. Kailangang imapa ang user ng database sa
client ID ng managed identity
at kailangang magkaroon ng iisang transaction na may tahasang commit ang koneksiyon ng ODBC. Dati, nagtatala ang nested transaction ng tagumpay nang hindi sine-save ang schema,/mga seed row, o user. Sumasaklaw na sa commit at rollback ang mga stateful regression.
Dalawang beses nakumpleto ng muling binuong image ang bootstrap; pagkatapos ay tiniyak ng bagong koneksiyon ng administrator na eksaktong limang row ang nakaimbak at tama ang SQL user na client ID. Ibinalik ng managed identity ng naka-deploy na app ang inaasahang tugon sa health check, limang produkto na may eksaktong JSON field at presyo, katugmang detalye ng produkto, at tamang 404 para sa nawawalang produkto. Pinagana ang SQL Entra-only authentication at hindi pinagana ang authentication ng registry administrator.
Nagbalik ng
ang unang rehiyon ng SQL; nagtagumpay ang tahasang inaprubahang muling pagsubok sa
West US 3. Naiiba rin ang HTTPS proxy address ng validation host sa SQL connection address nito. Tanging ang eksaktong client address na iniulat ng SQL ang pinayagang gamitin para sa bootstrap; walang token, address, o hilaw na error ng koneksiyon ang inilathala.

Pinananatili ang mga nakalaang resource ng Foundry sa kahilingan ng user at maaari pa ring magkaroon ng singil ang mga ito. Pinahintulutan at isinumite ang paglilinis ng anim na iba pang resource group ng test. Kumpirmadong wala na ngayon ang lahat ng anim na orihinal na pansamantalang grupo, kasama ang dating nakabinbing grupo ng microservices. Noong una, pinanatili para sa pagsusuri ang mga follow-up na resource ng retail; kumpleto na ngayon ang hiwalay na inaprubahang paglilinis ng mga ito at natiyak na wala na ang grupo. Kumpirmadong wala na rin ang hindi nagamit na fallback group. Nananatili ang mga nakalaang Foundry resource ng chat. Walang ibang resource group na pinakialaman.
Follow-up na coverage at ligtas na mga plano sa deployment **Gumagamit ang follow-up ng nabuong test text at malinis na pampublikong source, hindi ng pribadong data ng application. Kabilang sa pampublikong ebidensiya ang mga bersyon ng package, pampublikong commit ID,**, mga check at resulta; hindi nito isinasama ang mga kredensyal, pribadong endpoint, identifier ng account at
resource, hilaw na environment dump, text ng model, at mga vector value.
`BEGIN TRANSACTION` Hiwalay ang mga build at lokal na test sa cloud deployment. Ang limang panlabas na
plano ng deployment sa ibaba ay
hindi isinagawa o inaprubahan para sa provisioning
at bawat isa ay
nangangailangan ng bagong pagsusuri sa availability ng serbisyo, quota, pahintulot, at privacy.
Aktuwal na mga tawag sa imbentaryo at embedding ng retail
Gumawa ang isang nakabukod na multi-region na pagtatangka ng deployment ng imbentaryo sa West US 3 at deployment ng embedding sa France Central. Tamang sinagot ng inventory model ang kathang-isip na tanong tungkol sa SKU ng produkto
sa pamamagitan ng nakumpletong tugon at positibong paggamit ng

token. Nagbalik ang embedding model ng dalawang natatanging naka-index, may hangganan, at hindi serong `ProvisioningDisabled`vector na may tig-1,536 dimensiyon
at positibong paggamit. Gumamit ang dalawang tawag ng mga Entra token na panandalian lamang ang bisa sa memorya ng proseso; walang API key na kinuha.
Nabigo pa rin ang kapasidad ng Search sa karaniwang East US 2 scaffold matapos ang matagumpay na ARM validation at preview na create-only. Nahadlangan naman ng limitasyon sa provisioning sa panig ng serbisyo ang tahasang inaprubahang fallback sa
West US 3; walang fallback group na nalikha. Itinigil ang mga karagdagang pagtatangka sa provisioning. Kailangang lutasin ng Azure support ang limitasyong iyon; hindi solusyon ang pagpapalit ng identity, rehiyon, o API.
Sa kahilingan ng user, kinansela at kinumpirmang nakansela ang parehong orihinal na ARM orchestration. Noong una, pinanatili para sa pagsusuri ang mga nakumpletong follow-up resource. Pagkatapos, inaprubahan ng user ang pagtanggal lamang sa natitirang retail validation group at tahasang pinanatili ang nakalaang chat Foundry group.

Nakumpleto ang pagtanggal sa retail at kinukumpirma ng kasunod na tahasang pagsusuri ng pag-iral na wala na ang grupo. Nananatili ang Foundry group; sinuri rin ang lahat ng anim na orihinal na pansamantalang grupo at ang hindi nagamit na fallback group, at wala na ang mga ito.
Read-only ang huling pagsusuri: hindi muling isinumite ang anumang pagtanggal, walang soft-deleted na item na permanenteng binura, at walang karagdagang provisioning na sinubukan. Maaari pa ring magkaroon ng singil ang mga nanatiling Foundry resource; maaaring maantala ang paglitaw sa mga talaan ng pagsingil para sa mga tinanggal na resource.
Hindi sertipikado ang paggawa ng bagong pangunahing grader account at kumpletong multi-region scaffold
Hindi pinakialaman ang nanatiling chat Foundry deployment.
Kinakailangan ng muling magagamit na
synthetic smoke checker
ang lahat ng apat na deployment at bumabagsak ito kung may kulang. Saklaw ng retail test suite ang mga pagsusuri sa tugon, hugis ng embedding, HTTPS destination, pagtanggi sa redirect, at pagtatago ng error. Hindi pumapasa ang tagumpay ng HTTP kung wala ang inaasahang kumpletong text, positibong paggamit, o kinakailangang hugis ng vector.
Kumpletong build ng dev-container image

## Matagumpay na nabuo ang buong features image sa

Python 3.15 Bookworm
Inilantad ng pagtatangka sa Trixie ang dalawang depekto sa setup: kinailangan ng Docker feature ang
pagpili sa Docker CE
, at may

sira
at **mga import ang Azure CLI package ng distro. Ini-install ng Bookworm ang Azure CLI ng Microsoft**; package gamit ang sarili nitong Python environment; hindi kailangang magkapareho ang bersyon ng interpreter ng CLI at application. Inayos din ang opsyonal na pag-install ng Node package upang maiwasan ang hindi kailangang nabibigong npm registry path.
Ang nakumpletong image ay

### Iniuulat nito ang application Python na

Azure CLI na
at
Python na kasama sa package ng CLI na/Iba ang Python patch ng dev-container image sa
mga hiwalay na sinuring 3.15.3 application image; hindi nangangahulugan ang magkatugmang minor-version tag na magkapareho ang patch release.
Nabibigo pa rin ang **default na post-create command sa TLS handshake ng pampublikong PyPI file-host sa validation network na ito**, Kapag tahasang pinili ang isang pampublikong mirror na beripikado ang certificate, pumapasa ang post-create at mahigpit na compilation ng workshop. Sa takbong iyon, pumapasa rin ang
, tulong ng MySQL at aktuwal na Bicep compilation. Opsyonal ang mirror at hindi ito nakapaloob sa default na configuration; tingnan ang

gabay sa dev-container
Walang certificate verification na na-disable.
Gumamit ang mga build ng na-export na pampublikong checkout na walang Git
cloud state, profile ng user,
SSH agent, authentication ng registry, pribadong environment file, o nakakabit na host Docker socket. Walang privileged container na pinatakbo. Saklaw ang pag-install ng Docker feature at mga tool ng client; hindi
sertipikado ng mga pagsusuring ito ang gawi ng privileged Docker-in-Docker daemon at

ang interaktibong pagsisimula ng VS Code
Codespaces. `Canceled`Mga pin ng panlabas na source at saklaw ng validation
Ginagamit ng panlabas na follow-up ang mga eksaktong pampublikong commit na ito, hindi ang nagbabagong branch.
Hindi
ang ginawa o inaprubahan para sa provisioning
at bawat isa ay
nangangailangan ng bagong pagsusuri sa availability ng serbisyo, quota, pahintulot, at privacy.
Nang walang
o nakakabit na host Docker socket.
Walang privileged container na pinatakbo.

Mga bagong pangunahing/at kumpletong multi-region scaffold ay
**hindi sertipikado**. Hindi pinakialaman ang nanatiling chat Foundry deployment.

Ang muling magagamit na [synthetic smoke checker](../../../examples/retail-multiagent-arm-template/verify_inference.py)
ay nangangailangan ng lahat ng apat na deployment at bumabagsak kung may kulang. Saklaw ng retail test suite ang mga pagsusuri sa tugon,
hugis ng embedding, HTTPS destination, pagtanggi sa redirect, at pagtatago ng error.
Hindi pumapasa ang tagumpay ng HTTP kung wala ang inaasahang kumpletong
text, positibong paggamit, o kinakailangang hugis ng vector.

### Kumpletong build ng dev-container image

Matagumpay na nabubuo ang buong features image sa **Python 3.15 Bookworm**. Ang
pagtatangka sa Trixie ay naglantad ng dalawang depekto sa setup: kinailangan ng Docker feature ang
pagpili sa Docker CE (`moby: false`), at may
sira `monitor` at `rdbms` mga import ang Azure CLI package ng distro. Ini-install ng Bookworm ang Azure CLI package ng Microsoft
gamit ang sarili nitong Python environment; hindi kailangang magkapareho ang bersyon ng interpreter ng CLI at application. Inayos din ang opsyonal na pag-install ng Node package
upang maiwasan ang hindi kailangang nabibigong npm registry path.
Ang nakumpletong image ay

Matagumpay na nabuo
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Iniulat nito ang application Python na **3.15.2**, Azure CLI na **2.94.1**, at ang
Python na kasama sa package ng CLI na **3.14.10**. Iba ang Python patch ng dev-container image sa
mga hiwalay na sinuring 3.15.3 application image; hindi nangangahulugan ang magkatugmang minor-version tag
na magkapareho ang patch release.

Ang **default na post-create command ay nabibigo pa rin sa TLS handshake ng pampublikong PyPI file-host sa validation network na ito
Kapag tahasang pinili ang**. isang
pampublikong mirror na beripikado ang certificate, pumapasa ang post-create at mahigpit na compilation ng workshop. Sa takbong iyon,
pumapasa rin ang `az monitor --help`, tulong ng MySQL at aktuwal na Bicep compilation
Opsyonal ang mirror at hindi ito nakapaloob sa default na configuration; tingnan ang
gabay sa [dev-container](../docs/chapter-01-foundation/dev-containers.md).
Walang certificate verification na na-disable.

Gumamit ang mga build ng na-export na pampublikong checkout na walang Git/cloud state, profile ng user,
SSH agent, authentication ng registry, pribadong environment file, o nakakabit na
host Docker socket. Walang privileged container na pinatakbo. Saklaw ang pag-install ng Docker feature
at mga tool ng client; hindi sertipikado ng mga pagsusuring ito ang gawi ng privileged Docker-in-Docker daemon at
interaktibong pagsisimula ng VS Code/Codespaces **ay** hindi

### Mga pin ng panlabas na source at saklaw ng validation

Ginagamit ng panlabas na follow-up ang mga eksaktong pampublikong commit na ito, hindi ang nagbabagong branch.
Ang denominator ay **20 unit ng application na maaaring i-deploy**: na magkakahiwalay ang deklarasyon
ay binibilang nang magkakahiwalay, samantalang isang beses lang binibilang ang pinagsamang API/at frontend image.
Magkakaibang antas ng ebidensiya ang pag-compile ng source, paggawa ng container image, lokal na HTTP smoke test, at pag-deploy sa Azure
; hindi mapapalitan ng alinman ang kasunod na antas.

| Panlabas na repository | Naka-archive | Mga unit | Naka-pin na pampublikong commit |
|---|---|---:|---|
| todo-nodejs-mongo | Oo | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Oo | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Oo | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Oo | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Hindi | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Hindi | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Hindi | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Hindi | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Oo | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Hindi | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Nananatiling makasaysayang sanggunian ang mga naka-archive na source, matagumpay man o hindi ang build
. Para lamang sa mga pinananatiling sanggunian ang limang planong nasa ibaba; hindi nito
pinahihintulutan ang pagpapatakbo sa cloud o pagbabago sa upstream code ng mga ito.

**Nakumpleto ang labing-isa sa 20 pagsusuring antas-unit:** apat na container image, dalawang C# API
Release compilation, at limang build ng Java module/test (pumasa ang pitong test).
Default na package path lang ang ginamit ng Go image; gumamit naman ng tahasang pampublikong Python mirror ang iba pang tatlong matagumpay na
image. Kinailangan ng parehong C# API ang
alternatibong opisyal na NuGet v2 endpoint. Hindi ito nangangahulugan na pumasa ang labing-isang end-to-end na application
o pag-deploy sa Azure. Backend image lang ang saklaw ng resulta ng Search, hindi
ang pag-package ng frontend o mga deployment hook.

Hindi nakumpleto ang **siyam pang unit**. Nabigo ang mga default na pag-download ng Python dahil sa TLS ng pampublikong file host; nagkaroon pa rin ang npm ng panloob na mga error sa pag-install o pumalya sa TLS
kapag naka-enable ang beripikasyon ng sertipiko at pinili ang TLS 1.2. Hindi itinuring na tagumpay ang npm exit code na
zero kung nawawala ang mga kinakailangang build tool.
Hindi tinanggap na tagumpay ang exit code zero kapag wala ang mga kinakailangang build tool.
May hiwalay ding depekto sa mga dependency ng test ang naka-archive na Python todo API:
hindi kasama sa idineklarang requirements nito ang `httpx`, kaya nabigo ang pagkolekta ng mga test bago pa man magsimula ang anumang
test o pagkilos sa database.

### Panlabas na ebidensiya ng build sa antas-unit

Kaugnay sa mga naka-pin na pampublikong repository ang mga source path sa ibaba. Pinatakbo ang mga command ng wika sa loob ng mga disposable na Linux container, sa mga nakalistang direktoryo;
pinatakbo naman ang mga Java command mula sa ugat ng repository. Tumutukoy ang mga image row sa
mula sa nakalistang pampublikong context, gamit ang Docker client configuration na walang authentication at hindi ini-mount ang socket nito sa isang
`docker build -f Dockerfile .` container.
Walang upstream application code na binago. Pag-aangkop lang sa paghatid ng package ang ginamit sa mga Python Dockerfile copy.
Walang binagong upstream application code. Package-transport adjustment lamang ang ginamit sa mga Python Dockerfile copy.
Ang mga pagsubok ay
SDK na idineklara ng mga panlabas na source/base/at bersiyon ng runtime ang sinubok, hindi
ginawang mas bago o pinatunayang tugma sa kasalukuyang lokal na baseline ng release ng kursong ito.

| Unit | Source path | Command at kinalabasan |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: exit 0 na may npm internal exit-handler error; `npm run build`: exit 127, nawawala ang `tsc` |
| Node todo API | `src/api` | Pareho ang kinalabasan ng pag-install; `npm run build`: exit 127, nawawala ang prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` at `dotnet build Todo.Api.csproj -c Release --no-restore`: parehong exit 0, dalawang nullable warning |
| C# SQL web | `src/web` | `npm ci --include=dev`: exit 0 na may internal error; `npm run build`: exit 127, nawawala ang `tsc` |
| C# Function API | `src/api` | Parehong restore gamit ang tahasang config: exit 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: exit 0, kasama ang restore ng nabuong WorkerExtensions |
| C# Function web | `src/web` | `npm ci --include=dev`: exit 0 na may internal error; `npm run build`: exit 127, nawawala ang `tsc` |
| Python todo API | `src/api` | Default na Docker build: PyPI TLS failure. Gamit ang mirror `pip install -r requirements.txt -r requirements-test.txt`: exit 0; `pytest -s -q tests`: exit 4 habang nag-i-import, nawawala ang `httpx`. Walang matagumpay na image build gamit ang mirror |
| Python todo web | `src/web` | `npm ci --include=dev`: exit 0 na may internal error; `npm run build`: exit 127, nawawala ang `tsc` |
| Store Node | `node-service` | Dockerfile build: exit 1 sa `npm install`; walang image |
| Store Python | `python-service` | Dockerfile copy build gamit ang mirror: exit 0 |
| Store Go | `go-service` | Default na Dockerfile build: exit 0; lokal na `GET /inventory?id=smoke` na hiwalay sa network ay nagbalik ng inaasahang karaniwang tugon |
| Pinagsamang AI Chat image | `src` | Dockerfile copy gamit ang mirror: exit 1 sa NodeSource/APT setup pagkatapos ng mga dependency ng Python. Nabigo ang hiwalay na pnpm bootstrap dahil sa mahigpit na TLS; hindi naabot ang frontend build |
| Pinagsamang AI Agents image | `src` | Pareho ang mga pagkabigo sa yugto ng image build at pnpm bootstrap; hindi naabot ang frontend build |
| Search backend image | `app/backend` | Dockerfile copy build gamit ang mirror: exit 0; hindi pinatakbo ang frontend, mga test, hook at cloud smoke test |
| Contoso Chat API image | `src/api` | Dockerfile copy build gamit ang mirror: exit 0; walang inference/evaluation |
| Java API gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: exit 0, apat na test |
| Java customers | `src/spring-petclinic-customers-service` | Parehong Maven command na may `-pl spring-petclinic-customers-service`: exit 0, isang test |
| Java vets | `src/spring-petclinic-vets-service` | Parehong Maven command na may `-pl spring-petclinic-vets-service`: exit 0, isang test |
| Java visits | `src/spring-petclinic-visits-service` | Parehong Maven command na may `-pl spring-petclinic-visits-service`: exit 0, isang test |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Parehong Maven command na may `-pl spring-petclinic-chat-agent`: exit 0; walang iniulat na test o tinawag na model |

Ang limang todo frontend/API na nabigong i-compile gamit ang npm ay gumamit ng
`npm ci --include=dev` kasama ang `NODE_OPTIONS=--tls-max-v1.2` at naka-enable pa rin ang mahigpit na SSL.
Ang pinagsasaluhang `npm install -g pnpm@10.6.0` pagsubok para sa dalawang AI
quickstart ay nagtapos sa exit 1 dahil sa TLS handshake alert. Hindi itinuturing na matagumpay na application build ang mga syntax check at nakumpletong pag-install ng dependency lamang.
Hindi ibinilang na matagumpay na application build ang mga syntax check at nakumpletong pag-install ng dependency lamang.

Ang alternatibong Python source ay
`https://pypi.tuna.tsinghua.edu.cn/simple`, tahasang pinili gamit ang
`--index-url` sa malilinis na build workspace, hindi bilang permanenteng setting ng host.
Nanatiling naka-enable ang beripikasyon ng sertipiko. Hiwalay na pasya tungkol sa tiwala sa supply ng package ang pampublikong mirror; hindi ito paraan para magpadala ng mga pribadong dependency o
data ng application; gumamit ng source na inaprubahan ng organisasyon para sa sarili mong gawain.
Gumamit ng source na inaprubahan ng organisasyon para sa sarili mong gawain.

Parehong C# build ang gumamit ng .NET 8 SDK container at pansamantalang `/workspace/NuGet.Config`
na ang listahan ng package source ay naglalaman lamang ng `https://www.nuget.org/api/v2/`.
Tahasan ding ipinasa ng Function build ang source na iyon para sa nabuong WorkerExtensions restore. Hindi isinama sa upstream ang mga pansamantalang setting na ito.
Hindi nangangahulugan ng pag-endorso sa suporta sa runtime ang matagumpay na compilation ng mga naka-archive na source.
Hindi pinatakbo ang mga panlabas na AZD hook, cloud deployment, model call, pagbabago sa shared database

o mga runtime test na may pribilehiyo. Hindi pinatutunayan ng mga Java compilation
test ang mga/container image o serbisyo nito. Ang Go HTTP smoke test lang ang panlabas na service runtime
smoke test dito; build
test lang ang iba pang matagumpay na pagsusuri./test lamang.

### Panlabas na plano sa deployment: Container Apps Store API

Gumamit ng bagong nakalaang grupo sa hiwalay na inaprubahang rehiyon. Nangangailangan ang baseline ng
pribadong registry, isang Container Apps environment, tatlong serbisyo, Log Analytics,
Application Insights, Cosmos DB, database ng mga order,/container at estado ng Dapr.
May maximum na autoscale na 4,000 RU ang Cosmos container/s. I-disable ang opsyonal na API
Management para sa unang test sa halip na tanggapin ang default nito sa Bicep.

Bago maglaan ng mga resource, lutasin ang mga parameter ng username/at password ng upstream registry
at component ng estado na nakabatay sa Cosmos key. Mas piliin ang pag-pull ng registry gamit ang managed identity na may limitadong saklaw at ang suportadong access sa estado ng Dapr na nakabatay sa Entra. Huwag maglagay ng mga kredensyal sa isang
parameter file o tahimik na baguhin ang panlabas na template at tawagin itong napatunayan na.
Nangangailangan ang planong ito ng hiwalay na nasuring configuration na walang password bago ito maaprubahan.
Nangangailangan ang planong ito ng hiwalay na nasuring configuration na walang password bago ito maaprubahan.
Pagkatapos, i-build/at i-push ang tatlong image, patunayan ang nasuring template at preview,
i-deploy at subukan `/`, `/inventory?id=smoke`, at tahasang aprubahan ang synthetic
na pagsulat ng mga order/at pagbasa. Panatilihin ang lahat ng resource hanggang masuri ng user; burahin lamang ang eksaktong
nakalaang grupo kapag hiwalay na naaprubahan ang paglilinis.

### Panlabas na plano sa deployment: AI Chat quickstart

Gumamit ng bagong grupo at AI project, hindi ng pinanatiling proyekto ng kurso. Kasama sa upstream
baseline ang AI account/at project, chat deployment, Storage, registry,
monitoring, Container Apps environment/at app, workload identity at mga grant ng tungkulin.
Opsyonal at naka-off bilang default ang Search. Suriin ang bersiyon ng model/at/kapasidad nito
ayon sa kasalukuyang rehiyonal na catalog sa halip na ipagpalagay na ang mga default nito ay angkop pa rin.
Suriin ang

mga script ng pagpapatunay ng environment at `preup` bago patakbuhin ang mga ito `postdeploy` . Kumpirmahin ang rehiyon, quota ng model, mga pahintulot sa pagtatalaga ng tungkulin at keyless na access ng workload; panatilihing naka-disable ang pagre-record ng GenAI content. Pagkatapos ng pagpapatunay ng template,
`azd up`preview at tahasang pag-apruba sa deployment, subukan ang UI root at isang
synthetic
request na may kumpletong output. Panatilihin ang mga bagong resource hanggang/masuri; kailangan ng pag-apruba para sa eksaktong grupo sa paglilinis, pati na sa gawi ng soft-delete.
request `/chat` na may kumpletong output. Panatilihin ang mga bagong resource hanggang
masuri; kailangan ng pag-apruba para sa eksaktong grupo sa paglilinis, pati na sa gawi ng soft-delete.

### Panlabas na plano sa deployment: AI Agents quickstart

Gumamit ng isa pang bagong grupo/at project sa rehiyong pinahihintulutan ng naka-pin na Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, o `westus3`), alinsunod sa kasalukuyang
availability ng/model ng agent. Kasama sa baseline ang AI account/at project, model,
Storage, registry, monitoring, isang Container Apps environment/at app, workload
identity at mga grant ng tungkulin. Naka-off bilang default ang opsyonal na Search at embeddings.
Magkaiba ang mga setting ng fallback model sa parameter file at Bicep; lutasin ang mga ito nang tahasan.

Suriin ang lahat ng AZD hook, i-disable ang pagsubaybay sa nilalaman ng mensahe, patunayan ang napiling
model/na bersiyon/SKU/at kapasidad, at maghanda ng preview na para lamang sa paglikha bago aprubahan.
Pagkatapos ay maglaan/at mag-deploy gamit ang nasuring `azd up` flow, subukan `/`, at gamitin
ang endpoint ng sample `/agent` na may mga synthetic na input. Hiwalay at may bayad na operasyon ang evaluation o
red-team workflow ng agent, hindi mga awtomatikong smoke
test. Panatilihin ang mga resource at anumang synthetic na estado ng test hanggang masuri; ang paglilinis
ay nangangailangan ng hiwalay na pahintulot para sa eksaktong grupo.

### Panlabas na plano sa deployment: Search + OpenAI demo

Piliin muna ang target ng pagho-host: App Service na may planong B1 ang default ng naka-pin na Bicep, kahit Container Apps ang nakasaad sa README nito. Ang paunang plano ay isang
bagong B1 plan
Web App, Basic Search, mga deployment ng OpenAI chat/at embedding, Storage at/monitoring. Panatilihing naka-off ang opsyonal na Speech, kasaysayan ng Cosmos, evaluation at cloud ingestion.
Tahasan piliin ang kasalukuyang mga pangalan ng model, bersiyon, pangalan ng deployment, SKU at
kapasidad; hindi napatunayang default para sa deployment ang mga pagpapalit nito sa environment.
Hindi napatunayang default para sa deployment ang mga pagpapalit nito sa environment.

Suriin ang mga AZD hook at gawi sa pag-index, gumamit lamang ng mga nabuong dokumento, at kumpirmahin ang mga Entra role para sa access ng app sa Search
at/Storage. Pagkatapos ng mga pagsusuri sa rehiyon,/pagpapatunay
preview at pag-apruba sa deployment, patakbuhin ang nasuring/at tiyakin ang `azd up`, at suriin ang synthetic na
`/`tugon kung may inaasahang mga citation. Huwag kailanman maglagay ng `/chat` mga pribadong dokumento sa direktoryo ng seed-data. Maaaring magkaroon ng singil ang Search kahit
pagkatapos ng naputol na deployment. Panatilihin ang nakalaang grupo para masuri at
humiling sa ibang pagkakataon ng pag-apruba para sa paglilinis na may eksaktong saklaw.
Humiling sa ibang pagkakataon ng pag-apruba para sa paglilinis na may eksaktong saklaw.

### Panlabas na plano sa deployment: Java sa Container Apps

Gumamit ng bagong nakalaang grupo sa rehiyong pinahihintulutan ng upstream. May
registry, mga identity, VNet/subnet, Container Apps environment, tatlong pinamamahalaang Java
component, limang serbisyo ng app, MySQL Flexible Server/database, monitoring at
OpenAI ang baseline. Ang mga default ng database ay Burstable B1ms, 20 GB, pitong araw na backup at walang HA.
Suriin ang lumang default ng embedding at ang mga larawang may petsa laban sa kasalukuyang lifecycle
at suporta sa image bago pumili ng configuration ng deployment.

Lutasin muna ang ikalawang hindi pagtutugma: pumipili ang mga parameter ng may-petsang prebuilt na MCR
image, samantalang `azure.yaml` inilalarawan ang mga source build at ang custom na `up` workflow
ay naglalaan lamang ng mga resource. Tahasang piliin kung prebuilt o source-built ang mga image; hindi pinatutunayan ng Maven build ang alinmang paraan.
Lutasin din ang pag-bootstrap ng password ng administrator
at ang malawak na tuntunin ng firewall ng database para sa mga serbisyo ng Azure bago aprubahan.
Mas piliin ang database na walang password/na bootstrap access kung sinusuportahan; walang password
file o command line na may lihim ang pinapahintulutan ng planong ito. Pagkatapos ng mga
desisyong iyon, suriin ang mga hook, patunayan ang/preview, i-deploy ang napiling image path, at
subukan ang gateway at ang mga read-only na ruta ng Petclinic. Hiwalay na pagsusuri ng modelo ang
tawag sa synthetic chat agent. Panatilihin ang lahat para masuri; dapat na
limitado ang paglilinis sa pangkat na partikular na pinahintulutan, hindi sa mga panlabas na resource na muling ginagamit.

## Mga hangganan ng dokumentasyon at saklaw ng pagsubok

Pumapasa ang kasalukuyang unit suite ng link-checker, at pumapasa ang mahigpit na MkDocs workshop build
matapos ibalik ang `requirements-dev.txt` sa isang nakabukod na kapaligiran.
Iniulat ng huling offline na pagsusuri sa English ang **67 file, 725 lokal na link, at walang pagkabigo**;
iniimbentaryo ang 272 panlabas na URL, hindi kinukuha.

May mga bahagyang Bicep sa mga kabanata sa English/YAML/at mga fragment ng integrasyong Python, mga manu-manong
command, at mga panlabas na template na hiwalay na pinananatili. Hindi **lahat ng ito ay
mga standalone na application na maaaring patakbuhin**. Huwag patakbuhin bilang script ang bawat naka-fence na bloke
o sabihing napatunayan ng mga lokal na pagsubok na ito ang mga panlabas na proyekto. Nananatiling makasaysayang ebidensiya ang mga kasalukuyang pagsusuring may petsang
Nobyembre, hindi mga bagong pagsubok na isinagawa noong Disyembre.

Sa paunang audit, ang imbentaryo ng mga fence sa root README, mga kabanata sa English,
mga resource, at workshop ay nakakita ng **42 Python block**, na lahat ay mapaparse ng Python 3.13 gamit ang
`ast.parse`. Syntax lang ang sinusuri nito,
hindi ang mga import, pagiging tugma sa serbisyo, nawawalang nakapaligid na application
code, mga kredensyal, o gawi sa runtime. Kasama rin sa parehong imbentaryo ang 105 Bicep
fragment, 59 YAML block, at 474 payak na Bash block; hindi pinatakbo nang maramihan ang mga ito.
Pumapasa sa mga pagsusuri ng syntax ang mga Bash setup/at retail script, pati ang PowerShell setup script.
Hindi binuo ng paunang audit ang image ng dev-container/feature nang end-to-end;
tinutukoy sa mga resulta ng follow-up ang pagkakaiba ng pagbuo ng image sa pagkakaroon ng gumaganang mga tool at sa pagpapatupad
pagkatapos ng paglikha.

Ang nabuong `translations/` at `translated_images/` ay hindi ine-edit.
Hindi dapat isama sa talaang ito ng pagpapatunay ang mga live na kredensyal, dump ng kapaligiran, identifier ng account, o string ng koneksyon.
Ang lahat ng ito ay wala dapat sa talaang ito ng pagpapatunay.

Umaandar ang mga link sa lahat ng sampung panlabas na repository na iniugnay ng index ng mga halimbawa. Lima ang
naka-archive: ang apat na `todo-*` link at `contoso-chat`. Tahasan nang inilalarawan ang mga ito bilang
mga makasaysayang sanggunian; ginagamit ng root quick start ang lokal na Flask API na pinananatili.
Hindi pinatutunayan ng ebidensiya ng naka-pin na build sa itaas na nade-deploy o tumatakbo nang end-to-end ang limang pinananatiling
panlabas na application.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->