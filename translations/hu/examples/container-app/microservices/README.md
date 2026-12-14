# Két szolgáltatásos mikroservizek — Azure Container Apps

**Szint:** Középhaladó · **Időtartam:** 45–60 perc, beleértve a beállítást

Ez a tanulási példa egy **Node.js API átjárót** és egy **csak olvasható Python
termékszolgáltatást** valósít meg. Forráskód, Dockerfile-ok, Bicep és azd konfigurációk is szerepelnek.
Nem egy éles környezetbe szánt rendszer.

## Amit megtanulsz

- Két szolgáltatás független telepítése.
- Belső backend FQDN használata HTTPS-en keresztül.
- Sikeres, nem található és nem elérhető szolgáltatás válaszok ellenőrzése.
- Telemetria és független skálázási határok megértése.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

A termékkatalógus öt rögzített terméket tartalmaz a memóriában. **Nincsenek POST,
PUT vagy DELETE kezelők**, adatbázis, Service Bus, rendelés/felhasználó/értesítés szolgáltatás,
C# vagy Go kód. Ezek jövőbeli fejlesztési ötletek, nem tartalmazott funkciók.
A gateway nem hitelesíti a felhasználókat; a belső bejutás nem helyettesíti
az alkalmazás jogosultságkezelését.

## Előfeltételek

Fejezd be az [egyetlen Flask API-t](../../../../../examples/container-app/simple-flask-api) először.
Telepítsd az azd aktuális stabil verzióját (a 2026-12-10-én ellenőrzött kiadás: 1.40.1), az Azure CLI-t,
és a Dockert, amelynek démonja fut. Szükséged lesz egy Azure-előfizetésre, erőforrás-
létrehozási és szerepkör-hozzárendelési jogosultságokra, valamint a Container Appshez tartozó regionális kvótára.

```bash
azd version
az version
docker info
azd auth login
az login
```

Ugyanazt az előfizetést használja mindkét CLI eszközben. Az alábbi parancsok Bash-ben vannak.

## Telepítés és ellenőrzés

A tároló gyökérkönyvtárából:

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

**Siker:** health 200; lista 200 **öt** termékkel; az 1-es termék egy Laptop,
ára 999,99, készlet 50; az ismeretlen termék 404-et ad vissza.
A válaszok tartalmazzák a leírásokat; az időbélyegek változóak.

Az első üzembe helyezés nyilvános hello-world képeket használ port 80-on, így nem próbál
nem létező képeket lehúzni egy üres tárolóból. A szolgáltatás-specifikus Bicep modulok
és paraméter fájlok a beépített képekkel és alkalmazás portokkal/probírókkal helyettesítik ezeket a
`azd deploy` során. A fő paraméterek megőrzik a közzétett képek neveit a későbbi üzembe helyezéshez.

Az integrációhoz a fő bemenetek továbbra is `environmentName`, `location`,
`apiGatewayImage`, valamint `productServiceImage`. A képfájl értékei a
`SERVICE_API_GATEWAY_IMAGE_NAME` és `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
A szolgáltatás paraméterei a következőket használják fel `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, valamint `PRODUCT_SERVICE_HOST` kimeneteket. A regisztrációs végpont
a `AZURE_CONTAINER_REGISTRY_ENDPOINT`; a nyilvános ellenőrzési végpont
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` egy belső HTTPS-URL.
Nincsenek új, felhasználó által megadott hitelesítő adatok vagy kiépítési paraméterek.

## Szolgáltatások és hálózat

| Szolgáltatás | Kitettségi végpontok | Alapértelmezett erőforrások |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 példány |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 példány |

A Product belépési pont rendelkezik `external: false` és `allowInsecure: false`-zal. A Bicep beszúrja
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` a gateway-be. A HTTP
átirányítás; az HTTPS egyezik a konfigurált ingress-szel. Egy rövid DNS névnek meg kell egyeznie a
**valódi Container App névvel**, nem a logikai szolgáltatáskulccsal `product-service`.
Ne próbáld meg közvetlenül hívni a belső URL-t a laptopodról.

Az átjáró termékhívásoknál öt másodperces időkorlátot alkalmaz. A hiányzó termékazonosítók
404-es hibaként továbbítódnak; a hálózati hibák/az egyéb háttérrendszer-hibák pedig 503-as választ adnak. Az átjáró
`/health` csak magát az átjárót ellenőrzi, a háttérrendszer elérhetőségét nem.
A válaszok nem fedik fel a háttérrendszerek címeit vagy a kivételek részleteit. A hibás JSON
400-as választ eredményez, a túlméretes JSON-törzs 413-at, az ismeretlen útvonalak pedig JSON-formátumú 404-es választ adnak.

## Fájlok és konfiguráció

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

A skálázás, CPU/memória, portok és probe-ok az `infra/app/*.bicep` fájlban vannak beállítva. Módosítsd ezeket
a fájlokat, majd futtasd az `azd up` parancsot az infrastruktúra alkalmazásához és az újratelepítéshez. Nincs
`GATEWAY_MAX_REPLICAS` környezeti változós paraméter ebben a példában.

Csak kódváltozások esetén:

```bash
azd deploy product-service
azd deploy api-gateway
```

A Node-lemezkép a Node 26 LTS-t használja; a Python-lemezkép a Python 3.15-öt használja, amely megfelel
a Microsoft OpenTelemetry 1.6.0 `Python >=3.10` követelményének.
`0.0.0.0`. Az Ingress/próbák a 8080-as portot használják (átjáró) és a 8000-es portot használják (termék)esetén.
A privát lemezképek letöltéséhez külön felügyelt identitásokat használnak, amelyek regiszterszintű `AcrPull`,
nem pedig regiszter-rendszergazdai jelszavakat. A regiszter rendszergazdai fiókja le van tiltva.

A forrásregressziós tesztek helyi futtatásához használjon Python 3.15-öt és Node.js 26.12.1-et vagy újabb 26.x-es verziót:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Elvárás: hat termékteszt és nyolc Node-teszteredmény sikeres. Az átjárótesztek
egy helyi tesztháttérrendszert tesztelnek, beleértve az időtúllépést, a kapcsolat megszakadását, az 500-as háttérrendszerhibát,
a 404-es hibát, az érvénytelen azonosítókat, a hibás JSON-t és a túlméretes bemenetet. Nincs szükségük Azure-
hitelesítő adatokra. Az engedélyezett telemetriához tartozó regressziós tesztek az éles SDK-kat is friss
folyamatokban tesztelik, a nyomkövetési adatokat helyben rögzítve ahelyett, hogy az Azure-ba küldenék őket.
Lásd a [verzió- és HTTP-tesztelési útmutatót](../README.md#versions-and-local-regression-checks)
a pontos stabil kiadásokért, a hivatalos forrásokért és az opcionális csomagtükör-összeállítás argumentumaiért.

## Helyi fejlesztés Dockerral

Fuss ebből a példakönyvtárból. Használj felhasználó által definiált hálózatot, **ne `localhost`
az egyik tárolóból a másik eléréséhez**:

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

Várható eredmény: öt termék. Az HTTP csak ehhez a helyi Docker hálózathoz van használva.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitorozás

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` portálnézetet nyit meg; nem továbbít terminálnaplókat.
A Node SDK-nek el kell indulnia **mielőtt az Express és az Axios betöltődne**. Application
Insights 3.17.1 támogatja a tesztelt Node.js 26.15.0 futtatókörnyezetet (a Node 26-os motorjának
verziótartománya `^26.12.1`). Az npm-felülbírálások szándékosan a következő verzión rögzítik az exportert
`1.0.0-beta.47`, összhangban az Azure Monitor 1.21.0 függőségével, valamint az OpenTelemetry API
verzióját pedig `1.9.1`, az SDK 2.x peer-függőségi tartományán belül. Az Exporter `beta.48` SDK 3.x-függőségeket vezet be
függőségeket; mindkét API-generáció engedélyezése ebben a függőségi gráfban regisztrációs
hibákat és egy no-op tracer providert okozott. Tartsa be ezeket a kompatibilitási korlátozásokat, amíg
egy SDK-frissítés sikeresen át nem megy az engedélyezett telemetria regressziós tesztjén.
A HTTP-instrumentációs felülbírálás a `@opentelemetry/instrumentation-http` verzióját
`0.222.0` értékre rögzíti, hogy kijavítsa [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Ez a kiadás kitakarja az ismert érzékeny lekérdezési paramétereket, például az aláírt URL-ek
hitelesítő adatait a bejövő kérések spanjeiből. A telemetriai regressziós teszt ellenőrzi ezt a
kitakarást, miközben megőrzi a nem érzékeny lekérdezési paramétereket.

A Node SDK átjárókéréseket gyűjt össze/függőségeket. A Python a támogatott
`microsoft-opentelemetry` distro-t használja, nem az elavult OpenCensus-t. A Flask létrehozása előtt,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
automatikus Flask-kérésinstrumentálást és a támogatott függőségek
instrumentálását, valamint az alkalmazásnaplókat konfigurálja. Importáld `Flask` **a** hívás után: az
instrumentor lecseréli `flask.Flask`, így egy korábbi `from flask import Flask`
importálás egy nem instrumentált osztályt tart meg akkor is, ha a naplózás és a HTTP-függőségek működnek.
A distro beolvassa
`APPLICATIONINSIGHTS_CONNECTION_STRING` a környezetből; ezt a Bicep egy
Container Apps secretként injektálja. Telemetria-exportáló nem indul el, ha ez az érték
hiányzik, ezért a helyi tesztek offline működnek. A Node- és Python-instrumentálásnak
tovább kell adnia a szabványos trace contextet; az Azure-adatbetöltést és a szolgáltatások közötti korrelációt
a telepítéskor még ellenőrizni kell.

A bejövő HTTP SERVER spaneknek a `requests`táblát kell feltölteniük; a kimenő HTTP CLIENT
spanek töltik fel `dependencies`. A Python `logger.info` üzenetek töltik fel `traces`,
nem `requests`, még akkor sem, ha a szövegükben „Request” szerepel. A Gateway `console.log`
üzenetek stdout-naplók maradnak; a konzoltelemetria nincs engedélyezve. A mintavételezés és a
betöltési késleltetés miatt ezeknek a tábláknak nem feltétlenül azonos a sorszámuk.
Egy be nem állított futásidejű `OTEL_SERVICE_NAME` olyan tartalék szerepkört eredményez, mint
`unknown_service:python3.15`; ez önmagában nem jelenti azt, hogy a kérések nyomkövetése hibás.
Ezt a futásidejű változót jelenleg sem a Bicep nem injektálja, sem az azd env értékéből nincs leképezve.

Az Application Insights Logs-ban generálj kéréseket és vizsgáld meg azokat:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python alkalmazásüzenetek esetén:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Vedd figyelembe a feldolgozási késleltetést és a mintavételezést; ne várj pontos kérésszámot vagy
garantált késleltetést. Nincsenek testreszabott riasztások vagy műszerfalak konfigurálva.

## Gyakorlati feladatok

### 1. gyakorlat: Módosítsd a katalógust

**Kezdőpont:** `src/product-service/main.py`.
**Cél:** független szolgáltatás telepítésének ellenőrzése.
Változtasd meg a Laptop készletét 50-ről 49-re a rögzített `products` listában, futtasd
az `azd deploy product-service`-at, majd kérd le az `${GATEWAY_URL}/api/products/1`-et.

**Siker kritérium / megoldás:** HTTP 200 az `"stock":49`-tel. Állítsd vissza 50-re és telepítsd újra.
**Gyakori hiba:** a katalógust tartalmazó szolgáltatás helyett a gateway szerkesztése.
Ez a forrásadatokat változtatja, nem egy tartós készletadatbázist.

### 2. gyakorlat: Replika konfiguráció ellenőrzése

**Kezdőpont:** `infra/app/product-service.bicep`.
**Cél:** infrastruktúra-változás megfigyelése automatikus skálázás nélkül.
Változtasd `minReplicas: 1`-et `minReplicas: 2`-ra, futtasd az `azd up`-at, majd:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Siker kritérium:** konfigurált minimum 2, maximális érték 10 marad.
Állítsd vissza az 1-es minimumot és futtasd az `azd up`-at.
**Gyakori hiba:** az `azd deploy` egyedül nem alkalmaz változtatásokat a nem kapcsolódó megosztott
infrastruktúrára. Ne állítsd az `maxReplicas` értékét nullára mint leállási szimulációt.
Ez a konfiguráció ellenőrzése, nem terhelés-teszt vagy garantált azonnali replika szám.

### 3. gyakorlat: Teszteld a helyi nem elérhető szolgáltatás kezelését

**Kezdőpont:** mindkét helyi Docker konténer fent van.
**Cél:** megkülönböztetni a backend hibát a hiányzó terméktől.
Állítsd le csak a termék tárolót:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Siker kritérium:** leállítás alatt a gateway 503-at ad válaszként az
`"error":"Product service unavailable"`-val; újraindítás után a lista 200-at ad vissza.
Szükség esetén próbáld újra egy rövid indítási késleltetés után.
**Gyakori hiba:** a gateway megállítása más hibát tesztel (nincs HTTP válasz).

## Költségek és gyártási hiányosságok

Az alapértelmezett minimum replika a számítást folyamatosan futtatja. A Registry és a monitorozás is
költségeket okoz. Nincs validált fix havi összeg $50: becsüld meg a régió CPU/memória,
replika órák, lekérések, registry és log megőrzést az
[Azure árkalkulátor](https://azure.microsoft.com/pricing/calculator/) segítségével.
Töröld időben a tanulási erőforrásokat.

A produkciós munka magában foglalja a hitelesítést/az engedélyezést, a hatókörhöz kötött felügyelt identitásokat,
a tartós adatokat, a bemeneti//válaszellenőrzést, a megfigyelhetőség ellenőrzését,
terheléses/hibatesztelést, CI/CD-t, riasztásokat és helyreállítási eljárásokat. Egy rendelési
szolgáltatás, üzenetsor vagy adatbázis hozzáadása külön megvalósítási feladat, nem egy kész
gyakorlat vagy egy itt már elérhető funkció.

## Hibakeresés és takarítás

- **A lemezkép nem található az első kiépítés során:** a bootstrapnek a nyilvános lemezképet kell használnia;
  ellenőrizze a fő lemezkép-paraméter alapértelmezett értékeit és a telepítési modulok leképezéseit.
- **503-as válasz a termékeknél:** ellenőrizze a terméknaplókat, a lemezkép verzióját és a beinjektált belső HTTPS-URL-t.
- **404-es váratlan útvonal:** a termék-API csak olvasható; az útvonalat ellenőrizze, ne egy nem létező CRUD-kezelőt.
- **Nincs telemetria:** vizsgálja meg a futásidejű kapcsolati karakterláncokat anélkül, hogy felfedné őket, és
  hagyjon időt az adatgyűjtésre. Indulás előtt ellenőrizze, hogy a kapcsolati karakterláncot tartalmazó környezeti változó
  jelen van-e; a helyi futtatásoknál szándékosan le van tiltva a telemetria.
  Az SDK indítását tartsa a keretrendszerimportok előtt, és telepítse a commitolt lockfile-t
  paranccsal `npm ci`; az OpenTelemetry API-generációk keveredése észrevétlenül letilthatja a
  Node-szolgáltatót. A naplózott trace-ek önmagukban nem bizonyítják a Flask-kérések instrumentálását.

Innen a példa könyvtárból:

```bash
azd down
```

Nézd át a törlési megerősítéseket és ellenőrizd, hogy a dedikált erőforrás csoport törlésre került-e.

[Előző: Flask API](../../../../../examples/container-app/simple-flask-api) · [Következő: Adatbázis alkalmazás](../../../../../examples/database-app) ·
[AI fejlesztés](../../../docs/chapter-02-ai-development/README.md) ·
[Tanfolyam kezdőlap](../../../README.md) · [Jelents hibát](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->