# Õppejuhend – põhjalikud õpieesmärgid

**Õpiteekonna navigeerimine**
- **📚 Kursuse avaleht**: [AZD algajatele](../README.md)
- **📖 Alusta õppimist**: [1. peatükk: alused ja kiirkäivitus](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Edenemise jälgimine**: [Kursuse läbimine](../README.md#-course-completion--certification)

## Sissejuhatus

See põhjalik õppejuhend sisaldab struktureeritud õpieesmärke, põhimõisteid, praktilisi harjutusi ja hindamismaterjale, mis aitavad sul Azure Developer CLI-d omandada (azd). Kasuta seda juhendit oma edusammude jälgimiseks ja veendumaks, et oled käsitlenud kõiki olulisi teemasid.

## Õpieesmärgid

Selle õppejuhendi läbimise järel oskad:
- omandada kõik Azure Developer CLI põhi- ja edasijõudnute kontseptsioonid
- arendada Azure'i rakenduste juurutamise ja haldamise praktilisi oskusi
- suurendada kindlustunnet juurutuste tõrkeotsingul ja optimeerimisel
- mõista tootmiskõlbliku juurutamise tavasid ja turvalisusega seotud kaalutlusi

## Õpitulemused

Pärast õppejuhendi kõigi osade läbimist oskad:
- kavandada, juurutada ja hallata terviklikke rakendusearhitektuure azd abil
- rakendada terviklikke seire-, turbe- ja kulude optimeerimise strateegiaid
- lahendada iseseisvalt keerukaid juurutusprobleeme
- luua kohandatud malle ja panustada azd kogukonda

## Õppestruktuur: 8 peatükki

Kasuta [kuupäevaga näidisvalideerimise kirjet](../examples/VALIDATION.md) kõrval
seda juhendit. Selle detsembrikuu baasversioon on **azd 1.40.2**; Foundry komplekti
**miinimumversioon 1.37.0** ei tähenda väidet uusima versiooni kohta. Suitsukontroll on väike kontroll
päriselt töötava teenuse kohta, näiteks selle tervisekontrolli vastus. Edukas järk
üksi ei tõesta, et teenus juurutatakse või töötab.

Alusta [kohaliku rakenduse õpiteekonnast](../examples/README.md#recommended-learning-path).
Kasuta genereeritud sisendeid ja Microsoft Entra identiteedipõhist autentimist, mitte salvestatud API
võtmeid ega päris klientide andmeid. Jaemüügi näidislahendusel ja välistel projektidel on
eraldi teostuse, pakettide võrgust allalaadimise ja juurutamise piirangud; kasuta nende
dokumenteeritud tõendeid harjutuse valimiseks, selle asemel et eeldada, et kõik näited on
muutmata kujul käivitamiseks valmis.

### 1. peatükk: alused ja kiirkäivitus (1. nädal)
**Kestus**: 75–120 minutit, sealhulgas esimene juurutus | **Keerukus**: ⭐

#### Õpieesmärgid
- Mõista Azure Developer CLI põhikontseptsioone ja terminoloogiat
- Paigalda ja konfigureeri AZD edukalt oma arendusplatvormil
- Juuruta oma esimene rakendus olemasoleva malli abil
- Kasuta AZD käsurealiidest tõhusalt

#### Omandatavad põhimõisted
- AZD projekti struktuur ja komponendid (azure.yaml, infra/, src/)
- Mallipõhised juurutuse töövood
- Keskkonna konfigureerimise alused
- Ressursirühma ja tellimuse haldamine

#### Praktilised harjutused
1. **Paigalduse kontrollimine**: Paigalda AZD ja kontrolli seda käsuga `azd version`
2. **Esimene juurutus**: Juuruta [kohalik Flask API](../../../examples/container-app/simple-flask-api) ning kontrolli selle tervisekontrolli ja CRUD-vastuseid; ära alusta arhiveeritud todo-mallidest
3. **Keskkonna seadistamine**: Konfigureeri oma esimesed keskkonnamuutujad
4. **Ressurssidega tutvumine**: Tutvu juurutatud ressurssidega Azure'i portaalis
5. **Arenduskeskkond**: Kontrolli `azd version` jaotises [arenduskonteiner](../docs/chapter-01-foundation/dev-containers.md); erista pildi järgu edukust loomisejärgsest seadistamisest ja interaktiivsest käivitamisest
6. **Puhastamise kontrollimine**: Vaata üle `azd down` valitud keskkonna puhul ja veendu, et selle ressursid kaovad; ära kustuta automaatselt ega puhasta uuesti kasutatavaid projekte

#### Hindamisküsimused
- Millised on AZD projekti põhikomponendid?
- Kuidas lähtestada mallist uus projekt?
- Mis vahe on `azd up` ja `azd deploy`?
- Kuidas hallata AZD abil mitut keskkonda?

---

### 2. peatükk: tehisintellektikeskne arendus (2. nädal)
**Kestus**: 4–5 tundi, sealhulgas töötuba | **Keerukus**: ⭐⭐

#### Õpieesmärgid
- Lõimi Microsoft Foundry teenused AZD töövoogudega
- Kasuta üldiselt kättesaadavat `microsoft.foundry` paketti koos AZD 1.37.0 või uuema versiooniga majutatud agentide arendamiseks
- Juuruta ja konfigureeri tehisintellektipõhiseid rakendusi
- Mõista RAG-i (otsingu abil täiendatud genereerimine) teostusmustreid
- Halda tehisintellekti mudelite juurutusi ja skaleerimist

#### Omandatavad põhimõisted
- Microsoft Foundry Models teenuse lõimimine ja API haldamine
- AI Searchi konfigureerimine ja vektorindekseerimine
- Mudelite juurutamise strateegiad ja võimsuse planeerimine
- Tehisintellektirakenduste seire ja jõudluse optimeerimine
- Kohalik Agent Inspector võrrelduna pilvejälgede, lähtekoodi juurutamise ja versioonihalduses olevate hindamisvaradega

#### Praktilised harjutused
1. **Paroolivaba vestlus**: Järgi juhiseid [kohaliku vestluse CLI](../../../examples/azure-openai-chat) ressursside eraldamiseks ning sünteetilise vastuse ja vestlusajaloo kontrollimiseks
2. **Valikuline RAG-projekt**: Vaata üle [Search + OpenAI juurutusplaan](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) enne genereeritud dokumentide indekseerimist; taustaprogrammi pildi järk ei tõenda, et kogu rakendus töötab
3. **Mudeli konfigureerimine**: Seadista mitu eri otstarbega tehisintellekti mudelit
4. **Tehisintellekti seire**: Rakenda tehisintellekti töökoormuste jaoks Application Insights
5. **Majutatud agent, üldiselt kättesaadav**: Järgi juhiseid [majutatud agendi läbikäik](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); võrdle kohalikke ja pilvevastuseid, vaata hindamistulemust ning kontrolli puhastamise eest vastutajat

#### Hindamisküsimused
- Kuidas konfigureerida Microsoft Foundry Models teenuseid AZD mallis?
- Millised on RAG-arhitektuuri põhikomponendid?
- Kuidas hallata tehisintellekti mudeli võimsust ja skaleerimist?
- Millised seiremõõdikud on tehisintellektirakenduste puhul olulised?
- Millised laiendused on kaasatud `microsoft.foundry`, ja miks paigaldatakse hindamistööriistad eraldi?
- Miks tekitavad kohaliku agendi testid endiselt Azure'i mudelitasusid?
- Mida `azd down` jätab alles, kui kasutad olemasolevat Foundry projekti uuesti?
- Miks ei tõesta töötav kohalik vestluse CLI, et majutatud agent või RAG-rakendus on juurutatud?

---

### 3. peatükk: konfigureerimine ja autentimine (3. nädal)
**Kestus**: 90–150 minutit, sealhulgas lõimimise harjutus | **Keerukus**: ⭐⭐

#### Õpieesmärgid
- Omanda keskkonna konfigureerimise ja haldamise strateegiad
- Rakenda turvalisi autentimismustreid ja hallatavat identiteeti
- Korralda ressursid sobivate nimetamistavade abil
- Konfigureeri mitme keskkonnaga juurutused (dev, staging, prod)

#### Omandatavad põhimõisted
- Keskkondade hierarhia ja konfiguratsiooni ülimuslikkus
- Hallatav identiteet ja teenusepõhise identiteedi autentimine
- Key Vaulti lõimimine saladuste haldamiseks
- Keskkonnapõhine parameetrite haldamine

#### Praktilised harjutused
1. **Mitme keskkonna seadistamine**: Konfigureeri dev-, staging- ja prod-keskkonnad
2. **Turbekonfiguratsioon**: Rakenda hallatava identiteedi autentimine
3. **Saladuste haldamine**: Lõimi tundlike andmete jaoks Azure Key Vault
4. **Parameetrite haldamine**: Loo keskkonnapõhised konfiguratsioonid

#### Hindamisküsimused
- Kuidas konfigureerida AZD abil eri keskkondi?
- Mis eelised on hallatava identiteedi kasutamisel teenusepõhise identiteedi asemel?
- Kuidas hallata rakenduse saladusi turvaliselt?
- Milline on AZD konfiguratsioonihierarhia?

---

### 4. peatükk: taristu koodina ja juurutamine (4.–5. nädal)
**Kestus**: 2–3 tundi lugemiseks; arvesta lisaks juurutamiseks kuluva ajaga | **Keerukus**: ⭐⭐⭐

#### Õpieesmärgid
- Loo ja kohanda Bicepi taristumalle
- Rakenda täiustatud juurutusmustreid ja töövooge
- Mõista ressursside ettevalmistamise strateegiaid
- Kavanda skaleeritavaid mitme teenusega arhitektuure

- Juuruta konteinerrakendusi Azure Container Appsi ja AZD abil


#### Omandatavad põhimõisted
- Bicepi mallide struktuur ja head tavad
- Ressursside sõltuvused ja juurutamise järjekord
- Parameetrifailid ja mallide modulaarsus
- Kohandatud hook'id ja juurutamise automatiseerimine
- Konteinerrakenduste juurutusmustrid (kiirkäivitus, tootmiskeskkond, mikroteenused)

#### Praktilised harjutused
1. **Kohandatud malli loomine**: Loo mitme teenusega rakenduse mall
2. **Bicepi valdamine**: Loo modulaarseid ja korduskasutatavaid taristukomponente
3. **Juurutamise automatiseerimine**: Rakenda juurutamiseelseid/ja -järgseid hook'e
4. **Arhitektuuri kavandamine**: Juuruta keerukas mikroteenuste arhitektuur
5. **Konteinerrakenduse juurutamine**: Juuruta [lihtne Flask API](../../../examples/container-app/simple-flask-api) ja [mikroteenuste arhitektuuri](../../../examples/container-app/microservices) näited AZD abil

#### Hindamisküsimused
- Kuidas luua AZD jaoks kohandatud Bicepi malle?
- Millised on taristukoodi korraldamise head tavad?
- Kuidas hallata mallides ressursside sõltuvusi?
- Millised juurutusmustrid toetavad seisakuta uuendusi?

---

### 5. peatükk: mitme agendiga tehisintellektilahendused (6.–7. nädal)
**Kestus**: 2–3 tundi | **Keerukus**: ⭐⭐⭐⭐

#### Õpieesmärgid
- Kavanda ja teosta mitme agendiga tehisintellektiarhitektuure
- Korralda agentide koostööd ja suhtlust
- Selgita välja tootmiskeskkonna jaoks vajalik teostus- ja seiretöö
- Mõista agentide spetsialiseerumist ja töövoomustreid
- Lõimi mitme agendiga lahenduse osana konteineripõhiseid mikroteenuseid

#### Omandatavad põhimõisted
- Mitme agendiga arhitektuurimustrid ja kujunduspõhimõtted
- Agentide suhtlusprotokollid ja andmevoog
- Tehisintellekti agentide koormuse tasakaalustamise ja skaleerimise strateegiad
- Mitme agendiga süsteemide seire tootmiskeskkonnas
- Teenustevaheline suhtlus konteinerkeskkondades

#### Praktilised harjutused
1. **Jaemüügi arhitektuuri ülevaatus**: Analüüsi jaemüügi lahendusjoonist ja selgita välja, millised rakendusekomponendid tuleb enne juurutamist valmis teha
2. **Agentide kavandamine**: Määra Customer- ja Inventory-agendi käitumine teostustööna; jaemüügi konteinerid ei sisalda agendikoodi
3. **Arhitektuuri skaleerimine**: Koosta koormuse tasakaalustamise ja tõrkesiirde testid, selle asemel et eeldada, et need on juba olemas
4. **Tootmiskeskkonna seire**: Määra seire- ja teavitamisnõuded; Application Insightsi ettevalmistamine ei lisa rakendusele seireinstrumentatsiooni
5. **Mikroteenuste lõimimine**: Laienda näidet [mikroteenuste arhitektuur](../../../examples/container-app/microservices) agendipõhiste töövoogude toetamiseks
6. **Valikuline mudeli suitsutest**: Vaata jaemüügi [sünteetilise järeldamise kontrollijat](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) pärast eraldi heaks kiidetud ressursside ettevalmistamist; vajalikud on kõik neli juurutust ning mudeli järeldamine ei ole agentide otsast lõpuni test

#### Hindamisküsimused
- Kuidas kavandada tõhusaid mitme agendi suhtlusmustreid?
- Millised on tehisintellekti agentide töökoormuste skaleerimise peamised kaalutlused?
- Kuidas seirata ja siluda mitme agendiga tehisintellektisüsteeme?
- Millised tootmismustrid tagavad tehisintellekti agentide töökindluse?

---

### 6. peatükk: juurutuseelne valideerimine ja planeerimine (8. nädal)
**Kestus**: 2–4 tundi lugemiseks; arvesta kohandatud laboritööks lisajaga | **Keerukus**: ⭐⭐

#### Õpieesmärgid
- Tee põhjalikku võimsuse planeerimist ja valideeri ressursse
- Vali kulutõhususe tagamiseks optimaalsed Azure'i SKU-d
- Rakenda automaatseid juurutuseelseid kontrolle ja valideerimist
- Planeeri juurutusi kulude optimeerimise strateegiaid kasutades

#### Omandatavad põhimõisted
- Azure'i ressursikvoodid ja võimsuspiirangud
- SKU valikukriteeriumid ja kulude optimeerimine
- Automaatsed valideerimisskriptid ja testimine
- Juurutuse planeerimine ja riskihindamine

#### Praktilised harjutused
1. **Võimsuse analüüs**: Analüüsi oma rakenduste ressursivajadusi
2. **SKU optimeerimine**: Võrdle ja vali kulutõhusad teenusetasemed
3. **Valideerimise automatiseerimine**: Rakenda juurutuseelse kontrolli skripte
4. **Kulude planeerimine**: Koosta juurutuse kuluhinnangud ja eelarved

#### Hindamisküsimused
- Kuidas valideerida Azure'i võimsust enne juurutamist?
- Millised tegurid mõjutavad SKU valimise otsuseid?
- Kuidas automatiseerida juurutuseelset valideerimist?
- Millised strateegiad aitavad juurutuskulusid optimeerida?
- Miks võib ARM-i valideerimine ja saadaolev mudelikvoot olla korras, kuid teenus keelduda siiski ressursside ettevalmistamisest?
- Mida tuleks teha, kui Azure teatab kontotaseme ressursside ettevalmistamise piirangust, mitte võimsuse puudujäägist?

---

### 7. peatükk: tõrkeotsing ja silumine (9. nädal)
**Kestus**: 1–1,5 tundi | **Keerukus**: ⭐⭐

#### Õpieesmärgid
- Arenda AZD juurutuste süstemaatilisi silumisvõtteid
- Lahenda levinud juurutus- ja konfiguratsiooniprobleeme
- Siluge tehisintellektiga seotud probleeme ja jõudlusmuresid
- Rakenda seiret ja teavitusi probleemide ennetavaks tuvastamiseks

#### Omandatavad põhimõisted
- Diagnostikameetodid ja logimisstrateegiad
- Levinud tõrkemustrid ja nende lahendused
- Jõudluse seire ja optimeerimine
- Intsidentidele reageerimise ja taastamise protseduurid

#### Praktilised harjutused
1. **Diagnostikaoskused**: Harjuta tahtlikult rikkis juurutustega
2. **Logide analüüs**: Kasuta Azure Monitori ja Application Insightsi tõhusalt
3. **Jõudluse häälestamine**: Optimeeri aeglase jõudlusega rakendusi
4. **Taastamisprotseduurid**: Rakenda varundus- ja avariitaaste lahendusi
5. **Tõrgete turvaline käsitlemine**: Eemalda privaatsetest diagnostikaandmetest tundlik teave; teenusepoolsest ressursside ettevalmistamise piirangust teavita Azure'i tuge ning ära püüa sellest mööda minna identiteete, piirkondi või API-sid muutes

#### Hindamisküsimused
- Millised on kõige levinumad AZD juurutustõrked?
- Kuidas siluda autentimis- ja õiguste probleeme?
- Millised seirestrateegiad aitavad tootmiskeskkonna probleeme ennetada?
- Kuidas optimeerida Azure'i rakenduse jõudlust?

---

### 8. peatükk: tootmis- ja ettevõttemustrid (10.–11. nädal)
**Kestus**: 2–3 tundi | **Keerukus**: ⭐⭐⭐⭐

#### Õpieesmärgid
- Rakenda ettevõtte tasemel juurutusstrateegiaid
- Kavanda turbemustreid ja vastavusraamistikke
- Kehtesta seire, haldus ja kulude juhtimine
- Loo skaleeritavad CI/ja CD-konveierid AZD lõiminguga
- Rakenda konteinerrakenduste tootmiskeskkonda juurutamise häid tavasid (turve, seire, kulud, CI/CD)

#### Omandatavad põhimõisted
- Ettevõtte turbe- ja vastavusnõuded
- Haldusraamistikud ja poliitikate rakendamine
- Täiustatud seire ja kulude haldamine
- CI/ja CD lõimimine ning automaatsed juurutuskonveierid
- Sinise-rohelise ja kanaarilinnu juurutusstrateegiad konteineripõhiste töökoormuste jaoks

#### Praktilised harjutused
1. **Ettevõtte turve**: Rakenda põhjalikke turbemustreid
2. **Haldusraamistik**: Seadista Azure Policy ja ressursihaldus
3. **Täiustatud seire**: Loo armatuurlaudu ja automaatseid teavitusi
4. **CI/ja CD lõimimine**: Loo automaatsed juurutuskonveierid
5. **Tootmiskeskkonna Container Apps**: Rakendage turvet, seiret ja kulude optimeerimist [Mikroteenuste arhitektuur](../../../examples/container-app/microservices) näite puhul

#### Hindamisküsimused
- Kuidas rakendada AZD juurutustes ettevõttetaseme turvet?
- Millised juhtimismustrid tagavad nõuetele vastavuse ja kulude kontrolli?
- Kuidas kavandada tootmissüsteemidele skaleeritavat seiret?
- Millised CI/CD-mustrid sobivad AZD töövoogudega kõige paremini?

#### Õpieesmärgid
- Mõista Azure Developer CLI põhialuseid ja põhimõisteid
- Paigaldada ja konfigureerida azd edukalt oma arenduskeskkonnas
- Teha esimene juurutus olemasoleva malli abil
- Tutvuda azd projekti struktuuriga ja mõista selle põhikomponente

#### Olulised mõisted
- Mallid, keskkonnad ja teenused
- azure.yaml konfiguratsiooni struktuur
- azd põhikäsud (init, up, down, deploy)
- Taristu koodina põhimõtted
- Azure autentimine ja autoriseerimine

#### Praktilised harjutused

**Harjutus 1.1: paigaldamine ja seadistamine**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Harjutus 1.2: esimene juurutus**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Harjutus 1.3: projekti struktuuri analüüs**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Enesehindamise küsimused
1. Millised on azd arhitektuuri kolm põhimõistet?
2. Mis otstarve on failil azure.yaml?
3. Kuidas aitavad keskkonnad hallata erinevaid juurutamise sihtkohti?
4. Milliseid autentimismeetodeid saab azd-ga kasutada?
5. Mis juhtub, kui käivitate esimest korda `azd up` ?

---

## Edenemise jälgimise ja hindamise raamistik
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Harjutus 2.2: täpsem konfigureerimine**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Harjutus 2.3: turbekonfiguratsioon**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Enesehindamise küsimused
1. Kuidas käsitleb azd keskkonnamuutujate prioriteetsust?
2. Mis on juurutuskäivitid ja millal neid kasutada?
3. Kuidas konfigureerida eri keskkondade jaoks erinevaid SKU-sid?
4. Millised on eri autentimismeetodite turvamõjud?
5. Kuidas hallata saladusi ja tundlikke konfiguratsiooniandmeid?

### Moodul 3: juurutamine ja ettevalmistamine (4. nädal)

#### Õpieesmärgid
- Omandada juurutamise töövood ja head tavad
- Mõista Bicepi mallide abil taristut koodina
- Rakendada keerukaid mitme teenusega arhitektuure
- Optimeerida juurutamise jõudlust ja töökindlust

#### Olulised mõisted
- Bicepi mallide struktuur ja moodulid
- Ressursside sõltuvused ja järjestus
- Juurutusstrateegiad (sinine-roheline juurutus, jooksvalt uuendamine)
- Mitme regiooniga juurutused
- Andmebaaside migreerimine ja andmehaldus

#### Praktilised harjutused

**Harjutus 3.1: kohandatud taristu**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Harjutus 3.2: mitme teenusega rakendus**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Harjutus 3.3: andmebaasi integreerimine**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Enesehindamise küsimused
1. Millised on Bicepi kasutamise eelised ARM-mallide ees?
2. Kuidas käsitleda andmebaaside migreerimist azd juurutustes?
3. Millised strateegiad võimaldavad juurutamist ilma katkestuseta?
4. Kuidas hallata teenustevahelisi sõltuvusi?
5. Mida tuleb mitme regiooniga juurutuste puhul arvesse võtta?

### Moodul 4: juurutuseelne valideerimine (5. nädal)

#### Õpieesmärgid
- Rakendada põhjalikke juurutuseelseid kontrolle
- Omandada võimsuse planeerimine ja ressursside valideerimine
- Mõista SKU valimist ja kulude optimeerimist
- Luua automatiseeritud valideerimistorustikke

#### Olulised mõisted
- Azure'i ressursikvoodid ja piirangud
- SKU valimise kriteeriumid ja kulumõjud
- Automatiseeritud valideerimisskriptid ja tööriistad
- Võimsuse planeerimise metoodikad
- Jõudlustestimine ja optimeerimine

#### Praktilised harjutused

**Harjutus 4.1: võimsuse planeerimine**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Harjutus 4.2: juurutuseelne kontroll**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Harjutus 4.3: SKU optimeerimine**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Enesehindamise küsimused
1. Millised tegurid peaksid mõjutama SKU valimise otsuseid?
2. Kuidas valideerida Azure'i ressursside saadavust enne juurutamist?
3. Millised on juurutuseelse kontrollisüsteemi põhikomponendid?
4. Kuidas hinnata ja kontrollida juurutuskulusid?
5. Milline seire on võimsuse planeerimiseks hädavajalik?

### Moodul 5: tõrkeotsing ja silumine (6. nädal)

#### Õpieesmärgid
- Omandada süstemaatilised tõrkeotsingu meetodid
- Arendada oskusi keerukate juurutusprobleemide silumiseks
- Rakendada põhjalik seire ja häirete teavitus
- Luua intsidentidele reageerimise ja taastamise protseduurid

#### Olulised mõisted
- Levinud juurutustõrgete mustrid
- Logide analüüsi ja seostamise meetodid
- Jõudluse seire ja optimeerimine
- Turvaintsidentide tuvastamine ja neile reageerimine
- Taastamine katastroofi korral ja talitluspidevus

#### Praktilised harjutused

**Harjutus 5.1: tõrkeotsingu olukorrad**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Harjutus 5.2: seire rakendamine**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Harjutus 5.3: intsidentidele reageerimine**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Enesehindamise küsimused
1. Milline on azd juurutuste tõrkeotsingu süstemaatiline lähenemine?
2. Kuidas seostada logisid mitme teenuse ja ressursi lõikes?
3. Millised seiremõõdikud on probleemide varajaseks tuvastamiseks kõige olulisemad?
4. Kuidas rakendada tõhusaid katastroofijärgse taastamise protseduure?
5. Millised on intsidendile reageerimise plaani põhikomponendid?

### Moodul 6: edasijõudnute teemad ja head tavad (7.–8. nädal)

#### Õpieesmärgid
- Rakendada ettevõttetaseme juurutusmustreid
- Omandada CI/CD integreerimine ja automatiseerimine
- Arendada kohandatud malle ja panustada kogukonna töösse
- Mõista täiustatud turbe- ja nõuetele vastavuse nõudeid

#### Olulised mõisted
- CI/CD torujuhtme integreerimise mustrid
- Kohandatud mallide arendamine ja levitamine
- Ettevõtte juhtimine ja nõuetele vastavus
- Täiustatud võrgu- ja turbekonfiguratsioonid
- Jõudluse optimeerimine ja kulude haldus

#### Praktilised harjutused

**Harjutus 6.1: CI/CD integreerimine**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Harjutus 6.2: kohandatud mallide arendamine**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Harjutus 6.3: ettevõttetaseme rakendus**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Enesehindamise küsimused
1. Kuidas integreerida azd olemasolevatesse CI/CD töövoogudesse?
2. Mida tuleb kohandatud mallide arendamisel arvesse võtta?
3. Kuidas rakendada azd juurutustes juhtimist ja nõuetele vastavust?
4. Millised on ettevõttemastaabis juurutamise head tavad?
5. Kuidas panustada tõhusalt azd kogukonna töösse?

## Praktilised projektid

### Projekt 1: isiklik portfoolioleht
**Keerukus**: Algaja  
**Kestus**: 1–2 nädalat

Looge ja juurutage isiklik portfoolioleht, kasutades järgmist:
- Staatilise veebisaidi majutus Azure Storage'is
- Kohandatud domeeni seadistamine
- CDN-i integreerimine üleilmse jõudluse tagamiseks
- Automatiseeritud juurutustorustik

**Tulemid**:
- Azure'is juurutatud toimiv veebisait
- Kohandatud azd mall portfoolio juurutamiseks
- Juurutusprotsessi dokumentatsioon
- Kulude analüüs ja optimeerimissoovitused

### Projekt 2: ülesannete haldamise rakendus
**Keerukus**: Kesktase  
**Kestus**: 2–3 nädalat

Looge täisvirna ülesannete haldamise rakendus, milles on:
- Reacti kasutajaliides, mis on juurutatud App Service'i
- Node.js API taustateenus koos autentimisega
- PostgreSQL-i andmebaas koos migreerimistega
- Application Insightsi seire

**Tulemid**:
- Täielik rakendus koos kasutajate autentimisega
- Andmebaasi skeem ja migreerimisskriptid
- Seire armatuurlauad ja häirereeglid
- Mitme keskkonna juurutuse konfiguratsioon

### Projekt 3: mikroteenustel põhinev e-kaubanduse platvorm
**Keerukus**: Edasijõudnu  
**Kestus**: 4–6 nädalat

Kavandage ja juurutage mikroteenustel põhinev e-kaubanduse platvorm:
- Mitu API-teenust (kataloog, tellimused, maksed, kasutajad)
- Sõnumijärjekorra integreerimine Service Busiga
- Redise vahemälu jõudluse optimeerimiseks
- Põhjalik logimine ja seire

**Viitenäide**: Vaadake [Mikroteenuste arhitektuuri](../../../examples/container-app/microservices) kahe teenusega õppenäite ja juurutusjuhendi saamiseks. Järjekorrad, püsisalvestus, autentimine, maksete töötlemine ja tootmiskeskkonna tugevdamine on eraldi projektitööd.

**Tulemid**:
- Täielik mikroteenuste arhitektuur
- Teenustevahelise suhtluse mustrid
- Jõudlustestimine ja optimeerimine
- Tootmiskeskkonna jaoks valmis turberakendus

## Hindamine ja sertifitseerimine

### Teadmiste kontroll

Pärast iga moodulit tehke järgmised hindamised:

**Mooduli 1 hindamine**: Põhimõisted ja paigaldamine
- Valikvastustega küsimused põhimõistete kohta
- Praktilised paigaldus- ja seadistamisülesanded
- Lihtne juurutusharjutus

**Mooduli 2 hindamine**: Konfigureerimine ja keskkonnad
- Keskkondade haldamise olukorrad
- Konfiguratsiooni tõrkeotsingu harjutused
- Turbekonfiguratsiooni rakendamine

**Mooduli 3 hindamine**: Juurutamine ja ettevalmistamine
- Taristu kavandamise ülesanded
- Mitme teenuse juurutamise olukorrad
- Jõudluse optimeerimise harjutused

**Mooduli 4 hindamine**: Juurutuseelne valideerimine
- Võimsuse planeerimise juhtumiuuringud
- Kulude optimeerimise olukorrad
- Valideerimistorustiku rakendamine

**Mooduli 5 hindamine**: Tõrkeotsing ja silumine
- Probleemide diagnoosimise harjutused
- Seire rakendamise ülesanded
- Intsidentidele reageerimise simulatsioonid

**Mooduli 6 hindamine**: Edasijõudnute teemad
- CI/CD torujuhtme kavandamine
- Kohandatud mallide arendamine
- Ettevõtte arhitektuuri olukorrad

### Lõplik lõputööprojekt

Kavandage ja rakendage terviklik lahendus, mis tõendab kõigi mõistete valdamist:

**Nõuded**:
- Mitmekihiline rakenduse arhitektuur
- Mitu juurutuskeskkonda
- Põhjalik seire ja häirete teavitus
- Turbe ja nõuetele vastavuse rakendamine
- Kulude optimeerimine ja jõudluse häälestamine
- Täielik dokumentatsioon ja tegevusjuhendid

**Hindamiskriteeriumid**:
- Tehnilise teostuse kvaliteet
- Dokumentatsiooni täielikkus
- Turbe ja heade tavade järgimine
- Jõudluse ja kulude optimeerimine
- Tõrkeotsingu ja seire tõhusus

## Õppematerjalid ja viited

### Ametlik dokumentatsioon
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicepi dokumentatsioon](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure'i arhitektuurikeskus](https://learn.microsoft.com/en-us/azure/architecture/)

### Kogukonna materjalid
- [AZD mallide galerii](https://azure.github.io/awesome-azd/)
- [Azure-Samplesi GitHubi organisatsioon](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHubi hoidla](https://github.com/Azure/azure-dev)

### Harjutuskeskkonnad
- [Azure'i tasuta konto](https://azure.microsoft.com/free/)
- [Azure DevOpsi tasuta kasutustase](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Lisatööriistad
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Toolsi laienduste komplekt](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Soovitused õppekava koostamiseks

### Täiskoormusega õpe (8 nädalat)
- **1.–2. nädal**: moodulid 1–2 (Alustamine, konfigureerimine)
- **3.–4. nädal**: moodulid 3–4 (Juurutamine, juurutuseelne etapp)
- **5.–6. nädal**: moodulid 5–6 (Tõrkeotsing, edasijõudnute teemad)
- **7.–8. nädal**: Praktilised projektid ja lõpphindamine

### Osakoormusega õpe (16 nädalat)
- **1.–4. nädal**: moodul 1 (Alustamine)
- **5.–7. nädal**: moodul 2 (Konfigureerimine ja keskkonnad)
- **8.–10. nädal**: moodul 3 (Juurutamine ja ettevalmistamine)
- **11.–12. nädal**: moodul 4 (Juurutuseelne valideerimine)
- **13.–14. nädal**: moodul 5 (Tõrkeotsing ja silumine)
- **15.–16. nädal**: moodul 6 (Edasijõudnute teemad ja hindamine)

---

## Edenemise jälgimise ja hindamise raamistik

### Peatükkide läbimise kontrollnimekiri

Jälgige oma edenemist igas peatükis järgmiste mõõdetavate tulemuste abil:

#### 📚 Peatükk 1: alused ja kiire alustamine
- [ ] **Paigaldamine lõpetatud**: AZD on teie platvormile paigaldatud ja kontrollitud
- [ ] **Esimene juurutus**: todo-nodejs-mongo mall on edukalt juurutatud
- [ ] **Keskkonna seadistamine**: Esimesed keskkonnamuutujad on konfigureeritud
- [ ] **Ressurssidega tutvumine**: Tutvusite Azure'i portaalis juurutatud ressurssidega
- [ ] **Käskude valdamine**: AZD põhikäskude kasutamine on käpas

#### 🤖 Peatükk 2: tehisintellektikeskne arendus  
- [ ] **Tehisintellekti malli juurutamine**: azure-search-openai-demo on edukalt juurutatud
- [ ] **RAG-i rakendamine**: Dokumentide indekseerimine ja otsing on konfigureeritud
- [ ] **Mudelite konfigureerimine**: Seadistasite mitu eri otstarbega tehisintellekti mudelit
- [ ] **Tehisintellekti seire**: Rakendasite tehisintellekti töökoormuste jaoks Application Insightsi
- [ ] **Jõudluse optimeerimine**: Häälestasite tehisintellekti rakenduse jõudlust

#### ⚙️ Peatükk 3: konfigureerimine ja autentimine
- [ ] **Mitme keskkonna seadistamine**: Arendus-, testimis- ja tootmiskeskkonnad on konfigureeritud
- [ ] **Turbe rakendamine**: Seadistasite hallatava identiteedi autentimise
- [ ] **Saladuste haldamine**: Integreerisite tundlike andmete jaoks Azure Key Vaulti
- [ ] **Parameetrite haldamine**: Lõite keskkonnapõhised konfiguratsioonid
- [ ] **Autentimise valdamine**: Rakendasite turvalise juurdepääsu mustrid

#### 🏗️ Peatükk 4: taristu koodina ja juurutamine
- [ ] **Kohandatud malli loomine**: Lõite mitme teenusega rakenduse malli
- [ ] **Bicepi valdamine**: Lõite moodulpõhised korduskasutatavad taristukomponendid
- [ ] **Juurutamise automatiseerimine**: Rakendasite juurutuseelsed/ja -järgsed käivitid
- [ ] **Arhitektuuri kavandamine**: Juurutasite keeruka mikroteenuste arhitektuuri
- [ ] **Mallide optimeerimine**: Optimeerisite malle jõudluse ja kulude seisukohast

#### 🎯 Peatükk 5: mitme agendiga tehisintellektilahendused
- [ ] **Jaemüügi arhitektuuri ülevaatus**: Tuvastasite puuduvad rakenduse komponendid ning kavandasite nende rakendamise ja valideerimise
- [ ] **Agentide kohandamine**: Muutsite Customeri ja Inventory agendi käitumist
- [ ] **Arhitektuuri skaleerimine**: Rakendasite koormuse tasakaalustamise ja automaatse skaleerimise
- [ ] **Tootmiskeskkonna seire**: Seadistasite põhjaliku seire ja häirete teavituse
- [ ] **Jõudluse häälestamine**: Optimeerisite mitme agendiga süsteemi jõudlust

#### 🔍 Peatükk 6: juurutuseelne valideerimine ja planeerimine
- [ ] **Mahutavuse analüüs**: Analüüsiti rakenduste ressursivajadusi
- [ ] **SKU-de optimeerimine**: Valiti kulutõhusad teenusetasemed
- [ ] **Valideerimise automatiseerimine**: Rakendati juurutamiseelseid kontrollskripte
- [ ] **Kulude planeerimine**: Koostati juurutuskulude hinnangud ja eelarved
- [ ] **Riskianalüüs**: Tuvastati ja maandati juurutamisega seotud riskid

#### 🚨 Peatükk 7: Tõrkeotsing ja silumine
- [ ] **Diagnostikaoskused**: Siluti edukalt tahtlikult vigaseks muudetud juurutusi
- [ ] **Logide analüüs**: Kasutati tõhusalt Azure Monitori ja Application Insightsi
- [ ] **Jõudluse häälestamine**: Optimeeriti aeglaselt töötavaid rakendusi
- [ ] **Taastetoimingud**: Rakendati varundus- ja avariitaaste lahendused
- [ ] **Seire seadistamine**: Loodi ennetav seire ja häirete edastamine

#### 🏢 Peatükk 8: Tootmis- ja ettevõttemustrid
- [ ] **Ettevõtte turvalisus**: Rakendati terviklikud turvamustrid
- [ ] **Juhtimisraamistik**: Seadistati Azure Policy ja ressursihaldus
- [ ] **Täiustatud seire**: Loodi armatuurlauad ja automatiseeritud häirete edastamine
- [ ] **CI/CD-integratsioon**: Koostati automatiseeritud juurutustorud
- [ ] **Vastavuse tagamine**: Täideti ettevõtte vastavusnõuded

### Õpiteekond ja vahe-eesmärgid

#### 1.–2. nädal: vundamendi rajamine
- **Vahe-eesmärk**: Juurutada esimene tehisintellektirakendus AZD abil
- **Valideerimine**: Töötav rakendus, millele pääseb ligi avaliku URL-i kaudu
- **Oskused**: AZD põhitöövood ja tehisintellektiteenuste integreerimine

#### 3.–4. nädal: konfiguratsiooni valdamine
- **Vahe-eesmärk**: Mitme keskkonna juurutamine turvalise autentimisega
- **Valideerimine**: Sama rakendus juurutatud keskkonda dev/staging/prod
- **Oskused**: Keskkondade haldus ja turvalisuse rakendamine

#### 5.–6. nädal: taristu asjatundlikkus
- **Vahe-eesmärk**: Kohandatud mall keeruka, mitmest teenusest koosneva rakenduse jaoks
- **Valideerimine**: Teine meeskonnaliige juurutas korduskasutatava malli
- **Oskused**: Bicepi valdamine ja taristu automatiseerimine

#### 7.–8. nädal: täiustatud tehisintellekti rakendamine
- **Vahe-eesmärk**: Tootmiskõlblik mitme agendiga tehisintellektilahendus
- **Valideerimine**: Seirega süsteem, mis tuleb toime reaalse koormusega
- **Oskused**: Mitme agendi orkestreerimine ja jõudluse optimeerimine

#### 9.–10. nädal: tootmisvalmidus
- **Vahe-eesmärk**: Ettevõttetasemel juurutus koos täieliku vastavusega
- **Valideerimine**: Läbib turvaülevaatuse ja kulude optimeerimise auditi
- **Oskused**: Juhtimine, seire ja CI/CD-integratsioon

### Hindamine ja sertifitseerimine

#### Teadmiste valideerimise meetodid
1. **Praktilised juurutused**: Töötavad rakendused iga peatüki jaoks
2. **Koodiülevaatused**: Malli ja konfiguratsiooni kvaliteedi hindamine
3. **Probleemide lahendamine**: Tõrkeotsingu olukorrad ja lahendused
4. **Õpetamine kaaslastele**: Mõistete selgitamine teistele õppijatele
5. **Kogukonda panustamine**: Mallide või täiustuste jagamine

#### Tööalase arengu tulemused
- **Portfelliprojektid**: Õppejuurutused ja arhitektuuriharjutused; tootmisvalmidus eeldab eraldi rakendamist ja ülevaatust
- **Tehnilised oskused**: Valdkonna standarditele vastav AZD ja tehisintellekti juurutamise asjatundlikkus
- **Probleemide lahendamise oskus**: Iseseisev tõrkeotsing ja optimeerimine
- **Tunnustus kogukonnas**: Aktiivne osalemine Azure'i arendajate kogukonnas
- **Karjääri edendamine**: Oskused, mida saab vahetult rakendada pilve- ja tehisintellektiga seotud ametites

#### Edu mõõdikud
- **Juurutuste edukuse määr**: >95% juurutustest õnnestub
- **Tõrkeotsingule kuluv aeg**: <Levinud probleemide korral 30 minutit
- **Jõudluse optimeerimine**: Tõendatavad kulude ja jõudluse parandused
- **Turvaülevaatus**: Dokumenteerige kontrollmeetmed ja allesjäänud puudujäägid võrreldes oma organisatsiooni nõuetega; kursuse läbimine ei tõenda vastavust
- **Teadmiste edasiandmine**: Oskus teisi arendajaid juhendada

### Pidev õppimine ja kogukonna kaasatus

#### Hoia end kursis
- **Azure'i värskendused**: Jälgi Azure Developer CLI väljalaskemärkmeid
- **Kogukonnaüritused**: Osale Azure'i ja tehisintellekti arendajate üritustel
- **Dokumentatsioon**: Panusta kogukonna dokumentatsiooni ja näidete loomisse
- **Tagasiside**: Anna tagasisidet kursuse sisu ja Azure'i teenuste kohta

#### Karjääri arendamine
- **Professionaalne võrgustik**: Loo kontakte Azure'i ja tehisintellekti ekspertidega
- **Esinemisvõimalused**: Jaga õpitut konverentsidel või kohtumistel
- **Avatud lähtekoodiga projektidesse panustamine**: Panusta AZD mallidesse ja tööriistadesse
- **Mentorlus**: Juhenda teisi arendajaid nende AZD õpiteekonnal

---

**Peatükkide vahel liikumine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../README.md)
- **📖 Alusta õppimist**: [Peatükk 1: Alused ja kiirstart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Edusammude jälgimine**: Jälgi oma edenemist põhjalikus kaheksapeatükilises õppesüsteemis
- **🤝 Kogukond**: [Azure Discord](https://discord.gg/microsoft-azure) toe ja arutelude jaoks

**Õpiedusammude jälgimine**: Kasuta seda struktureeritud juhendit Azure Developer CLI valdamiseks järkjärgulise ja praktilise õppe kaudu, mille tulemused on mõõdetavad ning millest on kasu ka tööalases arengus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->