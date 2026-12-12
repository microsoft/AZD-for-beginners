# Rekodi ya uthibitishaji wa sampuli

Tarehe ya ukaguzi: **10 Desemba 2026**. Rekodi hii inatofautisha programu za ndani zinazoweza kutekelezwa
na mifumo msingi ya miundombinu, vipande vya masomo vya mfano na
miradi ya nje. Ujenzi uliofaulu au jaribio la kuigiza halithibitishi uwekaji.

## Mpango na msingi wa toleo

1. Kagua metadata ya matoleo ya umma na mizunguko ya maisha ya modeli za/runtime zinazotumika.
2. Sasisha programu nne za ndani na miundombinu ya rejareja inapohitajika.
3. Tekeleza majaribio lengwa ya programu, ujenzi wa kontena, uthibitishaji wa miundombinu,
   ukaguzi wa viungo vya Kiingereza na ujenzi mkali wa warsha.
4. Fanya majaribio ya Azure yaliyotengwa pale uthibitishaji, mgao wa kikanda na ufikiaji wa mtandao
   vinaporuhusu; rekodi vizuizi waziwazi.
5. Kagua tofauti za msimbo ili kuona hati tambulishi kabla ya kuwasilisha ombi la kuunganisha.

Toleo thabiti la sasa la azd ni
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Kontena la dev limeweka toleo hili la CLI kuu; lebo ya kipengele `azd:0` ni
toleo tofauti. Toleo la chini kabisa linalohitajika kwa msingi wa Foundry bundle, **1.37.0**, ni
kiwango cha chini, si dai kwamba hili ndilo toleo jipya zaidi.

Toleo la 1.40.2 huhifadhi alama za nukuu, viashiria vya kurudi nyuma na mistari mipya wakati wa ubadilishaji wa mazingira wa Bicep/na Terraform
Tekeleza tena `azd pipeline config` kwa mabomba yaliyopo
na ukague ushughulikiaji wa vigeu vilivyotengenezwa upya. Usaidizi wa watoa huduma wa viendelezi katika
`azd infra generate` ni **wa majaribio**, si hitaji kwa sampuli hizi.

| Utegemezi | Toleo la sasa lililokaguliwa | Chanzo cha awali |
|---|---|---|
| Python | 3.15.3 katika taswira za programu zilizojaribiwa | [Vipakuliwa vya Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Matoleo ya Node.js](https://nodejs.org/en/about/previous-releases) |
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

Metadata ya sajili si uthibitisho wa usakinishaji. Usakinishaji wa kwanza wa utegemezi ulitumia
faharasa iliyokosa matoleo mapya ya OpenAI. PyPI ya umma iliorodhesha 3.66.0, lakini metadata ya kifurushi chake
ya/seva ya upakuaji ilishindwa kukamilisha mawasiliano ya TLS kutoka kwa mashine ya uthibitishaji.
Toleo lilelile la **lebo rasmi ya toleo la GitHub 3.66.0** lilisanikishwa kwa mafanikio na likafaulu
`pip check`, marekebisho sita ya majaribio ya kuigiza na uelekezaji hitimishi wa moja kwa moja. Ukaguzi wa vyeti
haukuzimwa. Njia ya kawaida ya usakinishaji wa PyPI bado inategemea ufikiaji wa mtandao wako kwa
CDN ya kifurushi.

## Jedwali la programu na miundombinu

| Sampuli | Wigo | Hali ya uthibitishaji |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Programu ya CRUD inayotumia kumbukumbu | Taswira ya Python 3.15 AMD64, marekebisho lengwa ya CRUD, CRUD halisi kupitia HTTP ya ndani na iliyowekwa, uthabiti wa utegemezi, Bicep, azd preview na uwekaji kamili wa Azure vyote vimefaulu |
| [Microservices](../../../examples/container-app/microservices) | Lango na API ya bidhaa ya kusoma pekee | Taswira za Node 26/na Python 3.15, marekebisho lengwa, HTTP halisi/ya urejeshaji baada ya hitilafu, hakikisho la Bicep na Azure/na uwekaji, upokeaji halisi wa maombi ya seva na utendakazi tatu zilizounganishwa kati ya huduma vyote vimefaulu |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | Marekebisho 26 ya kontena, ODBC 18 asilia, Gunicorn isiyoendesha kama root,/schema ya Bicep, hakikisho la Azure na uwekaji wa West US 3 vimefaulu. Uendeshaji wawili wa kuanzisha, uthibitishaji kupitia muunganisho mpya wa bidhaa tano zilizohifadhiwa na utambulisho sahihi wa SQL, pamoja na usomaji halisi wa HTTP kwa kutumia utambulisho unaodhibitiwa, vimefaulu |
| [Chat](../../../examples/azure-openai-chat) | CLI ya ndani, mradi wa Foundry usiohitaji nenosiri/modeli | Marekebisho sita, uthabiti wa utegemezi, Bicep, uthibitishaji wa kiolezo cha Azure na hakikisho la azd 1.40.2/usakinishaji wa kifurushi/na utoaji wa hitimishi wa moja kwa moja pamoja na historia ya mazungumzo vimefaulu |
| [Retail](../../../examples/retail-multiagent-arm-template) | Miundombinu na vihifadhi nafasi vya hello-world | Uwekaji wa kawaida wa/eneo moja katika West US 3 na ukaguzi wote wawili wa HTTP wa vihifadhi nafasi vimefaulu. Ufuatiliaji: marekebisho 11 ya faragha ya/majibu ya modeli/na uelekezaji halisi wa hitimishi wa orodha ya bidhaa/vimefaulu; utoaji kamili wa miundombinu katika maeneo mengi bado umezuiwa kama ilivyoelezwa hapa chini |

Chaguo-msingi la chat `gpt-6.1-sol` (`2026-09-29`) na chaguo-msingi la orodha ya bidhaa za rejareja
`gpt-5.4-mini` (`2026-03-17`) viliorodheshwa katika katalogi ya `GenerallyAvailable` East US 2. Embeddings za rejareja hutumia
toleo la `text-embedding-3-small` modeli `1`, si modeli ya zamani ya embedding ya
Ada. Huu ni uchunguzi wa tarehe husika, si ahadi ya upatikanaji katika
kila eneo au usajili. Kagua kila eneo kivyake na uondoe matoleo yaliyo
acha kutumika na/yaliyoondolewa kabla ya kutoa rasilimali.

Akaunti mpya maalum ya Foundry/na mradi pamoja na/modeli vilitolewa kwa mafanikio. Utoaji halisi wa v1 usiohitaji nenosiri
ulirudisha neno lililoombwa na tokeni 31 zilizoripotiwa; ombi la pili lilitumia kwa usahihi muktadha wa mazungumzo ya awali. Akaunti inaripoti
kiwango cha utumiaji. Hakuna ufunguo wa API uliopatikana wala kuhifadhiwa.
`disableLocalAuth: true`Hakuna ufunguo wa API uliopatikana wala kuhifadhiwa.

Jaribio la rejareja linaonyesha kwa nini uthibitishaji wa ARM uliofaulu na mgao wa modeli si
dhamana ya uwezo: Search ya East US 2 ilirudisha hitilafu ya uwezo. `InsufficientResourcesAvailable`.
Operesheni iliyoshindwa ilikaguliwa. Kwa idhini ya wazi ya mtumiaji, jaribio tofauti la kawaida la
eneo moja la West US 3/lilifanikiwa kutolewa. Miisho ya vihifadhi nafasi ya majaribio yote mawili
ilikaguliwa, na rasilimali ya Search ya jaribio kamili lililofanywa upya
iliripoti kuwa utoaji wa kiwango cha kawaida umefaulu. Majaribio hayo ya awali hayakuthibitisha
utoaji katika maeneo mengi, uelekezaji hitimishi wa embedding za orodha ya bidhaa/au programu ya
wakala inayofanya kazi. Ufuatiliaji hapa chini unaongeza miito halisi ya orodha ya bidhaa na embedding,
lakini haidai kuwa programu ya wakala inafanya kazi.

Kizuizi kamili cha modeli chaguomsingi pia kilibaini hitilafu halisi za usanidi: modeli ya sasa ya
orodha ya bidhaa haikupatikana West US 2, na SKU ya embedding iliyochaguliwa kwa eneo haikupatikana
France Central. Chaguo-msingi sasa zinatumia West US 3 kwa orodha ya bidhaa na
`GlobalStandard` kwa embeddings. Ukaguzi wote wa chaguo-msingi za modeli nne kwa/toleo,/SKU na jumla ya
mgao umefaulu katika maeneo yote matatu yaliyosanidiwa. Uchakataji wa kimataifa haumaanishi kuwa data inahifadhiwa katika eneo la akaunti.
Uchakataji wa kimataifa haumaanishi kuwa data inahifadhiwa katika eneo la akaunti.

Sasisho la telemetry linahusu tabia, si ongezeko la toleo la utegemezi pekee: SDK lazima zianze
kabla ya kuleta mifumo yake ya web. Grafu ya utegemezi wa OpenTelemetry ya Node
pia ilihitaji ubatilishaji wa API ya/exporter unaoendana, kama ilivyoandikwa; kuchanganya vizazi vya watoa huduma bila kufikiria
kulisababisha ufuatiliaji usiofanya kazi. Marekebisho ya ufuatiliaji halisi wa SDK sasa yanashughulikia
jambo hili, na taswira za Azure zilizojengwa upya zilitoa span za seva za huduma zote mbili zikiwa na vitambulisho sawa vya operesheni.
Sampuli rahisi ya Flask huandika kwenye stdout pekee; rasilimali ya Insights
haiwezeshi kiotomatiki upimaji wa programu hiyo.

Jaribio la wingu la SQL liligundua hitilafu mbili ambazo usomaji ulioigizwa haukuonyesha. Mtumiaji wa
database lazima aunganishwe na utambulisho unaodhibitiwa kupitia **kitambulisho cha mteja**, na muunganisho wa ODBC
lazima uwe na muamala mmoja unaosimamiwa na uwe na commit ya wazi. Muamala uliowekwa ndani hapo awali
`BEGIN TRANSACTION` ulirekodi mafanikio bila kuhifadhi schema,
mistari ya data ya mwanzo au mtumiaji. Marekebisho ya hali sasa yanashughulikia commit na rollback.
Taswira iliyojengwa upya ilikamilisha uanzishaji mara mbili; muunganisho mpya wa msimamizi
kisha ukathibitisha mistari mitano iliyohifadhiwa na mtumiaji wa SQL aliye na kitambulisho cha mteja. Utambulisho unaodhibitiwa wa programu iliyowekwa
ulirudisha jibu la afya lililotarajiwa, bidhaa tano zenye sehemu na bei sahihi za JSON, maelezo yanayolingana ya bidhaa na
404 sahihi ya bidhaa isiyopatikana. Uthibitishaji wa SQL kupitia Entra pekee umewezeshwa na
uthibitishaji wa msimamizi wa sajili umezimwa.
Uthibitishaji wa msimamizi wa sajili umezimwa.

Eneo la kwanza la SQL lilirudisha `ProvisioningDisabled`hitilafu; jaribio lililofanywa upya West US 3 kwa idhini ya wazi
lilifaulu. Anwani ya proksi ya HTTPS ya mashine ya uthibitishaji pia
ilitofautiana na anwani yake ya muunganisho wa SQL. Anwani ya mteja pekee iliyoonekana na SQL
iliruhusiwa kwa ajili ya uanzishaji; hakuna tokeni, anwani au hitilafu ghafi ya muunganisho
iliyochapishwa.

Rasilimali maalum za Foundry zimehifadhiwa kwa ombi la mtumiaji na zinaweza
kuendelea kutoza gharama. Usafishaji wa vikundi vingine vyote sita vya rasilimali za majaribio
uliidhinishwa na kuanzishwa. Vikundi vyote sita vya muda vya awali sasa vimethibitishwa
kuwa havipo, ikijumuisha kikundi cha microservices kilichokuwa kinasubiriwa. Rasilimali za rejareja za ufuatiliaji
zilihifadhiwa mwanzoni kwa ajili ya ukaguzi; usafishaji wake ulioidhinishwa kando
umekamilika na kutokuwepo kwa kikundi hicho kumethibitishwa. Kikundi mbadala kisichotumika
pia kimethibitishwa kutokuwepo. Rasilimali maalum za Foundry za chat
zimeendelea kuhifadhiwa. Hakuna vikundi vingine vya rasilimali visivyohusika vilivyolengwa.

## Ufuatiliaji wa ziada na mipango salama ya uwekaji

Ufuatiliaji wa ziada unatumia maandishi ya majaribio yaliyotengenezwa na chanzo safi cha
umma, si data ya programu ya faragha. Ushahidi wa umma unajumuisha matoleo ya vifurushi, vitambulisho vya commit vya umma,
ukaguzi na matokeo; haujumuishi hati tambulishi, miisho ya faragha, vitambulisho vya akaunti na
rasilimali, nakala ghafi za mazingira, maandishi ya modeli wala thamani za vekta.

Miundo na majaribio ya ndani ni tofauti na uwekaji wa wingu. Mipango mitano ya uwekaji wa nje
hapa chini **haijatekelezwa wala kuidhinishwa kwa ajili ya utoaji wa rasilimali**; na kila mmoja
unahitaji ukaguzi mpya wa upatikanaji wa huduma, mgao, ruhusa na faragha.

### Miito halisi ya orodha ya bidhaa za rejareja na embedding

Jaribio lililotengwa katika maeneo mengi liliunda uwekaji wa modeli ya orodha ya bidhaa katika West US 3
na uwekaji wa modeli ya embedding katika France Central. Modeli ya orodha ya bidhaa
ilijibu kwa usahihi swali la kubuniwa kuhusu bidhaa yenye/SKU kwa jibu lililokamilika na matumizi chanya ya
tokeni. Modeli ya embedding ilirudisha vekta mbili zenye faharasa za kipekee, zenye thamani halisi, zisizo sifuri, zenye
vipimo **1,536**, na matumizi chanya. Miito yote miwili ilitumia tokeni za Entra za muda mfupi zilizokuwa kwenye kumbukumbu ya mchakato; hakuna ufunguo wa API uliopatikana.
Hakuna ufunguo wa API uliopatikana.

Miundombinu ya kawaida ya East US 2 bado ilikumbana na hitilafu ya uwezo wa Search baada ya
uthibitishaji wa ARM kufaulu na hakikisho la uundaji pekee. Kisha jaribio mbadala la
West US 3 lililoidhinishwa wazi lilizuiwa na kizuizi cha utoaji upande wa huduma;
halikuunda kikundi mbadala. Majaribio zaidi ya utoaji yalisitishwa. Usaidizi wa Azure
lazima utatue kizuizi hicho; kubadilisha utambulisho, maeneo au API
si suluhisho.

Kwa ombi la mtumiaji, uratibu wote wawili wa awali wa ARM ulighairiwa na
kughairiwa kwake kukathibitishwa `Canceled`. Rasilimali za ufuatiliaji zilizokamilika zilihifadhiwa mwanzoni
kwa ajili ya ukaguzi. Baadaye mtumiaji aliidhinisha kufutwa kwa kikundi cha uthibitishaji cha rejareja kilichosalia pekee
na akabainisha wazi kuwa kikundi maalum cha Foundry cha chat kibaki.
Ufutaji wa rejareja ulikamilika na ukaguzi wa wazi uliofanywa baadaye unathibitisha
kuwa kikundi hicho hakipo. Kikundi cha Foundry kilichohifadhiwa bado kipo; vikundi vyote sita vya awali
vya muda na kikundi mbadala kisichotumika pia vilikaguliwa na havipo.
Ukaguzi wa mwisho ulikuwa wa kusoma pekee: hakuna ufutaji uliowasilishwa tena, hakuna vitu vilivyofutwa kwa muda vilivyoondolewa kabisa,
wala utoaji mwingine wowote uliojaribiwa. Rasilimali za Foundry zilizohifadhiwa
bado zinaweza kutoza gharama; rekodi za malipo za rasilimali zilizofutwa zinaweza kuchelewa.

Uundaji mpya wa akaunti ya msingi ya/grader na miundombinu kamili ya maeneo mengi bado
**havijathibitishwa**. Uwekaji wa Foundry wa chat uliohifadhiwa haukulengwa.

Kikagua [jaribio bandia linaloweza kutumiwa tena](../../../examples/retail-multiagent-arm-template/verify_inference.py)
kinahitaji uwekaji wote wanne na hushindwa ikiwa wowote haupo. Ukaguzi wake wa jibu,
muundo wa embedding, anwani ya HTTPS lengwa, kukataa uelekezaji upya na kuficha maelezo ya hitilafu
unashughulikiwa na mkusanyiko wa majaribio ya rejareja. Mafanikio ya HTTP bila maandishi yaliyotarajiwa kukamilika, matumizi chanya au
muundo unaohitajika wa vekta hayahesabiwi kuwa umefaulu.

### Ujenzi kamili wa taswira ya dev-container

Taswira kamili ya features inajengwa kwa mafanikio kwenye **Python 3.15 Bookworm**. Jaribio la
Trixie lilifichua hitilafu mbili za usanidi: kipengele cha Docker kilihitaji uteuzi wa
Docker CE (`moby: false`), na kifurushi cha Azure CLI cha distro kilikuwa na
hitilafu `monitor` katika `rdbms` miito ya uingizaji. Bookworm husakinisha Azure CLI ya Microsoft
katika mazingira yake ya Python; CLI na programu hazihitaji kutumia
toleo lilelile la mkalimani. Usakinishaji wa hiari wa vifurushi vya Node pia
ulirekebishwa ili kuepuka njia ya sajili ya npm iliyoshindwa bila sababu ya lazima.

Taswira iliyokamilishwa
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
inaripoti Python ya programu **3.15.2**, Azure CLI **2.94.1**, na Python ya
kifurushi cha CLI **3.14.10**. Toleo dogo la kiraka la Python la taswira ya dev-container linatofautiana na
taswira za programu za 3.15.3 zilizojaribiwa kando; lebo inayolingana ya toleo dogo
haimaanishi kuwa toleo la kiraka linafanana.

Amri chaguomsingi ya **baada ya kuunda bado inashindwa kwa sababu ya kujaribu muunganisho wa TLS wa seva ya faili za
PyPI ya umma kwenye mtandao huu wa uthibitishaji**. Kwa kutumia kioo cha umma kilichochaguliwa wazi na kuthibitishwa cheti,
hatua za baada ya kuunda na ukusanyaji mkali wa warsha hufaulu.
Katika uendeshaji huo, `az monitor --help`msaada wa MySQL na uundaji halisi wa Bicep
pia hufaulu. Kioo hicho ni cha hiari, hakijawekwa kwenye usanidi chaguomsingi; tazama
mwongozo wa [dev-container](../docs/chapter-01-foundation/dev-containers.md).
Hakuna uthibitishaji wa cheti uliozimwa.

Miundo ilitumia nakala ya umma iliyohamishwa nje bila Git/hali ya wingu, wasifu wa mtumiaji,
mawakala wa SSH, uthibitishaji wa sajili, faili za mazingira za faragha au soketi ya Docker iliyowekwa kutoka kwa mashine mwenyeji.
Hakuna kontena lenye ruhusa za juu lililoendeshwa. Usakinishaji wa kipengele cha Docker
na zana za mteja zimekaguliwa; tabia ya daemon ya Docker-in-Docker yenye ruhusa za juu na
uanzishaji shirikishi wa/Codespaces ya VS Code **havijathibitishwa** na ukaguzi huu.

### Vigezo vya chanzo cha nje vilivyowekwa na wigo wa uthibitishaji

Ufuatiliaji wa nje unatumia commit hizi halisi za umma, si tawi linalobadilika.
Kigawanyo ni **vitengo 20 vya programu vinavyoweza kutumwa**: vilivyotangazwa tofauti
huduma huhesabiwa kando, ilhali picha iliyounganishwa ya API/na frontend huhesabiwa mara moja.
Ukusanyaji wa msimbo wa chanzo, uundaji wa picha ya kontena, jaribio la HTTP la ndani, na
utumiaji kwenye Azure ni viwango tofauti vya ushahidi; hakuna kinachochukua nafasi ya kinachofuata.

| Hifadhi ya nje | Imehifadhiwa | Vitengo | Commit ya umma iliyobandikwa |
|---|---|---:|---|
| todo-nodejs-mongo | Ndiyo | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ndiyo | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ndiyo | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ndiyo | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Hapana | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Hapana | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Hapana | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Hapana | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ndiyo | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Hapana | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Misimbo ya chanzo iliyohifadhiwa hubaki marejeo ya kihistoria bila kujali kama ujenzi
unafanikiwa. Mipango mitano iliyo hapa chini inatumika tu kwa marejeo yanayotunzwa na haiidhinishi
utekelezaji wa wingu au mabadiliko kwenye msimbo wake wa chanzo wa upstream.

**Ukaguzi 11 kati ya 20 wa kiwango cha kitengo umekamilika:** picha nne za kontena, API mbili za C# API
ujenzi wa toleo, na miundo mitano ya moduli za Java/majaribio (majaribio saba yamefaulu).
Picha ya Go pekee ndiyo iliyotumia njia chaguomsingi ya kifurushi; picha nyingine tatu zilizofaulu
zilitumia kioo cha umma cha Python kilichobainishwa wazi. API zote mbili za C# zilihitaji
mwisho mbadala rasmi wa NuGet v2. Haya si majaribio kumi na moja ya programu kamili
au ya utumiaji kwenye Azure. Matokeo ya Search yanahusu picha yake ya backend, si
ufungashaji wa frontend au ndoano za utumiaji.

Vitengo vingine **tisa havikukamilika**. Upakuaji chaguomsingi wa Python ulishindwa kwa sababu ya
TLS ya seva pangishi ya faili za umma; npm bado ilitoa hitilafu za ndani za usakinishaji au ilishindwa kwa TLS
wakati uthibitishaji wa cheti uliwashwa na TLS 1.2 kuchaguliwa. Msimbo wa kutoka wa npm wa
sifuri haukukubaliwa kuwa mafanikio pale zana za ujenzi zilizohitajika zilipokosekana.
API ya todo ya Python iliyohifadhiwa pia ina hitilafu huru ya utegemezi wa majaribio:
requirements zake zilizotangazwa hazijumuishi `httpx`, kwa hiyo ukusanyaji wa majaribio ulishindwa kabla ya jaribio lolote au hatua ya
hifadhidata.

### Ushahidi wa ujenzi wa nje wa kiwango cha kitengo

Njia za msimbo wa chanzo hapa chini ni za ndani ya hifadhi za umma zilizobandikwa. Amri za lugha
ziliendeshwa ndani ya kontena za Linux zinazoweza kutupwa, kwenye saraka zilizoorodheshwa;
amri za Java ziliendeshwa kutoka kwenye mzizi wa hifadhi. Safu za picha zinarejelea ujenzi
`docker build -f Dockerfile .` kutoka kwenye muktadha wa umma ulioorodheshwa, kwa kutumia
usanidi wa mteja wa Docker usio na uthibitishaji, bila kupachika soketi yake ndani ya
kontena. Msimbo wa programu wa upstream haukubadilishwa. Nakala za Dockerfile za Python zilitumia
marekebisho ya usafirishaji wa vifurushi pekee.
Matoleo ya msingi ya SDK/na/runtime yaliyotangazwa na vyanzo vya nje yalijaribiwa; hayakubadilishwa kuwa ya kisasa
wala kuthibitishwa dhidi ya msingi wa toleo la sasa la ndani la kozi hii.

| Kitengo | Njia ya chanzo | Amri na matokeo |
|---|---|---|
| Tovuti ya todo ya Node | `src/web` | `npm ci --include=dev`: msimbo wa kutoka 0, pamoja na hitilafu ya ndani ya npm ya exit-handler; `npm run build`: msimbo wa kutoka 127, haipo `tsc` |
| API ya todo ya Node | `src/api` | Matokeo yaleyale ya usakinishaji; `npm run build`: msimbo wa kutoka 127, prebuild haipo `eslint` |
| C# API ya SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` na `dotnet build Todo.Api.csproj -c Release --no-restore`: zote zilitoka kwa msimbo 0, maonyo mawili ya nullable |
| Tovuti ya C# SQL | `src/web` | `npm ci --include=dev`: msimbo wa kutoka 0 pamoja na hitilafu ya ndani; `npm run build`: msimbo wa kutoka 127, haipo `tsc` |
| API ya C# Function | `src/api` | Urejeshaji uleule kwa usanidi bayana: msimbo wa kutoka 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: msimbo wa kutoka 0, ikijumuisha urejeshaji wa WorkerExtensions iliyozalishwa |
| Tovuti ya C# Function | `src/web` | `npm ci --include=dev`: msimbo wa kutoka 0 pamoja na hitilafu ya ndani; `npm run build`: msimbo wa kutoka 127, haipo `tsc` |
| API ya todo ya Python | `src/api` | Ujenzi chaguomsingi wa Docker: hitilafu ya TLS ya PyPI. Ujenzi unaotumia kioo `pip install -r requirements.txt -r requirements-test.txt`: msimbo wa kutoka 0; `pytest -s -q tests`: msimbo wa kutoka 4 wakati wa import, haipo `httpx`. Hakuna ujenzi wa picha uliofaulu kwa kutumia kioo |
| Tovuti ya todo ya Python | `src/web` | `npm ci --include=dev`: msimbo wa kutoka 0 pamoja na hitilafu ya ndani; `npm run build`: msimbo wa kutoka 127, haipo `tsc` |
| Node ya Store | `node-service` | Ujenzi wa Dockerfile: msimbo wa kutoka 1 kwenye `npm install`; hakuna picha |
| Python ya Store | `python-service` | Ujenzi wa nakala ya Dockerfile kwa kutumia kioo: msimbo wa kutoka 0 |
| Go ya Store | `go-service` | Ujenzi chaguomsingi wa Dockerfile: msimbo wa kutoka 0; jaribio la ndani lililotengwa na mtandao `GET /inventory?id=smoke` lilirudisha jibu la kawaida lililotarajiwa |
| Picha iliyounganishwa ya AI Chat | `src` | Nakala ya Dockerfile kwa kutumia kioo: msimbo wa kutoka 1 kwenye usanidi wa APT wa NodeSource/baada ya vitegemezi vya Python. Uanzishaji tofauti wa pnpm ulishindwa kwa TLS kali; ujenzi wa frontend haukuanza |
| Picha iliyounganishwa ya AI Agents | `src` | Hatua zilezile za ujenzi wa picha na hitilafu za uanzishaji wa pnpm; ujenzi wa frontend haukuanza |
| Picha ya backend ya Search | `app/backend` | Ujenzi wa nakala ya Dockerfile kwa kutumia kioo: msimbo wa kutoka 0; frontend, majaribio, ndoano na jaribio la wingu havikuendeshwa |
| Picha ya API ya Contoso Chat | `src/api` | Ujenzi wa nakala ya Dockerfile kwa kutumia kioo: msimbo wa kutoka 0; hakuna/tathmini ya uelekezaji |
| Lango la API la Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: msimbo wa kutoka 0, majaribio manne |
| Wateja wa Java | `src/spring-petclinic-customers-service` | Amri ileile ya Maven ikiwa na `-pl spring-petclinic-customers-service`: msimbo wa kutoka 0, jaribio moja |
| Madaktari wa mifugo wa Java | `src/spring-petclinic-vets-service` | Amri ileile ya Maven ikiwa na `-pl spring-petclinic-vets-service`: msimbo wa kutoka 0, jaribio moja |
| Ziara za Java | `src/spring-petclinic-visits-service` | Amri ileile ya Maven ikiwa na `-pl spring-petclinic-visits-service`: msimbo wa kutoka 0, jaribio moja |
| Wakala wa mazungumzo wa Java | `src/spring-petclinic-chat-agent` | Amri ileile ya Maven ikiwa na `-pl spring-petclinic-chat-agent`: msimbo wa kutoka 0; hakuna majaribio yaliyoripotiwa wala modeli iliyoitwa |

Frontend tano za todo/ambazo API zake zilishindwa katika mkusanyiko wa npm zilitumia
`npm ci --include=dev` pamoja na `NODE_OPTIONS=--tls-max-v1.2` SSL kali ikiwa bado imewashwa. Jaribio la pamoja la
vikianzishaji viwili vya AI `npm install -g pnpm@10.6.0` lilimalizika kwa msimbo 1 kwa sababu ya tahadhari ya mabadilishano ya TLS. Ukaguzi wa sintaksia na usakinishaji kamili wa
vitegemezi hauhesabiwi kama ujenzi wa programu uliofaulu.
Vitegemezi vilivyosakinishwa kikamilifu havihesabiwi kama ujenzi wa programu uliofaulu.

Chanzo mbadala cha Python kilikuwa
`https://pypi.tuna.tsinghua.edu.cn/simple`, kilichochaguliwa wazi kwa kutumia
`--index-url` katika maeneo safi ya kazi ya ujenzi, na kamwe si mpangilio wa kudumu wa seva pangishi.
Uthibitishaji wa cheti uliendelea kuwashwa. Kioo cha umma ni uamuzi tofauti wa uaminifu wa chanzo cha
vifurushi, si njia ya kutuma vitegemezi vya faragha au data ya programu; tumia chanzo kilichoidhinishwa na
shirika lako kwa kazi yako mwenyewe.

Miundo yote miwili ya C# ilitumia kontena za .NET 8 SDK na `/workspace/NuGet.Config`
ambayo orodha yake ya vyanzo vya vifurushi ilikuwa na `https://www.nuget.org/api/v2/`.
Ujenzi wa Function pia ulipitisha chanzo hicho wazi kwa urejeshaji wake wa WorkerExtensions
. Mipangilio hii ya muda haikujumuishwa kwenye upstream.
Ukusanyaji wa msimbo uliofaulu wa vyanzo vilivyohifadhiwa hauonyeshi uidhinishaji wa usaidizi wa runtime.

Hakuna ndoano za AZD za nje, utumiaji kwenye wingu, miito ya modeli, mabadiliko ya hifadhidata ya pamoja
au majaribio ya runtime yenye mamlaka yaliyotekelezwa. Ukusanyaji wa Java na/majaribio hayathibitishi picha zake za
kontena au huduma zake. Jaribio la HTTP la Go ndilo jaribio pekee la runtime ya huduma ya nje
hapa; ukaguzi mwingine uliofaulu ni ujenzi na/majaribio pekee.

### Mpango wa utumiaji wa nje: API ya Container Apps Store

Tumia kundi jipya maalumu katika eneo lililoidhinishwa tofauti. Msingi unahitaji
rejista ya faragha, mazingira moja ya Container Apps, huduma tatu, Log Analytics,
Application Insights, Cosmos DB, hifadhidata ya oda,/kontena na hali ya Dapr.
Kontena la Cosmos lina kiwango cha juu cha autoscale cha 4,000 RU/s. Zima API ya hiari ya
Management kwa jaribio la kwanza badala ya kukubali chaguomsingi lake la Bicep.

Kabla ya kutoa rasilimali, tatua vigezo vya jina la mtumiaji la rejista ya upstream/na nywila
pamoja na kipengele cha hali kinachotegemea ufunguo wa Cosmos. Pendelea ruhusa za kuvuta picha za rejista kwa utambulisho unaodhibitiwa wenye upeo finyu, na ufikiaji wa hali ya Dapr unaotumia Entra na unaoungwa mkono.
Usiandike vitambulisho kwenye faili ya vigezo au kurekebisha kimyakimya kiolezo cha nje na kukiita kimethibitishwa.
Mpango huu unahitaji usanidi tofauti usio na nywila uliopitiwa kabla ya kuidhinishwa.
Kisha jenga
na upeleke picha hizo tatu, thibitisha kiolezo kilichopitiwa na hakikisho,/peleka, na ujaribu
, pamoja na maandishi ya majaribio ya `/`, `/inventory?id=smoke`oda za kubuni zilizoidhinishwa wazi
na usomaji wake. Hifadhi rasilimali zote hadi ukaguzi wa mtumiaji; futa kundi maalumu pekee/baada ya idhini tofauti ya usafishaji.
Mpango wa utumiaji wa nje: Kianzishaji cha AI Chat

### Tumia kundi jipya na mradi wa AI, si mradi wa kozi uliohifadhiwa. Msingi wa upstream

unajumuisha akaunti ya AI
na mradi pamoja na utumiaji wa chat, Storage, rejista,/ufuatiliaji, mazingira ya Container Apps,
programu, utambulisho wa mzigo wa kazi na ruzuku za majukumu./Search ni ya hiari na imezimwa kwa chaguomsingi. Kagua toleo la modeli
na/uwezo/dhidi ya katalogi ya sasa ya kikanda badala ya kudhani chaguomsingi zake bado
zinafaa.
Kagua

uthibitishaji wa mazingira na `preup` milandiko kabla ya kuiendesha `postdeploy` . Thibitisha eneo, mgao wa modeli, ruhusa za kugawa majukumu na
`azd up`ufikiaji wa mzigo wa kazi usiotumia funguo; acha kurekodi maudhui ya GenAI kukiwa kumezimwa. Baada ya
uthibitishaji wa kiolezo, hakikisho na idhini ya wazi ya utumiaji, jaribu mzizi wa UI na
ombi/la kubuni lenye matokeo yaliyokamilika. Hifadhi rasilimali mpya hadi
ukaguzi; usafishaji unahitaji idhini ya kundi husika, ikijumuisha tabia ya soft-delete. `/chat` Mpango wa utumiaji wa nje: Kianzishaji cha AI Agents
Tumia kundi jipya jingine na

### mradi katika eneo linaloruhusiwa na Bicep iliyobandikwa

, au/, kwa kuzingatia upatikanaji wa sasa wa
(`eastus`, `eastus2`, `swedencentral`, `westus`wakala na modeli `westus3`). Msingi una akaunti ya AI
na mradi, modeli,/Storage, rejista, ufuatiliaji, mazingira moja ya Container Apps,/programu, utambulisho wa mzigo wa kazi
na ruzuku za majukumu. Search na embeddings za hiari zimezimwa kwa chaguomsingi./Mipangilio ya modeli kwenye faili ya vigezo na chaguo mbadala la Bicep hutofautiana; itatue waziwazi.
Kagua ndoano zote za AZD, zima ufuatiliaji wa maudhui ya ujumbe, thibitisha modeli iliyochaguliwa
toleo

SKU
uwezo na uandae hakikisho la kuunda pekee kabla ya idhini./Kisha toa rasilimali/na utumie kwa/mtiririko uliopitiwa, jaribu
, na ujaribu/mwisho wa `azd up` sampuli kwa data za kuingiza za kubuni. Tathmini ya wakala au `/`mtiririko wa red-team ni shughuli tofauti zinazotozwa, si ukaguzi wa majaribio unaofanyika moja kwa moja.
Hifadhi rasilimali na hali yoyote ya jaribio la kubuni hadi ukaguzi; usafishaji `/agent` unahitaji idhini tofauti inayohusu kundi husika pekee.
Mpango wa utumiaji wa nje: Demo ya Search + OpenAI
Kwanza chagua lengo la upangishaji: Bicep iliyobandikwa huchagua App Service kwa chaguomsingi yenye
mpango wa B1, licha ya maelezo ya Container Apps kwenye README. Mpango wa awali ni mpango

### mmoja mpya wa B1

Web App, Basic Search, utumiaji wa chat wa OpenAI na
embedding, Storage na
ufuatiliaji. Acha Speech ya hiari, historia ya Cosmos, tathmini na uwekaji data kutoka wingu/zikiwa zimezimwa. Chagua wazi majina ya sasa ya modeli, matoleo, majina ya utumiaji, SKU na/uwezo; vibadala vyake vya mazingira si mipangilio chaguomsingi ya utumiaji iliyothibitishwa.
Kagua ndoano za AZD na tabia ya kuorodhesha, tumia nyaraka zilizozalishwa pekee, na uthibitishe
majukumu ya Entra kwa ufikiaji wa Search,
OpenAI na

Storage wa programu. Baada ya ukaguzi wa eneo,
uthibitishaji,/hakikisho na idhini ya utumiaji, endesha/, thibitisha
, na kagua jibu la kubuni lenye marejeo yanayotarajiwa. Usiweke kamwe/nyaraka za faragha kwenye saraka ya data ya awali. Search inaweza kutoza gharama hata `azd up`baada ya utumiaji uliokatizwa. Hifadhi kundi maalumu kwa ajili ya ukaguzi na
`/`omba idhini ya usafishaji yenye upeo halisi baadaye. `/chat` Mpango wa utumiaji wa nje: Java kwenye Container Apps
Tumia kundi jipya maalumu katika eneo linaloruhusiwa na upstream. Msingi una
rejista, utambulisho, VNet
subnet, mazingira ya Container Apps, vipengele vitatu vya Java vinavyodhibitiwa,

### huduma tano za programu, hifadhidata ya MySQL Flexible Server,

ufuatiliaji na
OpenAI. Chaguomsingi za hifadhidata ni Burstable B1ms, GB 20, hifadhi rudufu ya siku saba na hakuna HA./Kagua chaguomsingi la zamani la embedding na picha zilizo na tarehe dhidi ya hali ya sasa ya mzunguko wa maisha
na usaidizi wa picha kabla ya kuchagua usanidi wa utumiaji./Tatua kwanza tofauti nyingine: vigezo vinachagua picha za MCR zilizoundwa awali zenye tarehe, ilhali
inaeleza ujenzi wa chanzo na mtiririko wake maalumu wa
kazi
hutoa rasilimali pekee. Chagua wazi picha zilizoundwa awali au zilizojengwa kutoka kwenye chanzo; hakuna njia inayothibitishwa na ujenzi wa Maven. Pia tatua uanzishaji wa

nywila ya msimamizi na sheria pana ya ngome ya hifadhidata ya huduma za Azure kabla ya idhini.
Tumia kundi jipya maalumu katika eneo lililoidhinishwa na upstream. Msingi una `azure.yaml` rejista, utambulisho, VNet `up` subnet, mazingira ya Container Apps, vipengele vitatu vya Java vinavyodhibitiwa,
huduma tano za programu, hifadhidata ya MySQL Flexible Server,
ufuatiliaji na
OpenAI.
Pendelea ufikiaji wa awali wa hifadhidata bila nenosiri/panapoungwa mkono; hakuna faili la nenosiri
au mstari wa amri wenye siri ulioidhinishwa na mpango huu. Baada ya kufanya
maamuzi hayo, kagua hooks, thibitisha/hakiki ya awali, tekeleza njia ya picha iliyochaguliwa, na
jaribu lango pamoja na njia za Petclinic za kusoma pekee. Wito wa majaribio wa wakala wa gumzo ni
ukaguzi tofauti wa modeli. Hifadhi kila kitu kwa ukaguzi; usafishaji wa baadaye lazima
uwekwe tu kwa kikundi kilichoidhinishwa mahususi, wala usitumie tena rasilimali za nje.

## Mipaka ya nyaraka na wigo wa majaribio

Mkusanyiko wa majaribio ya kitengo wa kikagua viungo uliopo unafaulu, na ujenzi mkali wa warsha ya MkDocs
unafaulu baada ya kurejesha `requirements-dev.txt` katika mazingira yaliyotengwa.
Ukaguzi wa mwisho wa Kiingereza bila mtandao unaripoti **faili 67, viungo 725 vya ndani, hakuna hitilafu**;
URL zake 272 za nje zimeorodheshwa, si kufunguliwa.

Sura za Kiingereza zina vipande vya Bicep/YAML/Python vya ujumuishaji,
amri za mikono, na violezo vya nje vinavyodumishwa kando. Hivi **si
programu zote zinazoweza kuendeshwa zenyewe**. Usiendeshe kila sehemu ya msimbo iliyo ndani ya alama za kunukuu kama hati ya programu
wala usieleze miradi ya nje kana kwamba imethibitishwa na majaribio haya ya ndani. Ukaguzi wa awali wenye tarehe wa
Novemba unabaki kuwa ushahidi wa kihistoria, si majaribio mapya ya Desemba yaliyotekelezwa.

Orodha ya awali ya sehemu za msimbo katika ukaguzi, iliyohusu README ya mzizi, sura za Kiingereza,
rasilimali, na warsha ilipata **sehemu 42 za Python**, ambazo zote zinaweza kuchanganuliwa na Python 3.13 kwa kutumia
`ast.parse`. Hii hukagua
sintaksia pekee, si uingizaji wa moduli, uoanifu wa huduma, msimbo wa programu unaokosekana
unaozunguka, vitambulisho, au tabia wakati wa utekelezaji. Orodha hiyo hiyo inajumuisha vipande 105 vya Bicep,
vitalu 59 vya YAML, na vitalu 474 vya Bash ya kawaida; havikuendeshwa vyote kwa pamoja.
Hati za usanidi za Bash za/retail na hati ya usanidi ya PowerShell zimefaulu ukaguzi wa sintaksia.
Ukaguzi wa awali haukujenga picha ya dev-container/na vipengele vyake kuanzia mwanzo hadi mwisho;
matokeo ya ufuatiliaji yanatofautisha ujenzi wa picha na zana zinazofanya kazi pamoja na utekelezaji wa
baada ya uundaji.

Faili zilizozalishwa za `translations/` na `translated_images/` hazijahaririwa.
Vitambulisho vya moja kwa moja, vijalizo vya mazingira, vitambulishi vya akaunti, au misururu ya
muunganisho havipaswi kuwekwa katika rekodi hii ya uthibitishaji.

Hifadhi zote kumi za nje zilizounganishwa na faharasa ya mifano zinafunguka. Tano zimehifadhiwa kwenye kumbukumbu: nne
za viungo vya `todo-*` na `contoso-chat`. Sasa zimebainishwa wazi kuwa ni
marejeleo ya kihistoria; mwongozo mfupi wa kuanza wa mzizi hutumia API ya Flask ya ndani inayodumishwa.
Ushahidi wa ujenzi uliobandikwa hapo juu hauthibitishi kuwa programu tano za nje zinazodumishwa
zinaweza kutekelezwa au kufanya kazi kuanzia mwanzo hadi mwisho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->