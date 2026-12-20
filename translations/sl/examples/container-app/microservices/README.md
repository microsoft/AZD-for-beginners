# Mikroservisi z dvema storitvama — Azure Container Apps

**Raven:** vmesni · **Čas:** 45–60 minut vključno z nastavitvijo

Ta učni primer implementira **Node.js API Gateway** in **Python storitev za izdelek samo za branje**.
Vključeni so izvorna koda, Dockerfiles, Bicep in konfiguracija azd.
Ni sistem, pripravljen za produkcijsko uporabo.

## Kaj se boste naučili

- Neodvisno namestiti dve storitvi.
- Uporabiti interno zadnjo FQDN preko HTTPS.
- Preveriti odgovore za uspeh, ni najdeno in nedosegljivo storitev.
- Razumeti telemetrijo in meje neodvisnega skaliranja.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalog izdelkov vsebuje pet fiksnih izdelkov v pomnilniku. Ni **obdelovalcev POST, 
PUT ali DELETE**, baze podatkov, Service Bus, servisov za naročila/uporabnike/obvestila, 
C# ali Go kode. To so ideje za prihodnji razvoj, niso vključene funkcionalnosti.
Prehod (gateway) ne preverja uporabnikov; notranji vhod ni nadomestilo 
za avtorizacijo aplikacije.

## Predpogoji

Dokončajte [enotni API v Flasku](../../../../../examples/container-app/simple-flask-api) najprej.
Namestite trenutno stabilno različico azd (preverjena izdaja na dan 10. 12. 2026: 1.40.1), Azure CLI,
in Docker z zagnanim demonom. Potrebujete naročnino na Azure, dovoljenja za ustvarjanje virov
in dodeljevanje vlog ter regionalno kvoto za Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

V obeh orodjih CLI uporabite isto naročnino. Ukazi spodaj uporabljajo Bash.

## Namestitev in preverjanje

Iz korena repozitorija:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Uspeh:** health 200; list 200 s **petimi** izdelki; izdelek 1 je prenosnik 
s ceno 999,99 in zalogo 50; neznan izdelek vrne 404.
Opisi so vključeni v odgovore; časovne oznake se razlikujejo.

Začetna oskrba uporablja javne slike hello-world na vratih 80, da ne poskuša
potegniti neobstoječih slik iz praznega registra. Moduli Bicep za posamezne storitve
in datoteke s parametri zamenjajo s slikanimi slikami in vhodnimi točkami/preizkusi aplikacij med
`azd deploy`. Glavni parametri ohranijo objavljena imena slik za kasnejše zagotavljanje.

Za integracijo ostajajo glavni vhodi `environmentName`, `location`,
`apiGatewayImage`, in `productServiceImage`.
`SERVICE_API_GATEWAY_IMAGE_NAME` in `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parametri storitve uporabljajo `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, in `PRODUCT_SERVICE_HOST` izhode. Končna točka registra
je `AZURE_CONTAINER_REGISTRY_ENDPOINT`; javna končna točka za preverjanje je
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` je notranji URL HTTPS.
Uporabnik ne posreduje novih poverilnic ali parametrov za vzpostavitev.

## Storitve in omrežje

| Storitev | Izpostavljene končne točke | Privzeti viri |
|---|---|---|
| Prehod | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replik |
| Izdelek | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replik |

Vhod izdelka ima `external: false` in `allowInsecure: false`. Bicep vbrizga
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` v prehod. HTTP bi se
preusmeril, HTTPS pa ustreza konfiguriranemu vhodu. Kratko DNS ime mora ustrezati
**dejanskemu imenu Container App**, ne logičnemu ključu storitve `product-service`.
Ne poskušajte neposredno poklicati notranjega URL-ja iz vašega prenosnika.

Prehod ima pri klicih za izdelke petsekundno časovno omejitev. Manjkajoči ID-ji izdelkov
se obravnavajo kot 404; napake pri prenosu/druge napake zalednega sistema vrnejo 503. Prehod
`/health` preverja samo prehod, ne pa razpoložljivosti zalednega sistema.
Odgovori ne razkrivajo naslovov zalednih sistemov ali podrobnosti izjem. Nepravilno oblikovan JSON
vrne 400, preveliko telo JSON vrne 413, neznane poti pa vrnejo JSON 404.

## Datoteke in konfiguracija

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Merjenje obremenitve, CPU/spomin, pristanišča in preizkuse nastavimo v `infra/app/*.bicep`. Spremenite te
datoteke in zaženite `azd up`, da uporabite infrastrukturo in znova namestite. Ni
`GATEWAY_MAX_REPLICAS` parametra okoljske spremenljivke v tem vzorcu.

Za spremembe samo kode:

```bash
azd deploy product-service
azd deploy api-gateway
```

Slika Node uporablja Node 26 LTS; slika Python uporablja Python 3.15, ki izpolnjuje
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` zahteve.
`0.0.0.0`./Preverjanja Ingress uporabljajo vrata 8080 (prehod) in 8000 (izdelek), oziroma.
Zasebni prenosi slik uporabljajo ločene upravljane identitete z obsegom, omejenim na register `AcrPull`,
ne gesel skrbnika registra. Skrbniški račun registra je onemogočen.

Za regresijske teste izvorne kode lokalno uporabite Python 3.15 in Node.js 26.12.1 ali novejšo izdajo 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Pričakovano: uspešno prestanih šest testov izdelka in osem rezultatov testov Node. Testi prehoda
preizkušajo lokalno testno zaledno storitev, vključno s časovno omejitvijo, prekinitvijo povezave, napako 500 zaledne storitve,
napako 404, neveljavnimi ID-ji, nepravilno oblikovanim JSON-om in prevelikim vhodom. Ne potrebujejo poverilnic za Azure.
Regresijski testi z omogočeno telemetrijo preizkušajo tudi prave SDK-je v novih
procesih, pri čemer lokalno zajemajo razpone, namesto da bi jih pošiljali v Azure.
Oglejte si [vodnik za različice in teste HTTP](../README.md#versions-and-local-regression-checks)
za natančne stabilne izdaje, uradne vire in izbirne argumente gradnje z zrcalom paketov.

## Lokalni razvoj z Dockerjem

Zaženite iz tega imenika vzorcev. Uporabite omrežje, ki ga definira uporabnik, **ne `localhost`
iz ene posode, da dosežete drugo**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Pričakovano: pet izdelkov. HTTP se uporablja samo za to lokalno omrežje Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Nadzor

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` odpre pogled portala; ne pretaka dnevnikov terminala.
SDK za Node se mora zagnati **preden se naložita Express in Axios**. Application
Insights 3.17.1 podpira preizkušeno okolje izvajanja Node.js 26.15.0 (razpon njegovega mehanizma Node 26
je `^26.12.1`). Nadomestitve npm namerno ohranjajo njegov izvoznik na
`1.0.0-beta.47`, kar ustreza odvisnosti Azure Monitor 1.21.0, in API-ju OpenTelemetry
na `1.9.1`, znotraj razpona vrstnikov SDK 2.x. Izvoznik `beta.48` uvede odvisnosti SDK 3.x
odvisnosti; dovoljevanje obeh generacij API-ja v tem grafu je povzročilo napake pri registraciji
in ponudnika sledenja, ki ne počne ničesar. Te omejitve združljivosti ohranite, dokler
posodobitev SDK-ja ne prestane regresijskega preizkusa omogočene telemetrije.
Prepis instrumentacije HTTP določa različico `@opentelemetry/instrumentation-http` na
`0.222.0` za odpravo [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Ta izdaja odstrani znane občutljive parametre poizvedbe, kot so podpisani URL-ji, katerih
poverilnice se odstranijo iz prihajajočih razponov zahtevkov. Telemetrijska regresijska preverba preverja to redakcijo, hkrati pa ohranja neobčutljive parametre poizvedbe.
to redakcijo, hkrati pa ohranja neobčutljive parametre poizvedbe.

Node SDK zbira zahteve prehoda/in odvisnosti. Python uporablja podprto
`microsoft-opentelemetry` distribucijo, ne opuščenega OpenCensus. Preden se ustvari Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
nastavi samodejno instrumentacijo zahtev Flask, instrumentacijo podprtih odvisnosti
in dnevnike aplikacije. Uvozite `Flask` **po** tem klicu: instrumentator
zamenja `flask.Flask`, zato prejšnji `from flask import Flask`
ohrani neinstrumentiran razred, tudi če beleženje in odvisnosti HTTP delujejo.
Distribucija prebere
`APPLICATIONINSIGHTS_CONNECTION_STRING` iz okolja, vbrizgano kot
skrivnost Container Apps, ki jo vbrizga Bicep. Telemetrijski izvoznik se ne zažene, ko te vrednosti
ni, zato lokalni testi delujejo brez povezave. Instrumentacija Node in Pythona bi morala
posredovati standardni kontekst sledenja; vnos v Azure in korelacijo med storitvami
je še treba preveriti pri uvajanju.

Dohodne HTTP SERVER sledi bi morale zapolniti `requests`; odhodne HTTP CLIENT
sledi zapolnijo `dependencies`. Python `logger.info` sporočila zapolnijo `traces`,
ne `requests`, tudi kadar njihovo besedilo pravi »Request«. Sporočila prehoda `console.log`
ostanejo dnevniki stdout; telemetrija konzole ni omogočena. Vzorčenje in
zakasnitev pri vnosu pomenita, da te tabele nimajo nujno enakega števila vrstic.
Če `OTEL_SERVICE_NAME` ni nastavljena, se uporabi nadomestna vloga, kot je
`unknown_service:python3.15`; to samo po sebi ne pomeni, da sledenje zahtevam ne deluje.
Ta spremenljivka izvajalnega okolja trenutno ni vbrizgana z Bicep niti preslikana iz azd env.

V Application Insights Logs ustvarjajte zahteve in preglejte:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Za sporočila aplikacije Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Dovolite zamudo pri vnosu in vzorčenju; ne pričakujte natančnega števila zahtev ali
zagotovljene zakasnitve. Ni konfiguriranih prilagojenih opozoril ali nadzornih plošč.

## Praktične vaje

### Vaja 1: Spremenite katalog

**Začetna točka:** `src/product-service/main.py`.
**Cilj:** preveriti neodvisno nameščanje storitve.
Spremenite zalogo prenosnika iz 50 na 49 v fiksnem seznamu `products`, zaženite
`azd deploy product-service`, nato zahtevajte `${GATEWAY_URL}/api/products/1`.

**Merila uspeha / rešitev:** HTTP 200 z `"stock":49`. Obnovite 50 in znova namestite.
**Pogosta težava:** urejanje prehoda namesto storitve, ki ima v lasti katalog.
To spremeni izvorne podatke, ne trajno bazo podatkov inventarja.

### Vaja 2: Preverite konfiguracijo replik

**Začetna točka:** `infra/app/product-service.bicep`.
**Cilj:** opazovati spremembo infrastrukture brez ugibanja o samodejnem merjenju obremenitve.
Spremenite `minReplicas: 1` na `minReplicas: 2`, zaženite `azd up`, nato:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Merila uspeha:** konfigurirana najmanjša vrednost je 2, največja pa ostane 10.
Obnovite najmanjšo vrednost 1 in zaženite `azd up`.
**Pogosta težava:** `azd deploy` sam ne spremeni skupne
infrastrukture, ki ni povezana. Ne nastavite `maxReplicas` na nič kot simulacijo napake.
To preverja konfiguracijo, ne preskus obremenitve ali zagotovljeno takojšnjo število replik.

### Vaja 3: Lokalne preizkušnje ravnanja z nedosegljivo storitvijo

**Začetna točka:** oba lokalna kontejnerja Docker zgoraj sta zagnana.
**Cilj:** razlikovati zaledno napako od manjkajočega izdelka.
Ustavite samo kontejner izdelka:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Merila uspeha:** med ustavitvijo prehod vrne 503 s
`"error":"Product service unavailable"`; po ponovnem zagonu seznam vrne 200.
Po potrebi ponovite po kratki začetni zamudi.
**Pogosta težava:** ustavitev prehoda preizkuša drugačno napako (noben HTTP odgovor).

## Stroški in proizvodne vrzeli

Privzete minimalne replike ohranjajo delovanje računalnika. Tudi register in nadzor povzročata
stroške. Ni preverjenega fiksnega skupnega zneska $50/mesec: ocenite regionalni CPU/spomin,
ure replik, zahteve, register in zadrževanje dnevnikov v
[Azure ceniku](https://azure.microsoft.com/pricing/calculator/).
Učinkovito izbrišite učne vire.

Delo v produkcijskem okolju vključuje preverjanje pristnosti/in avtorizacijo, upravljane identitete z omejenim obsegom,
trajne podatke, vhodno/in izhodno preverjanje veljavnosti, preverjanje opazljivosti,
obremenitveno/in testiranje odpovedi, CI/in CD, opozorila ter postopke obnovitve. Dodajanje naročila
storitve, čakalne vrste ali podatkovne zbirke je ločena izvedbena naloga, ne dokončana
vaja ali funkcija, ki je že na voljo tukaj.

## Odpravljanje težav in čiščenje

- **Slika ni bila najdena med prvo pripravo:** zagonski postopek naj uporabi javno sliko;
  preverite privzete vrednosti parametra glavne slike in preslikave modula za uvajanje.
- **Izdelki z napako 503:** preverite dnevnike izdelka, revizijo slike in vstavljeni interni URL HTTPS.
- **404 – nepričakovana pot:** API izdelka je samo za branje; preverite pot, ne neobstoječega obdelovalnika CRUD.
- **Brez telemetrije:** preglejte nize povezav med izvajanjem, ne da bi jih razkrili, in
  upoštevajte zakasnitev pri sprejemu podatkov. Pred zagonom potrdite, da je spremenljivka okolja z nizom povezave
  prisotna; pri lokalnih zagonih je telemetrija namerno onemogočena.
  Ohranite zagon SDK pred uvozi ogrodja in namestite potrjeno datoteko z zaklenjenimi različicami
  z `npm ci`; različne generacije API-ja OpenTelemetry lahko neopazno onemogočijo ponudnika
  Node. Zapisovanje zgolj sledi ne dokazuje instrumentacije zahtev Flask.

Iz tega imenika vzorca:

```bash
azd down
```

Preglejte pozive za brisanje in preverite, da je namenjena skupina virov odstranjena.

[Prejšnje: Flask API](../../../../../examples/container-app/simple-flask-api) · [Naslednje: Aplikacija baze podatkov](../../../../../examples/database-app) ·
[Razvoj AI](../../../docs/chapter-02-ai-development/README.md) ·
[Izvorna stran tečaja](../../../README.md) · [Poročanje o težavi](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->