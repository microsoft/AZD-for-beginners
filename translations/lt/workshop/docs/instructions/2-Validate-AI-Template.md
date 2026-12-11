# 2. Šablono patvirtinimas

> Šaltinio rekomendacijos peržiūrėtos pagal AZD 1.37.2 ir dabartinį pavyzdį 2026 m. lapkričio 4 d. Ekrano kopijos yra iliustracinės; portalo naršymas, numatytosios šablono reikšmės ir paslaugų pasiekiamumas gali keistis. Šios peržiūros metu Azure diegimas realioje aplinkoje nebuvo atliktas.

> [!TIP]
> **Baigę šį modulį galėsite:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Patikrinkite būtinas sąlygas

[Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) valdo programos diegimą naudodama šablono konfigūraciją, infrastruktūrą ir kodą. Patikrinkite įdiegtą versiją:

```bash
azd version
```

Jei reikia, vadovaukitės [dabartinėmis diegimo / naujinimo instrukcijomis](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd). Peržiūrėtame pavyzdyje nurodyta AZD `>=1.14.0`, tačiau rekomenduojama naudoti šiuo metu palaikomą leidimą. Pasirenkamiems DI plėtiniams taikomi atskiri versijų reikalavimai; įprastai šio pavyzdžio darbo eigai `azd up` nereikia agents plėtinio.

Prieš suteikdami išteklius perskaitykite pavyzdžio [Azure paskyros sąrankos](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) ir [diegimo vadovą](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Patvirtinkite prenumeratą, teises, modelio pasiekiamumą, regioninę kvotą ir numatomus mokesčius. Nemokama Azure paskyra negarantuoja prieigos prie visų reikiamų paslaugų ar nemokamo jų naudojimo.

## 2. Atidarykite pasirinktą pavyzdį

Naudokite 1 modulyje inicijuotą saugyklą [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents). Jei jos neinicijavote, pasirinkite vieną iš šių alternatyvų:

- Atidarykite [pavyzdžio Codespace](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klonuokite pavyzdį ir atlikite vietinės aplinkos / kūrimo konteinerio sąranką pagal instrukcijas.
- **Tuščiame kataloge** paleiskite:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Neinicijuokite antro šablono esamame projekte. Tolesnes komandas vykdykite iš pavyzdžio šakninio katalogo, kuriame yra `azure.yaml`, o ne iš kurso saugyklos šakninio katalogo.

Pavyzdyje priglobta agentu paremta pokalbių programa „Container Apps“ aplinkoje ir suteikiami palaikomieji „Foundry“ ištekliai. Peržiūrėkite dabartinę architektūrą ir pasirenkamas paslaugas, o ne laikykite seną ekrano kopiją tiksliu išteklių sąrašu.

![Architektūros iliustracija](../../../../../translated_images/lt/architecture.8cec470ec15c65c7.webp)

## 3. Diekite apgalvotai

```bash
azd auth login
azd up
```

Peržiūrėkite raginimus:

1. Pasirinkite unikalų AZD aplinkos pavadinimą.
2. Pasirinkite numatytąją prenumeratą, o ne tiesiog pirmą pasiūlytą prenumeratą.
3. Pasirinkite regioną, kuriame palaikomas reikiamas modelis / versija / SKU ir turite kvotą.
4. Perskaitykite išteklių suteikimo, diegimo ir po diegimo vykdomų veiksmų išvestį.

Peržiūrėtos numatytosios reikšmės: `gpt-5-mini`, versija `2025-08-07` ir `GlobalStandard`. Patikrinkite inicijuotą šabloną ir [palaikomus modelių ir regionų derinius](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Nėra regiono, kuriame veikimas būtų visuotinai garantuotas.

Diegimo trukmė gali skirtis. Jei išteklių suteikti nepavyksta, išsaugokite klaidos informaciją ir prieš bandydami dar kartą pašalinkite jos priežastį. Nenaikinkite diegimo ir neatlikite negrįžtamo išteklių panaikinimo kaip bendro trikčių šalinimo veiksmo.

## 4. Patikrinkite programą

```bash
azd show
```

Atidarykite `api_and_frontend` galinį punktą arba raskite „Container App“ diegimo išteklių grupėje [Azure portale](https://portal.azure.com/). Jei reikia prisijungti, vadovaukitės pavyzdžio prieigos / autentifikavimo instrukcijomis; neišjunkite autentifikavimo, kad patikrinimas pavyktų.

![Programos ekrano iliustracija](../../../../../translated_images/lt/03-test-application.471910da12c3038e.webp)

Išbandykite kelis [pavyzdinius klausimus](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Bendro pobūdžio faktinį klausimą.
- Klausimą, į kurį atsakymas turėtų būti pateiktas pavyzdyje įkeltuose dokumentuose.
- Klausimą, į kurį negalima atsakyti remiantis tais dokumentais.

Patikrinkite, ar įkeliama vartotojo sąsaja, atsako API, ieškant naudojami numatyti duomenys, citatos atitinka šaltinio turinį, o į nepagrįstus klausimus tinkamai reaguojama. Vien sėkmingas pranešimas `azd up` šių rezultatų nepatvirtina.

## 5. Patikrinkite įdiegtą agentą

Atidarykite projektą [Foundry portale](https://ai.azure.com/). Peržiūrėtoje portalo darbo eigoje pasirinkite **Build**, tada **Agents** ir raskite pavyzdžio sukurtą agentą. Naršymo elementų pavadinimai gali keistis.

Užsirašykite:

- Agento pavadinimą ir versiją.
- Jo sukonfigūruotą modelio diegimą.
- Faktines instrukcijas ir įjungtus įrankius.
- Kokie failai ar paieškos indeksas prijungti ir ar sąranka sėkmingai baigta.

Peržiūrėtame pavyzdyje vertinimo bandymams naudojamas agento identifikatorius formatu `agent_name:agent_version`. Nekopijuokite klasikinio agento / gijos identifikatoriaus iš senos ekrano kopijos į naujesnę API darbo eigą.

Palyginkite įkeltus dokumentus su `src/files/` inicijuotoje peržiūroje. Ankstesnėse ekrano kopijose buvo rodoma 32 failai; šis skaičius nėra garantuota dabartinė numatytoji reikšmė. Patikrinkite kiekvieną atsakymą apie pavyzdinius klientus / produktus pagal tikruosius sintetinius šaltinio duomenis ir šiam pratimui neįkelkite tikrų klientų duomenų.

## 6. Palyginkite su žaidimų aikštele

Atidarykite pasirinkto agento žaidimų aikštelę „Foundry“ aplinkoje ir užduokite tą patį informacijos paieškos klausimą. Palyginkite su įdiegta programa sukonfigūruotą agento versiją, įrankius, citatas ir atsakymų kokybę.

Atsakymai yra tikimybiniai, todėl pažodinis sutapimas nėra kriterijus. Jei rezultatai labai skiriasi, patikrinkite, ar programa ir žaidimų aikštelė naudoja tą patį projektą, agentą / versiją ir žinių šaltinį.

## 7. Patikrinkite stebimumo būtinas sąlygas

Pavyzdžio [stebimumo vadovas](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) yra pagrindinis informacijos šaltinis apie sekimo, vertinimo ir red-team testų sąranką.

Peržiūrėtoje numatytojoje infrastruktūros konfigūracijoje „Application Insights“ įjungta, bet **kliento sekimas išjungtas** (`ENABLE_AZURE_MONITOR_TRACING=false`). Stebėjimo ištekliaus sukūrimas neįrodo, kad programa eksportuoja sekimo duomenis. 5 modulyje aptariamas sekimo įjungimas ir bandomosios užklausos siuntimas.

Paleisties / API klaidoms tirti naudokite „Container App“ programos žurnalus. „Foundry“ aplinkoje peržiūrėkite agento galimus sekimo ir stebėjimo rodinius. Vertinimo įrašams reikia atitinkamos konfigūracijos, palaikomų vertintuvų / regiono ir tikrų užklausų; negarantuojama, kad jie bus automatiškai rodomi po kiekvieno paleidimo.

Palikite raginimų / atsakymų turinio fiksavimą išjungtą, nebent būtų peržiūrėti privatumo, saugojimo, prieigos ir duomenų maskavimo reikalavimai.

## 8. Supraskite aplinkos reikšmes

AZD saugo pasirinktą aplinką vietoje `.azure/<environment-name>/`. Išsaugotas įvesties reikšmes ir diegimo išvestis galima nuskaityti taip:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` pateikia visas reikšmes, tarp kurių gali būti konfidencialios konfigūracijos. Nekopijuokite šios išvesties į viešas problemas ar žurnalus.

AZD naudoja pasirinktą aplinką vykdydama savo komandas / veiksmus, o proceso aplinkos kintamieji taip pat gali turėti įtakos komandoms ir šablonams. Tai **neeksportuoja** reikšmių į pagrindinį apvalkalą ar kiekvieną atskirai paleistą Python procesą. Vadovaukitės pavyzdžio [vietinio kūrimo instrukcijomis](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Šablono numatytosios reikšmės gali būti pritaikytos faile `infra/main.parameters.json`, net jei jos nerodomos kaip aiškios vietinės reikšmės. Savavališko kintamojo nustatymas nepakeičia infrastruktūros, nebent šablonas jį naudoja.

Pavyzdžiui, norėdami aiškiai pasirinkti peržiūrėtas numatytąsias modelio reikšmes:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Pirmiausia patikrinkite suderinamumą, pajėgumą, pasiekiamumą ir numatomus pakeitimus. Infrastruktūros naujinimams reikia suteikti išteklius; vien `azd deploy` nepakanka. Palaikomiems modelio pakeitimams paprastai nereikia išardyti visos programos.

`azd env refresh` nuskaito pasiekiamos aplinkos diegimo išvestis; jis neatkuria visų pasirinktinių įvesčių, nesinchronizuoja slaptųjų duomenų ir nepakeičia konfigūracijos valdymo.

## 9. Užfiksuokite pradinę būseną

- [ ] Patikrinta teisinga aplinka, prenumerata, regionas ir modelis.
- [ ] Išteklių suteikimas, diegimas ir būtini sąrankos veiksmai baigti be neišspręstų klaidų.
- [ ] Patikrinta prieiga prie programos, pokalbių funkcija, informacijos paieška ir citatos.
- [ ] Nustatytas agentas / versija ir žinių šaltinis.
- [ ] Užfiksuotos stebimumo būtinos sąlygos ir likusios kliūtys.

Tęskite skyrių [Šablono išskaidymas](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->