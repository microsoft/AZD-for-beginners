# Pavyzdžiai — angliškas šaltinis ir „Azure“ pavyzdžiai

Tai mokomieji pavyzdžiai, o ne gamybinei aplinkai sertifikuotos programos. Prieš
vykdydami komandas perskaitykite kiekvieno pavyzdžio būtinas sąlygas, apribojimus, kainas ir
išteklių pašalinimo instrukcijas. Patikrinkite „Azure“ paslaugų prieinamumą ir kvotas savo prenumeratoje.

- [Kurso pradinis puslapis](../README.md)
- [Diegimas](../docs/chapter-01-foundation/installation.md)
- [Trikčių šalinimas](../docs/chapter-07-troubleshooting/common-issues.md)

## Kas iš tikrųjų yra saugykloje

Yra **keturi programų pavyzdžiai** ir **vienas infrastruktūros karkasas**:

| Pavyzdys | Vietinė realizacija | Mokymosi tikslas | Lygis |
|---|---|---|---|
| [Paprasta „Flask“ API](../../../examples/container-app/simple-flask-api) | „Flask“ CRUD API, „Dockerfile“, „Bicep“, `azure.yaml` | Diegimas konteineryje, tikrinimai, žurnalai | Pradedantiesiems |
| [Dviejų paslaugų mikropaslaugos](../../../examples/container-app/microservices) | „Node.js“ šliuzas ir tik skaitanti „Python“ produktų paslauga, „Dockerfile“ failai, „Bicep“, `azure.yaml` | Vidinis HTTPS ryšys, nepriklausomas mastelio keitimas | Vidutinis |
| [Duomenų bazės programa](../../../examples/database-app) | „Flask“ skaitymo API, „Azure SQL“, „App Service“, „Bicep“, `azure.yaml` | SQL ryšys, inicijavimas, žurnalai | Vidutinis |
| [„Azure OpenAI“ pokalbis](../../../examples/azure-openai-chat) | Vietinė „Python“ CLI, „Azure OpenAI“ ir „Key Vault“ „Bicep“, tik infrastruktūros `azure.yaml` | Modelio parengimas, pokalbių istorija, žetonų skaičiaus įverčiai | Vidutinis |
| [Mažmeninės prekybos infrastruktūra](../../../examples/retail-multiagent-arm-template) | ARM šablonas, parametrai, „Bash“ diegimo scenarijus; **tik „hello-world“ konteineriai** | Būsimos kelių agentų programos infrastruktūra | Pažengusiems |

[Mažmeninės prekybos scenarijus](retail-scenario.md) yra **architektūros projektas**, o ne
išbaigta kelių agentų realizacija. Jame nėra mažmeninės prekybos agentų kodo, pokalbių sąsajos, maršrutizatoriaus
API, paieškos duomenų konvejerio, vertinimo CLI, automatinio perjungimo į atsarginę sistemą ar gamybinės aplinkos
sustiprinimo. Visa tai reikia suprojektuoti, sukurti ir išbandyti atskirai.

[Mikropaslaugų apžvalgoje](microservices/README.md) pateikiama nuoroda į veikiantį
dviejų paslaugų pavyzdį; tai nėra kitas diegimo katalogas.

## Rekomenduojama mokymosi seka

1. Įdiekite „Flask“ API ir patikrinkite `/health` bei CRUD operacijas.
2. Įdiekite duomenų bazės programą ir patikrinkite penkis iš anksto įkeltus produktus.
3. Įdiekite dviejų paslaugų pavyzdį ir patikrinkite šliuzo užklausas produktų paslaugai.
4. Paruoškite pokalbio išteklius ir paleiskite interaktyvią CLI **lokaliai**.
5. Išstudijuokite mažmeninės prekybos architektūros projektą baigę veikiančių pavyzdžių užduotis.

Kiekvienam programos pavyzdžiui skirkite maždaug 30–60 minučių, įskaitant būtinas sąlygas ir
patikrinimą. Mažmeninės prekybos sprendimo realizavimas yra atskiras kūrimo projektas, o ne
30 minučių trukmės praktinis užsiėmimas. Architektūrai perskaityti prireiks maždaug 2–3 valandų; realizavimas
ir parengimas gamybinei aplinkai gali užtrukti gerokai ilgiau nei vadove nurodytos apytikslės
80–120 kūrimo valandų.

## Greita pradžia

Iš saugyklos šakninio katalogo, pirmojo konteinerio pavyzdžio atveju:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Tikimasi: HTTP 200 ir JSON, kuriame yra `"status": "healthy"`.
Vietiniam konteinerio atvaizdo kūrimui turi veikti „Docker“.

Norėdami išbandyti pokalbį, vadovaukitės [pokalbio README](azure-openai-chat/README.md): naudokite
`azd provision`, įkelkite API raktą iš „Key Vault“ į dabartinį apvalkalą, įdiekite
`src/requirements.txt` ir paleiskite `python src/chat.py`. Priglobtos pokalbių paslaugos nėra.

Mažmeninės prekybos sprendimui naudokite [ARM vadovą](retail-multiagent-arm-template/README.md).
Jame nėra `azure.yaml` ir jis **nediegiamas bei nepašalinamas naudojant** `azd up`/`azd down`.

## Kainos ir apribojimai

- Už visus diegimus sukuriami apmokestinami „Azure“ ištekliai. Mastelio mažinimas iki nulio taikomas tik
  programų skaičiavimo ištekliams; jis nepanaikina registro, duomenų bazės, saugyklos, paieškos ar žurnalų išlaidų.
- Tikslios kainos priklauso nuo regiono, valiutos, srauto, modelio / SKU ir saugojimo trukmės.
  Prieš diegdami naudokite [„Azure“ kainų skaičiuoklę](https://azure.microsoft.com/pricing/calculator/)
  ir „Azure Cost Management“ nustatykite biudžetą.
- „Flask“ CRUD duomenys laikomi atmintyje; pagal numatytąsias nuostatas naudojamas tik vienas vykdytojas ir ne daugiau kaip viena kopija.
  Duomenys dingsta paleidus programą iš naujo arba sumažinus mastelį iki nulio. Tai nėra patvari saugykla.
- Produktų mikropaslauga teikia tik GET galinius punktus. Neįtraukta užsakymų paslauga, naudotojų
  paslauga, duomenų bazė, „Service Bus“, „C#“ ar „Go“ realizacija.
- „Application Insights“ ištekliai automatiškai neinstrumentuoja kiekvienos programos.
  Kiekviename pavyzdyje aprašoma, kokie telemetrijos duomenys iš tikrųjų siunčiami.
- Pavyzdžiuose nerealizuotas programų autentifikavimas. Prieš naudodami gamybinėje aplinkoje pridėkite tapatybės valdymą, autorizavimą,
  patvarią saugyklą, tinklo valdiklius, testus ir eksploatavimo procedūras.

## Išoriniai „Azure“ pavyzdžiai — klonuokite atskirai

Šios nuorodos veda į atskiras saugyklas, tai **nėra vietiniai pavyzdžiai**.
Jų priežiūros komandos atsako už sąrankos instrukcijas, realizaciją, priklausomybes ir išlaidas.

| Pavyzdys | Paskirtis |
|---|---|
| [„Node.js“ + „MongoDB“ užduočių programa](https://github.com/Azure-Samples/todo-nodejs-mongo) | „Node.js“ programa su duomenų baze |
| [„C#“ + SQL užduočių programa](https://github.com/Azure-Samples/todo-csharp-sql) | „C#“ ir „Azure SQL“ |
| [„Static Web Apps“ + „Functions“](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statinė sąsaja su „C# Functions“ ir SQL |
| [„Python Functions“ + „MongoDB“](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | „Python“ programa be serverio |
| [„Container Apps“ parduotuvės API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Konteinerizuota parduotuvės galinė sistema |
| [DI pokalbio greitoji pradžia](https://github.com/Azure-Samples/get-started-with-ai-chat) | DI pokalbių programa |
| [DI agentų greitoji pradžia](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentų programa |
| [Paieškos + „OpenAI“ demonstracija](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG su paieška ir citatomis |
| [„Contoso Chat“](https://github.com/Azure-Samples/contoso-chat) | Pokalbinio DI pavyzdys |
| [„Java“ su „Container Apps“](https://github.com/Azure-Samples/java-on-aca) | „Java“ mikropaslaugos |

Daugiau projektų rasite [AZD šablonų galerijoje](https://azure.github.io/awesome-azd/).
Nemanykite, kad išorinis projektas palaiko `azd`, kol nepatikrinote jo dabartinio README.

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

Nėra bendro `configurations/`, `scripts/` ar testų katalogo, kuris būtų žadamas šiame
rodyklės puslapyje. Esami failai ir papildomos idėjos nurodyti kiekviename vadove.

## Išteklių pašalinimas

Keturių AZD pavyzdžių atveju paleiskite šią komandą **pasirinkto pavyzdžio kataloge**:

```bash
azd down
```

Peržiūrėkite naikinimo patvirtinimo užklausą. Mažmeninės prekybos sprendimo atveju ištrinkite tik tam skirtą išteklių grupę,
kurią sukūrėte, vadovaudamiesi ARM vadovo instrukcijomis. Pašalinę išteklius patikrinkite „Azure Cost Management“;
atsiskaitymo duomenys gali pasirodyti vėliau.

## Prisidėjimas

Kartu su kiekvienu programos pavyzdžiu pateikite šaltinio kodą, infrastruktūros ir diegimo konfigūraciją, aiškius sąrankos bei
patikrinimo veiksmus, apribojimus ir išteklių pašalinimo instrukcijas.
Architektūros aprašus ir neužbaigtus kodo fragmentus aiškiai pažymėkite.
Netvirtinkite, kad sprendimas paruoštas gamybinei aplinkai, neatlikę diegimo, funkcinių ir eksploatavimo testų.

[DUK](../resources/faq.md) · [Mokymosi vadovas](../resources/study-guide.md) ·
[Pranešti apie problemą](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->