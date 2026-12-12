# Mwongozo wa Masomo - Malengo Kamili ya Kujifunza

**Uelekezaji wa Njia ya Kujifunza**
- **📚 Ukurasa Mkuu wa Kozi**: [AZD kwa Wanaoanza](../README.md)
- **📖 Anza Kujifunza**: [Sura ya 1: Misingi na Mwanzo wa Haraka](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Ufuatiliaji wa Maendeleo**: [Kukamilisha Kozi](../README.md#-course-completion--certification)

## Utangulizi

Mwongozo huu kamili wa masomo unatoa malengo ya kujifunza yaliyopangwa, dhana muhimu, mazoezi ya vitendo na nyenzo za tathmini ili kukusaidia kuimudu Azure Developer CLI (azd). Tumia mwongozo huu kufuatilia maendeleo yako na kuhakikisha umeshughulikia mada zote muhimu.

## Malengo ya Kujifunza

Kwa kukamilisha mwongozo huu wa masomo, utaweza:
- Kuzimudu dhana zote za msingi na za juu za Azure Developer CLI
- Kukuza ujuzi wa vitendo wa kupeleka na kusimamia programu za Azure
- Kujenga ujasiri katika kutatua matatizo na kuboresha utekelezaji
- Kuelewa mbinu za utekelezaji zilizo tayari kwa uzalishaji na mambo ya kuzingatia kuhusu usalama

## Matokeo ya Kujifunza

Baada ya kukamilisha sehemu zote za mwongozo huu wa masomo, utaweza:
- Kubuni, kupeleka na kusimamia usanifu kamili wa programu kwa kutumia azd
- Kutekeleza mikakati kamili ya ufuatiliaji, usalama na uboreshaji wa gharama
- Kutatua matatizo changamano ya utekelezaji kwa kujitegemea
- Kuunda templeti maalum na kuchangia katika jumuiya ya azd

## Muundo wa Kujifunza wa Sura 8

Tumia [rekodi ya uthibitishaji wa sampuli yenye tarehe](../examples/VALIDATION.md) pamoja na
mwongozo huu. Toleo lake la msingi la Desemba ni **azd 1.40.2**; toleo la chini kabisa la kifurushi cha Foundry,
**1.37.0** halimaanishi kuwa ndilo toleo la hivi karibuni. Jaribio la awali ni ukaguzi mdogo
wa huduma halisi inayoendeshwa, kama vile jibu la ukaguzi wa hali yake. Ujenzi uliofanikiwa
peke yake hauthibitishi kuwa huduma imepelekwa au inafanya kazi.

Anza na [njia ya kujifunza programu ya ndani](../examples/README.md#recommended-learning-path).
Tumia ingizo zilizozalishwa na uthibitishaji wa utambulisho wa Microsoft Entra, si funguo
za API zilizohifadhiwa au data halisi ya wateja. Muundo wa msingi wa rejareja na miradi ya nje ina
mipaka tofauti ya utekelezaji, mtandao wa vifurushi na upelekaji; tumia
ushahidi wake uliorekodiwa kuchagua zoezi badala ya kudhani kuwa kila mfano
uko tayari kuendeshwa bila mabadiliko.

### Sura ya 1: Misingi na Mwanzo wa Haraka (Wiki ya 1)
**Muda**: Dakika 75-120 zikiwemo za upelekaji wa kwanza | **Ugumu**: ⭐

#### Malengo ya Kujifunza
- Kuelewa dhana na istilahi kuu za Azure Developer CLI
- Kusakinisha na kusanidi AZD kwa mafanikio kwenye jukwaa lako la maendeleo
- Kupeleka programu yako ya kwanza kwa kutumia templeti iliyopo
- Kutumia kiolesura cha mstari wa amri cha AZD kwa ufanisi

#### Dhana Muhimu za Kuzimudu
- Muundo na vipengele vya mradi wa AZD (azure.yaml, infra/, src/)
- Mtiririko wa kazi wa upelekaji unaotegemea templeti
- Misingi ya usanidi wa mazingira
- Usimamizi wa vikundi vya rasilimali na usajili

#### Mazoezi ya Vitendo
1. **Uhakiki wa Usakinishaji**: Sakinisha AZD na uhakiki kwa kutumia `azd version`
2. **Upelekaji wa Kwanza**: Peleka [Flask API ya ndani](../../../examples/container-app/simple-flask-api) na uhakiki hali yake na majibu ya CRUD; usianze na templeti za todo zilizowekwa kwenye kumbukumbu
3. **Usanidi wa Mazingira**: Sanidi vigezo vyako vya kwanza vya mazingira
4. **Kuchunguza Rasilimali**: Chunguza rasilimali zilizowekwa kwenye Azure Portal
5. **Mazingira ya Maendeleo**: Kagua `azd version` katika [kontena la maendeleo](../docs/chapter-01-foundation/dev-containers.md); tofautisha ujenzi wa picha uliofanikiwa na usanidi baada ya kuunda na uanzishaji wa mwingiliano
6. **Uhakiki wa Usafishaji**: Kagua `azd down` kwa mazingira uliyochagua na uhakikishe rasilimali zake zimeondolewa; usiondoe kabisa au kufuta miradi inayotumika tena moja kwa moja

#### Maswali ya Tathmini
- Vipengele vikuu vya mradi wa AZD ni vipi?
- Unaanzishaje mradi mpya kutoka kwenye templeti?
- Kuna tofauti gani kati ya `azd up` na `azd deploy`?
- Unasimamiaje mazingira mengi kwa kutumia AZD?

---

### Sura ya 2: Maendeleo Yanayoipa AI Kipaumbele (Wiki ya 2)
**Muda**: Saa 4-5 zikiwemo za warsha | **Ugumu**: ⭐⭐

#### Malengo ya Kujifunza
- Kuunganisha huduma za Microsoft Foundry na mtiririko wa kazi wa AZD
- Kutumia kifurushi cha GA `microsoft.foundry` pamoja na AZD 1.37.0+ kwa maendeleo ya ajenti inayopangishwa
- Kupeleka na kusanidi programu zinazotumia AI
- Kuelewa mifumo ya utekelezaji wa RAG (Retrieval-Augmented Generation) na namna inavyotumika
- Kusimamia upelekaji na upanuzi wa modeli za AI

#### Dhana Muhimu za Kuzimudu
- Ujumuishaji wa huduma ya Microsoft Foundry Models na usimamizi wa API
- Usanidi wa AI Search na uundaji wa faharasa za vekta
- Mikakati ya upelekaji wa modeli na upangaji wa uwezo
- Ufuatiliaji wa programu za AI na uboreshaji wa utendaji
- Agent Inspector ya ndani ikilinganishwa na rekodi za ufuatiliaji za wingu, upelekaji wa msimbo wa chanzo na nyenzo za tathmini katika udhibiti wa matoleo

#### Mazoezi ya Vitendo
1. **Mazungumzo Bila Nenosiri**: Fuata [CLI ya mazungumzo ya ndani](../../../examples/azure-openai-chat) ili kuandaa rasilimali zake maalum na kuhakiki jibu la majaribio na historia ya mazungumzo
2. **Mradi wa Hiari wa RAG**: Kagua [mpango wa upelekaji wa Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) kabla ya kuunda faharasa ya nyaraka zilizozalishwa; ujenzi wa picha ya backend hauthibitishi programu nzima
3. **Usanidi wa Modeli**: Sanidi modeli nyingi za AI kwa madhumuni tofauti
4. **Ufuatiliaji wa AI**: Tekeleza Application Insights kwa kazi za AI
5. **Ajenti ya GA Inayopangishwa**: Fuata [mwongozo wa ajenti inayopangishwa](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); linganisha majibu ya ndani na ya wingu, kagua matokeo ya tathmini na uhakiki anayehusika na usafishaji

#### Maswali ya Tathmini
- Unasanidije huduma za Microsoft Foundry Models katika templeti ya AZD?
- Vipengele muhimu vya usanifu wa RAG ni vipi?
- Unasimamiaje uwezo na upanuzi wa modeli za AI?
- Ni vipimo gani vya ufuatiliaji vilivyo muhimu kwa programu za AI?
- Ni viendelezi gani vilivyojumuishwa katika `microsoft.foundry`, na kwa nini tathmini husakinishwa kando?
- Kwa nini majaribio ya ajenti ya ndani bado yanasababisha gharama za modeli za Azure?
- Je, `azd down` inaacha nini unapotumia tena mradi wa Foundry uliopo?
- Kwa nini CLI ya mazungumzo ya ndani inayofanya kazi haithibitishi kuwa programu ya ajenti inayopangishwa au ya RAG imepelekwa?

---

### Sura ya 3: Usanidi na Uthibitishaji (Wiki ya 3)
**Muda**: Dakika 90-150 zikiwemo za mazoezi ya ujumuishaji | **Ugumu**: ⭐⭐

#### Malengo ya Kujifunza
- Kumudu mikakati ya usanidi na usimamizi wa mazingira
- Kutekeleza mifumo salama ya uthibitishaji na utambulisho unaosimamiwa
- Kupanga rasilimali kwa kutumia kanuni zinazofaa za majina
- Kusanidi upelekaji wa mazingira mengi (dev, staging, prod)

#### Dhana Muhimu za Kuzimudu
- Madaraja ya mazingira na vipaumbele vya usanidi
- Uthibitishaji kwa utambulisho unaosimamiwa na service principal
- Ujumuishaji wa Key Vault kwa usimamizi wa siri
- Usimamizi wa vigezo maalum vya kila mazingira

#### Mazoezi ya Vitendo
1. **Usanidi wa Mazingira Mengi**: Sanidi mazingira ya dev, staging na prod
2. **Usanidi wa Usalama**: Tekeleza uthibitishaji kwa utambulisho unaosimamiwa
3. **Usimamizi wa Siri**: Unganisha Azure Key Vault kwa data nyeti
4. **Usimamizi wa Vigezo**: Unda usanidi maalum kwa kila mazingira

#### Maswali ya Tathmini
- Unasanidije mazingira tofauti kwa kutumia AZD?
- Kuna faida gani za kutumia utambulisho unaosimamiwa badala ya service principal?
- Unasimamiaje siri za programu kwa usalama?
- Madaraja ya usanidi katika AZD ni yapi?

---

### Sura ya 4: Miundombinu kama Msimbo na Upelekaji (Wiki ya 4-5)
**Muda**: Saa 2-3 za kusoma; tenga muda wa ziada wa upelekaji | **Ugumu**: ⭐⭐⭐

#### Malengo ya Kujifunza
- Kuunda na kubinafsisha templeti za miundombinu za Bicep
- Kutekeleza mifumo na mitiririko ya juu ya kazi ya upelekaji
- Kuelewa mikakati ya uandaaji wa rasilimali
- Kubuni usanifu wa huduma nyingi unaoweza kupanuliwa

- Kupeleka programu zilizowekwa kwenye kontena kwa kutumia Azure Container Apps na AZD


#### Dhana Muhimu za Kuzimudu
- Muundo wa templeti za Bicep na mbinu bora
- Utegemezi wa rasilimali na mpangilio wa upelekaji
- Faili za vigezo na ugawaji wa templeti katika moduli
- Hook maalum na uwekaji otomatiki wa upelekaji
- Mifumo ya upelekaji wa programu za kontena (mwanzo wa haraka, uzalishaji, huduma ndogo)

#### Mazoezi ya Vitendo
1. **Kuunda Templeti Maalum**: Tengeneza templeti ya programu ya huduma nyingi
2. **Kumudu Bicep**: Unda vipengele vya miundombinu vya moduli vinavyoweza kutumika tena
3. **Uwekaji Otomatiki wa Upelekaji**: Tekeleza hook za kabla/na baada ya upelekaji
4. **Ubunifu wa Usanifu**: Peleka usanifu changamano wa huduma ndogo
5. **Upelekaji wa Programu ya Kontena**: Peleka mifano ya [Flask API Rahisi](../../../examples/container-app/simple-flask-api) na [Usanifu wa Huduma Ndogo](../../../examples/container-app/microservices) kwa kutumia AZD

#### Maswali ya Tathmini
- Unaundaje templeti maalum za Bicep kwa AZD?
- Ni mbinu gani bora za kupanga msimbo wa miundombinu?
- Unashughulikiaje utegemezi wa rasilimali katika templeti?
- Ni mifumo gani ya upelekaji inayowezesha masasisho bila kusimamisha huduma?

---

### Sura ya 5: Suluhisho za AI zenye Ajenti Nyingi (Wiki ya 6-7)
**Muda**: Saa 2-3 | **Ugumu**: ⭐⭐⭐⭐

#### Malengo ya Kujifunza
- Kubuni na kutekeleza usanifu wa AI wenye ajenti nyingi
- Kuratibu ushirikiano na mawasiliano ya ajenti
- Kutambua kazi ya utekelezaji na ufuatiliaji inayohitajika kabla ya uzalishaji
- Kuelewa utaalamu maalum wa ajenti na mifumo ya mtiririko wa kazi
- Kuunganisha huduma ndogo zilizowekwa kwenye kontena kama sehemu ya suluhisho zenye ajenti nyingi

#### Dhana Muhimu za Kuzimudu
- Mifumo ya usanifu wa ajenti nyingi na kanuni za ubunifu
- Itifaki za mawasiliano ya ajenti na mtiririko wa data
- Mikakati ya kusawazisha mzigo na kupanua uwezo wa ajenti za AI
- Ufuatiliaji wa uzalishaji kwa mifumo yenye ajenti nyingi
- Mawasiliano kati ya huduma katika mazingira ya kontena

#### Mazoezi ya Vitendo
1. **Mapitio ya Usanifu wa Rejareja**: Changanua mchoro wa rejareja na utambue vipengele vya programu vinavyopaswa kutekelezwa kabla ya upelekaji
2. **Ubunifu wa Ajenti**: Bainisha tabia za ajenti za Customer na Inventory kama kazi ya utekelezaji; kontena za rejareja hazina msimbo wa ajenti
3. **Upanuzi wa Usanifu**: Andaa majaribio ya kusawazisha mzigo na kuhamia mfumo mbadala badala ya kudhani kuwa yametolewa
4. **Ufuatiliaji wa Uzalishaji**: Bainisha mahitaji ya ufuatiliaji na tahadhari; kuandaa Application Insights hakuongezi vifaa vya ufuatiliaji kwenye programu
5. **Ujumuishaji wa Huduma Ndogo**: Panua mfano wa [Usanifu wa Huduma Ndogo](../../../examples/container-app/microservices) ili kusaidia mitiririko ya kazi inayotegemea ajenti
6. **Jaribio la Awali la Hiari la Modeli**: Kagua [kikagua uelekezaji wa majaribio](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) cha rejareja baada ya uandaaji ulioidhinishwa kando; utekelezaji wote minne unahitajika, na uelekezaji wa modeli si jaribio la ajenti la mwanzo hadi mwisho

#### Maswali ya Tathmini
- Unabunije mifumo bora ya mawasiliano ya ajenti nyingi?
- Ni mambo gani muhimu ya kuzingatia unapopanua kazi za ajenti za AI?
- Unafuatiliaje na kutatua hitilafu katika mifumo ya AI yenye ajenti nyingi?
- Ni mifumo gani ya uzalishaji inayohakikisha uaminifu wa ajenti za AI?

---

### Sura ya 6: Uthibitishaji na Upangaji Kabla ya Upelekaji (Wiki ya 8)
**Muda**: Saa 2-4 za kusoma; tenga muda wa ziada kwa maabara iliyorekebishwa | **Ugumu**: ⭐⭐

#### Malengo ya Kujifunza
- Kufanya upangaji kamili wa uwezo na uthibitishaji wa rasilimali
- Kuchagua SKU bora za Azure kwa ufanisi wa gharama
- Kutekeleza ukaguzi na uthibitishaji wa kiotomatiki kabla ya kuanza
- Kupanga upelekaji kwa kutumia mikakati ya kuboresha gharama

#### Dhana Muhimu za Kuzimudu
- Viwango vya juu na mipaka ya uwezo wa rasilimali za Azure
- Vigezo vya kuchagua SKU na uboreshaji wa gharama
- Skripti za uthibitishaji wa kiotomatiki na majaribio
- Upangaji wa upelekaji na tathmini ya hatari

#### Mazoezi ya Vitendo
1. **Uchambuzi wa Uwezo**: Changanua mahitaji ya rasilimali kwa programu zako
2. **Uboreshaji wa SKU**: Linganisha na uchague ngazi za huduma zenye gharama nafuu
3. **Uwekaji Otomatiki wa Uthibitishaji**: Tekeleza skripti za ukaguzi kabla ya upelekaji
4. **Upangaji wa Gharama**: Unda makadirio ya gharama za upelekaji na bajeti

#### Maswali ya Tathmini
- Unathibitishaje uwezo wa Azure kabla ya upelekaji?
- Ni mambo gani yanayoathiri maamuzi ya kuchagua SKU?
- Unawekaje uthibitishaji wa kabla ya upelekaji katika mfumo wa kiotomatiki?
- Ni mikakati gani inayosaidia kuboresha gharama za upelekaji?
- Kwa nini uthibitishaji wa ARM na kiwango cha modeli kinachopatikana vinaweza kupita huku huduma bado ikikataa uandaaji?
- Unapaswa kufanya nini Azure inaporipoti kizuizi cha uandaaji katika kiwango cha akaunti badala ya upungufu wa uwezo?

---

### Sura ya 7: Utatuzi wa Matatizo na Hitilafu (Wiki ya 9)
**Muda**: Saa 1-1.5 | **Ugumu**: ⭐⭐

#### Malengo ya Kujifunza
- Kuunda mbinu za kimfumo za kutatua hitilafu katika upelekaji wa AZD
- Kutatua matatizo ya kawaida ya upelekaji na usanidi
- Kutatua matatizo mahususi ya AI na matatizo ya utendaji
- Kutekeleza ufuatiliaji na tahadhari ili kugundua matatizo mapema

#### Dhana Muhimu za Kuzimudu
- Mbinu za uchunguzi na mikakati ya kurekodi matukio
- Mifumo ya kawaida ya hitilafu na suluhisho zake
- Ufuatiliaji na uboreshaji wa utendaji
- Taratibu za kushughulikia matukio na kurejesha huduma

#### Mazoezi ya Vitendo
1. **Ujuzi wa Uchunguzi**: Fanya mazoezi kwa kutumia utekelezaji ulioharibiwa kimakusudi
2. **Uchambuzi wa Kumbukumbu**: Tumia Azure Monitor na Application Insights kwa ufanisi
3. **Uboreshaji wa Utendaji**: Boresha programu zinazofanya kazi polepole
4. **Taratibu za Urejeshaji**: Tekeleza uhifadhi wa nakala na urejeshaji baada ya janga
5. **Ushughulikiaji Salama wa Hitilafu**: Ficha taarifa binafsi katika matokeo ya uchunguzi; simama na uwasiliane na usaidizi wa Azure kuhusu kizuizi cha uandaaji cha upande wa huduma badala ya kubadilisha utambulisho, maeneo au API ili kukikwepa

#### Maswali ya Tathmini
- Ni hitilafu zipi za kawaida zaidi za upelekaji wa AZD?
- Unatatuaje matatizo ya uthibitishaji na ruhusa?
- Ni mikakati gani ya ufuatiliaji inayosaidia kuzuia matatizo ya uzalishaji?
- Unaboreshaje utendaji wa programu katika Azure?

---

### Sura ya 8: Mifumo ya Uzalishaji na Biashara (Wiki ya 10-11)
**Muda**: Saa 2-3 | **Ugumu**: ⭐⭐⭐⭐

#### Malengo ya Kujifunza
- Kutekeleza mikakati ya upelekaji ya kiwango cha biashara
- Kubuni mifumo ya usalama na mifumo ya kufuata kanuni
- Kuweka mifumo ya ufuatiliaji, utawala na usimamizi wa gharama
- Kuunda njia za CI/CD zinazoweza kupanuliwa na kuunganishwa na AZD
- Kutumia mbinu bora kwa upelekaji wa programu za kontena katika uzalishaji (usalama, ufuatiliaji, gharama, CI/CD)

#### Dhana Muhimu za Kuzimudu
- Mahitaji ya usalama na ufuataji wa kanuni za biashara
- Mifumo ya utawala na utekelezaji wa sera
- Ufuatiliaji wa hali ya juu na usimamizi wa gharama
- CI/CD na njia za kiotomatiki za upelekaji
- Mikakati ya upelekaji ya blue-green na canary kwa kazi zilizowekwa kwenye kontena

#### Mazoezi ya Vitendo
1. **Usalama wa Biashara**: Tekeleza mifumo kamili ya usalama
2. **Mfumo wa Utawala**: Sanidi Azure Policy na usimamizi wa rasilimali
3. **Ufuatiliaji wa Hali ya Juu**: Unda dashibodi na tahadhari za kiotomatiki
4. **CI/Ujumuishaji wa CD**: Tengeneza njia za kiotomatiki za upelekaji
5. **Programu za Container Apps za Uzalishaji**: Tumia usalama, ufuatiliaji na uboreshaji wa gharama kwenye [Usanifu wa Microservices](../../../examples/container-app/microservices) mfano

#### Maswali ya Tathmini
- Unatekelezaje usalama wa kiwango cha biashara katika uwekaji wa AZD?
- Ni mifumo gani ya usimamizi inayohakikisha uzingatiaji na udhibiti wa gharama?
- Unasanifu vipi ufuatiliaji unaoweza kupanuka kwa mifumo ya uzalishaji?
- Ni mifumo gani ya CI/CD inayofanya kazi vyema zaidi na mitiririko ya kazi ya AZD?

#### Malengo ya Kujifunza
- Elewa misingi na dhana kuu za Azure Developer CLI
- Sakinisha na usanidi azd kwa mafanikio katika mazingira yako ya uendelezaji
- Kamilisha uwekaji wako wa kwanza kwa kutumia kiolezo kilichopo
- Fahamu muundo wa mradi wa azd na uelewe vipengele muhimu

#### Dhana Muhimu za Kujifunza
- Violezo, mazingira na huduma
- Muundo wa usanidi wa azure.yaml
- Amri za msingi za azd (init, up, down, deploy)
- Kanuni za Infrastructure as Code
- Uthibitishaji na uidhinishaji wa Azure

#### Mazoezi ya Vitendo

**Zoezi la 1.1: Usakinishaji na Usanidi**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Zoezi la 1.2: Uwekaji wa Kwanza**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Zoezi la 1.3: Uchambuzi wa Muundo wa Mradi**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Maswali ya Kujitathmini
1. Ni dhana gani tatu kuu za usanifu wa azd?
2. Faili ya azure.yaml ina madhumuni gani?
3. Mazingira husaidiaje kusimamia malengo mbalimbali ya uwekaji?
4. Ni mbinu zipi za uthibitishaji zinazoweza kutumiwa na azd?
5. Nini hutokea unapoendesha `azd up` kwa mara ya kwanza?

---

## Mfumo wa Kufuatilia Maendeleo na Tathmini
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Zoezi la 2.2: Usanidi wa Kina**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Zoezi la 2.3: Usanidi wa Usalama**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Maswali ya Kujitathmini
1. azd hushughulikiaje kipaumbele cha vigezo vya mazingira?
2. Hooks za uwekaji ni nini na unapaswa kuzitumia lini?
3. Unasanidije SKU tofauti kwa mazingira tofauti?
4. Athari za kiusalama za mbinu mbalimbali za uthibitishaji ni zipi?
5. Unasimamiaje siri na data nyeti ya usanidi?

### Moduli ya 3: Uwekaji na Utoaji wa Rasilimali (Wiki ya 4)

#### Malengo ya Kujifunza
- Bobea katika mitiririko ya kazi ya uwekaji na mbinu bora
- Elewa Infrastructure as Code kwa kutumia violezo vya Bicep
- Tekeleza usanifu changamano wenye huduma nyingi
- Boresha utendaji na kutegemeka kwa uwekaji

#### Dhana Muhimu za Kujifunza
- Muundo na moduli za kiolezo cha Bicep
- Mategemezi na mpangilio wa rasilimali
- Mikakati ya uwekaji (blue-green, masasisho ya mzunguko)
- Uwekaji katika maeneo mengi
- Uhamishaji wa hifadhidata na usimamizi wa data

#### Mazoezi ya Vitendo

**Zoezi la 3.1: Miundombinu Maalum**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Zoezi la 3.2: Programu yenye Huduma Nyingi**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Zoezi la 3.3: Muunganisho wa Hifadhidata**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Maswali ya Kujitathmini
1. Ni faida gani za kutumia Bicep badala ya violezo vya ARM?
2. Unashughulikiaje uhamishaji wa hifadhidata katika uwekaji wa azd?
3. Kuna mikakati gani ya uwekaji bila muda wa kutopatikana kwa huduma?
4. Unasimamiaje mategemezi kati ya huduma?
5. Ni mambo gani ya kuzingatia kwa uwekaji katika maeneo mengi?

### Moduli ya 4: Uthibitishaji Kabla ya Uwekaji (Wiki ya 5)

#### Malengo ya Kujifunza
- Tekeleza ukaguzi wa kina kabla ya uwekaji
- Bobea katika upangaji wa uwezo na uthibitishaji wa rasilimali
- Elewa uteuzi wa SKU na uboreshaji wa gharama
- Jenga mabomba ya uthibitishaji ya kiotomatiki

#### Dhana Muhimu za Kujifunza
- Viwango vya juu na mipaka ya rasilimali za Azure
- Vigezo vya uteuzi wa SKU na athari zake kwa gharama
- Hati na zana za uthibitishaji wa kiotomatiki
- Mbinu za kupanga uwezo
- Upimaji na uboreshaji wa utendaji

#### Mazoezi ya Vitendo

**Zoezi la 4.1: Upangaji wa Uwezo**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Zoezi la 4.2: Uthibitishaji wa Kabla ya Uwekaji**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Zoezi la 4.3: Uboreshaji wa SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Maswali ya Kujitathmini
1. Ni mambo gani yanapaswa kuathiri maamuzi ya uteuzi wa SKU?
2. Unathibitishaje upatikanaji wa rasilimali za Azure kabla ya uwekaji?
3. Vipengele muhimu vya mfumo wa ukaguzi wa kabla ya utekelezaji ni vipi?
4. Unakadiria na kudhibiti vipi gharama za uwekaji?
5. Ni ufuatiliaji gani muhimu kwa upangaji wa uwezo?

### Moduli ya 5: Utatuzi wa Matatizo na Utatuzi wa Hitilafu (Wiki ya 6)

#### Malengo ya Kujifunza
- Bobea katika mbinu za utatuzi wa matatizo kwa utaratibu
- Jenga utaalamu wa kutatua hitilafu changamano za uwekaji
- Tekeleza ufuatiliaji na arifa za kina
- Jenga taratibu za kukabiliana na matukio na kurejesha huduma

#### Dhana Muhimu za Kujifunza
- Mifumo ya kawaida ya kushindwa kwa uwekaji
- Mbinu za uchanganuzi na ulinganishaji wa kumbukumbu
- Ufuatiliaji na uboreshaji wa utendaji
- Ugunduzi na ushughulikiaji wa matukio ya usalama
- Urejeshaji wa maafa na mwendelezo wa biashara

#### Mazoezi ya Vitendo

**Zoezi la 5.1: Hali za Utatuzi wa Matatizo**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Zoezi la 5.2: Utekelezaji wa Ufuatiliaji**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Zoezi la 5.3: Kukabiliana na Matukio**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Maswali ya Kujitathmini
1. Ni ipi mbinu ya kimfumo ya kutatua matatizo katika uwekaji wa azd?
2. Unalinganishaje kumbukumbu katika huduma na rasilimali nyingi?
3. Ni vipimo vipi vya ufuatiliaji vilivyo muhimu zaidi kwa ugunduzi wa mapema wa matatizo?
4. Unatekelezaje taratibu bora za urejeshaji wa maafa?
5. Vipengele muhimu vya mpango wa kukabiliana na matukio ni vipi?

### Moduli ya 6: Mada za Kina na Mbinu Bora (Wiki ya 7–8)

#### Malengo ya Kujifunza
- Tekeleza mifumo ya uwekaji ya kiwango cha biashara
- Bobea katika CI/Muunganisho na uotomatishaji wa CD
- Tengeneza violezo maalum na uchangie katika jumuiya
- Elewa mahitaji ya kina ya usalama na uzingatiaji

#### Dhana Muhimu za Kujifunza
- CI/Mifumo ya muunganisho wa bomba la CD
- Uundaji na usambazaji wa violezo maalum
- Usimamizi na uzingatiaji wa kiwango cha biashara
- Mipangilio ya kina ya mitandao na usalama
- Uboreshaji wa utendaji na usimamizi wa gharama

#### Mazoezi ya Vitendo

**Zoezi la 6.1: Muunganisho wa CI/na CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Zoezi la 6.2: Uundaji wa Kiolezo Maalum**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Zoezi la 6.3: Utekelezaji wa Kiwango cha Biashara**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Maswali ya Kujitathmini
1. Unajumuishaje azd katika mitiririko ya kazi iliyopo ya CI/na CD?
2. Ni mambo gani muhimu ya kuzingatia unapotengeneza violezo maalum?
3. Unatekelezaje usimamizi na uzingatiaji katika uwekaji wa azd?
4. Ni mbinu zipi bora za uwekaji wa kiwango cha biashara?
5. Unachangiaje kwa ufanisi katika jumuiya ya azd?

## Miradi ya Vitendo

### Mradi wa 1: Tovuti ya Kwingineko Binafsi
**Ugumu**: Mwanzo  
**Muda**: Wiki 1–2

Jenga na uweke tovuti ya kwingineko binafsi ukitumia:
- Upangishaji wa tovuti tuli kwenye Azure Storage
- Usanidi wa kikoa maalum
- Muunganisho wa CDN kwa utendaji wa kimataifa
- Bomba la uwekaji wa kiotomatiki

**Matokeo Yanayotarajiwa**:
- Tovuti inayofanya kazi na iliyowekwa kwenye Azure
- Kiolezo maalum cha azd kwa uwekaji wa tovuti za kwingineko
- Nyaraka za mchakato wa uwekaji
- Uchambuzi wa gharama na mapendekezo ya uboreshaji

### Mradi wa 2: Programu ya Kusimamia Kazi
**Ugumu**: Wastani  
**Muda**: Wiki 2–3

Unda programu ya kusimamia kazi yenye sehemu za mbele na nyuma ikiwa na:
- Sehemu ya mbele ya React iliyowekwa kwenye App Service
- Sehemu ya nyuma ya API ya Node.js yenye uthibitishaji
- Hifadhidata ya PostgreSQL yenye hati za uhamishaji
- Ufuatiliaji wa Application Insights

**Matokeo Yanayotarajiwa**:
- Programu kamili yenye uthibitishaji wa mtumiaji
- Muundo wa hifadhidata na hati za uhamishaji
- Dashibodi za ufuatiliaji na kanuni za arifa
- Usanidi wa uwekaji katika mazingira mengi

### Mradi wa 3: Jukwaa la Biashara ya Kielektroniki la Microservices
**Ugumu**: Juu  
**Muda**: Wiki 4–6

Sanifu na utekeleze jukwaa la biashara ya kielektroniki linalotumia microservices:
- Huduma nyingi za API (orodha, maagizo, malipo, watumiaji)
- Muunganisho wa foleni ya ujumbe na Service Bus
- Akiba ya Redis kwa uboreshaji wa utendaji
- Uwekaji kumbukumbu na ufuatiliaji wa kina

**Mfano wa Marejeleo**: Tazama [Usanifu wa Microservices](../../../examples/container-app/microservices) kwa sampuli ya kujifunzia ya huduma mbili na mwongozo wa uwekaji. Foleni, uhifadhi wa data, uthibitishaji, uchakataji wa malipo na uimarishaji wa uzalishaji ni kazi tofauti za mradi.

**Matokeo Yanayotarajiwa**:
- Usanifu kamili wa microservices
- Mifumo ya mawasiliano kati ya huduma
- Upimaji na uboreshaji wa utendaji
- Utekelezaji wa usalama ulio tayari kwa uzalishaji

## Tathmini na Uthibitishaji

### Ukaguzi wa Maarifa

Kamilisha tathmini hizi baada ya kila moduli:

**Tathmini ya Moduli ya 1**: Dhana za msingi na usakinishaji
- Maswali ya kuchagua jibu kuhusu dhana kuu
- Kazi za vitendo za usakinishaji na usanidi
- Zoezi rahisi la uwekaji

**Tathmini ya Moduli ya 2**: Usanidi na mazingira
- Matukio ya usimamizi wa mazingira
- Mazoezi ya utatuzi wa matatizo ya usanidi
- Utekelezaji wa usanidi wa usalama

**Tathmini ya Moduli ya 3**: Uwekaji na utoaji wa rasilimali
- Changamoto za usanifu wa miundombinu
- Matukio ya uwekaji wa huduma nyingi
- Mazoezi ya uboreshaji wa utendaji

**Tathmini ya Moduli ya 4**: Uthibitishaji kabla ya uwekaji
- Masomo ya hali ya upangaji wa uwezo
- Matukio ya uboreshaji wa gharama
- Utekelezaji wa bomba la uthibitishaji

**Tathmini ya Moduli ya 5**: Utatuzi wa matatizo na utatuzi wa hitilafu
- Mazoezi ya kutambua matatizo
- Kazi za utekelezaji wa ufuatiliaji
- Mazoezi ya kuiga kukabiliana na matukio

**Tathmini ya Moduli ya 6**: Mada za kina
- CI/Usanifu wa bomba la CD
- Uundaji wa kiolezo maalum
- Matukio ya usanifu wa biashara

### Mradi wa Mwisho wa Muhtasari

Sanifu na utekeleze suluhisho kamili linaloonyesha umilisi wa dhana zote:

**Mahitaji**:
- Usanifu wa programu wa ngazi nyingi
- Mazingira mengi ya uwekaji
- Ufuatiliaji na arifa za kina
- Utekelezaji wa usalama na uzingatiaji
- Uboreshaji wa gharama na utendaji
- Nyaraka na vitabu vya mwongozo kamili

**Vigezo vya Tathmini**:
- Ubora wa utekelezaji wa kiufundi
- Ukamilifu wa nyaraka
- Kuzingatia usalama na mbinu bora
- Uboreshaji wa utendaji na gharama
- Ufanisi wa utatuzi wa matatizo na ufuatiliaji

## Rasilimali na Marejeleo ya Kujifunzia

### Nyaraka Rasmi
- [Nyaraka za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Nyaraka za Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Kituo cha Usanifu wa Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Rasilimali za Jumuiya
- [Matunzio ya Violezo vya AZD](https://azure.github.io/awesome-azd/)
- [Shirika la GitHub la Azure-Samples](https://github.com/Azure-Samples)
- [Hazina ya GitHub ya Azure Developer CLI](https://github.com/Azure/azure-dev)

### Mazingira ya Mazoezi
- [Akaunti ya Azure Isiyolipishwa](https://azure.microsoft.com/free/)
- [Kiwango Isiyolipishwa cha Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Zana za Ziada
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Kifurushi cha Viendelezi vya Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Mapendekezo ya Ratiba ya Kujifunza

### Kujifunza Muda Kamili (Wiki 8)
- **Wiki ya 1–2**: Moduli za 1–2 (Kuanza, Usanidi)
- **Wiki ya 3–4**: Moduli za 3–4 (Uwekaji, Kabla ya uwekaji)
- **Wiki ya 5–6**: Moduli za 5–6 (Utatuzi wa Matatizo, Mada za Kina)
- **Wiki ya 7–8**: Miradi ya Vitendo na Tathmini ya Mwisho

### Kujifunza Muda wa Sehemu (Wiki 16)
- **Wiki ya 1–4**: Moduli ya 1 (Kuanza)
- **Wiki ya 5–7**: Moduli ya 2 (Usanidi na Mazingira)
- **Wiki ya 8–10**: Moduli ya 3 (Uwekaji na Utoaji wa Rasilimali)
- **Wiki ya 11–12**: Moduli ya 4 (Uthibitishaji Kabla ya Uwekaji)
- **Wiki ya 13–14**: Moduli ya 5 (Utatuzi wa Matatizo na Utatuzi wa Hitilafu)
- **Wiki ya 15–16**: Moduli ya 6 (Mada za Kina na Tathmini)

---

## Mfumo wa Kufuatilia Maendeleo na Tathmini

### Orodha ya Kukamilisha Sura

Fuatilia maendeleo yako katika kila sura kwa kutumia matokeo haya yanayoweza kupimwa:

#### 📚 Sura ya 1: Misingi na Mwanzo wa Haraka
- [ ] **Usakinishaji Umekamilika**: AZD imesakinishwa na kuthibitishwa kwenye mfumo wako
- [ ] **Uwekaji wa Kwanza**: Kiolezo cha todo-nodejs-mongo kimewekwa kwa mafanikio
- [ ] **Usanidi wa Mazingira**: Umesanidi vigezo vya kwanza vya mazingira
- [ ] **Kuelekeza Rasilimali**: Umechunguza rasilimali zilizowekwa katika Azure Portal
- [ ] **Umilisi wa Amri**: Unaweza kutumia amri za msingi za AZD kwa urahisi

#### 🤖 Sura ya 2: Uendelezaji Unaotanguliza AI  
- [ ] **Uwekaji wa Kiolezo cha AI**: azure-search-openai-demo imewekwa kwa mafanikio
- [ ] **Utekelezaji wa RAG**: Umesanidi uorodheshaji na urejeshaji wa nyaraka
- [ ] **Usanidi wa Miundo**: Umesanidi miundo mingi ya AI kwa madhumuni tofauti
- [ ] **Ufuatiliaji wa AI**: Umetekeleza Application Insights kwa mizigo ya kazi ya AI
- [ ] **Uboreshaji wa Utendaji**: Umeboresha utendaji wa programu ya AI

#### ⚙️ Sura ya 3: Usanidi na Uthibitishaji
- [ ] **Usanidi wa Mazingira Mengi**: Umesanidi mazingira ya dev, staging na prod
- [ ] **Utekelezaji wa Usalama**: Umesanidi uthibitishaji wa utambulisho unaosimamiwa
- [ ] **Usimamizi wa Siri**: Umeunganisha Azure Key Vault kwa data nyeti
- [ ] **Usimamizi wa Vigezo**: Umeunda usanidi maalum kwa kila mazingira
- [ ] **Umilisi wa Uthibitishaji**: Umetekeleza mifumo salama ya ufikiaji

#### 🏗️ Sura ya 4: Infrastructure as Code na Uwekaji
- [ ] **Uundaji wa Kiolezo Maalum**: Umeunda kiolezo cha programu yenye huduma nyingi
- [ ] **Umilisi wa Bicep**: Umeunda vipengele vya miundombinu vya moduli vinavyoweza kutumika tena
- [ ] **Uotomatishaji wa Uwekaji**: Umetekeleza hooks za kabla ya/na baada ya uwekaji
- [ ] **Usanifu wa Mfumo**: Umeweka usanifu changamano wa microservices
- [ ] **Uboreshaji wa Violezo**: Umeboresha violezo kwa utendaji na gharama

#### 🎯 Sura ya 5: Suluhisho za AI za Wakala Wengi
- [ ] **Mapitio ya Usanifu wa Rejareja**: Umetambua vipengele vya programu vilivyokosekana na kupanga utekelezaji na uthibitishaji wake
- [ ] **Urekebishaji wa Wakala**: Umebadilisha tabia za wakala wa Customer na Inventory
- [ ] **Upanuzi wa Usanifu**: Umetekeleza usawazishaji wa mzigo na upanuzi wa kiotomatiki
- [ ] **Ufuatiliaji wa Uzalishaji**: Umesanidi ufuatiliaji na arifa za kina
- [ ] **Urekebishaji wa Utendaji**: Umeboresha utendaji wa mfumo wa mawakala wengi

#### 🔍 Sura ya 6: Uthibitishaji na Upangaji Kabla ya Uwekaji
- [ ] **Uchambuzi wa Uwezo**: Mahitaji ya rasilimali za programu yalichanganuliwa
- [ ] **Uboreshaji wa SKU**: Viwango vya huduma vya gharama nafuu vilichaguliwa
- [ ] **Uendeshaji Otomatiki wa Uthibitishaji**: Hati za ukaguzi kabla ya usambazaji zilitekelezwa
- [ ] **Upangaji wa Gharama**: Makadirio ya gharama na bajeti za usambazaji ziliandaliwa
- [ ] **Tathmini ya Hatari**: Hatari za usambazaji zilitambuliwa na kupunguzwa

#### 🚨 Sura ya 7: Utatuzi wa Matatizo na Urekebishaji wa Hitilafu
- [ ] **Ujuzi wa Utambuzi**: Usambazaji uliovunjwa kimakusudi ulirekebishwa kwa mafanikio
- [ ] **Uchambuzi wa Kumbukumbu**: Azure Monitor na Application Insights zilitumika kwa ufanisi
- [ ] **Urekebishaji wa Utendaji**: Programu zilizokuwa zikifanya kazi polepole ziliboreshwa
- [ ] **Taratibu za Urejeshaji**: Hifadhi rudufu na urejeshaji wa maafa vilitekelezwa
- [ ] **Usanidi wa Ufuatiliaji**: Ufuatiliaji na arifa za mapema ziliundwa

#### 🏢 Sura ya 8: Miundo ya Uzalishaji na Biashara
- [ ] **Usalama wa Biashara**: Miundo kamili ya usalama ilitekelezwa
- [ ] **Mfumo wa Utawala**: Azure Policy na usimamizi wa rasilimali vilisanidiwa
- [ ] **Ufuatiliaji wa Kina**: Dashibodi na arifa za kiotomatiki ziliundwa
- [ ] **CI/Muunganisho wa CD**: Mabomba ya usambazaji wa kiotomatiki yaliundwa
- [ ] **Utekelezaji wa Uzingatiaji**: Mahitaji ya uzingatiaji wa biashara yalitimizwa

### Ratiba ya Kujifunza na Hatua Muhimu

#### Wiki ya 1–2: Kujenga Misingi
- **Hatua muhimu**: Sambaza programu ya kwanza ya AI ukitumia AZD
- **Uthibitishaji**: Programu inayofanya kazi inayofikika kupitia URL ya umma
- **Ujuzi**: Mtiririko wa msingi wa AZD na ujumuishaji wa huduma za AI

#### Wiki ya 3–4: Umahiri wa Usanidi
- **Hatua muhimu**: Usambazaji katika mazingira mengi kwa kutumia uthibitishaji salama
- **Uthibitishaji**: Programu ileile iliyosambazwa kwenye dev/staging/prod
- **Ujuzi**: Usimamizi wa mazingira na utekelezaji wa usalama

#### Wiki ya 5–6: Utaalamu wa Miundombinu
- **Hatua muhimu**: Kiolezo maalum cha programu changamano yenye huduma nyingi
- **Uthibitishaji**: Kiolezo kinachoweza kutumiwa tena kilisambazwa na mshiriki mwingine wa timu
- **Ujuzi**: Umahiri wa Bicep na uendeshaji otomatiki wa miundombinu

#### Wiki ya 7–8: Utekelezaji wa Kina wa AI
- **Hatua muhimu**: Suluhisho la AI la mawakala wengi lililo tayari kwa uzalishaji
- **Uthibitishaji**: Mfumo unaoshughulikia mzigo wa matumizi halisi pamoja na ufuatiliaji
- **Ujuzi**: Uratibu wa mawakala wengi na uboreshaji wa utendaji

#### Wiki ya 9–10: Maandalizi ya Uzalishaji
- **Hatua muhimu**: Usambazaji wa kiwango cha biashara wenye uzingatiaji kamili
- **Uthibitishaji**: Umepita ukaguzi wa usalama na ukaguzi wa uboreshaji wa gharama
- **Ujuzi**: Utawala, ufuatiliaji na CI/Muunganisho wa CD

### Tathmini na Uthibitishaji wa Umahiri

#### Mbinu za Kuthibitisha Maarifa
1. **Usambazaji wa Vitendo**: Programu zinazofanya kazi kwa kila sura
2. **Mapitio ya Msimbo**: Tathmini ya ubora wa violezo na usanidi
3. **Utatuzi wa Matatizo**: Matukio na suluhisho za utatuzi wa matatizo
4. **Kufundisha Wenzako**: Eleza dhana kwa wanafunzi wengine
5. **Mchango kwa Jumuiya**: Shiriki violezo au maboresho

#### Matokeo ya Maendeleo ya Kitaalamu
- **Miradi ya Kwingineko**: Usambazaji wa kujifunzia na mazoezi ya usanifu; utayari wa uzalishaji unahitaji utekelezaji na mapitio tofauti
- **Ujuzi wa Kiufundi**: Utaalamu wa AZD na usambazaji wa AI unaofuata viwango vya sekta
- **Uwezo wa Kutatua Matatizo**: Utatuzi na uboreshaji huru wa matatizo
- **Kutambuliwa na Jumuiya**: Ushiriki hai katika jumuiya ya wasanidi programu wa Azure
- **Maendeleo ya Kazi**: Ujuzi unaotumika moja kwa moja katika majukumu ya wingu na AI

#### Vipimo vya Mafanikio
- **Kiwango cha Mafanikio ya Usambazaji**: >95% ya usambazaji uliofanikiwa
- **Muda wa Utatuzi wa Matatizo**: <Dakika 30 kwa matatizo ya kawaida
- **Uboreshaji wa Utendaji**: Maboresho yanayoweza kuonyeshwa katika gharama na utendaji
- **Ukaguzi wa Usalama**: Andika vidhibiti na mapengo yaliyosalia ikilinganishwa na mahitaji ya shirika lako; kukamilisha kozi hakuthibitishi uzingatiaji
- **Uhamishaji wa Maarifa**: Uwezo wa kuwashauri wasanidi programu wengine

### Kuendelea Kujifunza na Kushiriki na Jumuiya

#### Endelea Kufuatilia Mabadiliko
- **Masasisho ya Azure**: Fuatilia maelezo ya matoleo ya Azure Developer CLI
- **Matukio ya Jumuiya**: Shiriki katika matukio ya wasanidi programu wa Azure na AI
- **Nyaraka**: Changia nyaraka na mifano kwa jumuiya
- **Mzunguko wa Maoni**: Toa maoni kuhusu maudhui ya kozi na huduma za Azure

#### Maendeleo ya Kazi
- **Mtandao wa Kitaalamu**: Wasiliana na wataalamu wa Azure na AI
- **Fursa za Kuzungumza**: Wasilisha yale uliyojifunza kwenye mikutano au vikao vya jumuiya
- **Mchango kwa Programu Huria**: Changia violezo na zana za AZD
- **Ushauri**: Waongoze wasanidi programu wengine katika safari yao ya kujifunza AZD

---

**Urambazaji wa Sura:**
- **📚 Mwanzo wa Kozi**: [AZD kwa Wanaoanza](../README.md)
- **📖 Anza Kujifunza**: [Sura ya 1: Misingi na Mwanzo wa Haraka](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Ufuatiliaji wa Maendeleo**: Fuatilia maendeleo yako katika mfumo kamili wa kujifunza wa sura 8
- **🤝 Jumuiya**: [Azure Discord](https://discord.gg/microsoft-azure) kwa usaidizi na majadiliano

**Ufuatiliaji wa Maendeleo ya Masomo**: Tumia mwongozo huu uliopangwa vizuri ili kupata umahiri wa Azure Developer CLI kupitia mafunzo ya hatua kwa hatua na ya vitendo, yenye matokeo yanayopimika na manufaa ya maendeleo ya kitaalamu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->