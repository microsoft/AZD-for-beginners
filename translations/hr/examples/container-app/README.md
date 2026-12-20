# Primjeri implementacije Container Appsa s AZD-om

Ovaj direktorij sadrži dva uzorka za učenje sa izvornim kodom, Dockerfileovima,
Bicep infrastrukturom i `azure.yaml`. Nijedan nije za produkciju.

## Odaberite primjer

| Uzorak | Što je implementirano | Preduvjeti |
|---|---|---|
| [Jednostavni Flask API](../../../../examples/container-app/simple-flask-api) | Jedan Python CRUD API, stavke u memoriji, health probeovi, HTTP skaliranje | Osnovno znanje CLI-a i HTTP-a |
| [Mikroservisi s dvije usluge](../../../../examples/container-app/microservices) | Node.js gateway, interno read-only Python service za proizvode, telemetrija i skaliranje | Prvo dovršite uzorak s jednom uslugom |

Planirajte 30–60 minuta uključujući postavljanje i provjeru. Vrijeme za Azure provisioning varira.

## Preduvjeti

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) za naredbe provjere
- Docker s pokrenutim daemon-om za izradu ovih container imageova
- Azure pretplata s dopuštenjima za kreiranje resursa i dovoljno regionalnog kvote
- Bash za shell primjere, ili odgovarajuće PowerShell naredbe

```bash
azd version
az version
docker info
azd auth login
az login
```

Oba alata imaju zasebne sesije prijave. Upotrijebite aktualni stabilni azd; trenutačno
izdanje potvrđeno u vrijeme pregleda (2026-12-10) iznosi 1.40.1. Starije tvrdnje o minimalnoj verziji nisu
jamstvo kompatibilnosti.

## Brzi početak

Iz korijena repozitorija:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Očekivano: HTTP 200 s `"status": "healthy"`. Slijedite README uzorka za kreiranje,
čitanje, ažuriranje i brisanje stavke te pregled zapisa.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Početno postavljanje koristi javni hello-world image na portu 80. Specifične
Bicep parametarske datoteke omogućuju `azd deploy` zamjenu s izgrađenim imageom aplikacije
i ispravnim portom/probe za aplikaciju (8000 za Flask/proizvod, 8080 za gateway).
Ove datoteke zadržite sa njihovim `azure.yaml` `module` postavkama.

## Konfiguracija: što mijenja što

`azure.yaml` bira izvorišne direktorije, jezike, hostove i module implementacije.
CPU/memorija kontejnera, ulazi, probeovi, brojevi replika i pravila skaliranja definiraju se
u **Bicep-u**, a ne proizvoljnim svojstvima usluga kao što su `resources`, `scale` ili `regions`.

`azd env set SOME_VALUE ...` pohranjuje vrijednost lokalno. Ona mijenja implementirani
resurs samo kada parametar, mapiranje okoline ili hook eksplicitno koristi tu
vrijednost. Ovi primjeri ne koriste `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ili prilagođene canary postavke iz azd varijabli okoline.
Uredite odgovarajući Bicep i pokrenite `azd up` za ponovno postavljanje i implementaciju.

Nemojte stavljati izvor aplikacije pod `infra/`. `project` mora pokazivati na izvorni
direktorij koji sadrži Dockerfile i manifest ovisnosti.

## Praćenje i troškovi

- `azd monitor --logs` otvara prikaz na portalu; to nije tok zapisnika terminala.
  Upotrijebite `az containerapp logs show --follow` s nazivom stvarnog resursa.
- Jednostavni API zapisuje stdout zapisnike koje prikuplja Container Apps/Log Analytics.
  Njegov dodijeljeni resurs Application Insights nije automatski instrumentiran.
- pristupnik mikrousluga koristi Node.js Application Insights SDK; Python
  usluga koristi podržanu Microsoftovu OpenTelemetry distribuciju za Flask zahtjeve,
  podržane ovisnosti i zapisnike aplikacije kada je postavljen niz za povezivanje.
- Skaliranje na nulu može smanjiti troškove računalnih resursa, no registar i unos//pohrana
  i dalje mogu stvarati troškove. Zadane postavke mikrousluga održavaju replike pokrenutima.
  Procijenite svoju regiju i upotrebu u
  [Azure kalkulatoru cijena](https://azure.microsoft.com/pricing/calculator/).

## Napredni obrasci — ne uključene implementacije

Ovo su smjernice dizajna, ne dodatni lokalni projekti ili isječci za kopiranje i pokretanje:

- **Postojani podaci i autentikacija:** zamijenite memorijske pohrane i dodajte
  Microsoft Entra ID autentikaciju/autorizaciju prije produkcije.
- **Blue-green/canary:** koristite višerevizijski način Container Appsa, oznake revizija,
  težine prometa, provjeru zdravlja i postupke vraćanja.
  Ne postoji `deploymentStrategy: canary` azd konfiguracija u ovim uzorcima.
  Pogledajte [upravljenje revizijama](https://learn.microsoft.com/azure/container-apps/revisions).
- **Višeregionalno:** kreirajte zasebne okoline i aplikacije u Bicepu i dizajnirajte
  globalno usmjeravanje i dosljednost podataka. Lista usluga `regions` nije azd
  mehanizam implementacije.
- **Radnici u redu:** dodajte izvor radnika, ovisnosti, resurse reda, upravljani
  identitet s ulogama na razini podataka i autentificirano pravilo skaliranja. Nemojte kopirati
  praznu `src/worker` putanju i očekivati pokretljiv projekt.
- **Dapr:** postavite komponente, konfigurirajte sidecar, instalirajte odgovarajući SDK
  i implementirajte rukovanje pogreškama stanja/pub-sub-a.
- **Tajne:** koristite upravljani identitet i dodjele uloga gdje je moguće. Samo
  kreiranje Key Vaulta ne daje aplikacijama pristup ili učitavanje tajni.

## Verzije i lokalne regresijske provjere

Slike koriste Node.js 26 LTS i Python 3.15. Microsoft OpenTelemetry 1.6.0
navodi `Python >=3.10` bez gornje granice; njegovi PyPI klasifikatori trenutačno
navode verzije do 3.14, što nije izričito isključivanje verzije 3.15.
Ovisnosti su fiksirane na stabilna izdanja provjerena 2026-12-10.

• **Python API-ji**: Flask 3.1.3, Werkzeug 3.1.9 i Gunicorn 27.0.1.
• **Pristupnik**: Express 5.3.0, Axios 1.22.0 i Application Insights 3.17.1.
  `npm ci` koristi predanu datoteku zaključavanja provjerenu s obzirom na integritet.
  Zamjene radi kompatibilnosti zadržavaju izvoznik `1.0.0-beta.47` i OpenTelemetry API
  `1.9.1` za graf OpenTelemetryja 2.x SDK-a; izvoznik `beta.48` uvlači
  nekompatibilan graf 3.x. Regresijski test s doista omogućenim SDK-om štiti ovu granicu.
• **Telemetrija za Python**: `microsoft-opentelemetry` 1.6.0 zamjenjuje povučeni
  `opencensus-ext-azure`. Njegova stabilna distribucija uključuje predizdanja iz uzvodnih
  OpenTelemetry instrumentacija/izvoznika; riječ je o
  skupu ovisnosti podržanog paketa, a ne tvrdnji da je svaki tranzitivni paket GA.
• **Dohvaćanje slika**: svaka aplikacija ima vlastiti identitet kojim upravlja korisnik, s
  opsegom ograničenim na registar `AcrPull`; administratorske lozinke registra su onemogućene. Glavni
  za implementaciju mora imati dopuštenje za stvaranje dodjela uloga, kao i resursa.
  `LegacyRegistryPermissions` izričito odabire ACR-ov način RBAC za `AcrPull`;
  prelazak na ABAC zahtijeva različite uloge za repozitorije.

Najprije slijedite naredbe za testiranje izvornog koda za svaki primjer. Zatim, iz korijena repozitorija,
pokrenite zajedničke HTTP smoke testove protiv **isključivo svojih lokalnih spremnika**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Objavite port proizvoda 8000 kao port glavnog računala 8001 za izravne provjere proizvoda.
URL-ovi koji nisu postavljeni preskaču taj uzorak. Zaustavite samo svoj spremnik proizvoda, a zatim testirajte rukovanje pogreškama
pomoću `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
i istom naredbom unittest (ostavite `PRODUCT_URL` nedefiniranim). Nakon toga ga ponovno pokrenite.
Testovi obuhvaćaju stvarne CRUD operacije, proizvode samo za čitanje, prosljeđivanje putem pristupnika i sanitizirane pogreške
503. Nisu potrebne Azure operacije ni vjerodajnice.

Službene reference: [životni ciklus Pythona](https://devguide.python.org/versions/),
[izdanja Node.js-a](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[API i podrška za runtime za Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[povijest izdanja izvornog projekta](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
i [Microsoftova preporuka za uvođenje](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Dockerove izgradnje prema zadanim postavkama upotrebljavaju javni PyPI/npm. Ako vaše okruženje upotrebljava odobreni
anonimno zrcalo, proslijedite `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` ili
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nikad ne stavljajte vjerodajnice u argumente za izgradnju
datoteke zaključavanja, `.env` datoteke ili predani izvorni kod. Ponovno generirajte datoteku zaključavanja za npm
pomoću `npm install --package-lock-only --omit-lockfile-registry-resolved` kako bi se
URL-ovi feeda/računa specifičnih za okruženje ne bilježili; hash-vrijednosti integriteta ostaju.

Predlošci Bicepa koriste stabilne API-je:
[Container Apps/okruženja 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
i [grupe resursa 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokalno prevođenje ne dokazuje uspjeh implementacije; stariji paketi tipova za Bicep mogu
upozoravati da najnovija shema za Registry nije dostupna.

### Snimka validacije — 2026-12-10

Slika pristupnika uspješno je izgrađena na lokalnom Docker mehanizmu ARM64
(Node.js 26.15.0). Obje Pythonove slike ponovno su izgrađene i testirane s
`--platform linux/amd64`, uz Python 3.15.3. Sve slike rade kao UID 1000. Upotrijebljeno je odobreno anonimno
zrcalo paketa jer TLS rukovanja s javnim CDN-ovima paketa nisu uspjela u
testnom okruženju; nisu onemogućene provjere certifikata niti su vraćene starije verzije.
`azd` prema zadanim postavkama postavlja izgradnju slika za Container Apps na AMD64; lokalna testiranja slika nisu
zamjena za provjeru implementacije i unosa telemetrije u Azure.

• **Testovi izvornog koda**: Flask 5/5, proizvod 6/6, pristupnik 8/8 prošlo, uključujući stvarno
  čekanje od pet sekundi na svakoj ruti proizvoda pristupnika. Obje Python slike prošle su
  `python -m pip check`; pristupnik `npm ls --omit=dev` nije prijavio probleme.
• **HTTP smoke testovi**: sva su tri skupa prošla na izgrađenim spremnicima na
  dinamički dodijeljenim loopback priključcima. Zaustavljanje samo spremnika proizvoda
  dalo je sanitizirane odgovore pristupnika 503; ponovnim pokretanjem vraćeni su odgovori 200.
  Zaustavljeni/i ponovno pokrenuti prolazi namjerno su preskočili dva nepovezana skupa testova.
  Te su provjere cijelog stoga isprva koristile Python 3.14; nakon ažuriranja na 3.15.3,
  obje Python slike prošle su testove izvornog koda, provjere ovisnosti i stvarne
  Gunicorn HTTP CRUD/provjere samo za čitanje ponovno na AMD64.
• **Pokretanje telemetrije**: konzolni izvoznik instalirane Microsoftove distribucije
  izvan mreže emitirao je stvarni Flask span zahtjeva. Izvoz i ingestija u Azure nisu
  testirani. Naknadne regresije s omogućenom telemetrijom ponovno su otkrile nedostajuće
  SERVER spanove prije popravka redoslijeda uvoza okvira. Nodeu je također bio potreban čist,
  kompatibilan graf ovisnosti OpenTelemetry: prethodne pomiješane verzije API-ja
  ostavile su davatelja usluge bez operacija unatoč prolasku testova samo za HTTP. Popravljena lock datoteka
  generira se bez prethodnih upozorenja o razrješavanju peer ovisnosti, a stvarni SDK
  sada izvozi lokalno zabilježene spanove zahtjeva/i ovisnosti sa zajedničkim ID-jem praćenja.
• **Infrastruktura**: ove su naredbe samo za lokalno okruženje kompilirale oba glavna predloška
  i njihove servisne module pomoću Bicepa 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompajler je izdao upozorenje `BCP081` za Registry API 2026-11-01 (tipovi još nisu bili dostupni u
tom lokalnom paketu kompajlera) i najavio noviji Bicep; nijedan globalni alat nije bio
ažuriran. `git diff --check -- examples/container-app` je prošao. Provjera
poveznica izvan mreže u repozitoriju potvrdila je sve tri uređene README datoteke: 15 lokalnih poveznica, nula
neuspjeha (pokrenuto u jednokratnom spremniku jer na glavnom računalu nije bio dostupan Markdown).
Nisu provedene nikakve operacije nad Azure resursima,
implementacija u oblaku, objavljivanje slika ni provjera telemetrije uživo za ove uzorke. Dodjela resursa
implementacija/i propagacija Azure RBAC-a
ostaju zasebne integracijske provjere.

## Čišćenje

Iz direktorija uzorka:

```bash
azd down
```

Pregledajte upite za brisanje i potvrdite uklanjanje posvećene grupe resursa.
Nemojte koristiti ove uzorke kao osnovu za produkciju bez dodatnog dizajna i testova.

[Indeks primjera](../README.md) · [Početna stranica tečaja](../../README.md) ·
[Dokumentacija Container Appsa](https://learn.microsoft.com/azure/container-apps/) ·
[Prijavite problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->