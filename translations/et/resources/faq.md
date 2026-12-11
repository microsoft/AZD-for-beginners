# Korduma kippuvad küsimused (KKK)

**Abi peatükkide kaupa**
- **📚 Kursuse avaleht**: [AZD algajatele](../README.md)
- **🚆 Paigaldusprobleemid**: [1. peatükk: paigaldamine ja seadistamine](../docs/chapter-01-foundation/installation.md)
- **🤖 AI-ga seotud küsimused**: [2. peatükk: AI-põhine arendus](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 Tõrkeotsing**: [7. peatükk: tõrkeotsing ja silumine](../docs/chapter-07-troubleshooting/common-issues.md)

## Sissejuhatus

See põhjalik KKK annab vastused Azure Developer CLI (azd) ja Azure'i juurutamise kohta kõige sagedamini esitatavatele küsimustele. Leia kiiresti lahendusi levinud probleemidele, tutvu parimate tavadega ning saa selgust azd mõistete ja töövoogude kohta.

## Õpieesmärgid

Seda KKK-d läbi vaadates saad:
- kiired vastused Azure Developer CLI levinud küsimustele ja probleemidele
- mõista praktilise küsimuste ja vastuste vormi abil põhimõisteid ja terminoloogiat
- leida lahendusi sagedastele probleemidele ja tõrkeolukordadele
- õppida optimeerimise kohta korduma kippuvate küsimuste kaudu parimaid tavasid
- avastada eksperditaseme küsimuste kaudu täpsemaid funktsioone ja võimalusi
- leida tõhusalt juhiseid kulude, turvalisuse ja juurutusstrateegia kohta

## Õpitulemused

Seda KKK-d regulaarselt kasutades oskad:
- lahendada esitatud lahenduste abil iseseisvalt levinud Azure Developer CLI probleeme
- teha teadlikke otsuseid juurutusstrateegiate ja konfiguratsioonide kohta
- mõista azd seost teiste Azure'i tööriistade ja teenustega
- rakendada kogukonna kogemustel ja ekspertide soovitustel põhinevaid parimaid tavasid
- tõrkeotsida tõhusalt autentimise, juurutamise ja konfiguratsiooniga seotud probleeme
- optimeerida kulusid ja jõudlust KKK ülevaadete ja soovituste abil

## Sisukord

- [Alustamine](#getting-started)
- [Autentimine ja juurdepääs](#authentication--access)
- [Mallid ja projektid](#templates--projects)
- [Juurutamine ja taristu](#deployment--infrastructure)
- [Konfiguratsioon ja keskkonnad](#configuration--environments)
- [Tõrkeotsing](#troubleshooting)
- [Kulud ja arveldamine](#cost--billing)
- [Parimad tavad](#best-practices)
- [Täpsemad teemad](#advanced-topics)

---

## Alustamine

### K: Mis on Azure Developer CLI (azd)?
**V**: Azure Developer CLI (azd) on arendajatele suunatud käsureatööriist, mis kiirendab rakenduse kohalikust arenduskeskkonnast Azure'i viimise protsessi. See pakub mallide kaudu parimaid tavasid ja aitab kogu juurutuse elutsükli vältel.

### K: Mille poolest erineb azd Azure CLI-st?
**V**: 
- **Azure CLI**: Üldotstarbeline tööriist Azure'i ressursside haldamiseks
- **azd**: Arendajatele suunatud tööriist rakenduste juurutamise töövoogude jaoks
- azd-l on oma autentimis- ja juurutustöövoog; Azure CLI on eraldiseisev, täiendav tööriist
- azd sisaldab malle, keskkondade haldust ja juurutuse automatiseerimist

### K: Kas azd kasutamiseks peab Azure CLI olema installitud?
**V**: AZD põhivoogude jaoks mitte. Autendi käsuga `azd auth login`. Installi Azure CLI eraldi, kui malli hook või harjutus käivitab selgesõnaliselt `az` käske.

### K: Milliseid programmeerimiskeeli azd toetab?
**V**: azd ei sõltu programmeerimiskeelest. See töötab järgmistega:
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- Staatilised veebisaidid
- Konteineritesse paigutatud rakendused

### K: Kas saan azd kasutada olemasolevate projektidega?
**V**: Jah! Võid kas:
1. kasutada käsku `azd init` azd konfiguratsiooni lisamiseks olemasolevatele projektidele
2. kohandada olemasolevad projektid azd malli struktuurile vastavaks
3. luua olemasoleva arhitektuuri põhjal kohandatud malle

### K: Mis muutus Foundry laienduse üldkättesaadavaks saamisel?
**V**: laienduspaketi `microsoft.foundry` versiooniks sai 1.0 ning see muutus üldkättesaadavaks 5. novembril 2026. AZD 1.37.0 ja uuema versiooniga kasuta käsku `azd ext install microsoft.foundry` seitsme põhilaienduse installimiseks agentide, ühenduste, inspektori, projektide, rutiinide, oskuste ja tööriistakastide jaoks. See ei ole uus käsuruum ning selle komponente versioonitakse üksteisest sõltumatult. Hindamised, andmestikud, peenhäälestus ja kohandatud mudelid installitakse eraldi; valikulised eelvaatefunktsioonid ei muutu üldkättesaadavaks üksnes seetõttu, et laienduspakett on üldkättesaadav.

Juhendis [hostitud agendi samm-sammuline ülevaade](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) kasutatakse Python 3.13+ ja uv uusimat versiooni. `azd ai agent run` avab Agent Inspectori kohalikult, kuid mudelikutsed kasutavad endiselt Azure'i ja nendega kaasnevad kulud. Koodirežiim `azd deploy` laadib lähtekoodi kaugjärgus koostamiseks üles, ilma et oleks vaja kohalikku konteinerikoostet.

### K: Kas `azd down` eemaldab olemasolevast Foundry projektist hostitud agendi?
**V**: Kiirkäivitusjuhendis kirjeldatud olemasoleva projekti taaskasutamise korral mitte: projekt, hostitud agent ja muud ressursid jäävad alles. Eemalda soovimatud ressursid eraldi, ilma jagatud ressursse kustutamata. Kui keskkonnas loodi uus Foundry projekt, siis `azd down` kustutab selle ressursirühma ja kõik selles sisalduva. Enne kinnitamist vaata üle [puhastusjuhised](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) ja kustutamise kinnitusviibad.

---

## Autentimine ja juurdepääs

### K: Kuidas autentida Azure'iga azd abil?
**V**: Kasuta käsku `azd auth login` mis avab Azure'iga autentimiseks brauseriakna. CI/CD-stsenaariumides kasuta teenusepõhimõtteid või hallatavaid identiteete.

### K: Kas saan azd kasutada mitme Azure'i tellimusega?
**V**: Jah. Kasuta käsku `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` et määrata, millist tellimust iga keskkonna puhul kasutada.

### K: Milliseid õigusi vajan azd abil juurutamiseks?
**V**: Tavaliselt vajad järgmisi õigusi:
- **Contributor** roll ressursirühmas või tellimuses
- **User Access Administrator** kui juurutad ressursse, mille jaoks on vaja rollimääranguid
- Vajalikud konkreetsed õigused sõltuvad mallist ja juurutatavatest ressurssidest

### K: Kas saan azd kasutada CI/CD-konveierites?
**V**: Kindlasti! azd on loodud CI/CD-integratsiooni jaoks. Kasuta autentimiseks teenusepõhimõtteid ja määra konfiguratsiooniks keskkonnamuutujad.

### K: Kuidas hallata autentimist GitHub Actionsis?
**V**: Eelista töökoormuse identiteedi föderatsiooni (OIDC), mis on seadistatud käsuga `azd pipeline config`. Loodud töövoog installib AZD ja autendib AZD otse föderatiivse identiteediga. Ainult `azure/login` samm ei loo AZD sisselogimist. Olemasolevas töös tehtav sisselogimissamm on järgmine:
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

Loo ressursid või juuruta pärast sisselogimist, kui soovitud AZD keskkond, tellimus ja asukoht on seadistatud. Identiteedi föderatiivne mandaat peab usaldama töövoo hoidlat/viidet või GitHubi keskkonda ning selle Azure'i rollid peavad lubama soovitud toiminguid.

---

## Mallid ja projektid

### K: Kust leida azd malle?
**V**: 
- Ametlikud ja kogukonna mallid: [Awesome AZD](https://azure.github.io/awesome-azd/)
- Kogukonna mallid: otsi GitHubist märksõna „azd-template“
- Kasuta käsku `azd template list` saadaolevate mallide sirvimiseks

### K: Kuidas luua kohandatud malli?
**V**: 
1. Alusta olemasoleva malli struktuurist
2. Muuda `azure.yaml`, taristufaile ja rakenduse koodi
3. Testi põhjalikult käsuga `azd up`
4. Avalda GitHubis sobivate siltidega

### K: Kas saan azd kasutada ilma mallita?
**V**: Jah, kasuta olemasolevas projektis käsku `azd init` vajalike konfiguratsioonifailide loomiseks. Pead käsitsi seadistama `azure.yaml` ja taristufailid.

### K: Mille poolest erinevad ametlikud mallid kogukonna mallidest?
**V**: 
- **Ametlikud mallid**: Microsofti hooldatud, regulaarselt uuendatavad ja põhjaliku dokumentatsiooniga
- **Kogukonna mallid**: Arendajate loodud, võivad olla mõeldud erijuhtudeks ning nende kvaliteet ja hooldus võivad erineda

### K: Kuidas projekti malli uuendada?
**V**: Malle ei uuendata automaatselt. Võid:
1. võrrelda lähte mallis tehtud muudatusi käsitsi ja need ühendada
2. alustada uuesti käsuga `azd init` kasutades uuendatud malli
3. valida uuendatud mallidest välja konkreetsed täiustused

---

## Juurutamine ja taristu

### K: Milliseid Azure'i teenuseid saab azd juurutada?
**V**: azd saab Bicepi/ARM-i mallide kaudu juurutada mis tahes Azure'i teenust, sealhulgas:
- App Services, Container Apps, Functions
- Andmebaasid (SQL, PostgreSQL, Cosmos DB)
- Salvestusruum, Key Vault, Application Insights
- Võrgu-, turbe- ja seireressursid

### K: Kas saan juurutada mitmesse piirkonda?
**V**: Jah, seadista Bicepi mallides mitu piirkonda ja määra iga keskkonna jaoks asukohaparameeter sobivalt.

### K: Kuidas hallata andmebaasi skeemi migreerimisi?
**V**: Kasuta juurutuse hook'e käsus `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### K: Kas saan juurutada ainult taristu, ilma rakendusteta?
**V**: Jah, kasuta käsku `azd provision` et juurutada ainult mallides määratletud taristukomponendid.

### K: Kuidas juurutada olemasolevatesse Azure'i ressurssidesse?
**V**: Jah, kui mall seda toetab. Viita olemasolevatele ressurssidele Bicepi `existing` deklaratsioonide või mallis dokumenteeritud olemasoleva ressursi parameetrite abil ning seo rakenduse teenused neile ette nähtud sihtkohtadega. See ei impordi omandiõigust ega loo puuduvaid õigusi automaatselt. Vaata mall enne juurutamist üle.

### K: Kas Bicepi asemel saab kasutada Terraformi?
**V**: Jah. AZD toetab nii Terraformi kui ka Bicepi. Vali Terraformil põhinev mall või seadista `infra.provider: terraform` failis `azure.yaml`, koos sobivate Terraformi failide ja oleku/taustsüsteemi konfiguratsiooniga. Vaata [Terraformi töövoogu](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## Konfiguratsioon ja keskkonnad

### K: Kuidas hallata eri keskkondi (arendus, testkeskkond, tootmiskeskkond)?
**V**: Loo käsuga eraldi keskkonnad `azd env new <environment-name>` ja seadista igaühe jaoks erinevad sätted:
```bash
azd env new development
azd env new staging  
azd env new production
```

### K: Kus keskkonna konfiguratsioone hoitakse?
**V**: projekti kataloogi kaustas `.azure` . Igal keskkonnal on oma kaust konfiguratsioonifailidega.

### K: Kuidas seadistada keskkonnapõhist konfiguratsiooni?
**V**: Kasuta käsku `azd env set` keskkonnamuutujate seadistamiseks:
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### K: Kas saan keskkonna konfiguratsioone meeskonnaliikmetega jagada?
**V**: Kaust `.azure` sisaldab tundlikku teavet ja seda ei tohiks versioonihaldusse lisada. Selle asemel:
1. dokumenteeri vajalikud keskkonnamuutujad
2. kasuta keskkondade seadistamiseks juurutusskripte
3. kasuta tundliku konfiguratsiooni jaoks Azure Key Vaulti

### K: Kuidas alistada malli vaikeväärtusi?
**V**: Määra malliparameetritele vastavad keskkonnamuutujad:
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

Juurutamist mõjutavad ainult need muutujad, mida mall kasutab. `SKU_NAME` ülal on näide kohandatud sisendist, mitte AZD üldsäte.

---

## Tõrkeotsing

### K: Miks `azd up` ei tööta?
**V**: Levinud põhjused:
1. **Autentimisprobleemid**: Käivita käsk `azd auth login`
2. **Ebapiisavad õigused**: Kontrolli Azure'i rollimääranguid
3. **Ressursinimede konfliktid**: Vaata üle konfliktne ressurss ja malli nimesisendid; loo eraldi keskkond käsuga `azd env new` kui on vaja eraldatust
4. **Kvoodi- või/mahu probleemid**: Kontrolli piirkondlikku saadavust
5. **Malli vead**: Valideeri Bicepi mallid

### K: Kuidas juurutuse tõrkeid siluda?
**V**: 
1. Kasuta käsku `azd deploy --debug` üksikasjaliku väljundi saamiseks
2. Kontrolli Azure'i portaali juurutuste ajalugu
3. Vaata Azure'i portaalis tegevuste logi
4. Kasuta käsku `azd show` praeguse keskkonna oleku kuvamiseks

### K: Miks mu keskkonnamuutujad ei tööta?
**V**: Kontrolli järgmist:
1. Muutujanimed vastavad täpselt malliparameetritele
2. Kui väärtused sisaldavad tühikuid, on need õigesti jutumärkides
3. Keskkond on valitud: `azd env select <environment>`
4. Muutujad on määratud õiges keskkonnas

### K: Kuidas ebaõnnestunud juurutused koristada?
**V**: 
```bash
azd down
```
Vaata esmalt üle valitud keskkond ja kustutamise kinnitus. See kustutab loodud Azure'i ressursid, mitte kohalikku `.azure` keskkonna konfiguratsiooni. `--purge` taotleb lisaks toetatud pehmelt kustutatud ressursside jäädavat kustutamist ning selle võib blokeerida säilitusaja/puhastuskaitse; see ei ole tavapärane taasteprotseduur.

### K: Miks pole mu rakendus pärast juurutamist kättesaadav?
**V**: Kontrolli järgmist:
1. Juurutamine lõpetati edukalt
2. Rakendus töötab (vaata logisid Azure'i portaalis)
3. Võrguturberühmad lubavad liiklust
4. DNS-i ja/kohandatud domeenide konfiguratsioon on korrektne

---

## Kulud ja arveldamine

### K: Kui palju azd juurutused maksavad?
**V**: Kulud sõltuvad järgmisest:
- juurutatud Azure'i teenused
- teenusetasemed/valitud SKU-d
- piirkondadevahelised hinnavahed
- kasutusmustrid

Kasuta prognooside koostamiseks [Azure'i hinnakalkulaatorit](https://azure.microsoft.com/pricing/calculator/) .

### K: Kuidas azd juurutuste kulusid kontrolli all hoida?
**V**: 
1. Kasuta arenduskeskkondades madalama taseme SKU-sid
2. Seadista Azure'i eelarved ja teavitused
3. Kasuta käsku `azd down` ressursside eemaldamiseks, kui neid pole vaja
4. Vali sobivad piirkonnad (kulud erinevad asukohati)
5. Kasuta Azure Cost Managementi tööriistu

### K: Kas azd-mallidele on tasuta taseme valikuid?
**V**: Mõnel teenusel on tasuta SKU-d või igakuised kasutustoetused, olenevalt sobivuskriteeriumidest, hostimisplaanist, piirkonnast ja tellimuse piirangutest. See ei muuda tervet malli tasuta kasutatavaks: andmebaasid, otsing, võrgundus, registrid, telemeetria ja mudelite käitamine võivad eraldi tasusid kaasa tuua. Enne juurutamist kontrollige iga ressursi puhul [Azure'i tasuta teenuste loendit](https://azure.microsoft.com/free/) ja kehtivat hinnakirja.

### K: Kuidas saan kulusid enne juurutamist hinnata?
**V**: 
1. Vaadake malli `main.bicep` üle, et näha, millised ressursid luuakse
2. Kasutage konkreetsete SKU-dega Azure'i hinnakalkulaatorit
3. Juurutage esmalt arenduskeskkonda, et jälgida tegelikke kulusid
4. Kasutage üksikasjalikuks kulude analüüsiks Azure Cost Managementi

---

## Head tavad

### K: Millised on azd-projekti struktuuri head tavad?
**V**: 
1. Hoidke rakenduse kood taristust eraldi
2. Kasutage failis `azure.yaml`
3. Rakendage ehitusskriptides korralik veakäsitlus
4. Kasutage keskkonnapõhist konfiguratsiooni
5. Lisage põhjalik dokumentatsioon

### K: Kuidas peaksin azd-is mitut teenust korraldama?
**V**: Kasutage soovitatud struktuuri:
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### K: Kas peaksin lisama `.azure` kausta versioonihaldusse?
**V**: **Ei!** Kaust `.azure` sisaldab tundlikku teavet. Lisage see faili `.gitignore`:
```gitignore
.azure/
```

### K: Kuidas käsitleda saladusi ja tundlikku konfiguratsiooni?
**V**: 
1. Kasutage saladuste jaoks Azure Key Vaulti
2. Viidake rakenduse konfiguratsioonis Key Vaulti saladustele
3. Ärge kunagi lisage saladusi versioonihaldusse
4. Kasutage teenustevaheliseks autentimiseks hallatavaid identiteete

### K: Milline on azd-i CI/ja CD jaoks soovitatav lähenemisviis?
**V**: 
1. Kasutage iga etapi jaoks eraldi keskkonda (arendus/testkeskkond/tootmine)
2. Rakendage enne juurutamist automatiseeritud testimine
3. Kasutage autentimiseks teenusepõhimõtteid
4. Salvestage tundlik konfiguratsioon torujuhtme saladustesse/muutujatesse
5. Rakendage tootmiskeskkonda juurutamisel heakskiiduväravad

---

## Edasijõudnud teemad

### K: Kas saan azd-i kohandatud funktsioonidega laiendada?
**V**: Jah, juurutamise konksude kaudu failis `azure.yaml`:
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### K: Kuidas integreerida azd olemasolevate DevOpsi protsessidega?
**V**: 
1. Kasutage azd-käske olemasolevates torujuhtmeskriptides
2. Võtke meeskondades kasutusele azd-mallide standard
3. Integreerige olemasoleva jälgimise ja teavitustega
4. Kasutage torujuhtmega integreerimiseks azd-i JSON-väljundit

### K: Kas saan azd-i kasutada Azure DevOpsiga?
**V**: Jah, azd töötab kõigi CI/CD-süsteemidega. Looge Azure DevOpsis torujuhtmed, mis kasutavad azd-käske.

### K: Kuidas azd-i panustada või kogukonna malle luua?
**V**: 
1. **azd-tööriist**: Panustage projekti [Azure/azure-dev](https://github.com/Azure/azure-dev)
2. **Mallid**: Järgige [Awesome AZD galerii panustamisjuhiseid](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. **Dokumentatsioon**: Panustage dokumentatsiooni aadressil [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs)

### K: Milline on azd-i tegevuskava?
**V**: Vaadake [ametlikku tegevuskava](https://github.com/Azure/azure-dev/projects) kavandatud funktsioonide ja täiustuste kohta.

### K: Kuidas minna teistelt juurutustööriistadelt üle azd-ile?
**V**: 
1. Analüüsige praegust juurutustaristut
2. Looge samaväärsed Bicepi mallid
3. Seadistage `azure.yaml` praegustele teenustele vastavaks
4. Testige põhjalikult arenduskeskkonnas
5. Viige keskkonnad järk-järgult üle

---

## Kas teil on veel küsimusi?

### **Otsige kõigepealt**
- Vaadake [ametlikku dokumentatsiooni](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- Otsige [GitHubi probleemide hulgast](https://github.com/Azure/azure-dev/issues) sarnaseid probleeme

### **Küsige abi**
- [GitHubi arutelud](https://github.com/Azure/azure-dev/discussions) – kogukonna tugi
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) – tehnilised küsimused
- [Azure Discord](https://discord.gg/azure) – kogukonna vestlus reaalajas

### **Teatage probleemidest**
- [GitHubi probleemid](https://github.com/Azure/azure-dev/issues/new) – veateated ja funktsioonitaotlused
- Lisage asjakohased logid, veateated ja probleemi taasesitamise juhised

### **Lisateave**
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure'i arhitektuurikeskus](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*Tehnilised juhised vaadati üle 4. novembril 2026. Pilveteenuste saadavust ja hindu tuleb kontrollida oma tellimuse ja piirkonna kohta.*

---

**Navigeerimine**
- **Eelmine õppetund**: [Sõnastik](glossary.md)
- **Järgmine õppetund**: [Õppejuhend](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->