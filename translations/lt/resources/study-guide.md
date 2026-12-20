# Mokymosi vadovas – išsamūs mokymosi tikslai

**Mokymosi kelio navigacija**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../README.md)
- **📖 Pradėti mokytis**: [1 skyrius. Pagrindai ir greita pradžia](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Pažangos stebėjimas**: [Kurso baigimas](../README.md#-course-completion--certification)

## Įvadas

Šiame išsamiame mokymosi vadove pateikiami struktūruoti mokymosi tikslai, pagrindinės sąvokos, praktinės užduotys ir vertinimo medžiaga, padėsianti jums puikiai įvaldyti Azure Developer CLI (azd). Naudokite šį vadovą pažangai stebėti ir įsitikinti, kad išnagrinėjote visas būtinas temas.

## Mokymosi tikslai

Baigę šį mokymosi vadovą, galėsite:
- Puikiai išmanyti visas pagrindines ir išplėstines Azure Developer CLI sąvokas
- Įgyti praktinių Azure programų diegimo ir valdymo įgūdžių
- Užtikrintai šalinti diegimo problemas ir optimizuoti diegimus
- Suprasti gamybinėms aplinkoms paruošto diegimo praktiką ir saugumo aspektus

## Mokymosi rezultatai

Baigę visus šio mokymosi vadovo skyrius, galėsite:
- Naudodami azd projektuoti, diegti ir valdyti išsamias programų architektūras
- Taikyti išsamias stebėsenos, saugumo ir išlaidų optimizavimo strategijas
- Savarankiškai šalinti sudėtingas diegimo problemas
- Kurti pasirinktinius šablonus ir prisidėti prie azd bendruomenės

## 8 skyrių mokymosi struktūra

Naudokite [pavyzdinį patvirtinimo įrašą su datomis](../examples/VALIDATION.md) kartu su
šiuo vadovu. Gruodžio mėnesio pradinė versija yra **azd 1.40.2**; o Foundry rinkinio
**minimali versija 1.37.0** nereiškia, kad tai naujausia versija. Dūminis testas – nedidelis veikiančios paslaugos patikrinimas,
pavyzdžiui, jos sveikatos būsenos atsako. Sėkmingas komponavimas
pats savaime neįrodo, kad paslauga įdiegiama arba veikia.

Pradėkite nuo [vietinės programos mokymosi kelio](../examples/README.md#recommended-learning-path).
Naudokite sugeneruotus įvesties duomenis ir „Microsoft Entra“ tapatybės autentifikavimą, o ne išsaugotus API
raktus ar tikrus klientų duomenis. Mažmeninės prekybos karkasas ir išoriniai projektai turi
atskirus įgyvendinimo, paketų tinklo ir diegimo apribojimus; rinkdamiesi užduotį remkitės
užfiksuotais įrodymais, o ne manykite, kad kiekvieną pavyzdį galima
paleisti nepakeistą.

### 1 skyrius. Pagrindai ir greita pradžia (1 savaitė)
**Trukmė**: 75–120 minučių, įskaitant pirmąjį diegimą | **Sudėtingumas**: ⭐

#### Mokymosi tikslai
- Suprasti pagrindines Azure Developer CLI sąvokas ir terminiją
- Sėkmingai įdiegti ir sukonfigūruoti AZD savo kūrimo platformoje
- Įdiegti pirmąją programą naudojant esamą šabloną
- Veiksmingai naudotis AZD komandų eilutės sąsaja

#### Pagrindinės įsisavintinos sąvokos
- AZD projekto struktūra ir komponentai (azure.yaml, infra/, src/)
- Šablonais pagrįstos diegimo darbo eigos
- Aplinkos konfigūravimo pagrindai
- Išteklių grupių ir prenumeratų valdymas

#### Praktinės užduotys
1. **Diegimo patikrinimas**: Įdiekite AZD ir patikrinkite naudodami `azd version`
2. **Pirmasis diegimas**: Įdiekite [vietinę Flask API](../../../examples/container-app/simple-flask-api) ir patikrinkite jos sveikatos būseną bei CRUD atsakus; nepradėkite nuo archyvuotų užduočių šablonų
3. **Aplinkos nustatymas**: Sukonfigūruokite pirmuosius aplinkos kintamuosius
4. **Išteklių peržiūra**: Peržiūrėkite įdiegtus išteklius Azure portale
5. **Kūrimo aplinka**: Patikrinkite `azd version` kūrimo [konteineryje](../docs/chapter-01-foundation/dev-containers.md); atskirkite atvaizdo komponavimo sėkmę nuo konfigūravimo po sukūrimo ir interaktyvaus paleidimo
6. **Išvalymo patikrinimas**: Peržiūrėkite `azd down` pasirinktai aplinkai ir įsitikinkite, kad jos ištekliai pašalinami; automatiškai neišvalykite ir nešalinkite pakartotinai naudojamų projektų

#### Vertinimo klausimai
- Kokie yra pagrindiniai AZD projekto komponentai?
- Kaip inicijuoti naują projektą iš šablono?
- Kuo skiriasi `azd up` ir `azd deploy`?
- Kaip naudojant AZD valdyti kelias aplinkas?

---

### 2 skyrius. DI pagrįsta plėtra (2 savaitė)
**Trukmė**: 4–5 valandos, įskaitant praktinį seminarą | **Sudėtingumas**: ⭐⭐

#### Mokymosi tikslai
- Integruoti Microsoft Foundry paslaugas į AZD darbo eigas
- Naudoti GA `microsoft.foundry` rinkinį su AZD 1.37.0 ar naujesne versija nuomojamųjų agentų kūrimui
- Diegti ir konfigūruoti DI pagrįstas programas
- Suprasti RAG (generavimą papildant paieška) įgyvendinimo šablonus
- Valdyti DI modelių diegimą ir mastelio keitimą

#### Pagrindinės įsisavintinos sąvokos
- Microsoft Foundry Models paslaugos integravimas ir API valdymas
- AI Search konfigūravimas ir vektorių indeksavimas
- Modelių diegimo strategijos ir pajėgumų planavimas
- DI programų stebėsena ir našumo optimizavimas
- Vietinis Agent Inspector ir debesies sekimo duomenys, šaltinio kodo diegimas bei vertinimo ištekliai versijų valdyme

#### Praktinės užduotys
1. **Pokalbių programa be slaptažodžio**: Vadovaukitės [vietinės pokalbių CLI](../../../examples/azure-openai-chat) instrukcijomis, kad parengtumėte jai skirtus išteklius ir patikrintumėte sintetinį atsaką bei pokalbio istoriją
2. **Pasirinktinis RAG projektas**: Peržiūrėkite [Search + OpenAI diegimo planą](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) prieš indeksuodami sugeneruotus dokumentus; jo vidinės dalies atvaizdo komponavimas nepatvirtina visos programos veikimo
3. **Modelio konfigūravimas**: Nustatykite kelis skirtingos paskirties DI modelius
4. **DI stebėsena**: Įdiekite Application Insights DI darbo krūviams
5. **Nuomojamasis GA agentas**: Vadovaukitės [nuomojamojo agento instrukcija](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); palyginkite vietinius ir debesies atsakus, peržiūrėkite vertinimo rezultatą ir patikrinkite, kas atsakingas už išteklių išvalymą

#### Vertinimo klausimai
- Kaip AZD šablone konfigūruoti Microsoft Foundry Models paslaugas?
- Kokie yra pagrindiniai RAG architektūros komponentai?
- Kaip valdyti DI modelių pajėgumą ir mastelio keitimą?
- Kokie stebėsenos rodikliai svarbūs DI programoms?
- Kokie plėtiniai įtraukti į `microsoft.foundry`ir kodėl vertinimo įrankiai įdiegiami atskirai?
- Kodėl už vietinių agentų bandymus vis tiek reikia mokėti už Azure modelių naudojimą?
- Ką `azd down` palieka, kai pakartotinai naudojate esamą Foundry projektą?
- Kodėl veikianti vietinė pokalbių CLI neįrodo, kad nuomojamasis agentas arba RAG programa buvo įdiegta?

---

### 3 skyrius. Konfigūravimas ir autentifikavimas (3 savaitė)
**Trukmė**: 90–150 minučių, įskaitant integravimo praktiką | **Sudėtingumas**: ⭐⭐

#### Mokymosi tikslai
- Įvaldyti aplinkos konfigūravimo ir valdymo strategijas
- Taikyti saugaus autentifikavimo šablonus ir valdomąją tapatybę
- Tvarkyti išteklius naudojant tinkamas vardų suteikimo taisykles
- Konfigūruoti kelių aplinkų diegimus (dev, staging, prod)

#### Pagrindinės įsisavintinos sąvokos
- Aplinkų hierarchija ir konfigūracijos pirmumo taisyklės
- Valdomoji tapatybė ir paslaugos pagrindinės tapatybės autentifikavimas
- Key Vault integravimas paslaptims valdyti
- Aplinkai būdingų parametrų valdymas

#### Praktinės užduotys
1. **Kelių aplinkų nustatymas**: Sukonfigūruokite dev, staging ir prod aplinkas
2. **Saugumo konfigūravimas**: Įdiekite valdomosios tapatybės autentifikavimą
3. **Paslapčių valdymas**: Integruokite Azure Key Vault slaptiems duomenims
4. **Parametrų valdymas**: Sukurkite aplinkai būdingas konfigūracijas

#### Vertinimo klausimai
- Kaip AZD konfigūruoti skirtingas aplinkas?
- Kokie valdomosios tapatybės naudojimo pranašumai, palyginti su paslaugos pagrindinėmis tapatybėmis?
- Kaip saugiai valdyti programos paslaptis?
- Kokia yra AZD konfigūracijos hierarchija?

---

### 4 skyrius. Infrastruktūra kaip kodas ir diegimas (4–5 savaitės)
**Trukmė**: 2–3 valandos skaitymui; skirkite papildomo laiko diegimui | **Sudėtingumas**: ⭐⭐⭐

#### Mokymosi tikslai
- Kurti ir tinkinti Bicep infrastruktūros šablonus
- Taikyti pažangius diegimo šablonus ir darbo eigas
- Suprasti išteklių parengimo strategijas
- Projektuoti keičiamo mastelio kelių paslaugų architektūras

- Diegti konteinerizuotas programas naudojant Azure Container Apps ir AZD


#### Pagrindinės įsisavintinos sąvokos
- Bicep šablonų struktūra ir geriausia praktika
- Išteklių priklausomybės ir diegimo eiliškumas
- Parametrų failai ir šablonų moduliškumas
- Pasirinktiniai kabliai ir diegimo automatizavimas
- Konteinerių programų diegimo šablonai (greita pradžia, gamybinė aplinka, mikropaslaugos)

#### Praktinės užduotys
1. **Pasirinktinio šablono kūrimas**: Sukurkite kelių paslaugų programos šabloną
2. **Bicep įvaldymas**: Kurkite modulinius, pakartotinai naudojamus infrastruktūros komponentus
3. **Diegimo automatizavimas**: Įdiekite priešdiegimo/ir podiegimo kablius
4. **Architektūros projektavimas**: Įdiekite sudėtingą mikropaslaugų architektūrą
5. **Konteinerių programos diegimas**: Įdiekite [paprastą Flask API](../../../examples/container-app/simple-flask-api) ir [mikropaslaugų architektūros](../../../examples/container-app/microservices) pavyzdžius naudodami AZD

#### Vertinimo klausimai
- Kaip kurti pasirinktinius Bicep šablonus AZD?
- Kokia yra geriausia infrastruktūros kodo tvarkymo praktika?
- Kaip šablonuose tvarkyti išteklių priklausomybes?
- Kokie diegimo šablonai palaiko naujinimus be prastovų?

---

### 5 skyrius. Kelių agentų DI sprendimai (6–7 savaitės)
**Trukmė**: 2–3 valandos | **Sudėtingumas**: ⭐⭐⭐⭐

#### Mokymosi tikslai
- Projektuoti ir įgyvendinti kelių agentų DI architektūras
- Koordinuoti agentų veikimą ir tarpusavio ryšį
- Nustatyti įgyvendinimo ir stebėsenos darbus, būtinus prieš diegiant gamybinėje aplinkoje
- Suprasti agentų specializaciją ir darbo eigos šablonus
- Integruoti konteinerizuotas mikropaslaugas į kelių agentų sprendimus

#### Pagrindinės įsisavintinos sąvokos
- Kelių agentų architektūros šablonai ir projektavimo principai
- Agentų ryšio protokolai ir duomenų srautas
- DI agentų apkrovos balansavimo ir mastelio keitimo strategijos
- Kelių agentų sistemų stebėsena gamybinėje aplinkoje
- Paslaugų tarpusavio ryšys konteinerizuotose aplinkose

#### Praktinės užduotys
1. **Mažmeninės prekybos architektūros peržiūra**: Išanalizuokite mažmeninės prekybos projektą ir nustatykite, kuriuos programos komponentus būtina įgyvendinti prieš diegimą
2. **Agentų projektavimas**: Aprašykite Customer ir Inventory agentų veikimą kaip įgyvendinimo darbą; mažmeninės prekybos konteineriuose nėra agentų kodo
3. **Architektūros mastelio keitimas**: Parenkite apkrovos balansavimo ir perjungimo bandymus, o ne manykite, kad jie jau pateikti
4. **Gamybinės aplinkos stebėsena**: Apibrėžkite stebėsenos ir įspėjimų reikalavimus; Application Insights parengimas savaime nereiškia, kad programa instrumentuota
5. **Mikropaslaugų integravimas**: Išplėskite [mikropaslaugų architektūros](../../../examples/container-app/microservices) pavyzdį, kad palaikytų agentais pagrįstas darbo eigas
6. **Pasirinktinis modelio dūminis testas**: Peržiūrėkite mažmeninės prekybos [sintetinio išvadų generavimo tikrintuvą](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) atskirai patvirtinę išteklių parengimą; būtini visi keturi diegimai, o modelio išvadų generavimas nėra agento viso proceso bandymas

#### Vertinimo klausimai
- Kaip projektuoti veiksmingus kelių agentų ryšio šablonus?
- Į ką svarbiausia atsižvelgti keičiant DI agentų darbo krūvių mastelį?
- Kaip stebėti ir derinti kelių agentų DI sistemas?
- Kokie gamybinės aplinkos šablonai užtikrina DI agentų patikimumą?

---

### 6 skyrius. Patikrinimas ir planavimas prieš diegimą (8 savaitė)
**Trukmė**: 2–4 valandos skaitymui; skirkite papildomo laiko pritaikytoms laboratorinėms užduotims | **Sudėtingumas**: ⭐⭐

#### Mokymosi tikslai
- Išsamiai planuoti pajėgumus ir tikrinti išteklius
- Parinkti optimalius Azure SKU, kad išlaidos būtų efektyvios
- Taikyti automatizuotas parengiamąsias patikras ir tikrinimą
- Planuoti diegimus taikant išlaidų optimizavimo strategijas

#### Pagrindinės įsisavintinos sąvokos
- Azure išteklių kvotos ir pajėgumo apribojimai
- SKU parinkimo kriterijai ir išlaidų optimizavimas
- Automatizuoti tikrinimo scenarijai ir testavimas
- Diegimo planavimas ir rizikos vertinimas

#### Praktinės užduotys
1. **Pajėgumų analizė**: Išanalizuokite savo programų išteklių poreikius
2. **SKU optimizavimas**: Palyginkite ir pasirinkite ekonomiškas paslaugų pakopas
3. **Tikrinimo automatizavimas**: Įdiekite patikros prieš diegimą scenarijus
4. **Išlaidų planavimas**: Parenkite diegimo išlaidų sąmatas ir biudžetus

#### Vertinimo klausimai
- Kaip patikrinti Azure pajėgumą prieš diegimą?
- Kokie veiksniai lemia SKU parinkimą?
- Kaip automatizuoti tikrinimą prieš diegimą?
- Kokios strategijos padeda optimizuoti diegimo išlaidas?
- Kodėl ARM tikrinimas ir turima modelio kvota gali būti sėkmingi, nors paslauga vis tiek atmeta parengimą?
- Ką daryti, kai Azure nurodo paskyros lygmens parengimo apribojimą, o ne pajėgumo trūkumą?

---

### 7 skyrius. Problemų šalinimas ir derinimas (9 savaitė)
**Trukmė**: 1–1,5 valandos | **Sudėtingumas**: ⭐⭐

#### Mokymosi tikslai
- Kurti sistemingus AZD diegimų derinimo metodus
- Spręsti dažnas diegimo ir konfigūravimo problemas
- Derinti konkrečiai DI būdingas problemas ir našumo trikdžius
- Taikyti stebėseną ir įspėjimus, kad problemos būtų aptinkamos iš anksto

#### Pagrindinės įsisavintinos sąvokos
- Diagnostikos metodai ir registravimo strategijos
- Dažni gedimų scenarijai ir jų sprendimai
- Našumo stebėsena ir optimizavimas
- Reagavimo į incidentus ir atkūrimo procedūros

#### Praktinės užduotys
1. **Diagnostikos įgūdžiai**: Praktikuokitės naudodami tyčia sugadintus diegimus
2. **Žurnalų analizė**: Veiksmingai naudokite Azure Monitor ir Application Insights
3. **Našumo derinimas**: Optimizuokite lėtai veikiančias programas
4. **Atkūrimo procedūros**: Įdiekite atsarginių kopijų kūrimą ir atkūrimą po nelaimių
5. **Saugus gedimų tvarkymas**: Pašalinkite privačią diagnostikos informaciją; jei parengimą riboja paslaugos pusės apribojimas, sustokite ir kreipkitės į Azure palaikymo tarnybą, o ne keiskite tapatybes, regionus ar API, kad jį apeitumėte

#### Vertinimo klausimai
- Kokios yra dažniausios AZD diegimo nesėkmės?
- Kaip derinti autentifikavimo ir teisių problemas?
- Kokios stebėsenos strategijos padeda išvengti gamybinės aplinkos problemų?
- Kaip optimizuoti programos našumą Azure?

---

### 8 skyrius. Gamybinės aplinkos ir įmonių šablonai (10–11 savaitės)
**Trukmė**: 2–3 valandos | **Sudėtingumas**: ⭐⭐⭐⭐

#### Mokymosi tikslai
- Taikyti įmonės lygio diegimo strategijas
- Projektuoti saugumo šablonus ir atitikties sistemas
- Užtikrinti stebėseną, valdymą ir išlaidų kontrolę
- Kurti keičiamo mastelio CI/CD konvejerius su AZD integracija
- Taikyti konteinerių programų diegimo gamybinėje aplinkoje geriausią praktiką (saugumas, stebėsena, išlaidos, CI/CD)

#### Pagrindinės įsisavintinos sąvokos
- Įmonių saugumo ir atitikties reikalavimai
- Valdymo sistemos ir strategijų įgyvendinimas
- Pažangi stebėsena ir išlaidų valdymas
- CI/CD integravimas ir automatizuoti diegimo konvejeriai
- Mėlynai žaliojo ir kanarinių leidimų diegimo strategijos konteinerizuotiems darbo krūviams

#### Praktinės užduotys
1. **Įmonės saugumas**: Įdiekite išsamius saugumo šablonus
2. **Valdymo sistema**: Nustatykite Azure Policy ir išteklių valdymą
3. **Pažangi stebėsena**: Kurkite skydelius ir automatizuotus įspėjimus
4. **CI/CD integravimas**: Kurkite automatizuotus diegimo konvejerius
5. **Gamybinių konteinerių programos**: Pritaikykite saugą, stebėseną ir sąnaudų optimizavimą [Mikropaslaugų architektūra](../../../examples/container-app/microservices) pavyzdžiui

#### Žinių patikrinimo klausimai
- Kaip įgyvendinti įmonės lygio saugą AZD diegimuose?
- Kokie valdymo šablonai užtikrina atitiktį reikalavimams ir sąnaudų kontrolę?
- Kaip sukurti keičiamo mastelio gamybinių sistemų stebėseną?
- Kokie CI/CD šablonai geriausiai tinka AZD darbo eigoms?

#### Mokymosi tikslai
- Suprasti Azure Developer CLI pagrindus ir pagrindines sąvokas
- Sėkmingai įdiegti ir sukonfigūruoti azd savo kūrimo aplinkoje
- Atlikti pirmąjį diegimą naudojant esamą šabloną
- Naršyti azd projekto struktūrą ir suprasti pagrindinius komponentus

#### Pagrindinės įsisavintinos sąvokos
- Šablonai, aplinkos ir tarnybos
- azure.yaml konfigūracijos struktūra
- Pagrindinės azd komandos (init, up, down, deploy)
- Infrastruktūros kaip kodo principai
- Azure autentifikavimas ir autorizavimas

#### Praktinės užduotys

**1.1 užduotis: diegimas ir sąranka**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**1.2 užduotis: pirmasis diegimas**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**1.3 užduotis: projekto struktūros analizė**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Savikontrolės klausimai
1. Kokios yra trys pagrindinės azd architektūros sąvokos?
2. Kokia yra azure.yaml failo paskirtis?
3. Kaip aplinkos padeda valdyti skirtingus diegimo tikslus?
4. Kokius autentifikavimo metodus galima naudoti su azd?
5. Kas nutinka pirmą kartą paleidus `azd up` ?

---

## Pažangos stebėjimo ir vertinimo sistema
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**2.2 užduotis: išplėstinė konfigūracija**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**2.3 užduotis: saugos konfigūracija**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Savikontrolės klausimai
1. Kaip azd nustato aplinkos kintamųjų prioritetą?
2. Kas yra diegimo kabliai ir kada juos reikėtų naudoti?
3. Kaip sukonfigūruoti skirtingus SKU skirtingoms aplinkoms?
4. Kokios yra skirtingų autentifikavimo metodų saugos pasekmės?
5. Kaip valdyti slaptus ir konfidencialius konfigūracijos duomenis?

### 3 modulis: diegimas ir parengimas (4 savaitė)

#### Mokymosi tikslai
- Įvaldyti diegimo darbo eigas ir geriausią praktiką
- Suprasti infrastruktūrą kaip kodą naudojant Bicep šablonus
- Įgyvendinti sudėtingas kelių tarnybų architektūras
- Optimizuoti diegimo našumą ir patikimumą

#### Pagrindinės įsisavintinos sąvokos
- Bicep šablonų struktūra ir moduliai
- Išteklių priklausomybės ir tvarka
- Diegimo strategijos (mėlyna–žalia, laipsniškas naujinimas)
- Diegimas keliuose regionuose
- Duomenų bazių perkėlimas ir duomenų valdymas

#### Praktinės užduotys

**3.1 užduotis: pasirinktinė infrastruktūra**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**3.2 užduotis: kelių tarnybų programa**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**3.3 užduotis: duomenų bazės integravimas**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Savikontrolės klausimai
1. Kokie Bicep naudojimo pranašumai, palyginti su ARM šablonais?
2. Kaip valdyti duomenų bazių perkėlimą azd diegimuose?
3. Kokios strategijos leidžia diegti be prastovų?
4. Kaip valdyti tarnybų tarpusavio priklausomybes?
5. Į ką reikia atsižvelgti diegiant keliuose regionuose?

### 4 modulis: patikra prieš diegimą (5 savaitė)

#### Mokymosi tikslai
- Įgyvendinti išsamias patikras prieš diegimą
- Įvaldyti pajėgumų planavimą ir išteklių tikrinimą
- Suprasti SKU pasirinkimą ir sąnaudų optimizavimą
- Kurti automatizuotus tikrinimo konvejerius

#### Pagrindinės įsisavintinos sąvokos
- Azure išteklių kvotos ir apribojimai
- SKU pasirinkimo kriterijai ir sąnaudų pasekmės
- Automatizuoti tikrinimo scenarijai ir įrankiai
- Pajėgumų planavimo metodai
- Našumo testavimas ir optimizavimas

#### Praktinės užduotys

**4.1 užduotis: pajėgumų planavimas**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**4.2 užduotis: patikra prieš paleidimą**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**4.3 užduotis: SKU optimizavimas**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Savikontrolės klausimai
1. Kokie veiksniai turėtų lemti SKU pasirinkimą?
2. Kaip prieš diegimą patikrinti, ar pasiekiami Azure ištekliai?
3. Kokie yra pagrindiniai patikros prieš paleidimą sistemos komponentai?
4. Kaip įvertinti ir kontroliuoti diegimo sąnaudas?
5. Kokia stebėsena būtina planuojant pajėgumus?

### 5 modulis: trikčių šalinimas ir derinimas (6 savaitė)

#### Mokymosi tikslai
- Įvaldyti sisteminius trikčių šalinimo metodus
- Įgyti sudėtingų diegimo problemų derinimo įgūdžių
- Įgyvendinti išsamią stebėseną ir įspėjimus
- Parengti reagavimo į incidentus ir atkūrimo procedūras

#### Pagrindinės įsisavintinos sąvokos
- Dažniausi diegimo nesėkmių modeliai
- Žurnalų analizės ir koreliavimo metodai
- Našumo stebėsena ir optimizavimas
- Saugos incidentų aptikimas ir reagavimas į juos
- Atkūrimas po nelaimių ir veiklos tęstinumas

#### Praktinės užduotys

**5.1 užduotis: trikčių šalinimo scenarijai**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**5.2 užduotis: stebėsenos įgyvendinimas**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**5.3 užduotis: reagavimas į incidentus**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Savikontrolės klausimai
1. Koks sisteminis azd diegimų trikčių šalinimo metodas?
2. Kaip koreliuoti kelių tarnybų ir išteklių žurnalus?
3. Kokie stebėsenos rodikliai svarbiausi ankstyvam problemų aptikimui?
4. Kaip įgyvendinti veiksmingas atkūrimo po nelaimių procedūras?
5. Kokie yra pagrindiniai reagavimo į incidentus plano komponentai?

### 6 modulis: išplėstinės temos ir geriausia praktika (7–8 savaitės)

#### Mokymosi tikslai
- Įgyvendinti įmonės lygio diegimo šablonus
- Įvaldyti CI/CD integravimą ir automatizavimą
- Kurti pasirinktinius šablonus ir prisidėti prie bendruomenės
- Suprasti išplėstinius saugos ir atitikties reikalavimus

#### Pagrindinės įsisavintinos sąvokos
- CI/CD konvejerių integravimo šablonai
- Pasirinktinių šablonų kūrimas ir platinimas
- Įmonės valdymas ir atitiktis reikalavimams
- Išplėstinės tinklo ir saugos konfigūracijos
- Našumo optimizavimas ir sąnaudų valdymas

#### Praktinės užduotys

**6.1 užduotis: CI/CD integravimas**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**6.2 užduotis: pasirinktinio šablono kūrimas**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**6.3 užduotis: įmonės sprendimo įgyvendinimas**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Savikontrolės klausimai
1. Kaip integruoti azd į esamas CI/CD darbo eigas?
2. Į ką svarbiausia atsižvelgti kuriant pasirinktinius šablonus?
3. Kaip įgyvendinti azd diegimų valdymą ir atitiktį reikalavimams?
4. Kokia geriausia praktika taikoma įmonės masto diegimams?
5. Kaip veiksmingai prisidėti prie azd bendruomenės?

## Praktiniai projektai

### 1 projektas: asmeninė portfolio svetainė
**Sudėtingumas**: Pradedantiesiems  
**Trukmė**: 1–2 savaitės

Sukurkite ir įdiekite asmeninę portfolio svetainę, kurioje naudojama:
- Statinių svetainių priegloba Azure Storage
- Pasirinktinio domeno konfigūracija
- CDN integravimas pasauliniam našumui užtikrinti
- Automatizuotas diegimo konvejeris

**Rezultatai**:
- Veikianti svetainė, įdiegta Azure
- Pasirinktinis azd šablonas portfolio svetainėms diegti
- Diegimo proceso dokumentacija
- Sąnaudų analizė ir optimizavimo rekomendacijos

### 2 projektas: užduočių valdymo programa
**Sudėtingumas**: Vidutinis  
**Trukmė**: 2–3 savaitės

Sukurkite visos apimties užduočių valdymo programą su:
- React sąsaja, įdiegta App Service
- Node.js API vidine dalimi ir autentifikavimu
- PostgreSQL duomenų baze ir perkėlimo scenarijais
- Application Insights stebėsena

**Rezultatai**:
- Visa programa su naudotojų autentifikavimu
- Duomenų bazės schema ir perkėlimo scenarijai
- Stebėsenos ataskaitų sritys ir įspėjimų taisyklės
- Kelių aplinkų diegimo konfigūracija

### 3 projektas: mikropaslaugų el. prekybos platforma
**Sudėtingumas**: Pažengusiems  
**Trukmė**: 4–6 savaitės

Sukurkite ir įgyvendinkite mikropaslaugomis pagrįstą el. prekybos platformą:
- Kelios API tarnybos (katalogas, užsakymai, mokėjimai, naudotojai)
- Pranešimų eilės integravimas su Service Bus
- Redis podėlis našumui optimizuoti
- Išsamus registravimas ir stebėsena

**Pavyzdys**: Žr. [Mikropaslaugų architektūrą](../../../examples/container-app/microservices) dviejų tarnybų mokomajam pavyzdžiui ir diegimo vadovui. Eilės, duomenų saugojimas, autentifikavimas, mokėjimų apdorojimas ir parengimas gamybinei aplinkai yra atskiros projekto užduotys.

**Rezultatai**:
- Visa mikropaslaugų architektūra
- Tarnybų tarpusavio ryšio šablonai
- Našumo testavimas ir optimizavimas
- Gamybinei aplinkai parengtas saugos įgyvendinimas

## Vertinimas ir sertifikavimas

### Žinių patikrinimas

Kiekvieną modulį užbaigę atlikite šiuos vertinimus:

**1 modulio vertinimas**: Pagrindinės sąvokos ir diegimas
- Kelių atsakymų klausimai apie pagrindines sąvokas
- Praktinės diegimo ir konfigūravimo užduotys
- Paprasta diegimo užduotis

**2 modulio vertinimas**: Konfigūracija ir aplinkos
- Aplinkų valdymo scenarijai
- Konfigūracijos trikčių šalinimo užduotys
- Saugos konfigūracijos įgyvendinimas

**3 modulio vertinimas**: Diegimas ir parengimas
- Infrastruktūros projektavimo užduotys
- Kelių tarnybų diegimo scenarijai
- Našumo optimizavimo užduotys

**4 modulio vertinimas**: Patikra prieš diegimą
- Pajėgumų planavimo atvejų analizė
- Sąnaudų optimizavimo scenarijai
- Tikrinimo konvejerio įgyvendinimas

**5 modulio vertinimas**: Trikčių šalinimas ir derinimas
- Problemų diagnozavimo užduotys
- Stebėsenos įgyvendinimo užduotys
- Reagavimo į incidentus simuliacijos

**6 modulio vertinimas**: Išplėstinės temos
- CI/CD konvejerių projektavimas
- Pasirinktinių šablonų kūrimas
- Įmonės architektūros scenarijai

### Baigiamasis projektas

Sukurkite ir įgyvendinkite visavertį sprendimą, įrodantį visų sąvokų įsisavinimą:

**Reikalavimai**:
- Daugiapakopė programos architektūra
- Kelios diegimo aplinkos
- Išsami stebėsena ir įspėjimai
- Saugos ir atitikties reikalavimams įgyvendinimas
- Sąnaudų optimizavimas ir našumo derinimas
- Išsami dokumentacija ir veiksmų vadovai

**Vertinimo kriterijai**:
- Techninio įgyvendinimo kokybė
- Dokumentacijos išsamumas
- Saugos ir geriausios praktikos laikymasis
- Našumo ir sąnaudų optimizavimas
- Trikčių šalinimo ir stebėsenos veiksmingumas

## Mokymosi ištekliai ir nuorodos

### Oficialioji dokumentacija
- [Azure Developer CLI dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep dokumentacija](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure architektūros centras](https://learn.microsoft.com/en-us/azure/architecture/)

### Bendruomenės ištekliai
- [AZD šablonų galerija](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub organizacija](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub saugykla](https://github.com/Azure/azure-dev)

### Praktinės aplinkos
- [Nemokama Azure paskyra](https://azure.microsoft.com/free/)
- [Nemokamas Azure DevOps planas](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Papildomi įrankiai
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools plėtinių paketas](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Rekomendacijos dėl mokymosi tvarkaraščio

### Dieninės studijos (8 savaitės)
- **1–2 savaitės**: 1–2 moduliai (Darbo pradžia, konfigūracija)
- **3–4 savaitės**: 3–4 moduliai (Diegimas, patikra prieš diegimą)
- **5–6 savaitės**: 5–6 moduliai (Trikčių šalinimas, išplėstinės temos)
- **7–8 savaitės**: Praktiniai projektai ir baigiamasis vertinimas

### Ištęstinės studijos (16 savaičių)
- **1–4 savaitės**: 1 modulis (Darbo pradžia)
- **5–7 savaitės**: 2 modulis (Konfigūracija ir aplinkos)
- **8–10 savaitės**: 3 modulis (Diegimas ir parengimas)
- **11–12 savaitės**: 4 modulis (Patikra prieš diegimą)
- **13–14 savaitės**: 5 modulis (Trikčių šalinimas ir derinimas)
- **15–16 savaitės**: 6 modulis (Išplėstinės temos ir vertinimas)

---

## Pažangos stebėjimo ir vertinimo sistema

### Skyriaus užbaigimo kontrolinis sąrašas

Stebėkite kiekvieno skyriaus pažangą pagal šiuos išmatuojamus rezultatus:

#### 📚 1 skyrius: pagrindai ir greita pradžia
- [ ] **Diegimas baigtas**: AZD įdiegtas ir patikrintas jūsų platformoje
- [ ] **Pirmasis diegimas**: Sėkmingai įdiegtas todo-nodejs-mongo šablonas
- [ ] **Aplinkos sąranka**: Sukonfigūruoti pirmieji aplinkos kintamieji
- [ ] **Išteklių naršymas**: Azure portale peržiūrėti įdiegti ištekliai
- [ ] **Komandų įvaldymas**: Laisvai naudojamos pagrindinės AZD komandos

#### 🤖 2 skyrius: į DI orientuotas kūrimas  
- [ ] **DI šablono diegimas**: Sėkmingai įdiegtas azure-search-openai-demo
- [ ] **RAG įgyvendinimas**: Sukonfigūruotas dokumentų indeksavimas ir gavimas
- [ ] **Modelių konfigūracija**: Nustatyti keli skirtingos paskirties DI modeliai
- [ ] **DI stebėsena**: DI apkrovoms įgyvendinta Application Insights stebėsena
- [ ] **Našumo optimizavimas**: Optimizuotas DI programos našumas

#### ⚙️ 3 skyrius: konfigūracija ir autentifikavimas
- [ ] **Kelių aplinkų sąranka**: Sukonfigūruotos kūrimo, parengimo ir gamybinė aplinkos
- [ ] **Saugos įgyvendinimas**: Sukonfigūruotas autentifikavimas naudojant valdomąją tapatybę
- [ ] **Slaptažodžių tvarkymas**: Konfidencialiems duomenims integruotas Azure Key Vault
- [ ] **Parametrų valdymas**: Sukurtos aplinkai pritaikytos konfigūracijos
- [ ] **Autentifikavimo įvaldymas**: Įgyvendinti saugios prieigos šablonai

#### 🏗️ 4 skyrius: infrastruktūra kaip kodas ir diegimas
- [ ] **Pasirinktinio šablono kūrimas**: Sukurtas kelių tarnybų programos šablonas
- [ ] **Bicep įvaldymas**: Sukurti moduliniai, pakartotinai naudojami infrastruktūros komponentai
- [ ] **Diegimo automatizavimas**: Įgyvendinti kabliai prieš diegimą ir/po diegimo
- [ ] **Architektūros projektavimas**: Įdiegta sudėtinga mikropaslaugų architektūra
- [ ] **Šablonų optimizavimas**: Optimizuoti šablonai našumui ir sąnaudoms

#### 🎯 5 skyrius: kelių agentų DI sprendimai
- [ ] **Mažmeninės prekybos architektūros peržiūra**: Nustatyti trūkstami programos komponentai ir suplanuotas jų įgyvendinimas bei patikra
- [ ] **Agentų tinkinimas**: Pakeista Customer ir Inventory agentų veikla
- [ ] **Architektūros mastelio didinimas**: Įgyvendintas apkrovos balansavimas ir automatinis mastelio keitimas
- [ ] **Gamybinės aplinkos stebėsena**: Sukurta išsami stebėsena ir įspėjimai
- [ ] **Našumo derinimas**: Optimizuotas kelių agentų sistemos našumas

#### 🔍 6 skyrius: patikra ir planavimas prieš diegimą
- [ ] **Pajėgumų analizė**: Išanalizuoti programų išteklių poreikiai
- [ ] **SKU optimizavimas**: Parinkti ekonomiškai efektyvūs paslaugų lygiai
- [ ] **Automatizuotas tikrinimas**: Įdiegti tikrinimo prieš diegimą scenarijai
- [ ] **Išlaidų planavimas**: Sudaryti diegimo išlaidų įverčiai ir biudžetai
- [ ] **Rizikos vertinimas**: Nustatytos ir sumažintos diegimo rizikos

#### 🚨 7 skyrius. Trikčių šalinimas ir derinimas
- [ ] **Diagnostikos įgūdžiai**: Sėkmingai derintos tyčia sugadintos diegimo konfigūracijos
- [ ] **Žurnalų analizė**: Efektyviai naudoti Azure Monitor ir Application Insights
- [ ] **Našumo derinimas**: Optimizuotos lėtai veikiančios programos
- [ ] **Atkūrimo procedūros**: Įgyvendintas atsarginių kopijų kūrimas ir atkūrimas po avarijų
- [ ] **Stebėsenos sąranka**: Sukurta proaktyvioji stebėsena ir įspėjimai

#### 🏢 8 skyrius. Gamybinės ir įmonių aplinkos praktikos
- [ ] **Įmonės sauga**: Įgyvendintos išsamios saugos praktikos
- [ ] **Valdymo sistema**: Sukonfigūruoti Azure Policy ir išteklių valdymas
- [ ] **Pažangi stebėsena**: Sukurti valdymo skydai ir automatiniai įspėjimai
- [ ] **CI/CD integracija**: Sukurti automatizuoti diegimo procesai
- [ ] **Atitikties įgyvendinimas**: Įvykdyti įmonės atitikties reikalavimai

### Mokymosi planas ir etapai

#### 1–2 savaitė. Pagrindų kūrimas
- **Etapas**: Įdiegta pirmoji DI programa naudojant AZD
- **Patikra**: Veikianti programa pasiekiama viešuoju URL adresu
- **Įgūdžiai**: Pagrindinės AZD darbo eigos ir DI paslaugų integravimas

#### 3–4 savaitė. Konfigūracijos įvaldymas
- **Etapas**: Diegimas keliose aplinkose naudojant saugų autentifikavimą
- **Patikra**: Ta pati programa įdiegta kūrimo aplinkoje/parengiamojoje aplinkoje/gamybinėje aplinkoje
- **Įgūdžiai**: Aplinkų valdymas ir saugos įgyvendinimas

#### 5–6 savaitė. Infrastruktūros įvaldymas
- **Etapas**: Sukurtas tinkintas šablonas sudėtingai kelių paslaugų programai
- **Patikra**: Kitas komandos narys įdiegė pakartotinai naudojamą šabloną
- **Įgūdžiai**: Puikiai įvaldytas Bicep ir infrastruktūros automatizavimas

#### 7–8 savaitė. Pažangus DI įgyvendinimas
- **Etapas**: Gamybai parengtas kelių agentų DI sprendimas
- **Patikra**: Sistema, stebima esant realaus pasaulio apkrovai
- **Įgūdžiai**: Kelių agentų orkestravimas ir našumo optimizavimas

#### 9–10 savaitė. Pasirengimas gamybai
- **Etapas**: Įmonės lygio diegimas, visiškai atitinkantis reikalavimus
- **Patikra**: Sėkmingai atlikta saugos peržiūra ir išlaidų optimizavimo auditas
- **Įgūdžiai**: Valdymas, stebėsena ir CI/CD integracija

### Vertinimas ir sertifikavimas

#### Žinių tikrinimo metodai
1. **Praktiniai diegimai**: Veikiančios programos kiekvienam skyriui
2. **Kodo peržiūros**: Šablonų ir konfigūracijos kokybės vertinimas
3. **Problemų sprendimas**: Trikčių šalinimo scenarijai ir sprendimai
4. **Mokymas bendraamžiams**: Gebėjimas paaiškinti sąvokas kitiems besimokantiesiems
5. **Indėlis į bendruomenę**: Dalijimasis šablonais ar patobulinimais

#### Profesinio tobulėjimo rezultatai
- **Projektų aplankas**: Mokomieji diegimai ir architektūros pratimai; parengimas gamybai reikalauja atskiro įgyvendinimo ir peržiūros
- **Techniniai įgūdžiai**: AZD ir DI diegimo žinios, atitinkančios pramonės standartus
- **Problemų sprendimo gebėjimai**: Savarankiškas trikčių šalinimas ir optimizavimas
- **Bendruomenės pripažinimas**: Aktyvus dalyvavimas Azure kūrėjų bendruomenėje
- **Karjeros galimybės**: Įgūdžiai, tiesiogiai pritaikomi debesijos ir DI srityse

#### Sėkmės rodikliai
- **Sėkmingų diegimų rodiklis**: >95 % sėkmingų diegimų
- **Trikčių šalinimo trukmė**: <30 minučių dažniausiai pasitaikančioms problemoms išspręsti
- **Našumo optimizavimas**: Akivaizdūs išlaidų ir našumo patobulinimai
- **Saugos peržiūra**: Dokumentuokite kontrolės priemones ir likusias spragas, atsižvelgdami į savo organizacijos reikalavimus; kurso baigimas nereiškia, kad atitiktis yra sertifikuota
- **Žinių perdavimas**: Gebėjimas konsultuoti kitus kūrėjus

### Nuolatinis mokymasis ir įsitraukimas į bendruomenę

#### Sekite naujienas
- **Azure naujiniai**: Sekite Azure Developer CLI leidimo pastabas
- **Bendruomenės renginiai**: Dalyvaukite Azure ir DI kūrėjų renginiuose
- **Dokumentacija**: Prisidėkite prie bendruomenės dokumentacijos ir pavyzdžių
- **Grįžtamasis ryšys**: Pateikite atsiliepimų apie kurso turinį ir Azure paslaugas

#### Karjeros plėtra
- **Profesinis tinklas**: Užmegzkite ryšius su Azure ir DI ekspertais
- **Galimybės skaityti pranešimus**: Pristatykite, ko išmokote, konferencijose ar susitikimuose
- **Indėlis į atvirąjį kodą**: Prisidėkite prie AZD šablonų ir įrankių
- **Mentorystė**: Padėkite kitiems kūrėjams mokytis AZD

---

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../README.md)
- **📖 Pradėti mokytis**: [1 skyrius. Pagrindai ir greita pradžia](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Pažangos stebėjimas**: Stebėkite savo pažangą nuoseklioje 8 skyrių mokymosi programoje
- **🤝 Bendruomenė**: [Azure Discord](https://discord.gg/microsoft-azure) pagalba ir diskusijos

**Mokymosi pažangos stebėjimas**: Naudokitės šiuo nuosekliu vadovu, kad praktiškai mokydamiesi įvaldytumėte Azure Developer CLI, pasiektumėte išmatuojamų rezultatų ir įgytumėte profesinio tobulėjimo galimybių.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->