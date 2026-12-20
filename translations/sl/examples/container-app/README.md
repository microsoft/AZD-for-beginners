# Primeri nameščanja Container App z AZD

Ta imenik vsebuje dva učna primera s izvorno kodo, Dockerfile-i,
infrastrukturo Bicep in `azure.yaml`. Nobeden ni produkcijsko utrjen.

## Izberite primer

| Vzorec | Kaj je implementirano | Predpogoji |
|---|---|---|
| [Preprosto Flask API](../../../../examples/container-app/simple-flask-api) | Enoten Python CRUD API, elementi v pomnilniku, zdravstvene preveritve, HTTP skaliranje | Osnovno znanje CLI in HTTP |
| [Mikrostoritvi z dvema servisoma](../../../../examples/container-app/microservices) | Node.js prehod, interno le za branje Python produktna storitev, telemetrija in skaliranje | Najprej dokončajte enostaven enostoritveni primer |

Predviden čas 30–60 minut vključno z nastavitvijo in preverjanjem. Časi dodelitve Azure se razlikujejo.

## Predpogoji

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) za preverjalne ukaze
- Docker z zagonskim daemon-om za gradnjo container slik
- Azure naročnina z dovoljenji za ustvarjanje virov in zadostno regionalno kvoto
- Bash za primere s terminalom ali ustrezni PowerShell ukazi

```bash
azd version
az version
docker info
azd auth login
az login
```

Orodji imata ločeni prijavni seji. Uporabite trenutno stabilno različico azd; trenutno
preverjena izdaja v času pregleda (2026-12-10) je 1.40.1. Starejše navedbe o minimalnih različicah niso
zagotovilo združljivosti.

## Hitri začetek

Iz korena repozitorija:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Pričakovano: HTTP 200 z `"status": "healthy"`. Sledite navodilom v pripomočku README za ustvarjanje,
branje, posodabljanje in brisanje elementa ter pregled dnevnikov.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Začetna dodelitev uporablja javno hello-world sliko na vratih 80. Specifične
Bicep parametarske datoteke omogočajo, da `azd deploy` zamenja to s sestavljeno aplikacijsko sliko
in pravilnimi vrati/aplikacijskimi preveritvami (8000 za Flask/produkt, 8080 za prehod).
Te datoteke shranjujte z njihovimi `azure.yaml` `module` nastavitvami.

## Konfiguracija: kaj spreminja kaj

`azure.yaml` izbere izvorne mape, jezike, gostitelje in module za nameščanje.
CPU/pomnilnik vsebnika, dostop, preveritve, število replik in pravila skaliranja so definirana
v **Bicep**, ne v poljubnih `resources`, `scale` ali `regions` lastnostih servisa.

`azd env set SOME_VALUE ...` lokalno shrani vrednost. Spreminja le nameščen
vir, če parameter, preslikava okolja ali povezava eksplicitno porabi to
vrednost. Ti primeri ne uporabljajo `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ali lastnih nastavitvah kanarčkov iz vrednosti okolja azd.
Uredite ustrezen Bicep in za ponovno dodelavo ter namestitev zaženite `azd up`.

Ne shranjujte izvora aplikacije pod `infra/`. `project` mora kazati na izvorno
mapo, ki vsebuje Dockerfile in manifest odvisnosti.

## Nadzor in stroški

- `azd monitor --logs` odpre pogled portala; ne gre za tok terminalskega dnevnika.
  Uporabite `az containerapp logs show --follow` z dejanskim imenom vira.
- Preprosti API zapisuje dnevnike stdout, zbrane prek Container Apps/Log Analytics.
  Njegov ustvarjeni vir Application Insights ni samodejno instrumentiran.
- Mikrostoritveni prehod uporablja SDK Node.js Application Insights; storitev Python
  uporablja podprto distribucijo Microsoft OpenTelemetry za zahteve Flask,
  podprte odvisnosti in dnevnike aplikacije, ko je nastavljen njen povezovalni niz.
- stroški registra ter vnosa dnevnikov//shranjevanja
  lahko še vedno nastajajo. Privzete nastavitve mikrostoritev ohranjajo replike zagnane.
  Ocenite svojo regijo in uporabo v
  [kalkulatorju cen Azure](https://azure.microsoft.com/pricing/calculator/).

## Napredni vzorci — implementacije niso vključene

To so smernice za oblikovanje, ne dodatni lokalni projekti ali koščki za kopiranje in zagon:

- **Stalni podatki in avtentikacija:** zamenjajte pomnilniške skladišča in dodajte
  Microsoft Entra ID avtentikacijo/avtorizacijo pred produkcijo.
- **Blue-green/canary:** uporabite način več različic Container Apps, oznake različic,
  uteži prometa, preverjanje zdravja in postopke povrnitve.
  V teh primerih ni `deploymentStrategy: canary` azd konfiguracije.
  Glejte [upravljanje različic](https://learn.microsoft.com/azure/container-apps/revisions).
- **Večregijski:** ustvarite ločena okolja in aplikacije v Bicep ter oblikujte
  globalno usmerjanje in konsistenco podatkov. Seznam servisnih `regions` ni azd
  mehanizem za nameščanje.
- **Delavci čakalnih vrst:** dodajte izvor delavca, odvisnosti, vire čakalne vrste, upravljan
  identiteto z vlogami podatkovne ravni in overjeno pravilo za skaliranje. Ne kopirajte
  prazne poti `src/worker` in ne pričakujte izvedljivega projekta.
- **Dapr:** zagotovite komponente, konfigurirajte pomočnika (sidecar), namestite ustrezni SDK,
  in implementirajte obravnavo napak za stanje/pub-sub.
- **Skrivnosti:** kjer je mogoče, uporabljajte upravljano identiteto in dodelitve vlog. Samo
  ustvarjanje Key Vaulta ne podeli aplikacijam dostopa ali naloži skrivnosti.

## Različice in lokalna regresijska preverjanja

Slike uporabljajo Node.js 26 LTS in Python 3.15. Microsoft OpenTelemetry 1.6.0
deklarira `Python >=3.10` brez zgornje omejitve; njegovi klasifikatorji PyPI trenutno
navajajo različice do vključno 3.14, kar ne pomeni izrecne izključitve različice 3.15.
Odvisnosti so zaklenjene na stabilne izdaje, preverjene 2026-12-10.

• **API-ji za Python**: Flask 3.1.3, Werkzeug 3.1.9 in Gunicorn 27.0.1.
• **Prehod**: Express 5.3.0, Axios 1.22.0 in Application Insights 3.17.1.
  `npm ci` uporablja zaklenitveno datoteko, vključeno v repozitorij in preverjeno glede integritete.
  Združljivostne preglasitve ohranjajo izvoznik `1.0.0-beta.47` in API OpenTelemetry
  `1.9.1` za graf OpenTelemetry 2.x SDK-ja; izvoznik `beta.48` vključi nezdružljiv graf 3.x. Resnični regresijski preizkus z omogočenim SDK-jem varuje to mejo.
  nezdružljiv graf 3.x. Resnični regresijski preizkus z omogočenim SDK-jem varuje to mejo.
• **Telemetrija Python**: `microsoft-opentelemetry` 1.6.0 nadomešča opuščeni
  `opencensus-ext-azure`. Njegova stabilna distribucija vključuje predizdajne različice iz izvornega projekta
  instrumentacij/izvoznikov OpenTelemetry; to je podprti paket
  nabor odvisnosti, ne trditev, da je vsak prehodni paket splošno razpoložljiv.
• **Prenosi slik**: vsaka aplikacija ima svojo uporabniško dodeljeno upravljano identiteto z
  obsegom, omejenim na register `AcrPull`; gesla skrbnika registra so onemogočena. Glavni subjekt, ki izvaja uvedbo
  potrebuje dovoljenje za ustvarjanje dodelitev vlog in virov.
  `LegacyRegistryPermissions` izrecno izbere način RBAC v ACR za `AcrPull`;
  preklop na ABAC zahteva drugačne vloge za repozitorije.

Najprej za vsak vzorec izvedite ukaze za izvorne teste. Nato v korenu repozitorija
zaženite skupne hitre teste HTTP proti **samo svojim lokalnim vsebnikom**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Objavite vrata izdelka 8000 kot vrata gostitelja 8001 za neposredna preverjanja izdelka.
Če URL-ji niso nastavljeni, se ta vzorec preskoči. Ustavite samo vsebnik izdelka, nato preizkusite obravnavo napak
z `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
in isti ukaz unittest (pustite `PRODUCT_URL` nenastavljen). Nato ga znova zaženite.
Preizkusi zajemajo dejanske operacije CRUD, izdelke samo za branje, posredovanje prek prehoda in sanirane
napake 503. Operacije Azure ali poverilnice niso potrebne.

Uradni viri: [Življenjski cikel Pythona](https://devguide.python.org/versions/),
[Izdaje Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Podpora za API in izvajalno okolje Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[zgodovina izdaj v upstreamu](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
in [Microsoftovo priporočilo za uvajanje](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Gradnje Docker privzeto uporabljajo javni PyPI/npm. Če vaše okolje uporablja odobren
anonimni zrcalni strežnik, podajte `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` ali
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Poverilnic nikoli ne vnašajte v
argumente za gradnjo, datoteke zaklepanja, `.env` datoteke ali potrjeno izvorno kodo. Znova ustvarite datoteko npm lock
z `npm install --package-lock-only --omit-lockfile-registry-resolved` tako da
okolju specifičnih virov/računov URL-ji niso zabeleženi; zgoščene vrednosti za preverjanje celovitosti ostanejo.

Predloge Bicep uporabljajo stabilne API-je:
[Container Apps/okolja 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
in [skupine virov 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokalno prevajanje ne dokazuje uspešne uvedbe; starejši paketi tipov Bicep morda
opozarjajo, da najnovejša shema Registry ni na voljo.

### Posnetek preverjanja — 2026-12-10

Slika prehoda je bila uspešno zgrajena v lokalnem pogonu Docker ARM64
(Node.js 26.15.0). Obe sliki Python sta bili znova zgrajeni in preizkušeni z
`--platform linux/amd64`, pri čemer se izvaja Python 3.15.3. Vse slike se izvajajo kot UID 1000. Odobreno anonimno
zrcalo paketov je bilo uporabljeno, ker postopki TLS-rokovanja z javnimi CDN-ji za pakete niso uspeli v
testnem okolju; preverjanja potrdil niso bila onemogočena in nobena različica ni bila znižana.
`azd` privzeto nastavi gradnje slik Container Apps na AMD64; preizkusi lokalnih slik niso
nadomestilo za preverjanje uvajanja in vnosa telemetrije v Azure.

• **Preizkusi izvorne kode**: Flask 5/5, produkt 6/6, prehod 8/8 uspešnih, vključno z dejansko
  petsekundno časovno omejitvijo za vsako produktno pot prehoda. Obe Pythonovi sliki sta uspešno prestali
  `python -m pip check`; prehod `npm ls --omit=dev` ni poročal o težavah.
• **Hitri preizkusi HTTP**: vsi trije sklopi so bili uspešno izvedeni v zgrajenih vsebnikih na
  dinamično dodeljenih povratnih vratih. Ustavitev samo vsebnika produkta
  je povzročila prečiščene odgovore prehoda 503; njegov ponovni zagon je obnovil odgovore 200.
  Ustavljeni/in znova zagnani preizkusi so namenoma izpustili dva nepovezana sklopa.
  Ti celoviti preizkusi so sprva uporabljali Python 3.14; po posodobitvi na 3.15.3,
  sta obe Pythonovi sliki uspešno prestali preizkuse izvorne kode, preverjanja odvisnosti in dejanske
  HTTP CRUD z Gunicornom/preverjanja samo za branje znova na AMD64.
• **Zagon telemetrije**: konzolni izvoznik nameščene Microsoftove distribucije
  je brez povezave ustvaril dejanski razpon zahteve Flask. Izvoz in zaužitje podatkov v Azure nista bila
  preizkušena. Nadaljnji regresijski preizkusi z omogočeno telemetrijo so znova pokazali manjkajoče
  razpone SERVER pred popravkom vrstnega reda uvažanja ogrodja. Node je prav tako potreboval čisto,
  združljivo drevo odvisnosti OpenTelemetry: prejšnje mešane različice API-ja so
  pustile neaktivnega ponudnika, čeprav so bili preizkusi samo HTTP uspešni. Popravljena zaklenjena
  datoteka se generira brez prejšnjih opozoril o razreševanju vrstnikov, dejanski SDK pa
  zdaj izvaža lokalno zajete razpone zahtev/in odvisnosti s skupnim ID-jem sledi.
• **Infrastruktura**: ti ukazi, namenjeni samo lokalni uporabi, so prevedli obe glavni predlogi
  in njuna servisna modula z Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Prevajalnik je opozoril `BCP081` za Registry API 2026-11-01 (vrste, ki še niso prisotne v
tem lokalnem svežnju prevajalnika) in ponudil novejši Bicep; globalna orodja niso bila
posodobljena. `git diff --check -- examples/container-app` je bil uspešen. Repozitorijev
preverjevalnik povezav brez povezave je preveril vse tri urejene datoteke README: 15 lokalnih povezav, nič
napak (zagon je potekal v začasnem vsebniku, ker gostitelj ni imel Markdowna).
Za Azure ni bilo
operacij z viri, uvajanja v oblak, objave slik ali preverjanja telemetrije v živo
izvedenih za te vzorce. Priprava/uvajanje in propagacija Azure RBAC
ostajajo ločena integracijska preverjanja.

## Čiščenje

Iz vzorčne mape:

```bash
azd down
```

Preglejte pozive za brisanje in potrdite odstranitev namenjene skupine virov.
Ne uporabljajte teh vzorcev kot osnovo za produkcijsko okolje brez dodatnega načrtovanja in testov.

[Indeks primerov](../README.md) · [Domača stran tečaja](../../README.md) ·
[Dokumentacija Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Prijavite težavo](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->