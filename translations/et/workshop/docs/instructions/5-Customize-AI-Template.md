# 5. Malli kohandamine

[!TIP]
> **SELLE MOODULI LÕPUKS OSKAD:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Lähteolukorra kindlakstegemine

Kasuta lähtestatud [Alustamine AI-agentidega](https://github.com/Azure-Samples/get-started-with-ai-agents) hoidlat eelmistest moodulitest. Pane enne muudatuste tegemist kirja malli versioon, AZD versioon, valitud keskkond, mudeli juurutus ja toimivad näidisküsimused.

Näidis rakendab agendipõhist vestlusrakendust. See **ei** muutu kahe agendiga jaemüügisüsteemiks pelgalt keskkonnamuutujate määramise või täiendavate juhisefailide salvestamisega. Täiendavad agendid, tööriistakäsitlejad, suunamine, autoriseerimine ja andmetele juurdepääs nõuavad rakendusekoodi.

Uuri Foundry's praegu juurutatud agendi juhiseid ja tööriistu. Katseta üht faktiküsimust, üht teabeotsinguküsimust ja üht küsimust, millele näidisandmed vastata ei suuda. Kontrolli viiteid tegelike lähtedokumentide põhjal, mitte ära eelda, et ladus vastus on õige.

## 5.2 Teadmiste otsingu kohandamine

Mall toetab failipõhist otsingut ja valikulist Azure AI Searchi integratsiooni. Järgi [kehtivat AI Searchi juhendit](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) indekseerimise ja tööriista seadistamise kohta.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Teenuse lubamine on vaid üks osa otsingust. Enne oma andmete üleslaadimist:

1. Veendu, et sul on dokumentide kasutamiseks luba, ja eemalda tundlik teave.
2. Vali sinu piirkonnas toetatav manustamismudel ning määra sellega ühilduv versioon, juurutuse tüüp ja vektorite mõõtmed.
3. Loo/ja täida indeks näidise dokumenteeritud protsessi järgi.
4. Seadista agendi otsingutööriist seda indeksit kasutama.
5. Testi otsingut, viiteid, autoriseerimist ja käitumist olukorras, kus asjakohast dokumenti pole.

Ära vaheta `text-embedding-3-small` teisele manustamismudelile ilma mõõtmeid kontrollimata ja vektoreid vajaduse korral uuesti üles ehitamata/või uuesti indekseerimata. Selline nimetus nagu `retail-products` ei ole rakendatud kataloog ega juurdepääsukontrolli eeskiri.

## 5.3 Jälgimine ja monitooring

Järgi [näidise jälgitavuse juhendit](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Veendu, et vajalik Application Insightsi ressurss ja ühendus on juba olemas; kui muudad taristu seadeid, kasuta `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Saada testpäring ja vaata seejärel üle Container Appi rakenduslogid ning agendi jäljevaade Foundry's. Kontrolli latentsust, tööriistakutseid, tõrkeid ja päringu ning jälje vahelist seost. Ära eelda, et telemeetria on ühendatud vaid seetõttu, et juurutamine õnnestus.

Jäta `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` välja lülitatuks, kui sa pole selgesõnaliselt üle vaadanud nõusolekut, andmete redigeerimist, säilitusaega ja juurdepääsukontrolli. Jäljed võivad sisaldada tundlikke tööriistaargumente või dokumendisisu isegi siis, kui tavalised rakenduslogid tunduvad ohutud.

## 5.4 Agendi hindamine

Näidise hindamise käivituspunkt on nüüd [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), mitte `evals/` kataloog. Kasuta näidise juurkaustas Pythoni keskkonda, mis vastab dokumenteeritud nõuetele:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Enne käivitamist täida [hindamise eeltingimused](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testid laadivad seadistuse valitud `.azure/<environment>/.env`keskkonnast; veendu, et valitud on õige keskkond. Olulised sisendid on muu hulgas järgmised:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, kasutades praeguse näidise nõutud vormingut (ülevaadatud versioon kasutab `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, mida kasutatakse hindamismudeli juurutusena

Uuri teste, et mõista hindaja valikut, lävendeid, nõutavaid rolle ja mudelikulusid. Testide edukas läbimine ei tähenda automaatselt, et kvaliteedikontrolli lävend on ületatud; vaata üle hinded, ebaõnnestunud/ja tõrkega lõppenud juhud ning lingitud Foundry tulemused.

### Eraldi AZD-i hindamislaiendus

Eespool kirjeldatud Pythoni test on **näidisele omane töövoog**. Valikuline `azure.ai.evaluations` laiendus on teistsugune töövoog, millel on oma `evals/azure.eval.yaml` seadistus. See paigaldatakse eraldi ega kuulu üldiselt kättesaadavasse `microsoft.foundry` 1.0 komplekti:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Laienduse täieliku seadistuse kohta leiad teavet juhendist [hindamise töövood ja üleminek](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Alates agents-laienduse versioonist beta.22 ära kasuta eemaldatud `azd ai agent eval` käske. Hindamislaienduse paigaldamine ei teisenda näidise Pythoni teste ega loo automaatselt hindamisseadistust.

Eraldi **üldiselt kättesaadava majutatud agendi harjutuse jaoks**, kasuta väljaspool selle töötoa näidist asuvat tühja kausta ja järgi [Foundry kohalikust pilve juhendit](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). See kasutab AZD versiooni 1.37.0 või uuemat, `microsoft.foundry` komplekti, Python 3.13 või uuemat versiooni ning praegust uv-d. Sa uurid `azure.yaml`, testid kohapeal Agent Inspectoriga, juurutad lähtekoodi Foundry kaugkoostamiseks ja koostad/vaatad andmestiku ja hindamismaatriksi üle, enne kui seadistad `azd ai eval init --name quality`. Ära asenda selle näidise teste ega eelda, et komplekti paigaldamine muudab selle majutusmudelit.

## 5.5 Tehisintellekti punatiimi testimine ja pidev hindamine

Praegune näidis pakub [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Enne käivitamist täida eeltingimused ning vaata üle sihtmärk ja kulud:

```bash
pytest tests/test_red_teaming.py -s
```

Kasuta testimiseks selleks volitatud juurutust ja sünteetilisi andmeid. Vaata loodud ründekatsed ja tulemused üle; see skannimine ei tõenda, et rakendus on turvaline või nõuetele vastav.

Jälgitavuse [juhend](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) kirjeldab ka konteineri käivitamisel seadistatavat pidevat hindamist. See hindab kasutajate tegelikke suhtlusi, mitte loodud testiliiklust, ja hindajate tugi oleneb piirkonnast. Kui suhtlusi pole, ei teki ka hindamistulemusi. Kontrolli paigaldatud näidise versiooni ja hindaja seadistust, selle asemel et eeldada, et kõik juurutused kasutavad samu vaikeväärtusi.

Autentimine on hindamisest eraldi. Järgi näidise dokumenteeritud identiteedi-/ja juurdepääsu seadistamise juhiseid. Avaliku lõpp-punkti kaitsmiseks pole dokumenteeritud „lihtautentimise varuvarianti”, millele saaks loota.

## 5.6 Kujundusharjutus: jaemüügi kohandamine

> [!WARNING]
> **Kujundusharjutus, mitte valmis juurutus**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Koosta lühike plaan, mis käsitleb järgmist:

| Valdkond | Otsus ja kogutavad tõendid |
|------|----------------------------------|
| Agentide vastutusalad | Alusta ühe agendiga või põhjenda eraldi Shopperi ja Loyalty agentide ning suunamisloogika kasutamist |
| Andmed | Määra sünteetiline kataloog/ja preemiaprogrammi andmestik ning uuenduste eest vastutaja |
| Tööriistad | Rakenda esmalt kirjutuskaitstud käsitlejad; määra kirjutustoimingute autoriseerimine ja valideerimine |
| Mudelid | Vali saadaoleva mudeli/versioon/ja SKU-de kombinatsioonid ning kontrolli kvooti; väldi kasutamata mudelite juurutamist |
| Otsing | Määra indekseerimine, manustuste mõõtmed, viited ja dokumenditaseme juurdepääsukontrollid |
| Hindamine | Lisa oodatud vastuste, toetamata küsimuste, tööriistakasutuse ja ohutuse juhud ning määra selged lävendid |
| Toimingud | Määra telemeetria, latentsuse/veaeelarved, kulupiirangud ja koristamise eest vastutaja |

Salvestamine `custom-agents/shopper-agent-instructions.md` ei pane näidist seda laadima. Leia rakendusekood, mis loob/või uuendab agendi, ühenda ülevaadatud juhised seal ning kontrolli enne testimist agendi versiooni. Juhised ei saa anda juurdepääsu andmetele ega tööriistadele, mida sa pole rakendanud.

Rakenda muudatusi ükshaaval, juuruta mõjutatud komponendid uuesti ning käivita lähteolukorra küsimused ja hindamised uuesti. Võrdluseks jäta alles toimiv versioon. Arhitektuurilise inspiratsiooni saamiseks vaata [jaemüügi arhitektuuriskeemi](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), mis pole samuti täielik jaemüügirakendus.

> [!NOTE]
> **SELLE LABORITÖÖ LÕPUKS PEAKSID OLEMA**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Jätka jaotisega [Taristu eemaldamine](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->