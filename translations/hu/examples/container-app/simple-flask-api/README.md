# Egyszerű Flask API — Azure Container Apps

**Szint:** Kezdő · **Időtartam:** 30–45 perc a beállítással együtt

Egy Python Flask CRUD API telepítése az Azure Developer CLI-vel (azd). Forráskód, Dockerfile,
Bicep és telepítési paraméterek mellékelve. Ez egy **tanulási példa**, nem
éles környezetbe szánt API.

## Amit megtanulsz

- Konténer építése és közzététele az azd segítségével.
- Ingress és liveness/readiness probe-ok konfigurálása.
- CRUD válaszok ellenőrzése és alkalmazásnaplók megtekintése.
- Megérteni, hogy az in-memory adat miért nem alkalmas tartós alkalmazásokhoz.

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**Fontos:** az elemek egy folyamaton belül vannak tárolva. Az alapértelmezett beállítás **egy Gunicorn munkás,
0–1 replika**, szándékosan elkerülve az inkonzisztens adatokat a munkások/replikák között.
Az elemek újraindítás, verzióváltás vagy nulla skálázás esetén elvesznek. A replikák növelése
megosztott perzisztens tárolót igényel. Az API nem rendelkezik hitelesítéssel vagy jogosultságkezeléssel.

## Előfeltételek

- [azd jelenlegi stabil verziója](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (az ellenőrzés idején validált kiadás, 2026-12-10: 1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ellenőrzéshez.
- Futó démonnal rendelkező Docker; ez szükséges az alapértelmezett helyi lemezkép-fordításhoz.
- Azure-előfizetés, erőforrások létrehozásához és szerepkörök hozzárendeléséhez szükséges engedélyek, valamint a Container Apps régiókvótája.
- Bash az alábbi parancsokhoz (vagy azzal egyenértékű PowerShell).
- Python 3.15 az opcionális helyi fejlesztéshez.

```bash
azd version
az version
docker info
azd auth login
az login
```

A CLI eszközök külön bejelentkezési szekciókat használnak. Mindkettőben ugyanazt az előfizetést használd.

## Gyors indítás

A repó gyökeréből:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

Várt eredmény: HTTP 200 és JSON, amely tartalmazza `"status":"healthy"`,
`"service":"simple-flask-api"`, és egy aktuális UTC időbélyeget.
A telepítés és a képépítés általában néhány percet vesz igénybe; az időzítés változó.

Az első telepítés egy publikus hello-world képet használ, amely a 80-as porton hallgat.
`azure.yaml` kiválasztja a `infra/app/api.bicep` és a hozzá tartozó paraméterfájl használatát a
szolgáltatás telepítéséhez, ami a képet, ingress-t és probe-okat 8000-es portra váltja.
Ne töröld ezeket a telepítési paramétereket.

Az integrációhoz a fő Bicep-bemenetek továbbra is `environmentName`, `location`,
és az opcionális `apiImage`. `main.parameters.json` ezeket a következőhöz rendeli: `AZURE_ENV_NAME`,
`AZURE_LOCATION`, valamint `SERVICE_API_IMAGE_NAME` (a bootstrap tartalékmegoldással).
A szolgáltatás telepítése a fő kimeneteket használja fel `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`, valamint `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
Használja `API_NAME`, `API_ENDPOINT`, valamint `AZURE_RESOURCE_GROUP` ellenőrzéshez.
Nincsenek új, felhasználó által megadott hitelesítő adatok vagy kiépítési paraméterek.

## CRUD ellenőrzése

Futtasd a következőket egymás után, miközben ugyanaz a replika aktív marad:

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

Sikeres: POST 201, olvasás/PUT 200, DELETE 204 törzs nélkül, majd hiányzó elem esetén 404.
Hibás/nem objektum típusú JSON, üres/nem karakterlánc típusú name vagy nem karakterlánc típusú description
400-at ad vissza. A hibás kérések nem hoznak létre és nem módosítanak elemeket.
Ha egy elem eltűnik a kérések között, ellenőrizze, történt-e újraindítás vagy nullára skálázás;
ez szándékos, memóriában tárolási korlátozás, nem perzisztencia.

| Endpoint | Módszerek |
|---|---|
| `/` | GET — szolgáltatás információ |
| `/health` | GET — liveness/readiness |
| `/api/items` | GET, POST |
| `/api/items/{id}` | GET, PUT, DELETE |

## Naplók és konfiguráció

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

Várt eredmény: Gunicorn indítás, kérés hozzáférési naplók, és alkalmazásüzenetek.
`azd monitor --logs` megnyit egy portál nézetet; nem streamel a terminálba.
Application Insights elő van készítve, de **ezt a Flask kód nem instrumentálja**;
stdout naplókhoz használd a Container Apps/Log Analytics-et.

Szerkeszd a `infra/app/api.bicep` fájlt CPU/memória, replika korlátok vagy skálázási szabályok miatt, majd
futtassa `azd up`. Az alapértelmezett értékek 0,5 vCPU, 1 GiB, minimum 0 / maximum 1 replika,
és az HTTP küszöbérték 50 egyidejű kérés. A skálázás nullára hidegindítási késleltetést okozhat.

A tárolóregisztrációs adatbázis rendszergazdai jelszavai le vannak tiltva. Az alkalmazás a privát lemezképeket a saját
felügyelt identitásával és egy, a tárolóregisztrációs adatbázis hatókörére korlátozott `AcrPull` hozzárendeléssel tölti le. Tartsa meg az identitást
és a szerepkör-hozzárendelést az alkalmazásmodullal együtt, amikor ezt a példát átalakítja.
A környezetnevek legfeljebb 25 karakter hosszúak lehetnek, hogy a létrehozott alkalmazás neve beleférjen a
Container Apps 32 karakteres korlátjába.

Tetszőleges `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL` vagy
`SCALE_TO_ZERO_TIMEOUT` értékek **nincsenek bekötve ehhez a sablonhoz vagy alkalmazáshoz**.
Egy érték beállítása nem automatikusan teszi futásidejű környezeti változóvá.
A kép explicit módon a 8000-es portot köti; ha változtatja a portot, frissítse együtt a Dockerfile-t, a Bicep ingress-t és a probe-okat.


## Fájlok

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## Helyi fejlesztés

Ebben a példa könyvtárban:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

Egy másik terminálban tesztelje az `http://localhost:8000/health`-t és a CRUD végpontokat.
Vagy építse meg és futtassa a tényleges képet:

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

A forráskódteszt várt eredménye: öt teszt sikeres. Ezek a CRUD-műveleteket, a hibás JSON-t,
az érvénytelen bemenet módosítás nélküli kezelését, az állapotellenőrzést és a hiányzó útvonalakat fedik le. A konténerkép nem root felhasználóként, egy
Gunicorn workerrel fut; ne növeld a workerek számát a
folyamaton belüli szótár lecserélése nélkül. Lásd a [verzió- és HTTP-tesztelési útmutatót](../README.md#versions-and-local-regression-checks)
a rögzített kiadásokhoz, hivatalos hivatkozásokhoz, tükörkonfigurációhoz és valós konténeres tesztekhez.

Csak kódváltoztatás esetén az első telepítés után futtassa az `azd deploy api`-ot.
Bicep változásokhoz futtassa az `azd up`-et az újratervezéshez és telepítéshez.

## Gyakorlati feladatok

### 1. Érvényesítse a bemenet elutasítását

**Kiindulópont:** telepített API, fent az `API_URL`.
**Cél:** ellenőrizze, hogy az API elutasítja a hibás JSON formátumokat és a hiányzó neveket.

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**Siker feltétele / megoldás:** mindkettő 400-as hibát ad vissza JSON hibával, nem 500-ast.
**Gyakori hiba:** a JSON tartalom-típus fejléc hiánya.

### 2. Adjon hozzá egy csak olvasható verzió végpontot

**Kiindulópont:** `src/app.py`. **Cél:** bővítse és telepítse újra az API-t.
Adja hozzá ezt az `if __name__ == '__main__':` blokk elé:

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

Futtassa az `azd deploy api`-et, majd az `curl --fail-with-body "${API_URL}/version"`-t.
**Siker feltétele:** HTTP 200 és `{"version":"1.0.0"}`.
**Gyakori hiba:** a route-ot az akadályozó `app.run()` hívás után elhelyezni, amikor
az `python src/app.py`-tal tesztelünk.

### Tudásellenőrzés

Miért nem elég egyetlen worker a tartós adatkezeléshez? Mert még egyetlen folyamat is elveszíti
a szótárát újraindításkor. Egy éles verziónak tartós, megosztott tárhelyre,
hitelesítésre, jogosultságkezelésre, migrációkra, tesztekre és működési megfigyelésre van szüksége.

## Költségek és hibakeresés

Ez nem garantáltan $0-ba kerülő telepítés: a Basic regisztráció és napló tárolás/betekintés
díjakat számíthat fel, még akkor is, ha az alkalmazás számítási kapacitása nulla. Használja a
[árkalkulátort](https://azure.microsoft.com/pricing/calculator/) a régiójára vonatkozóan.

- **Docker build hiba:** ellenőrizze `docker info`, a hálózati hozzáférést és a függőségeket.
- **Egészségtelen alkalmazás:** vizsgálja meg a konzol-/rendszernaplókat, és ellenőrizze, hogy az image port, az ingress
  és a probok összhangban vannak-e. A helyőrző nem lehet probe-olva a Flask porton.
- **403/jogosultság:** ellenőrizze az előfizetés és az erőforrás létrehozási jogosultságokat.
- **Elemek eltűnése:** a memóriabeli állapot újraindításkor/nullára skálázáskor törlődik; használjon adatbázist
  a tartós viselkedés érdekében.

## Takarítás és következő lépések

```bash
azd down
```

Tekintse át a törlési megerősítést, és ellenőrizze, hogy a dedikált erőforráscsoport eltávolításra került-e.
Ne használjon destruktív takarítást olyan erőforráscsoportra, amely nem kapcsolódó adatokat tartalmaz.

[Következő: Adatbázis alkalmazás](../../../../../examples/database-app) · [Mikroszolgáltatások](../../../../../examples/container-app/microservices) ·
[Konténer áttekintés](../README.md) · [Tanfolyam főoldal](../../../README.md) ·
[Jelentés hibáról](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->