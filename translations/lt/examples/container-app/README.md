# „Container App“ diegimo pavyzdžiai su AZD

Šiame kataloge pateikiami du mokomieji pavyzdžiai su šaltinio kodu, Dockerfile failais,
„Bicep“ infrastruktūra ir `azure.yaml`. Nė vienas iš jų nėra paruoštas naudoti produkcinėje aplinkoje.

## Pasirinkite pavyzdį

| Pavyzdys | Įgyvendinta | Būtinos žinios |
|---|---|---|
| [Paprasta Flask API](../../../../examples/container-app/simple-flask-api) | Vienos Python CRUD API, atmintyje saugomi elementai, būklės patikros, HTTP apkrovos mastelio keitimas | Pagrindinės CLI ir HTTP žinios |
| [Dviejų paslaugų mikropaslaugos](../../../../examples/container-app/microservices) | Node.js šliuzas, vidinė tik skaitoma Python produktų paslauga, telemetrija ir mastelio keitimas | Pirmiausia atlikite vienos paslaugos pavyzdį |

Skirkite 30–60 minučių, įskaitant sąranką ir patikrą. „Azure“ išteklių parengimo trukmė skiriasi.

## Būtinosios sąlygos

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) patikros komandoms
- Docker su veikiančiu demonu, skirtas šiems konteinerių atvaizdams kurti
- „Azure“ prenumerata su teisėmis kurti išteklius ir pakankama regiono kvota
- Bash apvalkalo pavyzdžiams arba lygiavertės „PowerShell“ komandos

```bash
azd version
az version
docker info
azd auth login
az login
```

Šie du įrankiai turi atskiras prisijungimo sesijas. Naudokite dabartinę stabilią azd versiją; peržiūros metu
patvirtinta versija (2026-12-10) yra 1.40.1. Teiginiai, kad senesnės versijos yra minimali versija, nėra
suderinamumo garantija.

## Greita pradžia

Iš saugyklos šakninio katalogo:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Tikėtinas rezultatas: HTTP 200 ir `"status": "healthy"`. Vadovaukitės pavyzdžio README, kad sukurtumėte,
perskaitytumėte, atnaujintumėte ir ištrintumėte elementą bei peržiūrėtumėte žurnalus.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Pradinis parengimas naudoja viešą „hello-world“ atvaizdą 80 prievade. Konkrečioms paslaugoms skirtuose
„Bicep“ parametrų failuose galima `azd deploy` jį pakeisti sukurtu programos atvaizdu
ir teisingu programos prievadu/patikroms (8000, skirtu Flask/produktui, 8080 – šliuzui).
Šiuos failus laikykite kartu su jų `azure.yaml` `module` nustatymais.

## Konfigūracija: kas ką keičia

`azure.yaml` pasirenkami šaltinio katalogai, kalbos, prieglobos aplinkos ir diegimo moduliai.
Konteinerio CPU/atmintis, įeinantis srautas, patikros, replikų skaičius ir mastelio keitimo taisyklės apibrėžiami
„Bicep“ faile **o ne atsitiktinėse**, arba `resources`, `scale`paslaugų ypatybėse. `regions` saugo reikšmę vietoje. Ji pakeičia įdiegtą

`azd env set SOME_VALUE ...` išteklių tik tada, jei ją aiškiai naudoja parametras, aplinkos susiejimas arba kabliukas.
Šiuose pavyzdžiuose nenaudojama
arba pasirinktiniai canary nustatymai iš azd aplinkos reikšmių. `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`Redaguokite atitinkamą „Bicep“ failą ir vykdykite
kad ištekliai būtų parengti iš naujo ir įdiegti. `azd up` Nedėkite programos šaltinio į

turi rodyti į šaltinio `infra/`. `project` katalogą, kuriame yra Dockerfile ir priklausomybių aprašas.
Stebėsena ir išlaidos

## atidaro portalo rodinį; tai nėra terminalo žurnalų srautas.

- `azd monitor --logs` Naudokite
  su tikruoju ištekliaus pavadinimu. `az containerapp logs show --follow` Paprastosios API stdout žurnalai renkami per Container Apps
- Log Analytics./Jos parengtas Application Insights išteklius automatiškai nėra instrumentuojamas.
  Mikropaslaugų šliuzas naudoja Node.js Application Insights SDK; Python
- paslauga naudoja „Microsoft OpenTelemetry“ palaikomą Flask užklausų, palaikomų priklausomybių
  ir programos žurnalų platinamąjį paketą, kai nustatyta jo ryšio eilutė.
  Mastelio sumažinimas iki nulio gali sumažinti skaičiavimo išlaidas, tačiau registro ir žurnalų įrašymo
- saugykla/vis tiek gali kainuoti. Numatytoji mikropaslaugų konfigūracija palaiko veikiančias replikas.
  Įvertinkite savo regioną ir naudojimą naudodami
  „Azure“ kainų skaičiuoklę
  [Pažangesni šablonai — neįgyvendintos funkcijos](https://azure.microsoft.com/pricing/calculator/).

## Tai projektavimo kryptys, o ne papildomi vietiniai projektai ar paruošti kopijuoti ir vykdyti fragmentai:

Nuolatiniai duomenys ir autentifikavimas

- **pakeiskite atmintyje saugomas duomenų saugyklas ir pridėkite:** „Microsoft Entra ID“ autentifikavimą
  bei autorizavimą prieš naudodami produkcinėje aplinkoje./Blue-green
- **canary/naudokite Container Apps kelių versijų režimą, versijų:** žymas, srauto svorius, būklės patikrą ir grąžinimo į ankstesnę versiją procedūras.
  Šiuose pavyzdžiuose nėra
  azd konfigūracijos. `deploymentStrategy: canary` Žr.
  versijų valdymą [Keli regionai](https://learn.microsoft.com/azure/container-apps/revisions).
- **kurkite atskiras aplinkas ir programas „Bicep“ faile bei suprojektuokite:** visuotinį maršrutizavimą ir duomenų nuoseklumą. Paslaugų
  sąrašas nėra azd `regions` diegimo mechanizmas.
  Eilių apdorojimo darbuotojai
- **pridėkite darbuotojo šaltinio kodą, priklausomybes, eilės išteklius, valdomą:** tapatybę su duomenų plokštumos vaidmenimis ir autentifikuotą mastelio keitimo taisyklę. Nekopijuokite
  tuščio
  kelio ir nesitikėkite, kad projektą bus galima paleisti. `src/worker` Dapr
- **parenkite komponentus, sukonfigūruokite sidecar, įdiekite atitinkamą SDK:** ir įgyvendinkite būsenos
  bei pub-sub klaidų apdorojimą./Paslaptys
- **kai įmanoma, naudokite valdomą tapatybę ir vaidmenų priskyrimus. Vien:** Key Vault sukūrimas nesuteikia programoms prieigos ir neįkelia paslapčių.
  Versijos ir vietinės regresijos patikros

## Atvaizduose naudojamos Node.js 26 LTS ir Python 3.15. „Microsoft OpenTelemetry“ 1.6.0

nurodo
be viršutinės versijos ribos; šiuo metu PyPI klasifikatoriuose `Python >=3.10` nurodomos versijos iki 3.14, tačiau tai nereiškia, kad 3.15 aiškiai nepalaikoma.
Priklausomybės prisegtos prie stabilių leidimų, patikrintų 2026-12-10.
Python API

• **Flask 3.1.3, Werkzeug 3.1.9 ir Gunicorn 27.0.1.**: Šliuzas
• **Express 5.3.0, Axios 1.22.0 ir Application Insights 3.17.1.**: naudoja į saugyklą įrašytą vientisumą tikrinantį užrakto failą.
  `npm ci` Suderinamumo išimtys palieka eksportuotoją
  ir OpenTelemetry API `1.0.0-beta.47` SDK OpenTelemetry 2.x priklausomybių grafui; eksportuotojas
  `1.9.1` įtraukia `beta.48` nesuderinamą 3.x priklausomybių grafą. Tikroji įjungto SDK regresijos patikra apsaugo nuo šios problemos.
  Python telemetrija
• **1.6.0 pakeičia nebenaudojamą**: `microsoft-opentelemetry` . Į stabilų platinamąjį paketą įtraukti upstream išankstinio leidimo
  `opencensus-ext-azure`OpenTelemetry instrumentavimo įrankiai
  ir eksportuotojai; tai palaikomo paketo/priklausomybių rinkinys, o ne teiginys, kad visi tranzityviniai paketai yra GA.
  Atvaizdų gavimas
• **kiekviena programa turi jai priskirtą atskirą valdomą vartotojo tapatybę su**: registrui taikoma
  ; registro administratoriaus slaptažodžiai išjungti. Diegiantis `AcrPull`principas turi turėti leidimą kurti vaidmenų priskyrimus ir išteklius.
  aiškiai parenka ACR RBAC režimą, skirtą
  `LegacyRegistryPermissions` perjungti į ABAC reikia kitokių saugyklos vaidmenų. `AcrPull`;
  Pirmiausia vykdykite kiekvieno pavyzdžio šaltinio kodo testavimo komandas. Tada iš saugyklos šakninio katalogo

vykdykite bendruosius HTTP dūmų testus, nukreiptus tik į
jūsų vietinius konteinerius **Tiesioginiams produkto patikrinimams publikuokite produkto 8000 prievadą kaip pagrindinio kompiuterio 8001 prievadą.**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Nenustatyti URL praleidžia tą pavyzdį. Sustabdykite tik produkto konteinerį, tada patikrinkite klaidų
apdorojimą naudodami
ir tą pačią unittest komandą `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
palikite (nenustatytą `PRODUCT_URL` . Po to paleiskite konteinerį iš naujo.)Testai apima tikrą CRUD, tik skaitomus produktus, užklausų persiuntimą per šliuzą ir nuasmenintas
503 klaidas. „Azure“ operacijų ar prisijungimo duomenų nereikia.
Oficialūs šaltiniai:

Python gyvavimo ciklas [Node.js leidimai](https://devguide.python.org/versions/),
[Flask](https://nodejs.org/en/about/previous-releases),
[Werkzeug](https://pypi.org/project/Flask/3.1.3/),
[Gunicorn](https://pypi.org/project/Werkzeug/3.1.9/),
[Express](https://pypi.org/project/gunicorn/27.0.1/),
[Axios](https://www.npmjs.com/package/express/v/5.3.0),
[Application Insights](https://www.npmjs.com/package/axios/v/1.22.0),
[„Microsoft OpenTelemetry“ 1.6.0 API ir vykdymo aplinkos palaikymas](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[upstream leidimų istorija](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[ir](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
„Microsoft“ rekomendacija pradedant naudoti [Docker atvaizdai pagal numatytuosius nustatymus kuriami naudojant viešą PyPI](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

npm. Jei jūsų aplinkoje naudojamas patvirtintas/anoniminis veidrodis, perduokite
arba `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` . Niekada nedėkite prisijungimo duomenų į kūrimo
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`argumentus, užrakto failus,
failus ar į saugyklą įrašytą šaltinio kodą. Iš naujo sukurkite npm užrakto failą `.env` naudodami
kad `npm install --package-lock-only --omit-lockfile-registry-resolved` aplinkai būdingi paketų šaltinio
paskyrų URL nebūtų įrašyti; vientisumo maišos reikšmės išlieka./„Bicep“ šablonuose naudojamos stabilios API:

Container Apps
[aplinkos 2026-07-01/Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[ir](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
išteklių grupės 2025-04-01 [Vietinis kompiliavimas neįrodo, kad diegimas pavyks; senesni „Bicep“ tipų paketai gali](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
įspėti, kad naujausia Registry schema nepasiekiama.
Patikros momentinė kopija — 2026-12-10

### Šliuzo atvaizdas sėkmingai sukurtas vietiniame ARM64 Docker variklyje

Node.js 26.15.0
(. Abu Python atvaizdai buvo sukurti iš naujo ir išbandyti su), naudojant Python 3.15.3. Visi atvaizdai veikia kaip UID 1000 naudotojas. Patvirtintas anoniminis
`--platform linux/amd64`paketų veidrodis naudotas, nes bandymų aplinkoje nepavyko užmegzti TLS ryšio su viešais paketų CDN; sertifikatų patikros nebuvo išjungtos ir versijos nebuvo sumažintos.
Container Apps atvaizdų kūrimas pagal numatytuosius nustatymus vykdomas AMD64 architektūrai; vietiniai atvaizdų testai nepakeičia
diegimo ir telemetrijos duomenų įrašymo į „Azure“ patikros.
`azd` Šaltinio kodo testai
Flask 5

• **5, produktas 6**: 6, šliuzas 8/8 sėkmingai išlaikyti testai, įskaitant tikrą/penkių sekundžių skirtąjį laiką kiekvienam šliuzo produkto maršrutui. Abu Python atvaizdai išlaikė/; šliuzas
  nepranešė apie problemas.
  `python -m pip check`HTTP dūmų testai `npm ls --omit=dev` visi trys rinkiniai sėkmingai išlaikyti naudojant sukurtus konteinerius ir
• **dinamiškai priskirtus loopback prievadus. Sustabdžius tik produkto konteinerį**: šliuzas grąžino nuasmenintus 503 atsakymus; jį paleidus iš naujo vėl gauti 200 atsakymai.
  Sustabdymo ir
  pakartotinio paleidimo bandymų metu sąmoningai praleisti du nesusiję testų rinkiniai.
  Šios viso steko patikros iš pradžių buvo atliekamos su Python 3.14; atnaujinus iki 3.15.3,/abu Python atvaizdai vėl išlaikė šaltinio kodo testus, priklausomybių patikras ir tikrus
  Gunicorn HTTP CRUD
  tik skaitomų funkcijų patikrinimus AMD64 aplinkoje.
  Telemetrijos paleidimas/įdiegtos „Microsoft“ distribucijos konsolės eksportuotojas
• **atjungties režimu išsiuntė tikrą Flask užklausos seką. Eksportavimas į „Azure“ ir duomenų įrašymas nebuvo**: tikrinami. Vėlesni įjungtos telemetrijos regresijos testai parodė, kad prieš pataisant karkaso importavimo tvarką trūko
  SERVER sekų. Node taip pat reikėjo švaraus,
  suderinamo OpenTelemetry priklausomybių grafo: ankstesnės mišrios API versijos
  paliko neveikiantį teikėją, nors HTTP testai buvo sėkmingi. Sutaisytas užrakto failas
  sukuriamas be ankstesnių priklausomybių sprendimo įspėjimų, o tikras SDK
  dabar eksportuoja vietoje užfiksuotas užklausų
  ir priklausomybių sekas su bendru sekimo ID.
  Infrastruktūra/šios tik vietinės komandos sukompiliavo abu pagrindinius šablonus
• **ir jų paslaugų modulius naudodamos Bicep 0.48.1:**: Kompiliatorius pateikė įspėjimą
  dėl Registry API 2026-11-01

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

tipų, kurių dar nėra `BCP081` šiame vietiniame kompiliatoriaus pakete (ir nurodė, kad yra naujesnis „Bicep“; pasauliniai įrankiai nebuvo
atnaujinti.) sėkmingai išlaikė. Saugyklos
neprisijungus veikianti nuorodų tikrinimo priemonė patikrino visus tris redaguotus README failus: 15 vietinių nuorodų, nulis `git diff --check -- examples/container-app` klaidų
paleista laikinoje talpykloje, nes pagrindinėje sistemoje nebuvo Markdown
Išteklių „Azure“ aplinkoje (operacijos, diegimas debesyje, atvaizdų publikavimas ar tiesioginė telemetrijos patikra).
šiems pavyzdžiams nebuvo atlikti. Išteklių parengimas
diegimas ir „Azure RBAC“ teisių sklaida
lieka atskiromis integravimo patikromis./Išvalymas
Iš pavyzdžio katalogo:

## Peržiūrėkite ištrynimo raginimus ir patvirtinkite, kad tam skirta išteklių grupė pašalinta.

Nenaudokite šių pavyzdžių kaip produkcinės aplinkos pagrindo be papildomo projektavimo ir testų.

```bash
azd down
```

Pavyzdžių rodyklė
Kurso pradžios puslapis

[Container Apps dokumentacija](../README.md) · [Pranešti apie problemą](../../README.md) ·
[Pranešti apie problemą](https://learn.microsoft.com/azure/container-apps/) ·
[Pranešti apie problemą](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->