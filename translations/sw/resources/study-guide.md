# Mwongozo wa Kujifunza - Malengo Kamili ya Kujifunza

**Urambazaji wa Njia ya Kujifunza**
- **📚 Ukurasa wa Mwanzo wa Kozi**: [AZD kwa Wanaoanza](../README.md)
- **📖 Anza Kujifunza**: [Sura ya 1: Misingi na Mwanzo wa Haraka](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Ufuatiliaji wa Maendeleo**: [Kukamilisha Kozi](../README.md#-course-completion--certification)

## Utangulizi

Mwongozo huu wa kina wa kujifunza unatoa malengo yaliyopangwa ya kujifunza, dhana muhimu, mazoezi ya vitendo na nyenzo za tathmini ili kukusaidia kuifahamu Azure Developer CLI kikamilifu (azd). Tumia mwongozo huu kufuatilia maendeleo yako na kuhakikisha kuwa umepitia mada zote muhimu.

## Malengo ya Kujifunza

Ukikamilisha mwongozo huu wa kujifunza, utaweza:
- Kumudu dhana zote za msingi na za kina za Azure Developer CLI
- Kukuza ujuzi wa vitendo wa kupeleka na kusimamia programu za Azure
- Kujenga ujasiri wa kutatua matatizo na kuboresha upelekaji
- Kuelewa mbinu za upelekaji zilizo tayari kwa matumizi ya uzalishaji na mambo ya usalama

## Matokeo ya Kujifunza

Baada ya kukamilisha sehemu zote za mwongozo huu wa kujifunza, utaweza:
- Kubuni, kupeleka na kusimamia usanifu kamili wa programu kwa kutumia azd
- Kutumia mikakati ya kina ya ufuatiliaji, usalama na uboreshaji wa gharama
- Kutatua kwa kujitegemea matatizo changamano ya upelekaji
- Kuunda violezo maalum na kuchangia katika jumuiya ya azd

## Muundo wa Kujifunza wa Sura 8

### Sura ya 1: Misingi na Mwanzo wa Haraka (Wiki ya 1)
**Muda**: Dakika 30-45 | **Utata**: ⭐

#### Malengo ya Kujifunza
- Kuelewa dhana kuu na istilahi za Azure Developer CLI
- Kusakinisha na kusanidi AZD kwa mafanikio kwenye jukwaa lako la usanidi
- Kupeleka programu yako ya kwanza kwa kutumia kiolezo kilichopo
- Kutumia kiolesura cha mstari wa amri cha AZD kwa ufanisi

#### Dhana Muhimu za Kumudu
- Muundo na vipengele vya mradi wa AZD (azure.yaml, infra/, src/)
- Mitiririko ya kazi ya upelekaji inayotegemea violezo
- Misingi ya usanidi wa mazingira
- Usimamizi wa vikundi vya rasilimali na usajili

#### Mazoezi ya Vitendo
1. **Uthibitishaji wa Usakinishaji**: Sakinisha AZD na uthibitishe kwa kutumia `azd version`
2. **Upelekaji wa Kwanza**: Peleka kiolezo cha todo-nodejs-mongo kwa mafanikio
3. **Usanidi wa Mazingira**: Sanidi vigeu vya kwanza vya mazingira
4. **Ugunduzi wa Rasilimali**: Vinjari rasilimali zilizowekwa kwenye Azure Portal

#### Maswali ya Tathmini
- Vipengele vikuu vya mradi wa AZD ni vipi?
- Unaanzishaje mradi mpya kutoka kwenye kiolezo?
- Kuna tofauti gani kati ya `azd up` na `azd deploy`?
- Unasimamiaje mazingira mengi kwa kutumia AZD?

---

### Sura ya 2: Uendelezaji Unaotanguliza AI (Wiki ya 2)
**Muda**: Saa 4-5, ikijumuisha warsha | **Utata**: ⭐⭐

#### Malengo ya Kujifunza
- Kuunganisha huduma za Microsoft Foundry na mitiririko ya kazi ya AZD
- Tumia kifurushi cha GA `microsoft.foundry` pamoja na AZD 1.37.0+ kwa ajili ya uendelezaji wa mawakala wanaopangishwa
- Kupeleka na kusanidi programu zinazotumia AI
- Kuelewa RAG (Uzalishaji Ulioimarishwa kwa Urejeshaji) miundo ya utekelezaji
- Kusimamia upelekaji na upanuzi wa modeli za AI

#### Dhana Muhimu za Kumudu
- Ujumuishaji wa huduma ya Microsoft Foundry Models na usimamizi wa API
- Usanidi wa AI Search na uorodheshaji wa vekta
- Mikakati ya upelekaji wa modeli na mipango ya uwezo
- Ufuatiliaji wa programu za AI na uboreshaji wa utendaji
- Local Agent Inspector dhidi ya ufuatiliaji wa wingu, upelekaji wa msimbo chanzo na vipengee vya tathmini katika udhibiti wa matoleo

#### Mazoezi ya Vitendo
1. **Upelekaji wa Mazungumzo ya AI**: Peleka kiolezo cha azure-search-openai-demo
2. **Utekelezaji wa RAG**: Sanidi uorodheshaji na urejeshaji wa hati
3. **Usanidi wa Modeli**: Sanidi modeli nyingi za AI zenye madhumuni tofauti
4. **Ufuatiliaji wa AI**: Tekeleza Application Insights kwa mizigo ya kazi ya AI
5. **Wakala Anayepangishwa wa GA**: Fuata [mwongozo wa hatua kwa hatua wa wakala anayepangishwa](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); linganisha majibu ya ndani na ya wingu, kagua matokeo ya tathmini na uthibitishe nani anawajibika kwa usafishaji

#### Maswali ya Tathmini
- Unasanidije huduma za Microsoft Foundry Models katika kiolezo cha AZD?
- Vipengele vikuu vya usanifu wa RAG ni vipi?
- Unasimamiaje uwezo na upanuzi wa modeli za AI?
- Vipimo vipi vya ufuatiliaji ni muhimu kwa programu za AI?
- Ni viendelezi vipi vilivyojumuishwa katika `microsoft.foundry`, na kwa nini tathmini husakinishwa kando?
- Kwa nini majaribio ya wakala wa ndani bado husababisha gharama za modeli za Azure?
- Ni nini ambacho `azd down` huacha nyuma unapotumia tena mradi uliopo wa Foundry?

---

### Sura ya 3: Usanidi na Uthibitishaji (Wiki ya 3)
**Muda**: Dakika 45-60 | **Utata**: ⭐⭐

#### Malengo ya Kujifunza
- Kumudu mikakati ya usanidi na usimamizi wa mazingira
- Kutumia mifumo salama ya uthibitishaji na utambulisho unaosimamiwa
- Kupanga rasilimali kwa kutumia kanuni zinazofaa za majina
- Kusanidi upelekaji wa mazingira mengi (dev, staging, prod)

#### Dhana Muhimu za Kumudu
- Mpangilio wa mazingira na kipaumbele cha usanidi
- Utambulisho unaosimamiwa na uthibitishaji wa mkuu wa huduma
- Ujumuishaji wa Key Vault kwa usimamizi wa siri
- Usimamizi wa vigezo maalum kwa kila mazingira

#### Mazoezi ya Vitendo
1. **Usanidi wa Mazingira Mengi**: Sanidi mazingira ya dev, staging na prod
2. **Usanidi wa Usalama**: Tekeleza uthibitishaji kwa kutumia utambulisho unaosimamiwa
3. **Usimamizi wa Siri**: Unganisha Azure Key Vault kwa data nyeti
4. **Usimamizi wa Vigezo**: Unda usanidi maalum kwa kila mazingira

#### Maswali ya Tathmini
- Unasanidije mazingira tofauti kwa kutumia AZD?
- Faida za kutumia utambulisho unaosimamiwa badala ya wakuu wa huduma ni zipi?
- Unasimamiaje siri za programu kwa usalama?
- Mpangilio wa usanidi katika AZD ukoje?

---

### Sura ya 4: Miundombinu kama Msimbo na Upelekaji (Wiki ya 4-5)
**Muda**: Saa 1-1.5 | **Utata**: ⭐⭐⭐

#### Malengo ya Kujifunza
- Kuunda na kubinafsisha violezo vya miundombinu vya Bicep
- Kutumia mifumo na mitiririko ya kazi ya upelekaji wa kina
- Kuelewa mikakati ya utoaji wa rasilimali
- Kubuni usanifu unaoweza kupanuka wa huduma nyingi

- Kupeleka programu zilizowekwa kwenye kontena kwa kutumia Azure Container Apps na AZD


#### Dhana Muhimu za Kumudu
- Muundo na mbinu bora za violezo vya Bicep
- Mategemeo ya rasilimali na mpangilio wa upelekaji
- Faili za vigezo na muundo wa moduli za violezo
- Hooks maalum na uotomatishaji wa upelekaji
- Miundo ya upelekaji wa programu za kontena (mwanzo wa haraka, uzalishaji, huduma ndogo)

#### Mazoezi ya Vitendo
1. **Uundaji wa Kiolezo Maalum**: Jenga kiolezo cha programu za huduma nyingi
2. **Umahiri wa Bicep**: Unda vipengele vya miundombinu vya moduli vinavyoweza kutumika tena
3. **Uotomatishaji wa Upelekaji**: Tekeleza hooks za kabla ya/na baada ya upelekaji
4. **Muundo wa Usanifu**: Peleka usanifu changamano wa huduma ndogo
5. **Upelekaji wa Programu za Kontena**: Peleka [Simple Flask API](../../../examples/container-app/simple-flask-api) na [Microservices Architecture](../../../examples/container-app/microservices) mifano kwa kutumia AZD

#### Maswali ya Tathmini
- Unaundaje violezo maalum vya Bicep kwa ajili ya AZD?
- Mbinu bora za kupanga msimbo wa miundombinu ni zipi?
- Unashughulikiaje mategemeo ya rasilimali katika violezo?
- Ni miundo gani ya upelekaji inayowezesha masasisho bila kukatiza huduma?

---

### Sura ya 5: Suluhisho za AI za Mawakala Wengi (Wiki ya 6-7)
**Muda**: Saa 2-3 | **Utata**: ⭐⭐⭐⭐

#### Malengo ya Kujifunza
- Kubuni na kutekeleza usanifu wa AI wa mawakala wengi
- Kuratibu ushirikiano na mawasiliano ya mawakala
- Kupeleka suluhisho za AI zilizo tayari kwa uzalishaji pamoja na ufuatiliaji
- Kuelewa utaalamu wa mawakala na miundo ya mtiririko wa kazi
- Kuunganisha huduma ndogo zilizowekwa kwenye kontena kama sehemu ya suluhisho za mawakala wengi

#### Dhana Muhimu za Kumudu
- Miundo ya usanifu wa mawakala wengi na kanuni za usanifu
- Itifaki za mawasiliano ya mawakala na mtiririko wa data
- Mikakati ya kusawazisha mzigo na kupanua mawakala wa AI
- Ufuatiliaji wa mifumo ya mawakala wengi katika mazingira ya uzalishaji
- Mawasiliano kati ya huduma katika mazingira ya kontena

#### Mazoezi ya Vitendo
1. **Mapitio ya Usanifu wa Rejareja**: Changanua mwongozo wa usanifu wa rejareja na utambue vipengele vya programu vinavyopaswa kutekelezwa kabla ya upelekaji
2. **Ubinafsishaji wa Mawakala**: Rekebisha tabia za mawakala wa Customer na Inventory
3. **Upanuzi wa Usanifu**: Tekeleza usawazishaji wa mzigo na upanuzi wa kiotomatiki
4. **Ufuatiliaji wa Uzalishaji**: Sanidi ufuatiliaji na arifa za kina
5. **Ujumuishaji wa Huduma Ndogo**: Panua mfano wa [Microservices Architecture](../../../examples/container-app/microservices) ili kusaidia mitiririko ya kazi inayotegemea mawakala

#### Maswali ya Tathmini
- Unabunije mifumo bora ya mawasiliano ya mawakala wengi?
- Mambo muhimu ya kuzingatia unapopanua mizigo ya kazi ya mawakala wa AI ni yapi?
- Unaufuatiliaje na kuutatua hitilafu katika mifumo ya AI ya mawakala wengi?
- Ni miundo gani ya uzalishaji inayohakikisha kutegemewa kwa mawakala wa AI?

---

### Sura ya 6: Uthibitishaji na Upangaji wa Kabla ya Upelekaji (Wiki ya 8)
**Muda**: Saa 1 | **Utata**: ⭐⭐

#### Malengo ya Kujifunza
- Kufanya mipango ya kina ya uwezo na uthibitishaji wa rasilimali
- Kuchagua Azure SKU bora kwa ajili ya ufanisi wa gharama
- Kutumia ukaguzi na uthibitishaji wa kiotomatiki kabla ya kuanza
- Kupanga upelekaji kwa mikakati ya uboreshaji wa gharama

#### Dhana Muhimu za Kumudu
- Vikomo vya mgao wa rasilimali za Azure na vizuizi vya uwezo
- Vigezo vya kuchagua SKU na uboreshaji wa gharama
- Hati za uthibitishaji na majaribio ya kiotomatiki
- Upangaji wa upelekaji na tathmini ya hatari

#### Mazoezi ya Vitendo
1. **Uchambuzi wa Uwezo**: Changanua mahitaji ya rasilimali kwa programu zako
2. **Uboreshaji wa SKU**: Linganisha na uchague viwango vya huduma vyenye gharama nafuu
3. **Uotomatishaji wa Uthibitishaji**: Tekeleza hati za ukaguzi wa kabla ya upelekaji
4. **Upangaji wa Gharama**: Tengeneza makadirio ya gharama na bajeti za upelekaji

#### Maswali ya Tathmini
- Unathibitishaje uwezo wa Azure kabla ya upelekaji?
- Ni mambo gani yanayoathiri maamuzi ya kuchagua SKU?
- Unaotomatishaje uthibitishaji wa kabla ya upelekaji?
- Ni mikakati gani inayosaidia kupunguza gharama za upelekaji?

---

### Sura ya 7: Utatuzi wa Matatizo na Urekebishaji wa Hitilafu (Wiki ya 9)
**Muda**: Saa 1-1.5 | **Utata**: ⭐⭐

#### Malengo ya Kujifunza
- Kuunda mbinu za kimfumo za kurekebisha hitilafu za upelekaji wa AZD
- Kutatua matatizo ya kawaida ya upelekaji na usanidi
- Kurekebisha matatizo mahususi ya AI na matatizo ya utendaji
- Kutumia ufuatiliaji na arifa ili kutambua matatizo mapema

#### Dhana Muhimu za Kumudu
- Mbinu za uchunguzi na mikakati ya kuweka kumbukumbu
- Miundo ya kawaida ya hitilafu na suluhisho zake
- Ufuatiliaji na uboreshaji wa utendaji
- Taratibu za kushughulikia matukio na kurejesha huduma

#### Mazoezi ya Vitendo
1. **Ujuzi wa Uchunguzi**: Fanya mazoezi kwa kutumia upelekaji wenye hitilafu zilizowekwa kimakusudi
2. **Uchambuzi wa Kumbukumbu**: Tumia Azure Monitor na Application Insights kwa ufanisi
3. **Urekebishaji wa Utendaji**: Boresha programu zinazofanya kazi polepole
4. **Taratibu za Urejeshaji**: Tekeleza taratibu za kuhifadhi nakala na kurejesha baada ya janga

#### Maswali ya Tathmini
- Ni hitilafu zipi za upelekaji wa AZD zinazotokea mara nyingi zaidi?
- Unarekebishaje matatizo ya uthibitishaji na ruhusa?
- Ni mikakati gani ya ufuatiliaji husaidia kuzuia matatizo ya uzalishaji?
- Unaboreshaje utendaji wa programu katika Azure?

---

### Sura ya 8: Miundo ya Uzalishaji na Biashara (Wiki ya 10-11)
**Muda**: Saa 2-3 | **Utata**: ⭐⭐⭐⭐

#### Malengo ya Kujifunza
- Kutumia mikakati ya upelekaji ya kiwango cha biashara
- Kubuni mifumo ya usalama na miundo ya uzingatiaji
- Kuweka misingi ya ufuatiliaji, usimamizi na udhibiti wa gharama
- Kuunda mabomba ya CI/CD yanayounganishwa na AZD na yanayoweza kupanuka
- Kutumia mbinu bora za upelekaji wa programu za kontena katika uzalishaji (usalama, ufuatiliaji, gharama, CI/CD)

#### Dhana Muhimu za Kumudu
- Mahitaji ya usalama na uzingatiaji wa biashara
- Miundo ya usimamizi na utekelezaji wa sera
- Ufuatiliaji wa kina na usimamizi wa gharama
- CI/Ujumuishaji wa CD na mabomba ya upelekaji wa kiotomatiki
- Mikakati ya upelekaji wa blue-green na canary kwa mizigo ya kazi iliyowekwa kwenye kontena

#### Mazoezi ya Vitendo
1. **Usalama wa Biashara**: Tekeleza mifumo ya kina ya usalama
2. **Mfumo wa Usimamizi**: Sanidi Azure Policy na usimamizi wa rasilimali
3. **Ufuatiliaji wa Kina**: Unda dashibodi na arifa za kiotomatiki
4. **CI/Ujumuishaji wa CD**: Jenga mabomba ya upelekaji wa kiotomatiki
5. **Programu za Kontena za Uzalishaji**: Tumia usalama, ufuatiliaji na uboreshaji wa gharama kwenye [Microservices Architecture](../../../examples/container-app/microservices) mfano

#### Maswali ya Tathmini
- Unatekelezaje usalama wa biashara katika upelekaji wa AZD?
- Ni miundo gani ya usimamizi inayohakikisha uzingatiaji na udhibiti wa gharama?
- Unabunije ufuatiliaji unaoweza kupanuka kwa mifumo ya uzalishaji?
- Ni miundo ipi ya CI/CD inayofanya kazi vyema zaidi na mitiririko ya kazi ya AZD?

#### Malengo ya Kujifunza
- Kuelewa misingi na dhana kuu za Azure Developer CLI
- Kusakinisha na kusanidi azd kwa mafanikio kwenye mazingira yako ya usanidi
- Kukamilisha upelekaji wako wa kwanza kwa kutumia kiolezo kilichopo
- Kuchunguza muundo wa mradi wa azd na kuelewa vipengele muhimu

#### Dhana Muhimu za Kumudu
- Violezo, mazingira na huduma
- Muundo wa usanidi wa azure.yaml
- Amri za msingi za azd (init, up, down, deploy)
- Kanuni za Miundombinu kama Msimbo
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

**Zoezi la 1.2: Upelekaji wa Kwanza**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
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
1. Dhana tatu kuu za usanifu wa azd ni zipi?
2. Madhumuni ya faili ya azure.yaml ni nini?
3. Mazingira husaidiaje kusimamia malengo tofauti ya upelekaji?
4. Ni mbinu zipi za uthibitishaji zinaweza kutumiwa na azd?
5. Nini hutokea unapoendesha `azd up` kwa mara ya kwanza?

---

## Ufuatiliaji wa Maendeleo na Mfumo wa Tathmini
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
1. azd hushughulikiaje kipaumbele cha vigeu vya mazingira?
2. Deployment hooks ni nini na unapaswa kuzitumia lini?
3. Unasanidije SKU tofauti kwa mazingira tofauti?
4. Athari za usalama za mbinu tofauti za uthibitishaji ni zipi?
5. Unasimamiaje siri na data nyeti ya usanidi?

### Moduli ya 3: Upelekaji na Utoaji wa Rasilimali (Wiki ya 4)

#### Malengo ya Kujifunza
- Kumudu mitiririko ya kazi ya upelekaji na mbinu bora
- Kuelewa Miundombinu kama Msimbo kwa kutumia violezo vya Bicep
- Kutumia usanifu changamano wa huduma nyingi
- Kuboresha kasi na kutegemewa kwa upelekaji

#### Dhana Muhimu za Kumudu
- Muundo na moduli za violezo vya Bicep
- Mategemeo na mpangilio wa rasilimali
- Mikakati ya upelekaji (blue-green, masasisho ya mfululizo)
- Upelekaji wa maeneo mengi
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

**Zoezi la 3.3: Ujumuishaji wa Hifadhidata**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Maswali ya Kujitathmini
1. Kuna faida gani za kutumia Bicep badala ya violezo vya ARM?
2. Unashughulikiaje uhamishaji wa hifadhidata katika uwekaji wa azd?
3. Kuna mikakati gani ya uwekaji bila muda wa kutopatikana?
4. Unadhibitije utegemezi kati ya huduma?
5. Ni mambo gani ya kuzingatia katika uwekaji wa maeneo mengi?

### Moduli ya 4: Uthibitishaji Kabla ya Uwekaji (Wiki ya 5)

#### Malengo ya Kujifunza
- Tekeleza ukaguzi wa kina kabla ya uwekaji
- Bobea katika kupanga uwezo na kuthibitisha rasilimali
- Elewa uteuzi wa SKU na uboreshaji wa gharama
- Jenga mifumo ya kiotomatiki ya uthibitishaji

#### Dhana Muhimu za Kujifunza
- Viwango vya mgao na vikomo vya rasilimali za Azure
- Vigezo vya kuchagua SKU na athari zake kwa gharama
- Hati na zana za uthibitishaji wa kiotomatiki
- Mbinu za kupanga uwezo
- Upimaji na uboreshaji wa utendaji

#### Mazoezi ya Vitendo

**Zoezi la 4.1: Kupanga Uwezo**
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
1. Ni mambo gani yanayopaswa kuathiri maamuzi ya kuchagua SKU?
2. Unathibitishaje upatikanaji wa rasilimali za Azure kabla ya uwekaji?
3. Ni vipengele gani muhimu vya mfumo wa ukaguzi wa kabla ya uwekaji?
4. Unakadiria na kudhibiti vipi gharama za uwekaji?
5. Ni ufuatiliaji gani muhimu kwa upangaji wa uwezo?

### Moduli ya 5: Kutatua Matatizo na Utatuzi wa Hitilafu (Wiki ya 6)

#### Malengo ya Kujifunza
- Bobea katika mbinu za kimfumo za kutatua matatizo
- Jenga utaalamu wa kutatua hitilafu changamano za uwekaji
- Tekeleza ufuatiliaji na arifa za kina
- Tengeneza taratibu za kukabiliana na matukio na kurejesha huduma

#### Dhana Muhimu za Kujifunza
- Miundo ya kawaida ya hitilafu za uwekaji
- Mbinu za kuchanganua na kuoanisha kumbukumbu za matukio
- Ufuatiliaji na uboreshaji wa utendaji
- Ugunduzi na mwitikio wa matukio ya usalama
- Urejeshaji baada ya maafa na mwendelezo wa biashara

#### Mazoezi ya Vitendo

**Zoezi la 5.1: Matukio ya Kutatua Matatizo**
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

**Zoezi la 5.3: Mwitikio wa Matukio**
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
2. Unaoanisha vipi kumbukumbu za matukio katika huduma na rasilimali nyingi?
3. Ni vipimo gani vya ufuatiliaji vilivyo muhimu zaidi ili kugundua matatizo mapema?
4. Unatekelezaje taratibu madhubuti za urejeshaji baada ya maafa?
5. Ni vipengele gani muhimu vya mpango wa mwitikio wa matukio?

### Moduli ya 6: Mada za Juu na Mbinu Bora (Wiki ya 7–8)

#### Malengo ya Kujifunza
- Tekeleza miundo ya uwekaji ya kiwango cha biashara
- CI/Ujumuishaji wa CD na uotomatiki
- Tengeneza violezo maalum na uchangie kwa jumuiya
- Elewa mahitaji ya juu ya usalama na uzingatiaji

#### Dhana Muhimu za Kujifunza
- CI/Miundo ya ujumuishaji wa mifumo ya CD
- Utengenezaji na usambazaji wa violezo maalum
- Utawala na uzingatiaji wa biashara
- Mipangilio ya juu ya mitandao na usalama
- Uboreshaji wa utendaji na usimamizi wa gharama

#### Mazoezi ya Vitendo

**Zoezi la 6.1: CI/Ujumuishaji wa CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Zoezi la 6.2: Utengenezaji wa Kiolezo Maalum**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Zoezi la 6.3: Utekelezaji wa Biashara**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Maswali ya Kujitathmini
1. Unaunganishaje azd katika taratibu zilizopo za CI/na CD?
2. Ni mambo gani muhimu ya kuzingatia unapotengeneza violezo maalum?
3. Unatekelezaje utawala na uzingatiaji katika uwekaji wa azd?
4. Ni mbinu gani bora za uwekaji wa kiwango cha biashara?
5. Unachangiaje kwa ufanisi katika jumuiya ya azd?

## Miradi ya Vitendo

### Mradi wa 1: Tovuti ya Wasifu Binafsi
**Ugumu**: Mwanzo  
**Muda**: Wiki 1–2

Tengeneza na uweke tovuti ya wasifu binafsi ukitumia:
- Ukaribishaji wa tovuti tuli kwenye Azure Storage
- Usanidi wa kikoa maalum
- Ujumuishaji wa CDN kwa utendaji wa kimataifa
- Mfumo wa uwekaji wa kiotomatiki

**Matokeo Yanayotarajiwa**:
- Tovuti inayofanya kazi na kuwekwa kwenye Azure
- Kiolezo maalum cha azd kwa uwekaji wa tovuti za wasifu
- Nyaraka za mchakato wa uwekaji
- Uchambuzi wa gharama na mapendekezo ya uboreshaji

### Mradi wa 2: Programu ya Usimamizi wa Kazi
**Ugumu**: Wastani  
**Muda**: Wiki 2–3

Tengeneza programu kamili ya usimamizi wa kazi yenye:
- Kiolesura cha React kilichowekwa kwenye App Service
- Sehemu ya nyuma ya API ya Node.js yenye uthibitishaji
- Hifadhidata ya PostgreSQL yenye hati za uhamishaji
- Ufuatiliaji wa Application Insights

**Matokeo Yanayotarajiwa**:
- Programu kamili yenye uthibitishaji wa watumiaji
- Muundo wa hifadhidata na hati za uhamishaji
- Dashibodi za ufuatiliaji na kanuni za arifa
- Usanidi wa uwekaji wa mazingira mengi

### Mradi wa 3: Jukwaa la Biashara ya Mtandaoni la Microservices
**Ugumu**: Juu  
**Muda**: Wiki 4–6

Buni na utekeleze jukwaa la biashara ya mtandaoni linalotumia microservices:
- Huduma nyingi za API (orodha ya bidhaa, maagizo, malipo, watumiaji)
- Ujumuishaji wa foleni ya ujumbe na Service Bus
- Akiba ya Redis kwa uboreshaji wa utendaji
- Uwekaji kumbukumbu na ufuatiliaji wa kina

**Mfano wa Rejea**: Tazama [Usanifu wa Microservices](../../../examples/container-app/microservices) kwa mfano wa mafunzo wa huduma mbili na mwongozo wa uwekaji. Foleni, uhifadhi wa data, uthibitishaji, uchakataji wa malipo na uimarishaji wa mfumo kwa matumizi ya uzalishaji ni kazi tofauti za mradi.

**Matokeo Yanayotarajiwa**:
- Usanifu kamili wa microservices
- Miundo ya mawasiliano kati ya huduma
- Upimaji na uboreshaji wa utendaji
- Utekelezaji wa usalama ulio tayari kwa uzalishaji

## Tathmini na Uthibitishaji

### Vipimo vya Maarifa

Kamilisha tathmini hizi baada ya kila moduli:

**Tathmini ya Moduli ya 1**: Dhana za msingi na usakinishaji
- Maswali ya kuchagua jibu sahihi kuhusu dhana za msingi
- Kazi za vitendo za usakinishaji na usanidi
- Zoezi rahisi la uwekaji

**Tathmini ya Moduli ya 2**: Usanidi na mazingira
- Matukio ya usimamizi wa mazingira
- Mazoezi ya kutatua matatizo ya usanidi
- Utekelezaji wa usanidi wa usalama

**Tathmini ya Moduli ya 3**: Uwekaji na utoaji wa rasilimali
- Changamoto za usanifu wa miundombinu
- Matukio ya uwekaji wa huduma nyingi
- Mazoezi ya uboreshaji wa utendaji

**Tathmini ya Moduli ya 4**: Uthibitishaji kabla ya uwekaji
- Uchunguzi kifani wa upangaji wa uwezo
- Matukio ya uboreshaji wa gharama
- Utekelezaji wa mfumo wa uthibitishaji

**Tathmini ya Moduli ya 5**: Kutatua matatizo na utatuzi wa hitilafu
- Mazoezi ya kutambua tatizo
- Kazi za utekelezaji wa ufuatiliaji
- Mazoezi ya kuiga mwitikio wa matukio

**Tathmini ya Moduli ya 6**: Mada za juu
- CI/Ubunifu wa mfumo wa CD
- Utengenezaji wa violezo maalum
- Matukio ya usanifu wa biashara

### Mradi wa Mwisho wa Vitendo

Buni na utekeleze suluhisho kamili linaloonyesha umahiri wa dhana zote:

**Mahitaji**:
- Usanifu wa programu wa tabaka nyingi
- Mazingira mengi ya uwekaji
- Ufuatiliaji na arifa za kina
- Utekelezaji wa usalama na uzingatiaji
- Uboreshaji wa gharama na utendaji
- Nyaraka kamili na miongozo ya uendeshaji

**Vigezo vya Tathmini**:
- Ubora wa utekelezaji wa kiufundi
- Ukamilifu wa nyaraka
- Kuzingatia usalama na mbinu bora
- Uboreshaji wa utendaji na gharama
- Ufanisi wa utatuzi wa matatizo na ufuatiliaji

## Nyenzo za Masomo na Marejeo

### Nyaraka Rasmi
- [Nyaraka za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Nyaraka za Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Kituo cha Usanifu wa Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Nyenzo za Jumuiya
- [Matunzio ya Violezo vya AZD](https://azure.github.io/awesome-azd/)
- [Shirika la Azure-Samples kwenye GitHub](https://github.com/Azure-Samples)
- [Hifadhi ya Azure Developer CLI kwenye GitHub](https://github.com/Azure/azure-dev)

### Mazingira ya Mazoezi
- [Akaunti ya Azure ya Bila Malipo](https://azure.microsoft.com/free/)
- [Kiwango cha Bila Malipo cha Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Zana za Ziada
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Kifurushi cha Viendelezi vya Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Mapendekezo ya Ratiba ya Masomo

### Masomo ya Muda Wote (Wiki 8)
- **Wiki 1–2**: Moduli 1–2 (Mwanzo, Usanidi)
- **Wiki 3–4**: Moduli 3–4 (Uwekaji, Uthibitishaji kabla ya uwekaji)
- **Wiki 5–6**: Moduli 5–6 (Utatuzi wa matatizo, Mada za Juu)
- **Wiki 7–8**: Miradi ya Vitendo na Tathmini ya Mwisho

### Masomo ya Muda wa Sehemu (Wiki 16)
- **Wiki 1–4**: Moduli ya 1 (Mwanzo)
- **Wiki 5–7**: Moduli ya 2 (Usanidi na Mazingira)
- **Wiki 8–10**: Moduli ya 3 (Uwekaji na Utoaji wa Rasilimali)
- **Wiki 11–12**: Moduli ya 4 (Uthibitishaji Kabla ya Uwekaji)
- **Wiki 13–14**: Moduli ya 5 (Kutatua Matatizo na Utatuzi wa Hitilafu)
- **Wiki 15–16**: Moduli ya 6 (Mada za Juu na Tathmini)

---

## Ufuatiliaji wa Maendeleo na Mfumo wa Tathmini

### Orodha Hakiki ya Kukamilisha Sura

Fuatilia maendeleo yako katika kila sura kwa matokeo haya yanayoweza kupimwa:

#### 📚 Sura ya 1: Misingi na Mwanzo wa Haraka
- [ ] **Usakinishaji Umekamilika**: AZD imesakinishwa na kuthibitishwa kwenye jukwaa lako
- [ ] **Uwekaji wa Kwanza**: Kiolezo cha todo-nodejs-mongo kimewekwa kwa mafanikio
- [ ] **Usanidi wa Mazingira**: Vigeu vya kwanza vya mazingira vimesanidiwa
- [ ] **Kuchunguza Rasilimali**: Umechunguza rasilimali zilizowekwa kwenye Azure Portal
- [ ] **Umahiri wa Amri**: Uko tayari kutumia amri za msingi za AZD

#### 🤖 Sura ya 2: Utengenezaji Unaotanguliza AI  
- [ ] **Uwekaji wa Kiolezo cha AI**: azure-search-openai-demo imewekwa kwa mafanikio
- [ ] **Utekelezaji wa RAG**: Uwekaji faharasa na urejeshaji wa hati umesanidiwa
- [ ] **Usanidi wa Modeli**: Modeli nyingi za AI zenye madhumuni tofauti zimesanidiwa
- [ ] **Ufuatiliaji wa AI**: Application Insights imetekelezwa kwa mifumo ya AI
- [ ] **Uboreshaji wa Utendaji**: Utendaji wa programu ya AI umeboreshwa

#### ⚙️ Sura ya 3: Usanidi na Uthibitishaji
- [ ] **Usanidi wa Mazingira Mengi**: Mazingira ya dev, staging na prod yamesanidiwa
- [ ] **Utekelezaji wa Usalama**: Uthibitishaji wa utambulisho unaosimamiwa umesanidiwa
- [ ] **Usimamizi wa Siri**: Azure Key Vault imeunganishwa kwa data nyeti
- [ ] **Usimamizi wa Vigezo**: Mipangilio mahususi kwa kila mazingira imeundwa
- [ ] **Umahiri wa Uthibitishaji**: Miundo salama ya ufikiaji imetekelezwa

#### 🏗️ Sura ya 4: Miundombinu kama Msimbo na Uwekaji
- [ ] **Uundaji wa Kiolezo Maalum**: Kiolezo cha programu yenye huduma nyingi kimeundwa
- [ ] **Umahiri wa Bicep**: Vipengele vya miundombinu vya moduli na vinavyoweza kutumika tena vimeundwa
- [ ] **Uotomatiki wa Uwekaji**: Imetekelezwa kabla ya uwekaji/na baada ya uwekaji
- [ ] **Usanifu wa Mfumo**: Usanifu changamano wa microservices umewekwa
- [ ] **Uboreshaji wa Violezo**: Violezo vimeboreshwa kwa utendaji na gharama

#### 🎯 Sura ya 5: Suluhisho za AI za Mawakala Wengi
- [ ] **Mapitio ya Usanifu wa Rejareja**: Vipengele vya programu vilivyokosekana vimetambuliwa na utekelezaji na uthibitishaji wake kupangwa
- [ ] **Ubinafsishaji wa Mawakala**: Tabia za mawakala wa Customer na Inventory zimebadilishwa
- [ ] **Upanuzi wa Usanifu**: Usawazishaji wa mzigo na upanuzi wa kiotomatiki vimetekelezwa
- [ ] **Ufuatiliaji wa Uzalishaji**: Ufuatiliaji na arifa za kina zimesanidiwa
- [ ] **Urekebishaji wa Utendaji**: Utendaji wa mfumo wa mawakala wengi umeboreshwa

#### 🔍 Sura ya 6: Uthibitishaji na Upangaji Kabla ya Uwekaji
- [ ] **Uchambuzi wa Uwezo**: Mahitaji ya rasilimali za programu yamechanganuliwa
- [ ] **Uboreshaji wa SKU**: Viwango vya huduma vya gharama nafuu vimechaguliwa
- [ ] **Uotomatiki wa Uthibitishaji**: Hati za ukaguzi kabla ya uwekaji zimetekelezwa
- [ ] **Upangaji wa Gharama**: Makadirio ya gharama na bajeti za uwekaji zimeandaliwa
- [ ] **Tathmini ya Hatari**: Hatari za uwekaji zimetambuliwa na kupunguzwa

#### 🚨 Sura ya 7: Kutatua Matatizo na Utatuzi wa Hitilafu
- [ ] **Ujuzi wa Uchunguzi**: Uwekaji uliovunjwa kimakusudi umetatuliwa kwa mafanikio
- [ ] **Uchambuzi wa Kumbukumbu za Matukio**: Azure Monitor na Application Insights zimetumika kwa ufanisi
- [ ] **Urekebishaji wa Utendaji**: Programu zilizokuwa zikifanya kazi polepole zimeboreshwa
- [ ] **Taratibu za Urejeshaji**: Hifadhi rudufu na urejeshaji baada ya maafa vimetekelezwa
- [ ] **Usanidi wa Ufuatiliaji**: Ufuatiliaji na arifa za kuzuia matatizo vimeundwa

#### 🏢 Sura ya 8: Miundo ya Uzalishaji na Biashara
- [ ] **Usalama wa Biashara**: Miundo ya kina ya usalama imetekelezwa
- [ ] **Mfumo wa Utawala**: Azure Policy na usimamizi wa rasilimali vimesanidiwa
- [ ] **Ufuatiliaji wa Juu**: Dashibodi na arifa za kiotomatiki zimeundwa
- [ ] **CI/Ujumuishaji wa CD**: Mifumo ya uwekaji wa kiotomatiki imejengwa
- [ ] **Utekelezaji wa Uzingatiaji**: Mahitaji ya uzingatiaji wa biashara yametimizwa

### Ratiba ya Kujifunza na Hatua Muhimu

#### Wiki 1–2: Kujenga Misingi
- **Hatua Muhimu**: Weka programu ya kwanza ya AI ukitumia AZD
- **Uthibitishaji**: Programu inayofanya kazi na kufikiwa kupitia URL ya umma
- **Ujuzi**: Mifumo ya msingi ya AZD na ujumuishaji wa huduma za AI

#### Wiki 3–4: Umahiri wa Usanidi
- **Hatua Muhimu**: Uwekaji wa mazingira mengi wenye uthibitishaji salama
- **Uthibitishaji**: Programu ileile imewekwa kwenye dev/staging/prod
- **Ujuzi**: Usimamizi wa mazingira na utekelezaji wa usalama

#### Wiki 5–6: Utaalamu wa Miundombinu
- **Hatua Muhimu**: Kiolezo maalum cha programu changamano yenye huduma nyingi
- **Uthibitishaji**: Mwanatimu mwingine ameweka kiolezo kinachoweza kutumika tena
- **Ujuzi**: Umahiri wa Bicep na uotomatiki wa miundombinu

#### Wiki 7–8: Utekelezaji wa Juu wa AI
- **Hatua Muhimu**: Suluhisho la AI la mawakala wengi lililo tayari kwa uzalishaji
- **Uthibitishaji**: Mfumo unaoshughulikia mzigo wa matumizi halisi ukiwa na ufuatiliaji
- **Ujuzi**: Uratibu wa mawakala wengi na uboreshaji wa utendaji

#### Wiki 9–10: Utayari wa Uzalishaji
- **Hatua Muhimu**: Uwekaji wa kiwango cha biashara unaozingatia kikamilifu mahitaji yote
- **Uthibitishaji**: Umepita ukaguzi wa usalama na ukaguzi wa uboreshaji wa gharama
- **Ujuzi**: Utawala, ufuatiliaji na CI/Ujumuishaji wa CD

### Tathmini na Uthibitishaji

#### Mbinu za Kuthibitisha Maarifa
1. **Utekelezaji wa Vitendo**: Programu zinazofanya kazi kwa kila sura
2. **Mapitio ya Msimbo**: Tathmini ya ubora wa violezo na usanidi
3. **Utatuzi wa Matatizo**: Matukio ya utatuzi na suluhu zake
4. **Kufundishana na Wenzako**: Eleza dhana kwa wanafunzi wengine
5. **Mchango kwa Jumuiya**: Shiriki violezo au maboresho

#### Matokeo ya Maendeleo ya Kitaaluma
- **Miradi ya Kwingineko**: Mazoezi ya ujifunzaji kuhusu utekelezaji na usanifu; utayari wa uzalishaji unahitaji utekelezaji na mapitio tofauti
- **Ujuzi wa Kiufundi**: Utaalamu wa AZD na utekelezaji wa AI unaozingatia viwango vya sekta
- **Uwezo wa Kutatua Matatizo**: Utatuzi wa matatizo na uboreshaji huru
- **Kutambuliwa na Jumuiya**: Ushiriki hai katika jumuiya ya wasanidi programu wa Azure
- **Maendeleo ya Kazi**: Ujuzi unaotumika moja kwa moja katika kazi za wingu na AI

#### Vipimo vya Mafanikio
- **Kiwango cha Mafanikio ya Utekelezaji**: >Utekelezaji uliofanikiwa kwa kiwango cha 95%
- **Muda wa Kutatua Matatizo**: <Dakika 30 kwa matatizo ya kawaida
- **Uboreshaji wa Utendaji**: Maboresho yanayoonekana katika gharama na utendaji
- **Mapitio ya Usalama**: Andika vidhibiti na mapungufu yaliyosalia ikilinganishwa na mahitaji ya shirika lako; kukamilisha kozi hakuthibitishi uzingatiaji wa kanuni
- **Uhamishaji wa Maarifa**: Uwezo wa kuwashauri wasanidi programu wengine

### Kuendelea Kujifunza na Kushiriki katika Jumuiya

#### Endelea Kusasishwa
- **Masasisho ya Azure**: Fuatilia madokezo ya matoleo ya Azure Developer CLI
- **Matukio ya Jumuiya**: Shiriki katika matukio ya wasanidi programu wa Azure na AI
- **Nyaraka**: Changia nyaraka na mifano ya jumuiya
- **Mzunguko wa Maoni**: Toa maoni kuhusu maudhui ya kozi na huduma za Azure

#### Maendeleo ya Kazi
- **Mtandao wa Kitaaluma**: Wasiliana na wataalamu wa Azure na AI
- **Fursa za Uwasilishaji**: Wasilisha ulichojifunza kwenye makongamano au mikutano ya jumuiya
- **Mchango kwa Programu Huria**: Changia violezo na zana za AZD
- **Ushauri**: Waongoze wasanidi programu wengine katika safari yao ya kujifunza AZD

---

**Uelekezaji wa Sura:**
- **📚 Ukurasa wa Mwanzo wa Kozi**: [AZD kwa Wanaoanza](../README.md)
- **📖 Anza Kujifunza**: [Sura ya 1: Misingi na Mwanzo wa Haraka](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Ufuatiliaji wa Maendeleo**: Fuatilia maendeleo yako katika mfumo huu wa kina wa kujifunza wenye sura 8
- **🤝 Jumuiya**: [Discord ya Azure](https://discord.gg/microsoft-azure) kwa usaidizi na majadiliano

**Ufuatiliaji wa Maendeleo ya Masomo**: Tumia mwongozo huu uliopangwa ili kuimudu Azure Developer CLI kupitia ujifunzaji wa hatua kwa hatua, wa vitendo, wenye matokeo yanayopimika na manufaa ya maendeleo ya kitaaluma.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->