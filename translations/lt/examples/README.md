# Pavyzdžiai — angliškas pradinis tekstas ir Azure pavyzdžiai

Tai mokomieji pavyzdžiai, o ne gamybai sertifikuotos programos. Prieš vykdydami komandas perskaitykite kiekvieno
pavyzdžio būtinas sąlygas, apribojimus, išlaidas ir išteklių pašalinimo instrukcijas.
Prieinamumą ir kvotas Azure aplinkoje reikia patikrinti savo prenumeratoje.

- [Kurso pradžios puslapis](../README.md)
- [Diegimas](../docs/chapter-01-foundation/installation.md)
- [Trikčių šalinimas](../docs/chapter-07-troubleshooting/common-issues.md)

## Kas iš tikrųjų yra vietoje

Yra **keturi programų pavyzdžiai** ir **vienas infrastruktūros karkasas**:

| Pavyzdys | Vietinė realizacija | Mokymosi tikslas | Lygis |
|---|---|---|---|
| [Paprasta Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | diegimas konteineryje, zondai, žurnalai | Pradedantiesiems |
| [Dviejų paslaugų mikropaslaugų pavyzdys](../../../examples/container-app/microservices) | Node.js šliuzas ir tik skaitoma Python produktų paslauga, Dockerfiles, Bicep, `azure.yaml` | vidinė HTTPS komunikacija, nepriklausomas mastelio keitimas | Vidutinis |
| [Duomenų bazės programa](../../../examples/database-app) | Flask skaitymo API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL ryšys, inicializavimas, žurnalai | Vidutinis |
| [Azure OpenAI pokalbis](../../../examples/azure-openai-chat) | Vietinė Python CLI, slaptažodžio nereikalaujanti Foundry paskyra/projektas/modelio Bicep, tik infrastruktūra `azure.yaml` | Entra autentifikavimas, v1 Responses, pokalbių istorija | Vidutinis |
| [Mažmeninės prekybos infrastruktūra](../../../examples/retail-multiagent-arm-template) | ARM šablonas, parametrai, Bash diegimo scenarijus; **tik „hello-world“ konteineriai** | infrastruktūra būsimai kelių agentų programai | Pažengusiesiems |

Šis [mažmeninės prekybos scenarijus](retail-scenario.md) yra **architektūros projektas**, o ne
visa kelių agentų realizacija. Jame nėra mažmeninės prekybos agento kodo, pokalbių sąsajos, maršrutizatoriaus
API, paieškos duomenų konvejerio, vertinimo CLI, automatinio perjungimo ar gamybinės aplinkos
parengimo. Visa tai reikia atskirai suprojektuoti, sukurti ir išbandyti.

Ši [mikropaslaugų apžvalga](microservices/README.md) nurodo į paleidžiamą
dviejų paslaugų pavyzdį; tai nėra atskiras diegimo katalogas.

## Kas patikrinta

2026 m. gruodžio 10 d. [patvirtinimo įraše](VALIDATION.md) išvardyti tikslūs patikrinimai
kiekvienai vietinei programai naudojant azd 1.40.2. Tai apima tikrus HTTP patikrinimus,
modelio iškvietimus be slaptažodžio, SQL duomenų išsaugojimo ir valdomos tapatybės patikrinimus bei
tarpuservisės telemetrijos tikrinimą, jei ji įdiegta. Pokalbių programa lieka
vietine CLI, kuri kreipiasi į Azure, o ne talpinama žiniatinklio programa.

Mažmeninės prekybos sprendime yra sėkmingo atsargų ir įterpinių išvadų gavimo įrodymų, tačiau
visas kelių regionų karkasas tebėra užblokuotas ir veikianti agentų programa nepateikiama.
Taip pat sėkmingai sukuriamas visas dev-container atvaizdas, tačiau dokumentuotas numatytasis
paketų tinklo apribojimas po kūrimo. Šaltinio kodo, atvaizdo, veikiančios paslaugos
ir viso Azure diegimo rezultatus laikykite skirtingais dalykais.

## Rekomenduojama mokymosi seka

1. Įdiekite Flask API ir patikrinkite `/health` bei CRUD operacijas.
2. Įdiekite duomenų bazės programą ir patikrinkite penkis jos pradinius produktus.
3. Įdiekite dviejų paslaugų pavyzdį ir patikrinkite šliuzo užklausas produktų paslaugai.
4. Paruoškite pokalbių išteklius ir paleiskite interaktyvią CLI **vietoje**.
5. Išstudijuokite mažmeninės prekybos projektą, kai jau būsite užbaigę veikiančius pavyzdžius.

Kiekvienam programos pavyzdžiui, įskaitant būtinas sąlygas ir patikrinimą, skirkite maždaug 30–60 minučių.
Mažmeninės prekybos sprendimo realizavimas yra atskiras kūrimo projektas, o ne
30 minučių trukmės praktinis užsiėmimas. Jo architektūrai perskaityti prireiks maždaug 2–3 valandų;
realizavimas ir parengimas gamybai gali užtrukti gerokai ilgiau nei vadove nurodytos
orientacinės 80–120 kūrimo valandų.

## Greita pradžia

Pirmojo konteinerio pavyzdžio komandas vykdykite iš saugyklos šakninio katalogo:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Tikimasi: HTTP 200 ir JSON, kuriame yra `"status": "healthy"`.
Vietiniam konteineriui sukurti reikia, kad Docker būtų paleista.

Pokalbių programai vadovaukitės [pokalbių programos README](azure-openai-chat/README.md): naudokite
`azd provision`, įkelkite ne slaptą galinio punkto adresą iš/diegimo išvesties, prisijunkite naudodami
Azure CLI, įdiekite `src/requirements.txt`ir paleiskite `python src/chat.py`.
Talpinamos pokalbių paslaugos nėra, taip pat nėra API rakto, kurį reikėtų gauti.

Mažmeninės prekybos sprendimui vadovaukitės [ARM vadovu](retail-multiagent-arm-template/README.md).
Jame nėra `azure.yaml` ir jis **nėra** įdiegtas ar pašalinamas naudojant `azd up`/`azd down`.

## Išlaidos ir apribojimai

- Visi diegimai sukuria apmokestinamus Azure išteklius. Mastelio sumažinimas iki nulio taikomas tik
  programos skaičiavimo ištekliams; jis nepanaikina registro, duomenų bazės, saugyklos, paieškos ar žurnalų išlaidų.
- Tikslios kainos priklauso nuo regiono, valiutos, srauto, modelio/SKU ir saugojimo trukmės.
  Prieš diegdami naudokite [Azure kainų skaičiuoklę](https://azure.microsoft.com/pricing/calculator/)
  ir Azure išlaidų valdyme nustatykite biudžetą.
- Flask CRUD duomenys saugomi atmintyje, pagal numatytuosius nustatymus naudojamas tik vienas darbinis procesas ir ne daugiau kaip viena replika.
  Duomenys prarandami paleidus iš naujo arba sumažinus mastelį iki nulio. Tai nėra patvari saugykla.
- Produktų mikropaslauga pateikia tik GET galinius punktus. Joje nėra užsakymų paslaugos, naudotojų
  paslaugos, duomenų bazės, Service Bus, C#arba Go realizacijos.
- Application Insights ištekliai automatiškai neįjungia visų programų instrumentavimo.
  Faktinę siunčiamą telemetriją rasite kiekvieno pavyzdžio apraše.
- Pavyzdžiuose programos autentifikavimas nerealizuotas. Prieš naudodami gamyboje pridėkite tapatybės valdymą, autorizavimą,
  patvarią saugyklą, tinklo valdiklius, testus ir veiklos procedūras.

## Išoriniai Azure pavyzdžiai — klonuokite atskirai

Šios nuorodos veda į atskiras saugyklas, **o ne į vietinius pavyzdžius**.
Jų prižiūrėtojai atsako už parengimo instrukcijas, realizaciją, priklausomybes ir išlaidas.

| Pavyzdys | Pagrindinis dėmesys |
|---|---|
| [Node.js + MongoDB užduočių sąrašas](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js programa su duomenų baze |
| [C# + SQL užduočių sąrašas](https://github.com/Azure-Samples/todo-csharp-sql) | C# ir Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statinė sąsaja su C# Functions ir SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python bes serverio programa |
| [Container Apps parduotuvės API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Konteinerizuota parduotuvės programos vidinė dalis |
| [AI pokalbių greitoji pradžia](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI pokalbių programa |
| [AI agentų greitoji pradžia](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentų programa |
| [Search + OpenAI demonstracija](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG su paieška ir citatomis |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Pokalbinio dirbtinio intelekto pavyzdys |
| [Java sistemoje Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java mikropaslaugos |

**Aukštesnio lygio projektų būsena patikrinta 2026 m. gruodžio 10 d.:** keturios `todo-*` saugyklos
ir `contoso-chat` šioje lentelėje yra **archyvuotos**. Palikite jas tik kaip istorines
nuorodas, o ne kaip dabartinius diegimo pradžios taškus. Kitos penkios saugyklos
nebuvo archyvuotos. Toliau pateiktame [susietame įraše](VALIDATION.md#external-source-pins-and-validation-scope)
užfiksuoti 11 iš 20 užbaigtų komponentų kūrimo/ir testavimo patikrinimų, įskaitant alternatyvius
viešųjų paketų transportavimo būdus. Devyni vienetai tebėra užblokuoti; nė viena iš šių išorinių
programų šio audito metu nebuvo naujai įdiegta Azure aplinkoje.

Atraskite daugiau projektų [AZD šablonų galerijoje](https://azure.github.io/awesome-azd/).
Nemanykite, kad išorinis projektas palaiko `azd` kol nepatikrinote jo dabartinio README.

## Saugyklos struktūra

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Nėra bendrų `configurations/`, `scripts/`, ar testų katalogo, kaip žadama
šioje rodyklėje. Faktiniai failai ir pasirenkamų plėtinių idėjos nurodytos kiekviename vadove.

## Išteklių pašalinimas

Keturiuose AZD pavyzdžiuose paleiskite šią komandą **pasirinkto pavyzdžio kataloge**:

```bash
azd down
```

Peržiūrėkite šalinimo patvirtinimo užklausą. Mažmeninės prekybos sprendimui pašalinkite tik tam skirtą išteklių grupę,
kurią sukūrėte, ir vadovaukitės jo ARM vadovo instrukcijomis. Po išteklių pašalinimo patikrinkite Azure išlaidų valdymą,
nes atsiskaitymo duomenys gali būti pateikti vėliau. Įsitikinkite, kad šalinimas baigtas,
o ne tik pateiktas. Nenaikinkite pakartotinai naudojamų Foundry projektų ir nešalinkite
laikinai panaikintų elementų be atskiros atsakomybės peržiūros ir aiškaus patvirtinimo.

## Prisidėjimas

Kartu su kiekvienu programos pavyzdžiu pateikite šaltinio kodą, infrastruktūrą, diegimo konfigūraciją, aiškias parengimo ir
patikrinimo instrukcijas, apribojimus ir išteklių pašalinimo instrukcijas.
Aiškiai pažymėkite tik architektūrą aprašančią medžiagą ir neužbaigtus fragmentus.
Netvirtinkite, kad sprendimas paruoštas gamybai, jei neatlikote diegimo, funkcinių ir eksploatacinių testų.

[DUK](../resources/faq.md) · [Mokymosi vadovas](../resources/study-guide.md) ·
[Pranešti apie problemą](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->