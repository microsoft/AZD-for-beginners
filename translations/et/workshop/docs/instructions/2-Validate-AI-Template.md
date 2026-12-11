# 2. Malli valideerimine

> Allikmaterjalid vaadati üle AZD 1.37.2 ja praeguse näidise põhjal 4. novembril 2026. Ekraanipildid on illustratiivsed; portaali navigeerimine, malli vaikeväärtused ja teenuste saadavus võivad muutuda. Selle ülevaatuse käigus ei tehtud Azure'i reaalset juurutust.

> [!TIP]
> **Selle mooduli lõpuks oskad:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Kontrolli eeltingimusi

Tööriist [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) haldab rakenduse juurutamist, kasutades malli konfiguratsiooni, taristut ja koodi. Kontrolli installitud versiooni:

```bash
azd version
```

Vajaduse korral kasuta [praeguse installi/värskendamisjuhiseid](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) vajaduse korral. Läbi vaadatud näidis deklareerib AZD `>=1.14.0`, kuid soovitatav on praegune toetatud väljalase. Valikulistel AI-laiendustel on eraldi versiooninõuded; selle näidise tavapärane `azd up` töövoog ei nõua agents-laiendust.

Enne ressursside loomist tutvu näidise [Azure'i konto seadistamise](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) ja [juurutamisjuhendiga](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Kinnita oma tellimus, õigused, mudeli kättesaadavus, piirkondlik kvoot ja eeldatavad kulud. Azure'i tasuta konto ei taga juurdepääsu kõigile nõutavatele teenustele ega nende tasuta kasutamist.

## 2. Ava valitud näidis

Kasuta [AI-agentidega alustamise](https://github.com/Azure-Samples/get-started-with-ai-agents) hoidlat, mis lähtestati moodulis 1. Kui sa pole seda lähtestanud, vali üks järgmistest alternatiividest:

- Ava [näidise Codespace](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klooni näidis ja järgi selle kohaliku/dev-containeri seadistust.
- Tühjas **kataloogis**, käivita:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Ära lähtesta olemasoleva projekti peale teist malli. Käivita järgnevad käsud näidise juurkataloogist, mis sisaldab `azure.yaml`, mitte kursuse hoidla juurkataloogist.

Näidise agenti kasutav vestlusrakendus töötab Container Appsis ja loob toetavaid Foundry ressursse. Vaata üle praegune arhitektuur ja valikulised teenused, mitte ära käsitle vana ekraanipilti täpse ressursside loendina.

![Näidislik arhitektuur](../../../../../translated_images/et/architecture.8cec470ec15c65c7.webp)

## 3. Juuruta teadlikult

```bash
azd auth login
azd up
```

Vaata viibad üle:

1. Vali kordumatu AZD keskkonna nimi.
2. Vali kavandatud tellimus, mitte lihtsalt esimene pakutav tellimus.
3. Vali piirkond, kus nõutav mudel on toetatud/versiooni/SKU ja sinu kvoodi jaoks.
4. Loe läbi ressursside ettevalmistamise, juurutamise ja juurutamisjärgsete konksude väljund.

Läbi vaadatud vaikeväärtused hõlmavad `gpt-5-mini`versiooni `2025-08-07`ja `GlobalStandard`. Kontrolli lähtestatud malli ning [toetatud mudeli/ja piirkonna kombinatsioone](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Ühegi piirkonna toimivus pole universaalselt garanteeritud.

Juurutuse kestus on erinev. Kui ressursside loomine nurjub, salvesta viga ja kõrvalda selle põhjus enne uuesti proovimist. Ära kustuta juurutust ega pühi ressursse jäädavalt üldise tõrkeotsingu võttena.

## 4. Valideeri rakendus

```bash
azd show
```

Ava aadress `api_and_frontend`või leia Container App juurutuse ressursirühmast [Azure'i portaalis](https://portal.azure.com/). Kui sisselogimine on nõutav, järgi näidise juurdepääsu/autentimisjuhiseid; ära lülita autentimist välja, et suitsutest läbi läheks.

![Näidislik rakenduse kuva](../../../../../translated_images/et/03-test-application.471910da12c3038e.webp)

Proovi mõnda [näidisküsimust](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Üldine faktiküsimus.
- Küsimus, mille vastus peaks sisalduma näidises üles laaditud dokumentides.
- Küsimus, millele ei saa nende dokumentide põhjal vastata.

Kontrolli, et kasutajaliides laaditakse, API vastab, otsing kasutab eeldatud andmeid, viited vastavad allika sisule ja vastamata küsimusi käsitletakse asjakohaselt. Edukas `azd up` sõnum üksi ei tõenda nende tulemuste saavutamist.

## 5. Uuri juurutatud agenti

Ava oma projekt [Foundry portaalis](https://ai.azure.com/). Läbi vaadatud portaali töövoos vali **Build**, seejärel **Agents**, ja leia näidise loodud agent. Navigeerimissildid võivad muutuda.

Pane kirja:

- Agendi nimi ja versioon.
- Selle konfigureeritud mudelijuurutus.
- Tegelikud juhised ja lubatud tööriistad.
- Millised failid või otsinguindeks on ühendatud ning kas seadistamine õnnestus.

Läbi vaadatud näidis kasutab hindamistestides agendi identifikaatorit `agent_name:agent_version` kujul. Ära kopeeri vanalt ekraanipildilt klassikalise agendi/lõime identifikaatorit uuemasse API töövoogu.

Võrdle üles laaditud dokumente failiga `src/files/` oma lähtestatud versioonis. Varasematel ekraanipiltidel oli 32 faili; see arv ei ole praeguse vaikeväärtusena garanteeritud. Kontrolli tegelike sünteetiliste lähteandmete põhjal kõiki näidisklientide/toodete kohta käivaid vastuseid ning ära laadi selle harjutuse jaoks üles päris kliendiandmeid.

## 6. Võrdle mänguväljakuga

Ava Foundrys valitud agendi mänguväljak ja esita sama otsinguküsimus. Võrdle konfigureeritud agendi versiooni, tööriistu, viiteid ja vastuste kvaliteeti juurutatud rakendusega.

Vastused on tõenäosuslikud; sõnasõnaline kokkulangevus pole kriteerium. Kui tulemused erinevad oluliselt, kontrolli, kas rakendus ja mänguväljak kasutavad sama projekti, agenti/versiooni ja teadmiste allikat.

## 7. Kontrolli jälgitavuse eeltingimusi

Näidise [jälgitavuse juhend](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) on jälgede, hindamise ja punase meeskonna testimise seadistamise tõeallikas.

Läbi vaadatud taristu vaikeväärtustes on Application Insights lubatud, kuid **kliendi poole jälgimine on keelatud** (`ENABLE_AZURE_MONITOR_TRACING=false`). Seireresursi loomine ei tõenda, et rakendus ekspordib jälgi. Moodulis 5 käsitletakse jälgimise lubamist ja testpäringu tegemist.

Kasuta Container Appi rakenduse logisid käivitamise ja/API vigade uurimiseks. Foundrys vaata agendi saadaolevaid jälgimis- ja seirevaateid. Hindamiskirjed nõuavad asjakohast konfiguratsiooni, toetatud hindajate/piirkonda ja tegelikke päringuid; nende automaatset ilmumist iga käituse puhul ei saa tagada.

Jäta viiba-/ja vastuse sisu hõivamine keelatuks, välja arvatud juhul, kui privaatsus-, säilitus-, juurdepääsu- ja andmete redigeerimise nõuded on läbi vaadatud.

## 8. Mõista keskkonnaväärtusi

AZD salvestab valitud keskkonna asukohta `.azure/<environment-name>/`. Püsivaid sisendeid ja juurutuse väljundeid saab lugeda käsuga:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` loetleb kõik väärtused, mis võivad sisaldada tundlikku konfiguratsiooni. Ära kleebi seda väljundit avalikesse probleemikirjeldustesse ega logidesse.

AZD kasutab valitud keskkonda käskude/konksude käitamisel, samal ajal kui protsessi keskkonnamuutujad võivad samuti käske ja malle mõjutada. See **ei** ekspordi väärtusi sinu emakoorele ega igale eraldi käivitatud Pythoni protsessile. Järgi näidise [kohaliku arenduse juhiseid](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Malli vaikeväärtusi saab rakendada `infra/main.parameters.json` ilma et need oleksid selgesõnaliste kohalike väärtustena nähtaval. Suvalise muutuja määramine ei muuda taristut, välja arvatud juhul, kui mall seda kasutab.

Näiteks vaadatud mudeli vaikeväärtuste selgesõnaliseks valimiseks:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Vaata esmalt üle ühilduvus, võimekus, kättesaadavus ja kavandatud muudatused. Taristu värskendamiseks on vaja ressursside ettevalmistamist; `azd deploy` üksi ei piisa. Toetatud mudelimuudatused ei nõua tavaliselt kogu rakenduse mahavõtmist.

`azd env refresh` toob kättesaadava keskkonna juurutuse väljundid; see ei taasta kõiki kohandatud sisendeid, sünkrooni saladusi ega asenda konfiguratsioonihaldust.

## 9. Pane algseis kirja

- [ ] Kinnita keskkond, tellimus, piirkond ja mudel.
- [ ] Ressursside ettevalmistamine, juurutamine ja nõutavad seadistamiskonksud lõpetati lahendamata vigadeta.
- [ ] Kontrolli rakendusele juurdepääsu, vestlust, otsingut ja viiteid.
- [ ] Tuvasta agendi/versioon ja teadmiste allikas.
- [ ] Pane kirja jälgitavuse eeltingimused ja kõik allesjäänud takistused.

Jätka teemaga [Malli lahtivõtmine](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->