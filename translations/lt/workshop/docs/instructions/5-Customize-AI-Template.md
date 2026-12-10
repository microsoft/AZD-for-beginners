# 5. Šablono tinkinimas

[!TIP]
> **BAIGĘ ŠĮ MODULĮ GALĖSITE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Pradinės būsenos nustatymas

Naudokite ankstesniuose moduliuose inicializuotą saugyklą [Darbo su DI agentais pradžia](https://github.com/Azure-Samples/get-started-with-ai-agents). Prieš ką nors keisdami, užregistruokite šablono reviziją, AZD versiją, pasirinktą aplinką, modelio diegimą ir pavyzdinius klausimus, kuriuos veikia programa.

Pavyzdyje įgyvendinta pokalbių programa, pagrįsta agentu. Vien nustatant aplinkos kintamuosius ar įrašant papildomus instrukcijų failus, ji **netampa** mažmeninės prekybos sistema su dviem agentais. Papildomiems agentams, įrankių apdorojimo programoms, maršrutizavimui, autorizavimui ir prieigai prie duomenų reikia programos kodo.

Patikrinkite šiuo metu įdiegto agento instrukcijas ir įrankius sistemoje „Foundry“. Išbandykite vieną faktinį klausimą, vieną informacijos gavimo klausimą ir vieną klausimą, į kurį pavyzdžio duomenimis atsakyti negalima. Patikrinkite citatas pagal tikruosius šaltinio dokumentus, o ne manykite, kad sklandus atsakymas yra teisingas.

## 5.2 Žinių gavimo tinkinimas

Šablonas palaiko gavimą iš failų ir pasirinktinę integraciją su „Azure AI Search“. Vadovaukitės [dabartiniu „AI Search“ vadovu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md), kuriame aprašomas indeksavimas ir įrankių konfigūravimas.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Paslaugos įjungimas tėra viena informacijos gavimo dalis. Prieš įkeldami savo duomenis:

1. Patvirtinkite, kad turite teisę naudoti dokumentus, ir pašalinkite slaptą informaciją.
2. Pasirinkite jūsų regione palaikomą įterpimų modelį ir nustatykite su juo suderinamą versiją, diegimo tipą bei vektorių matmenis.
3. Sukurkite / užpildykite indeksą pagal dokumentuotą pavyzdyje aprašytą procesą.
4. Sukonfigūruokite agento gavimo įrankį naudoti tą indeksą.
5. Išbandykite informacijos gavimą, citatas, autorizavimą ir veikimą, kai nėra susijusio dokumento.

Nepereikite nuo `text-embedding-3-small` prie kito įterpimų modelio nepatikrinę matmenų ir, jei reikia, neatkūrę / neperindeksavę vektorių. Toks pavadinimas kaip `retail-products` nėra įgyvendintas katalogas ar prieigos kontrolės politika.

## 5.3 Sekimas ir stebėsena

Vadovaukitės [pavyzdžio stebimumo vadovu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Įsitikinkite, kad reikiamas „Application Insights“ išteklius ir ryšys jau sukurti; keisdami infrastruktūros parametrus naudokite `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Išsiųskite bandomąją užklausą, tada patikrinkite „Container App“ taikomosios programos žurnalus ir agento sekimo rodinį sistemoje „Foundry“. Patikrinkite delsą, įrankių iškvietimus, klaidas ir užklausos bei sekimo sąsają. Nemanykite, kad telemetrija prijungta vien todėl, kad diegimas pavyko.

Palikite `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` išjungtą, nebent aiškiai peržiūrėjote sutikimą, duomenų redagavimą, saugojimo laikotarpį ir prieigos valdiklius. Sekimo duomenyse gali būti slaptų įrankių argumentų arba dokumentų turinio, net jei įprasti taikomosios programos žurnalai atrodo nepavojingi.

## 5.4 Agentų vertinimas

Dabar pavyzdžio vertinimo pradžios taškas yra [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), o ne `evals/` katalogas. Pavyzdžio šakniniame kataloge naudokite dokumentuotus reikalavimus atitinkančią „Python“ aplinką:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Prieš paleisdami įvykdykite [vertinimo išankstines sąlygas](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testai įkelia konfigūraciją iš pasirinktos `.azure/<environment>/.env`; patvirtinkite, kad pasirinkta norima aplinka. Svarbūs įvesties duomenys:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, naudojant dabartiniam pavyzdžiui reikalingą formatą (peržiūrėtoje versijoje naudojamas `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, naudojamas kaip vertinimo modelio diegimas

Peržiūrėkite testus, kad suprastumėte vertintojo pasirinkimą, slenksčius, reikiamus vaidmenis ir modelių sąnaudas. Sėkmingai užbaigtas paleidimas savaime nereiškia, kad kokybės patikra išlaikyta; patikrinkite įverčius, nepavykusius / klaidingus atvejus ir susietus „Foundry“ rezultatus.

### Atskiras AZD vertinimų plėtinys

Pirmiau aprašytas „Python“ testas yra **konkrečiam pavyzdžiui skirtas darbo procesas**. Pasirinktinis `azure.ai.evaluations` plėtinys yra kitas darbo procesas, turintis atskirą `evals/azure.eval.yaml` konfigūraciją. Jis įdiegiamas atskirai ir nėra įtrauktas į visuotinai prieinamą `microsoft.foundry` 1.0 paketą:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Išsamią informaciją apie plėtinio konfigūravimą rasite [vertinimo darbo procesų ir perkėlimo vadove](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Nuo „agents“ plėtinio beta.22 versijos nenaudokite pašalintų komandų `azd ai agent eval`. Įdiegus vertinimų plėtinį, pavyzdžio „Python“ testai nekeičiami ir vertinimo konfigūracija automatiškai nesukuriama.

Atskirai atliekamai **GA priglobto agento užduočiai** naudokite tuščią aplanką už šio praktinio darbo pavyzdžio ribų ir vadovaukitės [„Foundry“ vadovu, kaip pereiti nuo vietinės aplinkos prie debesijos](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Tam reikia AZD 1.37.0 ar naujesnės versijos, `microsoft.foundry` paketo, „Python“ 3.13 ar naujesnės versijos ir dabartinės „uv“ versijos. Peržiūrėsite `azure.yaml`, testuosite vietoje naudodami „Agent Inspector“, įdiegsite šaltinio kodą nuotoliniam „Foundry“ komponavimui ir sugeneruosite / peržiūrėsite duomenų rinkinį bei vertinimo kriterijus prieš konfigūruodami `azd ai eval init --name quality`. Nepakeiskite šio pavyzdžio testų ir nemanykite, kad įdiegus paketą pasikeis jo prieglobos modelis.

## 5.5 DI atsparumo testavimas ir nuolatinis vertinimas

Dabartiniame pavyzdyje pateiktas [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Prieš paleisdami įvykdykite jo išankstines sąlygas ir peržiūrėkite numatytą tikslą bei sąnaudas:

```bash
pytest tests/test_red_teaming.py -s
```

Naudokite testavimui skirtą autorizuotą diegimą ir sintetinius duomenis. Peržiūrėkite sugeneruotas atakas ir rezultatus; šis patikrinimas neįrodo, kad taikomoji programa yra saugi ar atitinka reikalavimus.

[Stebimumo vadove](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) taip pat aprašomas nuolatinis vertinimas, konfigūruojamas paleidžiant konteinerį. Vertinamos tikros naudotojų sąveikos, o ne sugeneruotas bandomasis srautas; vertintojų prieinamumas priklauso nuo regiono. Jei sąveikų nėra, vertinimo įrašų nebus. Patikrinkite įdiegtą pavyzdžio versiją ir vertintojo konfigūraciją, užuot manę, kad visuose diegimuose naudojami tie patys numatytieji parametrai.

Autentifikavimas yra atskirtas nuo vertinimo. Vadovaukitės dokumentuotomis pavyzdžio tapatybės ir prieigos sąrankos instrukcijomis. Nėra dokumentuoto „pagrindinio autentifikavimo atsarginio varianto“, kuriuo būtų galima pasikliauti apsaugant viešą galinį punktą.

## 5.6 Projektavimo užduotis: mažmeninės prekybos pritaikymas

> [!WARNING]
> **Projektavimo užduotis, o ne užbaigtas diegimas**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Parenkite trumpą planą, kuriame aptarkite:

| Sritis | Sprendimas ir rinktini įrodymai |
|------|----------------------------------|
| Agentų atsakomybės | Pradėkite nuo vieno agento arba pagrįskite atskirų „Shopper“ ir „Loyalty“ agentų bei maršrutizavimo logikos naudojimą |
| Duomenys | Apibrėžkite sintetinį katalogo / apdovanojimų duomenų rinkinį ir atsakomybę už jo atnaujinimą |
| Įrankiai | Pirmiausia įgyvendinkite tik skaitymo apdorojimo programas; nurodykite autorizavimą ir tikrinimą atliekant bet kokius įrašymo veiksmus |
| Modeliai | Pasirinkite prieinamus modelių / versijų / SKU derinius ir patikrinkite kvotą; venkite parengti naudoti modelius, kurių nereikia |
| Informacijos gavimas | Apibrėžkite indeksavimą, įterpimų matmenis, citatas ir dokumentų lygmens prieigos valdiklius |
| Vertinimas | Įtraukite tikėtino atsakymo, nepalaikomų klausimų, įrankių naudojimo ir saugos atvejus su aiškiais slenksčiais |
| Operacijos | Apibrėžkite telemetriją, delsos / klaidų biudžetus, sąnaudų ribas ir atsakomybę už išteklių išvalymą |

Įrašius `custom-agents/shopper-agent-instructions.md` pavyzdys jo neįkels. Raskite programos kodą, kuris sukuria / atnaujina agentą, prijunkite jame peržiūrėtas instrukcijas ir prieš testuodami patikrinkite gautą agento versiją. Instrukcijos negali suteikti prieigos prie duomenų ar įrankių, kurių neįgyvendinote.

Vienu metu atlikite po vieną pakeitimą, iš naujo įdiekite paveiktus komponentus ir pakartokite bazinius klausimus bei vertinimus. Palyginimui išsaugokite veikiančią reviziją. Architektūros idėjų rasite [mažmeninės prekybos gairėse](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), kurios taip pat nėra išbaigta mažmeninės prekybos programa.

> [!NOTE]
> **BAIGĘ ŠĮ PRAKTINĮ DARBĄ TURĖTUMĖTE TURĖTI**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Pereikite prie [Infrastruktūros išteklių pašalinimo](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->