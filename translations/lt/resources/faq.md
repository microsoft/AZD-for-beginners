# Dažnai užduodami klausimai (DUK)

**Pagalba pagal skyrius**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../README.md)
- **🚆 Diegimo problemos**: [1 skyrius. Diegimas ir sąranka](../docs/chapter-01-foundation/installation.md)
- **🤖 AI klausimai**: [2 skyrius. AI pirmiausia grindžiamas kūrimas](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 Trikčių šalinimas**: [7 skyrius. Trikčių šalinimas ir derinimas](../docs/chapter-07-troubleshooting/common-issues.md)

## Įvadas

Šiame išsamiame DUK pateikiami atsakymai į dažniausiai užduodamus klausimus apie Azure Developer CLI (azd) ir diegimą „Azure“. Čia rasite greitus dažnų problemų sprendimus, sužinosite geriausią praktiką ir geriau suprasite azd sąvokas bei darbo eigas.

## Mokymosi tikslai

Peržiūrėję šį DUK, galėsite:
- Greitai rasti atsakymus į dažnai užduodamus klausimus ir sprendimus, susijusius su Azure Developer CLI
- Suprasti pagrindines sąvokas ir terminiją, naudodamiesi praktiniu klausimų ir atsakymų formatu
- Rasti dažnų problemų ir klaidų scenarijų trikčių šalinimo sprendimus
- Sužinoti geriausią praktiką iš dažnai užduodamų optimizavimo klausimų
- Susipažinti su išplėstinėmis funkcijomis ir galimybėmis, atsakant į ekspertinio lygio klausimus
- Efektyviai rasti rekomendacijų dėl išlaidų, saugumo ir diegimo strategijos

## Mokymosi rezultatai

Reguliariai naudodamiesi šiuo DUK, galėsite:
- Savarankiškai spręsti įprastas Azure Developer CLI problemas naudodamiesi pateiktais sprendimais
- Priimti pagrįstus sprendimus dėl diegimo strategijų ir konfigūracijų
- Suprasti azd ir kitų Azure įrankių bei paslaugų ryšį
- Taikyti geriausią praktiką, pagrįstą bendruomenės patirtimi ir ekspertų rekomendacijomis
- Efektyviai šalinti autentifikavimo, diegimo ir konfigūravimo problemas
- Optimizuoti išlaidas ir našumą, pasinaudodami DUK įžvalgomis ir rekomendacijomis

## Turinys

- [Darbo pradžia](#getting-started)
- [Autentifikavimas ir prieiga](#authentication--access)
- [Šablonai ir projektai](#templates--projects)
- [Diegimas ir infrastruktūra](#deployment--infrastructure)
- [Konfigūracija ir aplinkos](#configuration--environments)
- [Trikčių šalinimas](#troubleshooting)
- [Išlaidos ir atsiskaitymas](#cost--billing)
- [Geriausia praktika](#best-practices)
- [Išplėstinės temos](#advanced-topics)

---

## Darbo pradžia

### K: Kas yra Azure Developer CLI (azd)?
**A**: Azure Developer CLI (azd) yra kūrėjams skirtas komandų eilutės įrankis, padedantis greičiau perkelti programą iš vietinės kūrimo aplinkos į „Azure“. Jame įdiegta geriausia praktika, pateikiama šablonų forma, ir jis padeda valdyti visą diegimo gyvavimo ciklą.

### K: Kuo azd skiriasi nuo Azure CLI?
**A**: 
- **Azure CLI**: Bendrosios paskirties įrankis „Azure“ ištekliams valdyti
- **azd**: Kūrėjams skirtas įrankis programų diegimo darbo eigoms
- azd turi atskirą autentifikavimo ir diegimo darbo eigą; Azure CLI yra atskiras, jį papildantis įrankis
- azd apima šablonus, aplinkų valdymą ir diegimo automatizavimą

### K: Ar norint naudoti azd reikia įdiegti Azure CLI?
**A**: Pagrindinei AZD darbo eigai – ne. Autentifikuokitės naudodami `azd auth login`. Azure CLI įdiekite atskirai, jei šablono kabliukas arba užduotis aiškiai vykdo `az` komandas.

### K: Kokias programavimo kalbas palaiko azd?
**A**: azd nepriklauso nuo programavimo kalbos. Jis veikia su:
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- Statinėmis svetainėmis
- Konteinerizuotomis programomis

### K: Ar galiu naudoti azd esamuose projektuose?
**A**: Taip! Galite:
1. Naudoti `azd init` ir pridėti azd konfigūraciją prie esamų projektų
2. Pritaikyti esamus projektus prie azd šablono struktūros
3. Kurti pasirinktinius šablonus pagal esamą architektūrą

### K: Kas pasikeitė „Foundry“ plėtiniui tapus visuotinai prieinamu?
**A**: `microsoft.foundry` rinkinys pasiekė 1.0 versiją ir tapo visuotinai prieinamas 2026 m. lapkričio 5 d. Naudodami AZD 1.37.0 ar naujesnę versiją, įdiekite septynis pagrindinius plėtinius, skirtus agentams, ryšiams, inspektoriui, projektams, rutinoms, įgūdžiams ir įrankių rinkiniams, naudodami `azd ext install microsoft.foundry`. Tai nėra nauja komandų vardų sritis, o jos komponentai turi nepriklausomas versijas. Vertinimai, duomenų rinkiniai, tikslusis derinimas ir pasirinktiniai modeliai diegiami atskirai; pasirenkamos peržiūros funkcijos netampa visuotinai prieinamos vien dėl to, kad rinkinys tapo visuotinai prieinamas.

[Priglobto agento naudojimo vadove](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) naudojama Python 3.13+ ir naujausia uv versija. `azd ai agent run` atidaro Agent Inspector vietiniame kompiuteryje, tačiau modelio iškvietoms vis tiek naudojamas „Azure“ ir jos yra mokamos. Kodo režimo `azd deploy` įkelia šaltinio kodą nuotoliniam komponavimui, todėl nereikia lokaliai komponuoti konteinerio.

### K: Ar `azd down` pašalina priglobtą agentą iš esamo „Foundry“ projekto?
**A**: Ne, jei naudojamas esamas projektas, kaip aprašyta priglobto agento greitojoje darbo pradžios instrukcijoje: projektas, priglobtas agentas ir kiti ištekliai paliekami. Nepageidaujamus išteklius pašalinkite atskirai, nešalindami bendrinamų išteklių. Jei aplinka sukūrė naują „Foundry“ projektą, `azd down` panaikina jo išteklių grupę ir viską, kas joje yra. Prieš patvirtindami peržiūrėkite [valymo gaires](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) ir šalinimo patvirtinimo raginimus.

---

## Autentifikavimas ir prieiga

### K: Kaip autentifikuotis „Azure“ naudojant azd?
**A**: Naudokite `azd auth login` – bus atidarytas naršyklės langas, kuriame galėsite autentifikuotis „Azure“. CI/CD scenarijuose naudokite paslaugų pagrindinius objektus arba valdomas tapatybes.

### K: Ar galiu naudoti azd su keliomis „Azure“ prenumeratomis?
**A**: Taip. Naudodami `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` nurodykite, kurią prenumeratą naudoti kiekvienoje aplinkoje.

### Kokių teisių reikia norint diegti naudojant azd?
**A**: Paprastai reikia:
- **Contributor** vaidmens išteklių grupėje arba prenumeratoje
- **User Access Administrator**, jei diegiami ištekliai, kuriems reikia priskirti vaidmenis
- Konkrečios teisės priklauso nuo šablono ir diegiamų išteklių

### K: Ar galiu naudoti azd CI/CD konvejeriuose?
**A**: Žinoma! azd sukurtas integruoti su CI/CD. Autentifikavimui naudokite paslaugų pagrindinius objektus, o konfigūracijai nustatykite aplinkos kintamuosius.

### K: Kaip tvarkyti autentifikavimą „GitHub Actions“?
**A**: Rekomenduojame naudoti darbo krūvio tapatybės federaciją (OIDC), sukonfigūruotą naudojant `azd pipeline config`. Sugeneruota darbo eiga įdiegia AZD ir tiesiogiai autentifikuoja AZD naudodama federuotą tapatybę. Vien `azure/login` veiksmo nepakanka AZD prisijungimui užmegzti. Esamoje užduotyje prisijungimo veiksmas atrodo taip:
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

Prisijungę paruoškite išteklius arba diekite, sukonfigūravę numatytą AZD aplinką, prenumeratą ir vietą. Tapatybės federuota kredencialo sąranka turi pasitikėti darbo eigos saugykla / nuoroda arba „GitHub“ aplinka, o jai priskirti „Azure“ vaidmenys turi leisti atlikti prašomas operacijas.

---

## Šablonai ir projektai

### K: Kur rasti azd šablonų?
**A**: 
- Oficialūs ir bendruomenės šablonai: [Awesome AZD](https://azure.github.io/awesome-azd/)
- Bendruomenės šablonai: „GitHub“ paieškoje ieškokite „azd-template“
- Naudokite `azd template list` ir naršykite galimus šablonus

### K: Kaip sukurti pasirinktinį šabloną?
**A**: 
1. Pradėkite nuo esamo šablono struktūros
2. Pakeiskite `azure.yaml`, infrastruktūros failus ir programos kodą
3. Kruopščiai išbandykite naudodami `azd up`
4. Paskelbkite „GitHub“ su tinkamomis žymomis

### K: Ar galiu naudoti azd be šablono?
**A**: Taip, naudokite `azd init` esamame projekte ir sukurkite reikiamus konfigūracijos failus. `azure.yaml` ir infrastruktūros failus reikės sukonfigūruoti rankiniu būdu.

### K: Kuo skiriasi oficialūs ir bendruomenės šablonai?
**A**: 
- **Oficialūs šablonai**: Prižiūrimi „Microsoft“, reguliariai atnaujinami, su išsamia dokumentacija
- **Bendruomenės šablonai**: Sukurti kūrėjų, gali būti skirti specializuotiems naudojimo atvejams, jų kokybė ir priežiūra gali skirtis

### K: Kaip atnaujinti šabloną projekte?
**A**: Šablonai neatnaujinami automatiškai. Galite:
1. Rankiniu būdu palyginti ir sujungti pakeitimus iš šaltinio šablono
2. Pradėti iš naujo su `azd init`, naudodami atnaujintą šabloną
3. Atrinkti konkrečius patobulinimus iš atnaujintų šablonų

---

## Diegimas ir infrastruktūra

### K: Kokias „Azure“ paslaugas gali diegti azd?
**A**: azd gali diegti bet kurią „Azure“ paslaugą naudodamas Bicep / ARM šablonus, įskaitant:
- „App Services“, „Container Apps“, „Functions“
- Duomenų bazes („SQL“, „PostgreSQL“, „Cosmos DB“)
- Saugyklą, „Key Vault“, „Application Insights“
- Tinklų, saugumo ir stebėjimo išteklius

### K: Ar galiu diegti keliuose regionuose?
**A**: Taip, Bicep šablonuose sukonfigūruokite kelis regionus ir kiekvienai aplinkai nustatykite tinkamą vietos parametrą.

### K: Kaip tvarkyti duomenų bazės schemos perkėlimus?
**A**: Naudokite diegimo kabliukus faile `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### K: Ar galiu diegti tik infrastruktūrą, be programų?
**A**: Taip, naudokite `azd provision` ir diekite tik šablonuose apibrėžtus infrastruktūros komponentus.

### K: Kaip diegti į esamus „Azure“ išteklius?
**A**: Taip, jei šablonas tai palaiko. Nurodykite esamus išteklius naudodami Bicep `existing` deklaracijas arba dokumentacijoje aprašytus šablono parametrus esamiems ištekliams, o programų paslaugas susiekite su numatytais ištekliais. Tai neperima išteklių nuosavybės ir automatiškai nesukuria trūkstamų teisių. Prieš diegdami peržiūrėkite šabloną.

### K: Ar galiu naudoti „Terraform“ vietoj „Bicep“?
**A**: Taip. AZD palaiko „Terraform“ ir „Bicep“. Pasirinkite „Terraform“ pagrįstą šabloną arba sukonfigūruokite `infra.provider: terraform` faile `azure.yaml`, taip pat tinkamus „Terraform“ failus ir būsenos / foninės tarnybos konfigūraciją. Žr. [„Terraform“ darbo eigą](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## Konfigūracija ir aplinkos

### K: Kaip tvarkyti skirtingas aplinkas (kūrimo, parengties, gamybinę)?
**A**: Sukurkite atskiras aplinkas naudodami `azd env new <environment-name>` ir kiekvienai sukonfigūruokite skirtingus parametrus:
```bash
azd env new development
azd env new staging  
azd env new production
```

### K: Kur saugomos aplinkų konfigūracijos?
**A**: Projekto kataloge esančiame aplanke `.azure`. Kiekviena aplinka turi atskirą aplanką su konfigūracijos failais.

### K: Kaip nustatyti konkrečiai aplinkai skirtą konfigūraciją?
**A**: Aplinkos kintamuosius sukonfigūruokite naudodami `azd env set`:
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### K: Ar galiu bendrinti aplinkų konfigūracijas su komandos nariais?
**A**: Aplanke `.azure` yra neskelbtinos informacijos, todėl jo nereikėtų įtraukti į versijų valdymą. Vietoj to:
1. Dokumentuokite reikiamus aplinkos kintamuosius
2. Aplinkoms nustatyti naudokite diegimo scenarijus
3. Neskelbtinai konfigūracijai naudokite „Azure Key Vault“

### K: Kaip pakeisti numatytąsias šablono reikšmes?
**A**: Nustatykite aplinkos kintamuosius, atitinkančius šablono parametrus:
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

Diegimui įtakos turi tik šablono naudojami kintamieji. Aukščiau pateiktas `SKU_NAME` yra pasirinktinės įvesties pavyzdys, o ne universalus AZD parametras.

---

## Trikčių šalinimas

### K: Kodėl nepavyksta `azd up`?
**A**: Dažniausios priežastys:
1. **Autentifikavimo problemos**: Vykdykite `azd auth login`
2. **Nepakankamos teisės**: Patikrinkite „Azure“ vaidmenų priskyrimus
3. **Išteklių pavadinimų konfliktai**: Peržiūrėkite konfliktuojantį išteklių ir šablono pavadinimų įvestis; jei reikia izoliacijos, sukurkite atskirą aplinką naudodami `azd env new`
4. **Kvotos / pajėgumo problemos**: Patikrinkite, ar ištekliai pasiekiami regione
5. **Šablono klaidos**: Patikrinkite Bicep šablonus

### K: Kaip derinti diegimo nesėkmes?
**A**: 
1. Išsamiai išveskite informaciją naudodami `azd deploy --debug`
2. Patikrinkite diegimo retrospektyvą „Azure“ portale
3. Peržiūrėkite veiklos žurnalą „Azure“ portale
4. Naudodami `azd show` parodykite dabartinę aplinkos būseną

### K: Kodėl neveikia aplinkos kintamieji?
**A**: Patikrinkite, ar:
1. Kintamųjų pavadinimai tiksliai atitinka šablono parametrus
2. Reikšmės tinkamai įrašytos kabutėse, jei jose yra tarpų
3. Pasirinkta aplinka: `azd env select <environment>`
4. Kintamieji nustatyti tinkamoje aplinkoje

### K: Kaip išvalyti nepavykusių diegimų išteklius?
**A**: 
```bash
azd down
```
Pirmiausia peržiūrėkite pasirinktą aplinką ir šalinimo patvirtinimą. Taip panaikinami parengti „Azure“ ištekliai, bet ne vietinė `.azure` aplinkos konfigūracija. `--purge` taip pat pateikia prašymą visam laikui panaikinti palaikomus išteklius, kurie buvo ištrinti su galimybe juos atkurti; šį veiksmą gali blokuoti saugojimo / išvalymo apsauga, todėl tai nėra įprastas atkūrimo veiksmas.

### K: Kodėl įdiegus programą ji nepasiekiama?
**A**: Patikrinkite, ar:
1. Diegimas sėkmingai baigtas
2. Programa veikia (patikrinkite žurnalus „Azure“ portale)
3. Tinklo saugos grupės leidžia perduoti srautą
4. DNS / pasirinktiniai domenai sukonfigūruoti tinkamai

---

## Išlaidos ir atsiskaitymas

### K: Kiek kainuos diegimas naudojant azd?
**A**: Išlaidos priklauso nuo:
- Įdiegtų „Azure“ paslaugų
- Pasirinktų paslaugų pakopų / SKU
- Regioninių kainų skirtumų
- Naudojimo pobūdžio

Išlaidas preliminariai įvertinkite naudodami [„Azure“ kainų skaičiuoklę](https://azure.microsoft.com/pricing/calculator/).

### K: Kaip valdyti azd diegimų išlaidas?
**A**: 
1. Kūrimo aplinkose naudokite žemesnės pakopos SKU
2. Nustatykite „Azure“ biudžetus ir įspėjimus
3. Kai išteklių nebereikia, pašalinkite juos naudodami `azd down`
4. Pasirinkite tinkamus regionus (išlaidos skiriasi pagal vietovę)
5. Naudokite „Azure Cost Management“ įrankius

### K: Ar yra nemokamų azd šablonų parinkčių?
**A**: Kai kurios paslaugos siūlo nemokamus SKU arba mėnesines nemokamas kvotas, atsižvelgiant į tinkamumo kriterijus, prieglobos planą, regioną ir prenumeratos apribojimus. Dėl to visas šablonas netampa nemokamas: už duomenų bazes, paiešką, tinklą, registrą, telemetriją ir modelių išvadas gali būti taikomi atskiri mokesčiai. Prieš diegdami patikrinkite [„Azure“ nemokamų paslaugų sąrašą](https://azure.microsoft.com/free/) ir dabartines kiekvieno ištekliaus kainas.

### K: Kaip įvertinti išlaidas prieš diegimą?
**A**: 
1. Peržiūrėkite šablono `main.bicep` ir sužinokite, kokie ištekliai sukuriami
2. Naudokite „Azure“ kainų skaičiuoklę su konkrečiais SKU
3. Pirmiausia įdiekite kūrimo aplinkoje ir stebėkite faktines išlaidas
4. Išsamiai išlaidų analizei naudokite „Azure Cost Management“

---

## Geriausia praktika

### K: Kokia yra geriausia azd projekto struktūros praktika?
**A**: 
1. Laikykite programos kodą atskirai nuo infrastruktūros
2. Naudokite prasmingus paslaugų pavadinimus faile `azure.yaml`
3. Sukūrimo scenarijuose tinkamai apdorokite klaidas
4. Naudokite konkrečiai aplinkai skirtą konfigūraciją
5. Pateikite išsamią dokumentaciją

### K: Kaip azd projekte turėčiau tvarkyti kelias paslaugas?
**A**: Naudokite rekomenduojamą struktūrą:
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### K: Ar turėčiau įtraukti aplanką `.azure` į versijų valdymą?
**A**: **Ne!** Aplanke `.azure` yra slaptos informacijos. Įtraukite jį į `.gitignore`:
```gitignore
.azure/
```

### K: Kaip tvarkyti slaptus duomenis ir konfidencialią konfigūraciją?
**A**: 
1. Slaptiems duomenims naudokite „Azure Key Vault“
2. Programos konfigūracijoje nurodykite „Key Vault“ slaptus duomenis
3. Niekada neįrašykite slaptų duomenų į versijų valdymo sistemą
4. Paslaugų tarpusavio autentifikavimui naudokite valdomas tapatybes

### K: Koks rekomenduojamas CI/CD naudojimo su azd būdas?
**A**: 
1. Kiekvienam etapui naudokite atskiras aplinkas (dev/staging/prod)
2. Prieš diegimą įgyvendinkite automatizuotą testavimą
3. Autentifikavimui naudokite paslaugų pagrindines tapatybes
4. Konfidencialią konfigūraciją saugokite dujotiekio paslaptyse / kintamuosiuose
5. Prieš diegdami į gamybinę aplinką įdiekite patvirtinimo etapus

---

## Išplėstinės temos

### K: Ar galiu išplėsti azd pritaikytomis funkcijomis?
**A**: Taip, naudojant diegimo kablius faile `azure.yaml`:
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### K: Kaip integruoti azd į esamus „DevOps“ procesus?
**A**: 
1. Naudokite azd komandas esamuose dujotiekio scenarijuose
2. Komandose standartizuokite azd šablonus
3. Integruokite su esama stebėjimo ir perspėjimo sistema
4. Dujotiekio integracijai naudokite azd JSON išvestį

### K: Ar galiu naudoti azd su „Azure DevOps“?
**A**: Taip, azd veikia su bet kuria CI/CD sistema. Sukurkite „Azure DevOps“ dujotiekius, kuriuose naudojamos azd komandos.

### K: Kaip prisidėti prie azd arba kurti bendruomenės šablonus?
**A**: 
1. **azd įrankis**: Prisidėkite prie [Azure/azure-dev](https://github.com/Azure/azure-dev)
2. **Šablonai**: Vadovaukitės [„Awesome AZD“ galerijos indėlio instrukcijomis](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. **Dokumentacija**: Prisidėkite prie dokumentacijos adresu [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs)

### K: Koks azd veiksmų planas?
**A**: Planuojamas funkcijas ir patobulinimus rasite [oficialiame veiksmų plane](https://github.com/Azure/azure-dev/projects).

### K: Kaip pereiti nuo kitų diegimo įrankių prie azd?
**A**: 
1. Išanalizuokite dabartinę diegimo architektūrą
2. Sukurkite atitinkamus „Bicep“ šablonus
3. Sukonfigūruokite `azure.yaml` taip, kad atitiktų dabartines paslaugas
4. Kruopščiai išbandykite kūrimo aplinkoje
5. Palaipsniui perkelkite aplinkas

---

## Vis dar turite klausimų?

### **Pirmiausia ieškokite**
- Peržiūrėkite [oficialią dokumentaciją](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- Ieškokite panašių problemų [„GitHub“ problemų sąraše](https://github.com/Azure/azure-dev/issues)

### **Gaukite pagalbos**
- [„GitHub“ diskusijos](https://github.com/Azure/azure-dev/discussions) - Bendruomenės pagalba
- [„Stack Overflow“](https://stackoverflow.com/questions/tagged/azure-developer-cli) - Techniniai klausimai
- [„Azure Discord“](https://discord.gg/azure) - Bendruomenės pokalbiai realiuoju laiku

### **Praneškite apie problemas**
- [„GitHub“ problemų sąrašas](https://github.com/Azure/azure-dev/issues/new) - Pranešimai apie klaidas ir funkcijų užklausos
- Pateikite susijusius žurnalus, klaidų pranešimus ir veiksmus problemai atkurti

### **Sužinokite daugiau**
- [„Azure Developer CLI“ dokumentacija](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [„Azure“ architektūros centras](https://learn.microsoft.com/en-us/azure/architecture/)
- [„Azure Well-Architected“ sistema](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*Techninės gairės peržiūrėtos: 2026 m. lapkričio 4 d. Debesijos paslaugų prieinamumą ir kainas būtina patikrinti pagal savo prenumeratą ir regioną.*

---

**Naršymas**
- **Ankstesnė pamoka**: [Terminų žodynas](glossary.md)
- **Kita pamoka**: [Mokymosi vadovas](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->