# Konteinerirakenduse juurutamise näited AZD-ga

See kataloog sisaldab kahte õppimisnäidet lähtekoodi,
Bicepi taristukirjelduste ja `azure.yaml`-ga. Kumbki pole tootmiskasutuseks kõvendatud.

## Näite valimine

| Näide | Teostatud funktsioonid | Eeltingimus |
|---|---|---|
| [Lihtne Flaski API](../../../../examples/container-app/simple-flask-api) | Üks Python CRUD API, mälus hoitavad üksused, tervisekontrollid, HTTP-põhine skaleerimine | Põhiteadmised käsureast ja HTTP-st |
| [Kahe teenusega mikroteenused](../../../../examples/container-app/microservices) | Node.js-i lüüs, sisemine kirjutuskaitstud Pythoni tooteteenus, telemeetria ja skaleerimine | Lõpeta kõigepealt ühe teenuse näide |

Arvesta seadistamise ja kontrollimisega 30–60 minutit. Azure'i ressursside loomise aeg varieerub.

## Eeltingimused

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) kontrollkäskude jaoks
- Docker, mille deemon töötab, nende konteineripiltide koostamiseks
- Azure'i tellimus, mis võimaldab ressursse luua ja mille piirkondlik kvoot on piisav
- Kestnäidete jaoks Bash või samaväärsed PowerShelli käsud

```bash
azd version
az version
docker info
azd auth login
az login
```

Nendel kahel tööriistal on eraldi sisselogimisseansid. Kasuta ajakohast stabiilset azd-versiooni; praegune
ülevaatuse ajal valideeritud väljalase (2026-12-10) on versioon 1.40.1. Väited vanema miinimumversiooni kohta ei ole
ühilduvuse garantii.

## Kiirkäivitus

Käivita hoidla juurkataloogist:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Oodatud tulemus: HTTP 200 koos `"status": "healthy"`-ga. Järgi näite README-d, et luua,
lugeda, uuendada ja kustutada üksus ning vaadata logisid.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Esmane ettevalmistus kasutab avalikku hello-world-pilti pordil 80. Teenusepõhised
Bicepi parameetrifailid võimaldavad `azd deploy` selle asendada koostatud rakendusepildiga
ja õige rakenduse pordiga/kontrollid (Flaski puhul 8000/toote puhul ja lüüsi puhul 8080).
Hoia neid faile koos nende `azure.yaml` `module` seadetega.

## Seadistus: mis mida muudab

`azure.yaml` valib lähtekataloogid, keeled, hostid ja juurutusmoodulid.
Konteineri CPU/mälu, sisene liiklus, kontrollid, koopiate arv ja skaleerimisreeglid on määratletud
failis **Bicep,**, mitte suvalistes `resources`, `scale`või `regions` teenuse atribuutides.

`azd env set SOME_VALUE ...` salvestab väärtuse lokaalselt. See muudab juurutatud
ressurssi ainult siis, kui parameeter, keskkonna vastendus või haakskript seda sõnaselgelt kasutab.
Need näited ei kasuta väärtusi `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`ega azd keskkonnamuutujatest pärinevaid kohandatud canary-seadeid.
Muuda asjakohast Bicepi faili ja käivita `azd up` ressursside taasloomiseks ja juurutamiseks.

Ära paiguta rakenduse lähtekoodi kausta `infra/`. `project` peab osutama lähte-
kataloogile, mis sisaldab Dockerfile'i ja sõltuvuste manifesti.

## Seire ja kulud

- `azd monitor --logs` avab portaali vaate; see ei ole terminali logivoog.
  Kasuta käsku `az containerapp logs show --follow` koos tegeliku ressursinimega.
- Lihtne API kirjutab stdout-logid, mida kogutakse Container Apps/Log Analyticsi kaudu.
  Selle loodud Application Insightsi ressurssi ei instrumenteerita automaatselt.
- Mikroteenuste lüüs kasutab Node.js-i Application Insightsi SDK-d; Pythoni
  teenus kasutab Flaski päringute, toetatud sõltuvuste ja rakenduse logide jaoks Microsofti toetatud
  OpenTelemetry distributsiooni, kui selle ühendusstring on määratud.
- Nullkoopiani skaleerimine võib arvutuskulusid vähendada, kuid registri ja logide allaneelamise/salvestusruum
  võib siiski raha maksta. Mikroteenuste vaikeseaded hoiavad koopiad käimas.
  Hinda oma piirkonda ja kasutust
  [Azure'i hinnakalkulaatoris](https://azure.microsoft.com/pricing/calculator/).

## Täiustatud mustrid — teostused puuduvad

Need on arhitektuurilised suunad, mitte täiendavad lokaalsed projektid ega käivitusvalmis koodinäited:

- **Püsivad andmed ja autentimine:** asenda mälus hoitavad andmed ning lisa
  Microsoft Entra ID autentimine/ja autoriseerimine enne tootmiskasutust.
- **Blue-green-juurutus/canary-juurutus:** kasuta Container Appsi mitme versiooni režiimi, versioonide
  silte, liikluskaale, tervisekontrolli ja tagasipööramise protseduure.
  Nendes näidetes puudub `deploymentStrategy: canary` azd konfiguratsioon.
  Vaata [versioonide haldamist](https://learn.microsoft.com/azure/container-apps/revisions).
- **Mitu piirkonda:** loo Bicepis eraldi keskkonnad ja rakendused ning kavanda
  globaalne marsruutimine ja andmete järjepidevus. Teenuste `regions` loend ei ole azd
  juurutusmehhanism.
- **Järjekorra töötlejad:** lisa töötleja lähtekood, sõltuvused, järjekorraressursid, andmetasandi rollidega hallatav
  identiteet ja autentitud skaleerimisreegel. Ära kopeeri tühja
  rada `src/worker` ja eelda, et saad käivitatava projekti.
- **Dapr:** loo komponendid, seadista külgprotsess, paigalda sobiv SDK
  ja teosta oleku/ning pub-subi tõrgete käsitlemine.
- **Saladused:** kasuta võimaluse korral hallatavat identiteeti ja rollimääranguid. Pelgalt
  Key Vaulti loomine ei anna rakendustele ligipääsu ega laadi saladusi.

## Versioonid ja lokaalsed regressioonikontrollid

Pildid kasutavad Node.js 26 LTS-i ja Python 3.15. Microsoft OpenTelemetry 1.6.0
deklareerib `Python >=3.10` ilma ülempiirita; selle PyPI klassifikaatorid
loetlevad praegu versioone kuni 3.14-ni, mis ei välista sõnaselgelt versiooni 3.15.
Sõltuvused on kinnitatud stabiilsetele väljalasetele, mida kontrolliti 2026-12-10.

• **Pythoni API-d**: Flask 3.1.3, Werkzeug 3.1.9 ja Gunicorn 27.0.1.
• **Lüüs**: Express 5.3.0, Axios 1.22.0 ja Application Insights 3.17.1.
  `npm ci` kasutab hoidlas olevat tervikluskontrolliga lukufaili.
  Ühilduvuse ülekirjutused säilitavad eksportija `1.0.0-beta.47` ja OpenTelemetry API
  `1.9.1` SDK OpenTelemetry 2.x sõltuvusgraafi jaoks; eksportija `beta.48` toob kaasa
  ühildumatu 3.x sõltuvusgraafi. Päris lubatud SDK-ga regressioonitest kaitseb seda piiri.
• **Pythoni telemeetria**: `microsoft-opentelemetry` 1.6.0 asendab kasutuselt kõrvaldatud
  `opencensus-ext-azure`-i. Selle stabiilne distributsioon sisaldab lähtekoodi eelväljalaske
  OpenTelemetry instrumentatsioone/ja eksportijaid; see on toetatud paketi
  sõltuvuste komplekt, mitte väide, et iga siirdepakett oleks GA-versioon.
• **Piltide tõmbamine**: igal rakendusel on oma kasutajale määratud hallatav identiteet, millel on
  registri ulatusega `AcrPull`; registri administraatori paroolid on keelatud. Juurutav
  põhisubjekt vajab lisaks ressursside loomise õigusele ka rollimäärangute loomise õigust.
  `LegacyRegistryPermissions` valib sõnaselgelt ACR-i RBAC-režiimi, et `AcrPull`;
  ABAC-ile üleminekuks on vaja teistsuguseid hoidla rolle.

Järgi kõigepealt iga näite lähtekooditestide käske. Seejärel käivita hoidla juurkataloogist ühised HTTP suitsutestid
aadressil **ainult oma lokaalsetes konteinerites**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Avalda toote port 8000 hosti pordina 8001, et teha toote otsekontrolle.
Määramata URL-id jätavad vastava näite vahele. Peata ainult oma tootekonteiner ja testi seejärel tõrgete
käsitlemist käskudega `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
ja sama unittest-käsuga (jäta `PRODUCT_URL` määramata). Käivita see pärast uuesti.
Testid hõlmavad päris CRUD-toiminguid, kirjutuskaitstud tooteid, lüüsi päringute edastamist ja puhastatud
503 tõrkeid. Azure'i toiminguid ega mandaate pole vaja.

Ametlikud viited: [Pythoni elutsükkel](https://devguide.python.org/versions/),
[Node.js-i väljalasked](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API ja käituskeskkonna tugi](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[ülesvoolu väljalasete ajalugu](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
ja [Microsofti alustamissoovitus](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Dockeri järgud kasutavad vaikimisi avalikku PyPI-d/ja npm-i. Kui sinu keskkond kasutab heakskiidetud
anonüümset peeglit, anna ette `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` või
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Ära kunagi pane mandaate järgu
argumentidesse, lukufailidesse, `.env` failidesse ega hoidlasse lisatud lähtekoodi. Genereeri npm-i lukufail uuesti käsuga
nii, `npm install --package-lock-only --omit-lockfile-registry-resolved` et
keskkonnaspetsiifilisi paketihoidla/konto URL-e ei salvestata; tervikluskontrolli räsi jäävad alles.

Bicepi mallid kasutavad stabiilseid API-sid:
[Container Apps/keskkonnad 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
ja [ressursirühmad 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokaalne kompileerimine ei tõenda juurutamise õnnestumist; vanemad Bicepi tüübituletid võivad
hoiatada, et uusim Registry skeem pole saadaval.

### Valideerimise hetkeseis — 2026-12-10

Lüüsi pilt koostati edukalt lokaalses ARM64 Docker Engine'is
(Node.js 26.15.0-ga). Mõlemad Pythoni pildid ehitati uuesti ja neid testiti
`--platform linux/amd64`abil, käivitades Python 3.15.3. Kõik pildid töötavad UID 1000 all. Heakskiidetud anonüümset
paketi peeglit kasutati, sest testkeskkonnas nurjusid avaliku paketi-CDN-i TLS-käepigistused;
sertifikaadikontrolle ei keelatud ja versioone ei viidud madalamale.
`azd` seadistab Container Appsi piltide järgu vaikimisi AMD64-le; lokaalsed pilditestid ei asenda
juurutamise ja telemeetria Azure'is vastuvõtmise valideerimist.

• **Lähtekooditestid**: Flask: 5/5, toode: 6/6, lüüs: 8/8 testi läbisid, sealhulgas iga lüüsi tootemarsruudi päris
  viiesekundiline ajalõpp. Mõlemad Pythoni pildid läbisid
  `python -m pip check`kontrollid; lüüs `npm ls --omit=dev` ei teatanud probleemidest.
• **HTTP suitsutestid**: kõik kolm testikomplekti läbisid testid koostatud konteinerite vastu
  dünaamiliselt määratud loopback-portidel. Ainult tootekonteineri peatamine
  andis puhastatud lüüsi 503 vastused; selle taaskäivitamine taastas 200 vastused.
  Peatatud ja/taaskäivitatud konteineri testid jätsid tahtlikult vahele kaks sõltumatut testikomplekti.
  Need täiskomplekti kontrollid kasutasid algselt Python 3.14; pärast uuendamist versioonile 3.15.3
  läbisid mõlemad Pythoni pildid taas lähtekooditestid, sõltuvuste kontrollid ja päris
  Gunicorni HTTP CRUD- ning/kirjutuskaitstud kontrollid AMD64-l.
• **Telemeetria käivitumine**: paigaldatud Microsofti distributsiooni konsoolieksportija
  väljastas võrguühenduseta päris Flaski päringu jälje. Azure'isse eksportimist ja andmete vastuvõtmist
  ei katsetatud. Järelkontrolliga telemeetriatestid tuvastasid puuduvaid
  SERVER-jälgi enne raamistiku importimisjärjekorra parandamist. Node vajas samuti puhast,
  ühilduvat OpenTelemetry sõltuvusgraafi: varasemad segatud API versioonid
  jätsid HTTP-põhiste testide läbimisest hoolimata kasutusele tühitoimelise pakkuja. Parandatud lukufail
  genereeritakse ilma varasemate partneralduslahenduse hoiatusteta ning päris SDK
  ekspordib nüüd lokaalselt salvestatud päringu- ja/sõltuvuste jäljed ühise jälje ID-ga.
• **Taristu**: need ainult kohaliku keskkonna käsud kompileerisid mõlemad peamised mallid
  ja nende teenusemoodulid Bicep 0.48.1-ga:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompilaator hoiatas, et `BCP081` Registry API 2026-11-01 (tüüpe pole veel
selles lokaalses kompilaatoripaketis) ning teatas uuema Bicepi saadavusest; globaalseid tööriistu
ei uuendatud. `git diff --check -- examples/container-app` läbis kontrolli. Hoidla
võrguühenduseta linkide kontrollija valideeris kõik kolm muudetud README-faili: 15 kohalikku linki, null
tõrget (käivitati ühekordses konteineris, sest hostis polnud Markdowni).
Azure'i ressursitoiminguid,
pilve juurutamist, piltide avaldamist ega reaalajas telemeetria kontrollimist nende näidete puhul ei tehtud.
Ressursside loomine,/juurutamine ja Azure'i RBAC-õiguste levik
on eraldi integratsioonikontrollid.

## Puhastamine

Näite kataloogist:

```bash
azd down
```

Vaata kustutamise kinnitusküsimused üle ja kinnita, et spetsiaalne ressursirühm eemaldatakse.
Ära kasuta neid näiteid tootmise lähtekohana ilma täiendava kavandamise ja testimiseta.

[Näidete register](../README.md) · [Kursuse avaleht](../../README.md) ·
[Container Appsi dokumentatsioon](https://learn.microsoft.com/azure/container-apps/) ·
[Teata probleemist](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->