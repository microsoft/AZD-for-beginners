# Mitme agendiga klienditugi — jaekaubanduse arhitektuurikavand

**5. peatükk: mitme agendiga tehisintellektilahendused**

- [Kursuse avaleht](../README.md)
- [5. peatükk](../docs/chapter-05-multi-agent/README.md)
- [Eeldus: tehisintellekti integreerimine](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [Järgmisena: võimsuse planeerimine](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARM-i taristukarkass](retail-multiagent-arm-template/README.md)

> **Arhitektuurijuhend, mitte töötav rakendus.** Ainsad jaekaubanduse teostuse
> failid on `azuredeploy.json`, `azuredeploy.parameters.json`, ja `deploy.sh` asukohas
> `retail-multiagent-arm-template/`. Ruuteri/kasutajaliidese konteinerid on hello-world
> kohatäited. Kohalikult ei ole ühtegi jaekaubanduse agenti, kasutajaliidest, ingestioonitoru, hindajat, skannerit ega
> rakenduse testikomplekti.

## Ülevaade

**Eesmärk:** kavandada kliendiagendi ja laoseisuagendiga klienditoesüsteem,
selgitada välja, mida taristu pakub, ning kavandada puuduvad rakenduse
liidesekokkulepped ja kontrollid.

**Sihtrühm:** arendajad, kes on läbinud kohalikud näited
[vestlusrakenduse](../../../examples/azure-openai-chat) ja [kahe teenusega konteinerirakenduse kohta](../../../examples/container-app/microservices).
Arhitektuuri uurimiseks arvestage 2–3 tundi. Rakenduse ehitamine on eraldi
projekt: 80–120 arendustundi on näitlik planeerimishinnang
kogenud arendajatele, **mitte valmimislubadus**; tootmiskõlblikuks muutmine, testid,
turvaülevaatus ja käitamine nõuavad lisatööd.

### Õpiväljundid

- Selgitada suunamist, vastuste allikatele tuginemist, tööriistade õigusi ja vestluse omandiõigust.
- Eristada mudeli identifikaatoreid, juurutuste nimesid, API versioone ja ARM-i versioone.
- Kavandada dokumentide ingestioon ja otsing sobivate vektorimõõtmetega.
- Määratleda kontrollitavad funktsionaalsed, hindamise ja tõrgetest taastumise nõuded.
- Eristada valikulisi arhitektuurieesmärke tegelikult loodud ressurssidest.

## Lahenduse arhitektuur

```mermaid
flowchart TB
    User[Customer] --> Frontend[Frontend — must build]
    Frontend --> Router[Authenticated router — must build]
    Router --> Customer[Customer agent — must build]
    Router --> Inventory[Inventory agent — must build]
    Customer --> Chat[Primary chat deployment]
    Inventory --> Mini[Optional mini deployment]
    Customer --> Search[AI Search — empty service]
    Inventory --> Stock[Inventory source + tool — must build]
    Search --> Index[Index + ingestion — must build]
    Blob[Blob documents] --> Processor[Document pipeline — must build]
    Processor --> DocAI[Document Intelligence]
    Processor --> Embeddings[Optional embeddings deployment]
    Processor --> Index
    Router --> Cosmos[Cosmos DB chat-history container]
    Router -. instrument .-> Insights[Optional Application Insights]
    Customer -. instrument .-> Insights
    Eval[Evaluation runner — must build] --> Grader[Grader deployment]
```

See on **rakenduse sihtarhitektuur**, mitte töötavate agenditeenuste
diagramm. ARM-i karkass loob ainult aluseks olevad teenused ja kaks
kohatäitekonteinerit. Front Door, register, hallatavad identiteedid, rollimäärangud,
privaatsed lõpp-punktid, tõrkesiire, rakenduse instrumenteerimine ja häired ei kuulu komplekti.

### Vastutusalad ja liidesekokkulepped

| Komponent | Nõutav käitumine | Valmisoleku tõend |
|---|---|---|
| Kasutajaliides | Autentida kasutajad, kuvada vestlus, laadida dokumendid turvaliselt üles | Kasutajaliidese ja üleslaadimise testid, ligipääsetavad veateated |
| Ruuter | Autoriseerida päringud, valida agent, piirata tööriistakutseid/ajalõppe | Suunamistestid, autoriseerimiskontrollid, tõrketestid |
| Kliendiagent | Tugineda poliitika/tootevastustes heakskiidetud allikatele | Õiged viited, vastamisest hoidumine andmete puudumisel |
| Laoseisutööriist | Lugeda laoseisu autoriteetsest allikast piiratud õigustega | Deterministlikud laoseisutestid; väljamõeldud saadavusandmeid ei ole |
| Dokumenditoru | Eraldada, tükeldada, luua manused, indekseerida, uuendada/kustutada | Indekseeritud testandmed ning korduskatsete/nurjunud sõnumite käsitlemine |
| Vestluste salvestus | Eraldada kasutajate andmed, rakendada säilitamistähtaegu | Kasutajatevahelise autoriseerimise ja TTL-i testid |
| Hindamise käivitaja | Võrrelda väljundeid tegelike kontrollandmete ja hindamiskriteeriumidega | Katvus, tõrgete arv, korratavad aruanded |

Käsitlege ruuterit vastuvõtulauana ja tööriistu piiratud juurdepääsuga sisesüsteemidena:
spetsialisti valimine ei anna õigust pääseda ligi kõigi klientide andmetele.
Rakendage identiteedi- ja õiguskontrolle rakenduse koodis ja andmeteenustes, mitte viipades.

## Taristu ja rakendus

Enne [karkassi README-faili](retail-multiagent-arm-template/README.md) lugege
ressursside loomist. See loetleb täpsed ressursid, režiimid, kulud ja piirangud.

| Loogiline kasutus | ARM-i juurutuse nimi | Mudel / versioon | Vaikeregioon |
|---|---|---|---|
| Kliendivestlus | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| Laoseis | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`, valikuline |
| Manused | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`, valikuline |
| Hindamine | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | Vaikimisi põhiregioon |

Kontrollige mudeli/versiooni/SKU saadavust ja kvooti **igas regioonis**. Chat/mini/grader
kasutavad `GlobalStandard`; manused kasutavad `Standard`. Võimsusühikute ja TPM-i vastavused on
mudelipõhised. Eri tüüpi võimsusühikute liitmine ei taga universaalset kvooti.

Azure OpenAI päringu `model` argument on **juurutuse nimi**, mitte
tingimata kataloogi mudeli identifikaator. Andmetasandi API versioon `2024-10-21`
erineb mudeli versioonist `2025-04-14` ja ARM-i ressursi versioonist `apiVersion`.
Kättesaamatu mudeli probleemi ei saa lahendada ainult andmetasandi API versiooni muutmisega.

`--no-multi-region` jätab teisese ja manuste konto loomata. Peamine vestluskonto ja
sõltumatu hindajakonto jäävad alles. Eraldi mudelikontod ei taga automaatset
tõrkesiiret; selleks on vaja rakendusepoolset suunamist, ühilduvaid juurutusi, seisundikontrolle,
korduskatsete piiranguid ja andmete asukoha nõuete ülevaatamist.

## Teostuse tegevuskava

### 1. Alustage ühest testitud suhtlusest

Enne suure karkassi juurutamist kasutage kohaliku vestluse näidet, et kontrollida
järeldusteenuse ühenduvust. Määratlege üks tüüpiline kliendiküsimus, heakskiidetud
vastuseallikas, oodatav viide ja käitumine allika puudumisel.

### 2. Määratlege suunamise ja tööriistade piirid

Looge oma ruuteri lähtekood, sõltuvuste manifest, Dockerfile ja testid.
Näitlik liidesekokkulepe võiks olla `POST /chat` koos `{"message":"...","conversation_id":"..."}`.
**See lõpp-punkt on disainiettepanek; ARM-i mall seda ei teosta.**

Valideerige päringukeha tüübid/ja piirangud, tuletage kasutaja identiteet autentimisest, jõustage
vestluse omandiõigus, rakendage päringutele ajalõpud ja tagastage tähenduslikud veakoodid.
Ärge käsitlege HTTP-tõrkeid ega tühje vastuseid agendi edukate tulemustena.

### 3. Teostage allikatele tuginemine ja ingestioon

ARM-i mall ei loo otsinguindeksit. See on **näidis-JSON-i
fragment oma indeksi määratluses kohandamiseks**, mitte hoidlas juba olemasolev fail:

```json
{
  "name": "retail-product-index",
  "fields": [
    {"name": "id", "type": "Edm.String", "key": true},
    {"name": "title", "type": "Edm.String", "searchable": true},
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "category", "type": "Edm.String", "filterable": true},
    {
      "name": "content_vector",
      "type": "Collection(Edm.Single)",
      "searchable": true,
      "dimensions": 1536,
      "vectorSearchProfile": "retail-profile"
    }
  ],
  "vectorSearch": {
    "algorithms": [{"name": "retail-hnsw", "kind": "hnsw"}],
    "profiles": [{"name": "retail-profile", "algorithm": "retail-hnsw"}]
  }
}
```

Profiil seob vektorvälja selle algoritmiga. Mõõtmed peavad vastama
tegelikule manuse väljundile (1536 selle `ada-002` juurutuse puhul). Pythonis otsimiseks
kasutage `azure.search.documents.models.VectorizedQuery` mitte mittetäielikku
sõnastikku, milles puudub vektorpäringu liik:

```python
# Reference function only: supply an authenticated async SearchClient and an embedding.
from azure.search.documents.models import VectorizedQuery

async def retrieve(search_client, embedding):
    results = await search_client.search(
        search_text=None,
        vector_queries=[VectorizedQuery(
            vector=embedding,
            k_nearest_neighbors=5,
            fields="content_vector"
        )],
        select=["id", "title", "content"]
    )
    return [document async for document in results]
```

Looge eraldi ingestioonilahendus, mis:

1. Autoriseerib üleslaadimise ning valideerib sisu tüübi ja suuruse.
2. Loeb privaatseid bloobe autentitud SDK-kutsetega. Privaatse bloobi URL üksi
   ei ole **piisav** Document Intelligence'i sisendiks; saatke allalaaditud baidid, kasutades
   `AnalyzeDocumentRequest(bytes_source=...)` või sobiva ulatusega
   lühiajalist SAS-i pärast juurdepääsunõuete läbivaatamist.
3. Eraldab teksti, tükeldab selle manustamise piirangute järgi ja loob manused.
4. Loob stabiilsed ja kehtivad dokumendivõtmed ning laadib tükid koos vastavate vektoritega üles.
5. Kontrollib iga dokumendi indekseerimistulemusi, käsitleb korduskatseid ning uuendab/kustutab aegunud andmed.

Ärge lisage suvalisi kasutaja võtmeid/väärtusi OData filtritesse interpolatsiooni teel. Kasutage lubatud väljade loendit,
valideerige väärtuste tüübid ja paomärkige sõnede jutumärgid. Tõeväärtus- ja arvufiltrid vajavad
tüübistatud literaale, mitte jutumärkides sõnesid.

### 4. Veebiallikatele tuginemine

**Bing Search v7 lõpetati 11. augustil 2025.** Vana `Microsoft.Bing/accounts`
ressurss ja `api.bing.microsoft.com/v7.0/search` näited ei ole toetatud
teostusviis. Hinnake praegu toetatud allikatele tuginemise lahendust
Microsoft Foundrys ning selle SDK, õiguste, arvelduse ja viitamise nõudeid;
siin ei ole ühtegi sellist lahendust teostatud. See ei ole lõpetatud lõpp-punkti otsene asendus.

### 5. Lisage telemeetria ja hindamine

Application Insightsi loomine ei instrumenteeri koodi. Uue rakenduse ehitamisel kasutage
toetatud Azure Monitor OpenTelemetry instrumenteerimist, edastage jälituskontekst
teenuste vahel ning vältige klientide viipade, dokumentide ja saladuste logimist.
Päringu kärpimine **ei** anonümiseeri seda.

Mõõtke päringute kestust, suunamis-/ja tööriistatõrkeid, otsingu asjakohasust, viidete
õigsust, tokenite kasutust ja vastamisest hoidumist. Salvestage tegelikud laoseisu-/poliitikafaktid
koos hindamisjuhtudega: hindaja ei saa faktitäpsust usaldusväärselt määrata
üksnes küsimuse ja vastuse põhjal.

Hindaja juurutus ei ole hindamise käivitaja. Teostage versioonitud hindamiskriteeriumid,
struktureeritud väljundi/skeemi valideerimine, hinnete vahemiku kontrollid, transporditõrgete loendamine
ja inimeste üle vaadatud juhud. Esitage puudulikud/veaga juhud eraldi; ärge muutke
neid edukateks hinneteks ega arvestage neid märkamatult nullkvaliteediga mudelivastustena.

Samuti ei ole mõned märksõnakontrollid turvasertifikaat. Nurjunud HTTP-
päringu, puuduva testistrateegia või tühja vastuse korral peab test olema **mittejäreldav või
nurjunud**, mitte andma tulemuseks „100% turvaline“. Enne tootmiskõlblikkuse kinnitamist tehke volitatud testimine sobivate
tööriistade ja inimülevaatusega.

### 6. Juurutage oma rakendus

Looge oma lähtekoodikataloogid, manifestid, testid, register ja piltide allalaadimise
õigused. Asendage kohatäited koostatud piltidega ning muutke sissetuleva liikluse seadistust/sonde nii, et need
vastaksid iga rakenduse kuulamisporti kasutavatele seadetele. Seadistage käituskeskkonna muutujad Bicepis
või selgesõnalises toetatud azd keskkonnavastenduses.

Üldist `config` sõnastikku azd teenuse all, mis automaatselt
looks käituskeskkonna muutujad, ei ole. `azd env set` muudab ainult ressursse, mis
neid väärtusi selgesõnaliselt kasutavad. Selles karkassis ei ole teostatud kanaarjuurutust, regioonide loendit ega peenhäälestuse liidest.
Ükski neist funktsioonidest ei kuulu karkassi.

## Praktilised disainiülesanded

Need on **arhitektuuriülesanded**, mitte väited käivitatava jaekaubanduse lähtekoodi olemasolu kohta.

### Ülesanne 1: kontrollige piiri

**Lähtepunkt:** kolm faili asukohas `retail-multiagent-arm-template/`.
**Eesmärk:** eristada ressursside loomist rakenduse funktsionaalsusest.
Avage `azuredeploy.json`, leidke mõlemad konteineripildid ja `targetPort` väärtused,
seejärel loetlege hoidlast puuduvad rakenduse komponendid.

**Edukriteeriumid / vastus:** mõlemad pildid on hello-world kohatäited, mis kuulavad
porti 80; agendid, vestluse kasutajaliides, ruuteri käsitlejad, indeksi/ingestioon, hindaja ja skanner
puuduvad. Edukas päring kohatäite juurpunkti ei valideeri `/chat`.
**Levinud probleem:** ressursinimede, näiteks `retail-router` tõlgendamine töötava koodina.

### Ülesanne 2: uurige vektorikonfiguratsiooni

**Lähtepunkt:** ülaltoodud indeksi JSON.
**Eesmärk:** mõista välja → profiili → algoritmi seost.
Tehke kindlaks, milliseid väärtusi tuleb muuta teistsuguse väljundmõõtmega
manusemudelile üleminekul, seejärel uurige `retrieve` funktsiooni.

**Edukriteeriumid / vastus:** muutke välja `dimensions` tegelikule vektori pikkusele;
hoidke `vectorSearchProfile` vastavuses deklareeritud profiili ja selle algoritmiga;
päringu `fields` peab nimetama vektorvälja. Looge olemasolevate dokumentide vektorid uuesti,
kui manusemudel muutub.
**Levinud probleem:** ainult mudeli nime muutmine, jättes alles ühildumatud vektorid.

### Ülesanne 3: määratlege tõrketest

**Lähtepunkt:** vastutusalade tabel.
**Eesmärk:** vältida ekslikku eduteadet.
Kirjutage oodatav käitumine olukordadeks, kus laoseisu API pole saadaval, otsinguindeksis pole
sobivaid dokumente ja hindamispäring tagastab HTTP 503.

**Edukriteeriumid / vastus:** väljamõeldud laoseisuandmeid ei esitata; konteksti puudumisel hoidutakse selgesõnaliselt vastamisest või
edastatakse juhtum edasi; hindamine teatab transporditõrkest, mitte
edukast kvaliteedi- või turvakontrollist. Rakenduse ehitamisel lisage käivitatavad testid.
**Levinud probleem:** kõigi erandite püüdmine ja tühja vastusega jätkamine.

## Kulud, tõrkeotsing ja puhastamine

- Taristuga kaasnevad püsikulud ka tühjade otsinguindeksite ja kohatäite-
  rakenduste korral. Kasutage jooksvaid piirkondlikke hindu; „minimaalne“ ega mitme regiooniga lahendus ei tähenda tasuta kasutust.
- Tokenite kulud sõltuvad mudelist, vahemällu salvestatud/salvestamata sisendist, väljundist ja juurutuse SKU-st.
  Suunamine säästab raha ainult siis, kui mõõdetud töökoormus ja kvaliteeditulemused seda õigustavad;
  kindel 60–80% sääst ei ole garanteeritud.
- Enne ressursside loomist kontrollige mudeli saadavust ja kvooti; eristage õiguste,
  juurutuse nime, regiooni, mudeli versiooni ja API versiooni vigu.
- Ärge käivitage puuduvaid `setup-data.sh`, hindaja CLI-sid ega `pytest tests/` käske.
  Nende teostused kuuluvad teie arendustööde loendisse.
- Karkass kasutab ainult ARM-i: järgige selle
  [kontrollimise ja puhastamise juhiseid](retail-multiagent-arm-template/README.md).
  `azd down` ei halda neid ressursse.

## Seotud materjalid

- [Töötav kohaliku vestluse näide](../../../examples/azure-openai-chat)
- [Töötav kahe teenusega konteinerinäide](../../../examples/container-app/microservices)
- [AI Searchi vektorindeksid](https://learn.microsoft.com/azure/search/vector-search-how-to-create-index)
- [Container Appsi dokumentatsioon](https://learn.microsoft.com/azure/container-apps/)
- [Tõrkeotsing](../docs/chapter-07-troubleshooting/common-issues.md)
- [Teatage probleemist](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->