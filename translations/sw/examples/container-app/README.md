# Mifano ya Usambazaji wa Container App kwa AZD

Saraka hii ina sampuli mbili za kujifunzia zenye msimbo chanzo, Dockerfiles,
miundombinu ya Bicep, na `azure.yaml`. Hakuna hata moja iliyoimarishwa kwa matumizi ya uzalishaji.

## Chagua mfano

| Sampuli | Kilichotekelezwa | Sharti la awali |
|---|---|---|
| [API Rahisi ya Flask](../../../../examples/container-app/simple-flask-api) | API moja ya CRUD ya Python, vipengee vya kumbukumbu ya muda mfupi, uchunguzi wa afya, upimaji wa HTTP | Ujuzi wa msingi wa CLI na HTTP |
| [Huduma ndogo mbili](../../../../examples/container-app/microservices) | Lango la Node.js, huduma ya ndani ya Python ya bidhaa za kusoma pekee, telemetry na upimaji | Kamilisha kwanza sampuli ya huduma moja |

Tenga dakika 30–60 ikijumuisha usanidi na uthibitishaji. Muda wa utoaji wa rasilimali za Azure hutofautiana.

## Mahitaji ya awali

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) kwa amri za uthibitishaji
- Docker ikiwa daemon yake inaendesha, kwa ajili ya kujenga picha hizi za kontena
- Usajili wa Azure wenye ruhusa za kuunda rasilimali na mgao wa kutosha wa eneo
- Bash kwa mifano ya shell, au amri sawia za PowerShell

```bash
azd version
az version
docker info
azd auth login
az login
```

Zana hizi mbili zina vipindi tofauti vya kuingia. Tumia toleo thabiti la sasa la azd; toleo la sasa
lililothibitishwa wakati wa ukaguzi (2026-12-10) ni 1.40.1. Madai ya chini ya toleo la zamani si
dhamana ya ulinganifu.

## Anza haraka

Kutoka kwenye mzizi wa hazina:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Inatarajiwa: HTTP 200 yenye `"status": "healthy"`. Fuata README ya sampuli ili kuunda,
kusoma, kusasisha na kufuta kipengee, na kukagua kumbukumbu.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Utoaji wa awali wa rasilimali hutumia picha ya hello-world ya umma kwenye mlango wa 80. Faili za vigezo mahususi kwa huduma za
Bicep huruhusu `azd deploy` kuibadilisha na picha ya programu iliyojengwa
na mlango sahihi wa programu kwa/uchunguzi (8000 kwa Flask/bidhaa, 8080 kwa lango).
Hifadhi faili hizi pamoja na `azure.yaml` `module` mipangilio yake.

## Usanidi: kinachobadilisha nini

`azure.yaml` huchagua saraka za msimbo chanzo, lugha, wapangishi na moduli za usambazaji.
CPU ya kontena,/kumbukumbu, ingress, uchunguzi, idadi ya nakala na kanuni za upimaji hufafanuliwa
katika **Bicep,**, si `resources`, `scale`au `regions` sifa za huduma zisizobainishwa.

`azd env set SOME_VALUE ...` huhifadhi thamani kwenye eneo la karibu. Hubadilisha rasilimali iliyosambazwa tu
wakati parameta, ulinganifu wa mazingira au hook inaitumia waziwazi thamani hiyo.
Mifano hii haitumii `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, wala mipangilio maalum ya canary kutoka kwa thamani za mazingira ya azd.
Hariri Bicep husika na uendeshe `azd up` ili kutoa upya rasilimali na kusambaza.

Usiweke msimbo chanzo wa programu chini ya `infra/`. `project` lazima ielekeze kwenye
saraka iliyo na Dockerfile na manifesti ya vitegemezi.

## Ufuatiliaji na gharama

- `azd monitor --logs` hufungua mwonekano wa portal; si mtiririko wa kumbukumbu wa terminal.
  Tumia `az containerapp logs show --follow` pamoja na jina halisi la rasilimali.
- API rahisi huandika kumbukumbu za stdout zinazokusanywa kupitia/Log Analytics ya Container Apps.
  Rasilimali yake ya Application Insights iliyotolewa haiwekewi instrumentation kiotomatiki.
- Lango la huduma ndogo hutumia SDK ya Application Insights ya Node.js; huduma ya Python
  hutumia Microsoft OpenTelemetry distro inayotumika kwa maombi ya Flask, vitegemezi
  vinavyotumika na kumbukumbu za programu ikiwa mfuatano wake wa muunganisho umewekwa.
- Kupunguza nakala hadi sifuri kunaweza kupunguza gharama za kompyuta, lakini hifadhi ya/rejista na uingizaji wa kumbukumbu
  bado vinaweza kugharimu. Mipangilio chaguomsingi ya huduma ndogo huacha nakala zikiendelea kufanya kazi.
  Kadiria eneo na matumizi yako kwenye
  [kikokotoo cha bei cha Azure](https://azure.microsoft.com/pricing/calculator/).

## Miundo ya kina — utekelezaji wake haujajumuishwa

Hizi ni mwelekeo wa usanifu, si miradi mingine ya ndani au vijisehemu vya kunakili na kuendesha:

- **Data endelevu na uthibitishaji:** badilisha hifadhi za kumbukumbu ya muda mfupi na uongeze
  uthibitishaji wa Microsoft Entra ID/na uidhinishaji kabla ya matumizi ya uzalishaji.
- **Blue-green/canary:** tumia hali ya marekebisho mengi ya Container Apps, lebo za marekebisho,
  uzani wa trafiki, uthibitishaji wa afya na taratibu za kurejesha toleo la awali.
  Hakuna `deploymentStrategy: canary` usanidi wa azd katika sampuli hizi.
  Tazama [usimamizi wa marekebisho](https://learn.microsoft.com/azure/container-apps/revisions).
- **Maeneo mengi:** unda mazingira na programu tofauti katika Bicep na ubuni
  uelekezaji wa kimataifa na uthabiti wa data. Orodha ya huduma `regions` si utaratibu wa usambazaji wa azd.
  wa usambazaji.
- **Wafanyakazi wa foleni:** ongeza msimbo chanzo wa mfanyakazi, vitegemezi, rasilimali za foleni, utambulisho unaosimamiwa
  wenye majukumu ya data-plane, na kanuni ya upimaji iliyothibitishwa. Usinakili
  njia tupu `src/worker` ukitarajia mradi unaoweza kuendeshwa.
- **Dapr:** toa vipengele, sanidi sidecar, sakinisha SDK inayolingana,
  na utekeleze ushughulikiaji wa hali/na hitilafu za pub-sub.
- **Siri:** tumia utambulisho unaosimamiwa na ugawaji wa majukumu inapowezekana. Kuunda tu
  Key Vault hakuyapi programu ruhusa ya kuifikia wala kupakia siri.

## Matoleo na ukaguzi wa urejeshaji wa ndani

Picha hutumia Node.js 26 LTS na Python 3.15. Microsoft OpenTelemetry 1.6.0
hutangaza `Python >=3.10` bila kikomo cha juu; viainishi vyake vya PyPI kwa sasa
vinaorodhesha matoleo hadi 3.14, jambo ambalo halimaanishi wazi kuwa 3.15 haijajumuishwa.
Vitegemezi vimefungwa kwenye matoleo thabiti yaliyothibitishwa tarehe 2026-12-10.

• **API za Python**: Flask 3.1.3, Werkzeug 3.1.9 na Gunicorn 27.0.1.
• **Lango**: Express 5.3.0, Axios 1.22.0 na Application Insights 3.17.1.
  `npm ci` hutumia faili ya lock iliyohifadhiwa kwenye hazina na kuthibitishwa kwa checksum.
  Marekebisho ya ulinganifu huhifadhi exporter `1.0.0-beta.47` na API ya OpenTelemetry
  `1.9.1` kwa grafu ya OpenTelemetry 2.x ya SDK; exporter `beta.48` huleta grafu ya
  3.x isiyolingana. Jaribio halisi la urejeshaji lenye SDK iliyowezeshwa hulinda mpaka huu.
• **Telemetry ya Python**: `microsoft-opentelemetry` 1.6.0 inachukua nafasi ya
  `opencensus-ext-azure`iliyostaafishwa. Usambazaji wake thabiti unajumuisha prerelease za upstream za
  instrumentations za OpenTelemetry/na exporters; hiki ni kifurushi cha vitegemezi cha kifurushi kinachotumika,
  si dai kwamba kila kifurushi tegemezi cha mpito ni GA.
• **Upakuaji wa picha**: kila programu ina utambulisho wake wa managed identity uliokabidhiwa na mtumiaji, wenye
  wigo wa rejista `AcrPull`; nywila za msimamizi wa rejista zimezimwa. Principal inayosambaza
  inahitajika kuwa na ruhusa ya kuunda ugawaji wa majukumu pamoja na rasilimali.
  `LegacyRegistryPermissions` huchagua waziwazi hali ya RBAC ya ACR kwa `AcrPull`;
  kubadilisha hadi ABAC kunahitaji majukumu tofauti ya hazina.

Fuata kwanza amri za majaribio ya msimbo chanzo za kila sampuli. Kisha, kutoka kwenye mzizi wa hazina,
endesha majaribio ya pamoja ya HTTP dhidi ya **kontena zako za ndani pekee**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Chapisha mlango wa bidhaa 8000 kama mlango wa mpangishi 8001 kwa ukaguzi wa moja kwa moja wa bidhaa.
URL zisipowekwa, sampuli hiyo hurukwa. Simamisha kontena la bidhaa pekee, kisha ujaribu ushughulikiaji wa hitilafu kwa
kutumia `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
na amri ileile ya unittest (ziache `PRODUCT_URL` bila kuwekwa). Liwashe upya baadaye.
Majaribio yanashughulikia CRUD halisi, bidhaa za kusoma pekee, uelekezaji wa lango na majibu ya 503 yaliyosafishwa.
Hakuna shughuli au vitambulisho vya Azure vinavyohitajika.

Marejeleo rasmi: [mzunguko wa maisha wa Python](https://devguide.python.org/versions/),
[matoleo ya Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[API na usaidizi wa runtime wa Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[historia ya matoleo ya upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
na [mapendekezo ya Microsoft ya kuanza kutumia](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Ujenzi wa Docker hutumia PyPI ya umma na/npm kwa chaguomsingi. Ikiwa mazingira yako yanatumia kioo kilichoidhinishwa
bila uthibitishaji, pitisha `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` au
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Usiweke kamwe vitambulisho kwenye
hoja za ujenzi, faili za lock, `.env` faili, au msimbo chanzo uliowasilishwa. Zalisha upya lock ya npm
kwa kutumia `npm install --package-lock-only --omit-lockfile-registry-resolved` ili
URL za akaunti za feed maalum kwa mazingira/zisihifadhiwe; heshi za uadilifu hubaki.

Violezo vya Bicep hutumia API thabiti:
[Container Apps/mazingira 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
na [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Kukompaili ndani ya mazingira ya ndani hakuthibitishi kuwa usambazaji utafaulu; vifurushi vya zamani vya aina za Bicep vinaweza
kuonya kwamba schema mpya zaidi ya Registry haipatikani.

### Muhtasari wa uthibitishaji — 2026-12-10

Picha ya lango ilijengwa kwa mafanikio kwenye injini ya Docker ya ndani ya ARM64
(Node.js 26.15.0). Picha zote mbili za Python zilijengwa upya na kujaribiwa kwa
`--platform linux/amd64`, zikiendesha Python 3.15.3. Picha zote zinaendeshwa kama UID 1000. Kioo cha vifurushi kilichoidhinishwa na kisichohitaji uthibitishaji
kilitumika kwa sababu miunganisho ya TLS ya CDN za vifurushi vya umma ilishindwa katika
mazingira ya jaribio; ukaguzi wa cheti haukuzimwa na matoleo hayakushushwa.
`azd` kwa chaguomsingi huweka ujenzi wa picha za Container Apps kuwa AMD64; majaribio ya picha za ndani si
mbadala wa kuthibitisha usambazaji na uingizaji wa telemetry katika Azure.

• **Majaribio ya msimbo chanzo**: Flask 5/5, bidhaa 6/6, lango 8/8 yalifaulu, yakiwemo jaribio halisi la
  muda wa kuisha wa sekunde tano kwa kila njia ya bidhaa ya lango. Picha zote mbili za Python zilifaulu
  `python -m pip check`; lango `npm ls --omit=dev` halikuonyesha matatizo.
• **Majaribio ya HTTP**: seti zote tatu zilifaulu dhidi ya kontena zilizojengwa kwenye
  milango ya loopback iliyokabidhiwa kwa nguvu. Kusimamisha kontena la bidhaa pekee
  kulizalisha majibu ya lango ya 503 yaliyosafishwa; kuliwasha upya kulirejesha majibu ya 200.
  Jaribio la kusimamisha na/kuwasha upya liliruka kimakusudi seti mbili zisizohusiana.
  Ukaguzi huo wa full-stack ulitumia Python 3.14 mwanzoni; baada ya kusasisha hadi 3.15.3,
  picha zote mbili za Python zilifaulu majaribio ya msimbo chanzo, ukaguzi wa vitegemezi na ukaguzi halisi wa
  CRUD ya HTTP ya Gunicorn/na ukaguzi wa kusoma pekee tena kwenye AMD64.
• **Kuanzisha telemetry**: exporter ya console ya Microsoft distro iliyosakinishwa
  ilitoa span halisi ya ombi la Flask bila mtandao. Usafirishaji na uingizaji wa Azure
  haukujaribiwa. Majaribio ya ufuatiliaji yaliyowezeshwa yaliyofuatia yalionyesha kutokuwepo kwa
  SERVER spans kabla ya kurekebisha mpangilio wa uingizaji wa framework. Node pia ilihitaji grafu safi na
  inayolingana ya vitegemezi vya OpenTelemetry: matoleo mchanganyiko ya API ya awali
  yaliacha provider isiyofanya kazi licha ya kufaulu kwa majaribio ya HTTP pekee. Lock iliyorekebishwa
  hujengwa bila maonyo ya awali ya utatuzi wa utegemezi wa peer, na SDK halisi
  sasa husafirisha spans za ombi zilizonaswa ndani ya mazingira ya ndani/pamoja na kitambulisho cha ufuatiliaji kinachoshirikiwa cha spans za vitegemezi.
• **Miundombinu**: amri hizi za ndani pekee zilikompaili violezo vikuu vyote viwili
  na moduli zake za huduma kwa Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompaila ilitoa onyo `BCP081` kuhusu aina za API ya Registry 2026-11-01 (ambazo bado hazipo katika
kifurushi hicho cha ndani cha kompaila) na kutangaza Bicep mpya zaidi; zana za jumla
hazikusasishwa. `git diff --check -- examples/container-app` ilifaulu. Kikagua viungo cha nje ya mtandao cha hazina kilithibitisha README zote tatu zilizohaririwa: viungo 15 vya ndani, sifuri
vilishindwa
— (iliendeshwa kwenye kontena la muda kwa sababu mpangishaji hakuwa na Markdown).
Hakuna shughuli za
rasilimali za Azure, usambazaji wa wingu, uchapishaji wa picha, au uthibitishaji wa telemetry ya moja kwa moja
uliofanywa kwa sampuli hizi. Kutoa rasilimali,/kusambaza na kusubiri uenezaji wa Azure RBAC
hubaki kuwa ukaguzi tofauti wa ujumuishaji.

## Usafishaji

Kutoka kwenye saraka ya sampuli:

```bash
azd down
```

Kagua vidokezo vya kufuta na uthibitishe kuwa kundi maalum la rasilimali limeondolewa.
Usitumie sampuli hizi kama msingi wa uzalishaji bila usanifu na majaribio ya ziada.

[Orodha ya mifano](../README.md) · [Ukurasa wa mwanzo wa kozi](../../README.md) ·
[Nyaraka za Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Ripoti tatizo](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->