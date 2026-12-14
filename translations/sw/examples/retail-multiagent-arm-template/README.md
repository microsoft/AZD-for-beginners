# Msingi wa Miundombinu ya Wakala Wengi wa Malzi

**Mfano wa usanifu wa hali ya juu — si programu ya wakala wengi inayofanya kazi.**

[Nyumbani kwa Kozi](../../README.md) ·
[Sura ya 5](../../docs/chapter-05-multi-agent/README.md) ·
[Mchoro wa usanifu](../retail-scenario.md)

## Hiki huchangia nini

Hii saraka ina templeti ya ARM, vigezo, na skiripti ya usambazaji ya Bash.
Hakuna **chanzo cha `azure.yaml` au programu ya malzi**.

| Rasilimali | Hali halisi baada ya utoaji wa rasilimali |
|---|---|
| Akaunti kuu ya Azure OpenAI | `chat` usambazaji unaotumia `gpt-6.1-sol` toleo `2026-09-29`, `GlobalStandard` |
| Akaunti ya pili ya OpenAI (hiari) | `inventory` usambazaji, modeli `gpt-5.4-mini` toleo `2026-03-17`, `GlobalStandard` |
| Akaunti ya embeddings (hiari) | `embedding` usambazaji, `text-embedding-3-small` toleo `1`, `GlobalStandard`; hakuna mchakato wa kuorodhesha |
| Akaunti ya OpenAI ya tathmini | `grader` usambazaji, modeli `gpt-6.1-sol` toleo `2026-09-29`, `GlobalStandard`; hakuna kitathmini |
| AI Search | Huduma tupu; hakuna faharasa wala hati |
| Hifadhi | Tupu `documents` na `uploads` kontena za blob |
| Cosmos DB | Akaunti isiyo na seva, `chathistory` hifadhidata, `conversations` kontena iliyogawanywa kulingana na `/userId`, TTL ya kipengee ya siku 30 |
| Container Apps | Kielekezaji na kiolesura cha mbele vyote vinaendeshwa `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` kwenye mlango wa 80 |
| Key Vault (hiari) | Vault tupu iliyowezeshwa kwa RBAC; **hakuna siri wala majukumu yaliyokabidhiwa** |
| Application Insights / Log Analytics (hiari) | Ukusanyaji wa kumbukumbu za rasilimali na mazingira; hakuna uwekaji maalum wa vifaa vya programu, arifa au dashibodi |
| Document Intelligence | Akaunti ya S0; hakuna mtiririko wa kazi wa uchakataji wa hati |

Utafutaji wa Legacy Bing v7 ulisitishwa Agosti 11, 2025 na **haujaundwa**.
Hakuna utekelezaji wa mchakato wa uunganisho wa mtandao wa kubadilisha.

**Sihusiani:** mawakala wa wateja/hesabu, API ya router `/chat`, UI ya mazungumzo ya mbele,
muundo wa utafutaji au skiripti za usindishaji, Azure Container Registry, vituo vya kibinafsi,
utambulisho ulioendeshwa, uteuzi wa majukumu ya RBAC, mabadiliko ya kiotomatiki, Front Door, skana ya timu nyekundu,
CLI ya tathmini, uthibitishaji, au CI/CD.

Ujumbe wa mafanikio wa ARM unahakikisha tu kuweka rasilimali. Hauhifadhi
utendaji kazi wa programu, usalama, upatikanaji, au utayari wa uzalishaji.

## Mahitaji na gharama

- Bash (Git Bash/WSL kwenye Windows) na
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, inapatikana kama `python3`, kwa ukaguzi wa awali wa SKU na kikomo cha modeli za kusoma pekee/SKU/kikomo
  kwa ukaguzi wa awali. Hutumia maktaba ya kawaida ya Python pekee.
- Usajili wenye ruhusa za kuunda rasilimali zote zilizoorodheshwa.
- Angalia upatikanaji wa **kila modeli/toleo/SKU katika kila eneo lililochaguliwa** na
  kikomo cha usajili wako. Chaguo-msingi ni mifano, si dhamana.
  Rejelea [upatikanaji wa modeli](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Chagua kikundi maalum cha rasilimali unachoweza kufuta baada ya majaribio.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Maeneo chaguomsingi: msingi `eastus2`, ya pili `westus3`, embeddings `francecentral`;
mkadiriaji hutumia eneo la msingi kwa chaguomsingi isipokuwa `graderLocation` imetolewa.
`--no-multi-region` hupuuza akaunti za pili na za embeddings; haipuuzi akaunti ya
mkadiriaji.

Huduma ya Utafutaji hulipishwa wakati imewekwa hata ikiwa tupu. Nakala ndogo za kontena,
wingi wa hifadhi, ombi la Cosmos DB/hifadhi, tokeni za mfano, simu za Document Intelligence,
na ingizo/hifadhi ya kumbukumbu vinaweza kuongeza malipo. Hakuna ada
jumla ya kila mwezi**. Kadiria SKUs halisi katika
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/) na
weka bajeti kabla ya kuweka.

### Njia za Uenezaji

Mipangilio hii ni ukubwa wa rasilimali, **si cheti za uzalishaji au SLA**:

| Njia | Chat / mini / embedding / grader units za uwezo | Nakala za router | Nakala za frontend | Kipengele cha utafutaji | Uhifadhi |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | msingi, nakala 1 | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | kawaida, nakala 1 | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, nakala 2 | Standard_GRS |

Kitengo cha uwezo wa modeli ni maalum kwa modeli/SKU; usiongeze kama dhamana ya TPM ya ulimwengu
. Premium haiwasha Programu za Kontena zenye mzunguko wa eneo: hiyo inahitaji
muundo zaidi wa mtandao. Utafutaji wa Msingi unasaidia utafutaji wa vekta, ukitegemea
vikwazo vya huduma; si kinyume kabisa na vekta.

`GlobalStandard` uchakataji hauzuiliwi kwenye eneo la akaunti. Ikiwa una
mahitaji ya ukaazi wa data, chagua SKU inayotumika ya kikanda/ya data-zone na usasishe
utekelezaji na ukaguzi wake wa awali unaolingana kabla ya matumizi.

## 🚀 Uenezaji wa Haraka

Hakiki `azuredeploy.json` na `azuredeploy.parameters.json` kwanza. Amri
hapa chini **huzalisha rasilimali za Azure zinazolipishwa**; sio ukaguzi wa offline.

Kutoka kwenye mizizi ya hazina:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Scripti hutumia njia zinazohusiana na saraka yake yenyewe, hukagua hali ya kuingia/zana/hoja,
hukataa modeli ambazo hazijaorodheshwa kuwa zinapatikana kwa jumla katika eneo lao/SKU, hukagua
uwezo wa jumla wa modeli ukilinganishwa na mgao unaopatikana, huunda kikundi cha rasilimali ikiwa
hakipo, huthibitisha uwekaji, huandaa, na
huonyesha matokeo yasiyo siri. Hakuna `jq`, ujazaji wa data, urejeshaji wa siri, au
usanidi wa programu baada ya uwekaji hauhitajiki wala haufanywi.

Tumia `--subscription "$SUBSCRIPTION_ID"` ili kulenga usajili bila kubadilisha
mipangilio chaguomsingi ya pamoja ya Azure CLI. Kwa ukaguzi wa modeli wa kusoma pekee, endesha
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Endesha majaribio yake ya regresheni ya nje ya mtandao kwa kutumia
`python3 -m unittest discover -s . -p "test_*.py"`.

Thamani za amri za mstari wa amri za skripti husababisha kuzidi thamani zinazolingana katika
faili ya vigezo. Hariri faili ya vigezo kwa mipangilio kama maeneo ya pili/tatizo;
tumia uenezaji wa moja kwa moja kwa CLI ikiwa unahitaji kubadilisha vigezo yoyote:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Uandikishaji unaweza kuchukua dakika 15–45 au zaidi, na unaweza kushindwa kwenye vikwazo vya kikanda au
vizuizi vya mzunguko wa maisha wa modeli. Usijaribu tena kwa upumbavu: soma operesheni iliyoshindwa kwanza.

## Chaguzi za usanidi

| Kigezo | Chaguomsingi katika kiolezo | Maana |
|---|---|---|
| `projectName` | Inahitajika (`retail` katika faili ya vigezo) | herufi ndogo 3–10/tarakimu |
| `location` | Eneo la kikundi cha rasilimali | Eneo msingi (`eastus2` katika faili ya vigezo) |
| `secondaryLocation` | `westus3` | Eneo la akaunti ya modeli ndogo |
| `tertiaryLocation` | `francecentral` | Eneo la akaunti ya embeddings |
| `graderLocation` | Eneo msingi | Eneo la akaunti ya mkadiriaji huru |
| `environmentName` | `dev` | `dev`, `staging`, au `prod`; jina pekee, si chaguo la kuimarisha usalama |
| `deploymentMode` | `standard` | SKU/uteuzi wa uwezo |
| `enableMultiRegion` | `true` | Ongeza akaunti za ziada na za embeddings |
| `enableMonitoring` | `true` | Ongeza Insights/ukusanyaji wa kumbukumbu za workspace na mazingira |
| `enableSecurity` | `true` | Unda vault tupu yenye RBAC pekee |

Kigezo cha `openAiApiVersion` kilichozua mkanganyiko kimeondolewa: toleo la API la data-plane
halidhibiti toleo za rasilimali za ARM au toleo za modeli. Majina/toleo za modeli
yako katika `variables.modelDeployments`; angalia pamoja na SKU ya uenezaji.

## Thibitisha uandikishaji

Tumia jina la uenezaji kutoka katika matokeo ya skripti au `az deployment group list`.
Kwa uenezaji wa moja kwa moja hapo juu:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Kinachotarajiwa: hali ya uenezaji `Succeeded`. Kwa kushindwa, angalia maelezo ya makosa ya operesheni.
Matokeo ya orodha ya rasilimali pekee si ukaguzi wa hali ya uandikishaji wa kuaminika.

Jaribu kielekezi **root**, si huduma inayokuwepo ya wakala:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Kinachotarajiwa: ukurasa wa HTTP 200 wa hello-world, **si jibu la chat**. Hitilafu ya HTTP
haihesabiwi kama kuthibitisha kwa mafanikio.

Ili kujaribu usambazaji wote wanne wa modeli kwa **ingizo sanisi pekee** (zinazotozwa),
tumia kikagua majaribio ya haraka kisichohitaji nenosiri. Utambulisho wako ulioingia unahitaji jukumu la
inferensi kama vile **Cognitive Services OpenAI User**, linalotumika kwa akaunti mpya au
kikundi chao maalum. Ruhusa ya usimamizi pekee haitoi uwezo wa
kufanya inferensi ya modeli. Kiolezo hakikupi jukumu hilo.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Endesha hili kutoka kwenye saraka hii ya sampuli baada ya utekelezaji **wa maeneo mengi** . Mwongozo wa
kuanza haraka wa eneo moja huruka kimakusudi orodha ya rasilimali na viwakilishi vya vekta, kwa hiyo
hauwezi kufaulu ukaguzi huu wa utekelezaji mara nne. Weka `SUBSCRIPTION_ID` na `RG` kwa faragha;
usihifadhi thamani zake au matokeo ya utekelezaji kwenye hifadhi ya msimbo.

Inatarajiwa: mazungumzo yaliyokamilika/orodha ya bidhaa/ukaguzi wa mfumo wa tathmini wenye matumizi chanya ya tokeni na
vekta mbili za embedding zenye vipimo 1,536, zenye thamani finiti na zisizo sifuri. Ukaguzi wa orodha ya bidhaa hutumia
bidhaa iliyobuniwa na huthibitisha SKU yake. Kikagua hutumia tokeni za Entra za muda mfupi
zilizo kwenye kumbukumbu, hakipati kamwe funguo za API, hukataa uelekezaji upya, na hakichapishi
miisho, vitambulisho vya rasilimali, maandishi ya modeli, au thamani za embedding.

Maombi ya Responses huweka `store: false`; hii haizimi sera zinazotumika za Azure kuhusu
Azure hupokea maombi ya majaribio sintetiki
maombi, na `GlobalStandard` uchakataji unaweza kufanyika nje ya eneo la akaunti.
Tokeni za kufikiri huhesabiwa kwenye kikomo cha matokeo; jibu lisilokamilika ni
ukaguzi uliofeli, si jaribio la HTTP pekee lililofaulu. Haya ni majaribio ya awali ya utendakazi wa uenezaji,
si ushahidi wa kuwepo kwa wakala aliyetekelezwa, muunganisho wa orodha ya bidhaa, mkondo wa urejeshaji,
au uwezo wa kuhamia eneo jingine.

## 🔧 Baada ya Usambazaji: Hatua Zifuatazo

Hii ni **orodha ya maendeleo**, si zoezi lililokamilika:

1. Tekeleza mawakala waliothibitishwa wa mteja/hisa na mkataba wa wasambazaji.
2. Tekeleza sehemu ya mbele na thibitisha usanidi wake.
3. Unda na jaza faharasa ya utafutaji yenye kipimo/profaili kinacholingana na
   mfano wa uwekeaji wako, na shughulikia kushindwa kwa hati na masasisho.
4. Unda rejista na usanidi vitambulisho/miruhusa ya kuvuta picha.
5. Jenga na sukuma picha halisi. Badilisha milango ya kuingiza na vipimo vya Container App ili
   ziendane na zile picha kabla ya kujaribu; mlango 80 hapa ni wa alama za nafasi.
6. Sanidi siri au vitambulisho vinavyodhibitiwa na nafasi za data-plane zilizoainishwa. Usitaje
   majina ya siri yasiyo halisi: templati hii haitaunda siri za programu yoyote.
7. Pima programu, sanidi arifa, jaribu kushindwa/pirejesho, na tathmini
   matokeo kwa ukweli wa ardhi unaowakilisha na ukaguzi wa binadamu.

Tazama [bango la usanifu](../retail-scenario.md) kwa mipaka ya muundo.

## Utatuzi wa matatizo na mipaka ya usalama

- **Modeli haipatikani:** sasisha modeli/toleo/SKU na eneo kwa pamoja. Hati
  husitisha utekelezaji kabla ya kuunda rasilimali ikiwa mzunguko wa maisha, SKU au mgao hauwezi kuthibitishwa.
  Amri za moja kwa moja `az deployment` hupita ukaguzi wa awali wa modeli wa hati.
- **Tafuta uwezo wa Search katika eneo:** `InsufficientResourcesAvailable` unaweza kutokea hata
  baada ya uthibitishaji wa ARM kufanikiwa. Kagua operesheni ya utumaji iliyoshindwa; ukaguzi wa mgao wa modeli
  hauhifadhi uwezo wa Search. Tumia eneo linaloungwa mkono lililoidhinishwa
  au ujaribu tena tu baada ya uwezo kubadilika, na uondoe rasilimali za majaribio zilizobaki.
- **Ufuatiliaji umezimwa:** mahali pa kumbukumbu za mazingira ni `none`, si usanidi wa
  Log Analytics ulio tupu na batili.
- **Vishikilia nafasi pekee:** `/chat`, tathmini ya wakala na uingizaji wa faili havipo.
- **Mtandao/utambulisho:** ncha za umma na uthibitishaji wa ndani zimewashwa.
  Kuwasha RBAC ya Key Vault pekee hakuundi ugawaji wa majukumu au vitambulisho.
- **Uzalishaji:** ongeza uthibitishaji, vitambulisho vyenye upeo maalum, usimamizi wa siri,
  mtandao wa faragha inapofaa, usanifu wa upatikanaji, na majaribio ya uendeshaji.
  Akaunti za modeli za maeneo mengi pekee hazitoi uwezo wa kuhamia kwenye mfumo mbadala.

## Usafishaji

Hakuna mradi wa AZD hapa; `azd down` si amri ya usafishaji.
Baada ya kuthibitisha kuwa kikundi kina rasilimali zako za kujifunza tu:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Kinachotarajiwa baada ya kufuta kumalizika: `false`. Rasilimali zilizo katika Key Vault na Huduma za Akili
zilizofutwa kwa upole zinaweza kuhifadhi majina; kusafisha kabisa kunahitaji ruhusa zinazofaa.
Angalia Usimamizi wa Gharama kwa malipo ya matumizi yaliyocheleweshwa.

[Ripoti tatizo](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->